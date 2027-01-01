package br.com.povminecraft;

import br.com.gritodepoder.poder.Fase;
import br.com.gritodepoder.poder.Poder;
import br.com.gritodepoder.rede.EfeitoS2C;
import br.com.gritodepoder.rede.EstadoS2C;
import com.google.gson.Gson;
import com.mojang.brigadier.StringReader;
import it.unimi.dsi.fastutil.ints.IntArrayList;
import it.unimi.dsi.fastutil.ints.IntList;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.fabricmc.fabric.api.client.rendering.v1.HudRenderCallback;
import net.fabricmc.fabric.api.client.rendering.v1.WorldRenderEvents;
import net.minecraft.client.Minecraft;
import net.minecraft.client.PrioritizeChunkUpdates;
import net.minecraft.client.Screenshot;
import net.minecraft.client.gui.screens.TitleScreen;
import net.minecraft.client.renderer.entity.EntityRendererProvider;
import net.minecraft.commands.arguments.blocks.BlockStateParser;
import net.minecraft.commands.arguments.item.ItemInput;
import net.minecraft.commands.arguments.item.ItemParser;
import net.minecraft.core.BlockPos;
import net.minecraft.core.particles.ParticleOptions;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.registries.Registries;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.Difficulty;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EquipmentSlot;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.component.FireworkExplosion;
import net.minecraft.world.level.GameRules;
import net.minecraft.world.level.GameType;
import net.minecraft.world.level.LevelSettings;
import net.minecraft.world.level.WorldDataConfiguration;
import net.minecraft.world.level.levelgen.WorldOptions;
import net.minecraft.world.level.levelgen.presets.WorldPresets;
import net.minecraft.world.phys.Vec3;

import java.io.IOException;
import java.io.Reader;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Arrays;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Semaphore;
import java.util.concurrent.TimeUnit;
import java.util.stream.Collectors;

/**
 * Filma uma cena quadro a quadro dentro do jogo. Tudo o que se mexe vem pronto em cena.json (feito por
 * ferramentas/animar.py); aqui só se monta o cenário, se aplica a pose de cada quadro e se salva a imagem.
 */
public class Gravador implements ClientModInitializer {
    private static final int QPS = 30, ESPERA = 160, IMAGENS_ANTES = 24;
    /** Imagens desenhadas depois do cenário pronto: com shader elas são lentas, e o mundo só se atualiza entre uma e outra. */
    private static int imagensAntes;
    private static final int POR_VISITA = 6;
    private static List<Integer> visitas;
    private static double[] camGravada;
    private static final Path PASTA = Path.of(System.getProperty("pov.cena", "."));
    private static final Set<Integer> SO_ESTES = Arrays.stream(System.getProperty("pov.quadros", "").split(","))
            .filter(s -> !s.isBlank()).map(s -> Integer.valueOf(s.trim())).collect(Collectors.toSet());

    public record Pose(float[] cabeca, float[] direito, float[] esquerdo, float[] pernas) { }

    private static class Cena {
        List<String> preparo;
        Map<String, Ator> atores;
        List<Quadro> quadros;
        /** Skin de quem filma (64x64), para o braço que aparece na tela. */
        String skin;
        List<Letreiros.Imagem> imagens;
        /** Quanto a mão vai para dentro da tela; sem isto, a posição feita para o graveto. */
        float[] mao;
        /** Mundo de água até o horizonte, em vez do gramado. */
        boolean mar;
    }

    private static class Ator {
        String tipo;
        Map<String, String> itens;
        String nome;
        Boneco.Visual visual;
    }

    private static class Quadro {
        double[] cam;
        Map<String, Marca> atores;
        List<String> eventos;
        /** Hora do mundo; sem isto, a do servidor. */
        Long hora;
        /** Abertura da lente deste plano, em graus. */
        Float fov;
        /** Primeiro quadro depois de um corte: é desenhado várias vezes, para o shader não misturar com o plano anterior. */
        boolean corte;
        /** Inventário e barra de itens por cima da imagem; sem isto, não aparecem. */
        Janela.Inventario inv;
        Janela.Barra barra;
    }

    public static class Marca {
        double[] p;
        float giro;
        float[] cabeca, direito, esquerdo, pernas;
        /** Deitar ou cair: giros em graus e deslocamento, a partir dos pés. */
        float[] tomba;
        /** Força dos olhos e luzes, de 0 a 1. */
        float brilho;
        /** Peças extras: giro x y z, deslocamento x y z, escala x y z. */
        Map<String, float[]> pecas;
        /** Ar no peito, de 0 a 1: estufa o tronco e levanta ombros e cabeça. */
        float respira;
    }

    private static Cena cena;
    private static final Map<String, LivingEntity> elenco = new HashMap<>();
    private static final Map<Integer, Pose> poses = new HashMap<>();
    private static final Map<Integer, Marca> marcas = new HashMap<>();
    private static final Map<Integer, Boneco> bonecos = new HashMap<>();
    private static final Map<String, String> nomes = new HashMap<>(), falas = new HashMap<>();
    private static final Map<String, Float> alturas = new HashMap<>();
    public static ResourceLocation skin;
    private static boolean criando;
    private static int espera = -1;
    /** -1 enquanto o cenário carrega; depois, o quadro que está sendo desenhado. */
    private static int quadro = -1;
    private static long inicio, ultimoReal;
    private static int comEventos = -1, repetidos;
    private static final ExecutorService gravadores = Executors.newFixedThreadPool(3);
    private static final Semaphore vagas = new Semaphore(8);

    @Override
    public void onInitializeClient() {
        try (Reader r = Files.newBufferedReader(PASTA.resolve("cena.json"))) {
            cena = new Gson().fromJson(r, Cena.class);
            Files.createDirectories(PASTA.resolve("quadros"));
        } catch (IOException e) {
            throw new IllegalStateException("Passe a pasta da cena em -Pcena", e);
        }
        ClientTickEvents.END_CLIENT_TICK.register(Gravador::preparar);
        WorldRenderEvents.AFTER_ENTITIES.register(c -> {
            if (quadro >= 0) Letreiros.desenhar(c, cena.imagens);
        });
        HudRenderCallback.EVENT.register((g, t) -> {
            if (quadro >= 0 && quadro < cena.quadros.size()) Janela.desenhar(g, cena.quadros.get(quadro).inv, cena.quadros.get(quadro).barra, elenco);
            if (quadro >= 0) Letreiros.textos(g, elenco, nomes, falas, alturas);
        });
    }

    private static void reacender(net.minecraft.world.level.Level mundo) {
        var vistos = new java.util.HashSet<Long>();
        int n = 0;
        for (int i = 0; i < cena.quadros.size(); i += 10) {
            var c = cena.quadros.get(i).cam;
            int cx = Math.floorDiv((int) c[0], 16), cz = Math.floorDiv((int) c[2], 16);
            for (int x = cx - 2; x <= cx + 2; x++) for (int z = cz - 2; z <= cz + 2; z++) {
                if (!vistos.add(net.minecraft.world.level.ChunkPos.asLong(x, z)) || !mundo.hasChunk(x, z)) continue;
                var pedaco = mundo.getChunk(x, z);
                for (int y = -64; y < -20; y++) for (int a = 0; a < 16; a++) for (int b = 0; b < 16; b++) {
                    var pos = new net.minecraft.core.BlockPos(x * 16 + a, y, z * 16 + b);
                    if (pedaco.getBlockState(pos).getLightEmission() > 0) { mundo.getLightEngine().checkBlock(pos); n++; }
                }
            }
        }
        System.out.println("[pov] luzes reacesas: " + n);
    }

    private static void preparar(Minecraft mc) {
        if (!criando && mc.screen instanceof TitleScreen && mc.getOverlay() == null) {
            criando = true;
            GameRules regras = new GameRules();
            for (var r : List.of(GameRules.RULE_DAYLIGHT, GameRules.RULE_DOMOBSPAWNING, GameRules.RULE_WEATHER_CYCLE,
                    GameRules.RULE_SENDCOMMANDFEEDBACK, GameRules.RULE_ANNOUNCE_ADVANCEMENTS)) regras.getRule(r).set(false, null);
            regras.getRule(GameRules.RULE_RANDOMTICKING).set(0, null);
            mc.createWorldOpenFlows().createFreshLevel("pov-" + System.currentTimeMillis(),
                    new LevelSettings("pov", GameType.SURVIVAL, false, Difficulty.PEACEFUL, true, regras, WorldDataConfiguration.DEFAULT),
                    new WorldOptions(1, false, false),
                    r -> {
                        var d = r.registryOrThrow(Registries.WORLD_PRESET).getHolderOrThrow(WorldPresets.FLAT).value().createWorldDimensions();
                        if (!cena.mar) return d;
                        // "mar": true na cena = mundo de água até o horizonte, com a cor do bosque de cerejeiras
                        var f = new net.minecraft.world.level.levelgen.flat.FlatLevelGeneratorSettings(java.util.Optional.empty(),
                                r.lookupOrThrow(Registries.BIOME).getOrThrow(net.minecraft.world.level.biome.Biomes.CHERRY_GROVE), List.of());
                        f.getLayersInfo().add(new net.minecraft.world.level.levelgen.flat.FlatLayerInfo(1, net.minecraft.world.level.block.Blocks.LIGHT_BLUE_CONCRETE));
                        f.getLayersInfo().add(new net.minecraft.world.level.levelgen.flat.FlatLayerInfo(3, net.minecraft.world.level.block.Blocks.WATER));
                        f.updateLayers();
                        return d.replaceOverworldGenerator(r, new net.minecraft.world.level.levelgen.FlatLevelSource(f));
                    }, mc.screen);
        }
        if (quadro >= 0 || mc.player == null || mc.level == null || mc.screen != null) return;
        if (++espera == 5) {
            var s = mc.getSingleplayerServer();
            s.execute(() -> cena.preparo.forEach(c -> {
                if (c.startsWith("carregar ")) {        // carregar <raio em chunks>: sem isto, comando em lugar distante é ignorado
                    int r = Integer.parseInt(c.substring(9));
                    for (int x = -r; x <= r; x++) for (int z = -r; z <= r; z++) {
                        s.overworld().setChunkForced(x, z, true);
                        s.overworld().getChunk(x, z);
                    }
                } else s.getCommands().performPrefixedCommand(s.createCommandSourceStack(), c);
            }));
        }
        if (espera < 5) return;
        // antes de gravar, passa por onde cada corte cai: assim todos os lugares já estão montados na hora
        if (visitas == null) {
            visitas = new java.util.ArrayList<>();
            var lugares = new java.util.HashSet<String>();      // cada lugar uma vez só, olhando para os quatro lados: a câmera pode virar no meio da cena
            for (int i = 0; i < cena.quadros.size(); i++) if (i % 45 == 0 || cena.quadros.get(i).corte) {
                var c = cena.quadros.get(i).cam;
                if (lugares.add(Math.floorDiv((int) c[0], 16) + "," + Math.floorDiv((int) c[2], 16))) for (int g = 0; g < 4; g++) visitas.add(i * 4 + g);
            }
        }
        int v = espera > ESPERA ? imagensAntes / POR_VISITA : visitas.size();
        if (v < visitas.size()) {
            var q = cena.quadros.get(visitas.get(v) / 4);
            double[] era = q.cam;
            q.cam = era.clone();
            q.cam[3] = era[3] + 90 * (visitas.get(v) % 4);
            aplicarCamera(mc, q);
            q.cam = era;
        } else aplicarCamera(mc, cena.quadros.get(0));
        // a luz às vezes chegava pela metade (casa escura ou manchada, diferente a cada gravação): acende tudo de novo, no servidor e na tela
        if (espera == 70 || espera == 110) { var s = mc.getSingleplayerServer(); s.execute(() -> reacender(s.overworld())); }
        if (espera == 145) reacender(mc.level);
        if (espera == ESPERA) {
            mc.levelRenderer.allChanged();      // refaz o mundo inteiro: com shader algum pedaço podia ficar velho
            imagensAntes = 0;
        }
        if (espera >= ESPERA && imagensAntes >= IMAGENS_ANTES + visitas.size() * POR_VISITA) {
            mc.gameRenderer.setRenderBlockOutline(false);
            mc.options.prioritizeChunkUpdates().set(PrioritizeChunkUpdates.NEARBY);
            if (cena.skin != null) skin = Boneco.carregar(PASTA.resolve(cena.skin), "skin");
            if (cena.imagens != null) Letreiros.carregar(PASTA, cena.imagens);
            cena.atores.forEach((nome, a) -> elenco.put(nome, criar(mc, nome, a)));
            inicio = ultimoReal;
            quadro = 0;
            System.out.println("[pov] gravando " + cena.quadros.size() + " quadros em " + mc.getWindow().getWidth() + "x" + mc.getWindow().getHeight());
        }
    }

    private static LivingEntity criar(Minecraft mc, String nome, Ator a) {
        LivingEntity e = (LivingEntity) BuiltInRegistries.ENTITY_TYPE.get(ResourceLocation.parse(a.tipo)).create(mc.level);
        e.setId(-1000 - elenco.size());
        e.noCulling = true;
        if (a.itens != null) a.itens.forEach((lugar, item) -> vestir(mc, e, lugar, item));
        if (a.nome != null) nomes.put(nome, a.nome);
        if (a.visual != null) {
            var d = mc.getEntityRenderDispatcher();
            bonecos.put(e.getId(), new Boneco(new EntityRendererProvider.Context(d, mc.getItemRenderer(), mc.getBlockRenderer(), d.getItemInHandRenderer(),
                    mc.getResourceManager(), mc.getEntityModels(), mc.font), PASTA, nome, a.visual));
            alturas.put(nome, a.visual.tamanho);
        }
        double[] p = cena.quadros.getFirst().atores.get(nome).p;
        e.setPos(p[0], p[1], p[2]);
        mc.level.addEntity(e);
        return e;
    }

    private static void vestir(Minecraft mc, LivingEntity e, String lugar, String item) {
        try {
            var r = new ItemParser(mc.level.registryAccess()).parse(new StringReader(item));
            e.setItemSlot(EquipmentSlot.byName(lugar), item.endsWith("air") ? ItemStack.EMPTY : new ItemInput(r.item(), r.components()).createItemStack(1, false));
        } catch (com.mojang.brigadier.exceptions.CommandSyntaxException x) {
            throw new IllegalArgumentException(item, x);
        }
    }

    /** Só o roteiro manda no golpe; o servidor corre em outro tempo e é ignorado (EstadoDoRoteiro). */
    public static boolean estadoDoRoteiro;

    /** golpe CARREGANDO|SOLTANDO|NADA carga alcance volume */
    private static void golpe(Minecraft mc, String[] p) {
        boolean nada = p[1].equals("NADA");
        var estado = new EstadoS2C(mc.player.getId(), (byte) (nada ? -1 : Poder.KAMEHAMEHA.ordinal()), (byte) (nada ? 0 : Fase.valueOf(p[1]).ordinal()),
                Float.parseFloat(p[2]), Float.parseFloat(p[3]), Float.parseFloat(p[4]), (byte) -1, 100);
        estadoDoRoteiro = true;
        try {
            var m = br.com.gritodepoder.cliente.GritoDePoderCliente.class.getDeclaredMethod("receberEstado", Minecraft.class, EstadoS2C.class);
            m.setAccessible(true);
            m.invoke(null, mc, estado);
        } catch (ReflectiveOperationException x) {
            throw new IllegalStateException(x);
        } finally {
            estadoDoRoteiro = false;
        }
    }

    /** Chamado uma vez por volta do jogo, antes dos ticks. */
    public static long relogio(long real) {
        ultimoReal = real;
        Minecraft mc = Minecraft.getInstance();
        if (quadro < 0) return real;
        if (quadro >= cena.quadros.size()) {
            if (!gravadores.isShutdown()) {
                gravadores.shutdown();
                try {
                    gravadores.awaitTermination(2, TimeUnit.MINUTES);
                } catch (InterruptedException ignored) { }
                System.out.println("[pov] pronto");
                mc.stop();
            }
            return inicio + quadro * 1000L / QPS;
        }
        posar();
        List<String> eventos = cena.quadros.get(quadro).eventos;
        if (eventos != null && comEventos < quadro) {
            comEventos = quadro;
            eventos.forEach(e -> evento(mc, e));
        }
        mc.noRender = !SO_ESTES.isEmpty() && !SO_ESTES.contains(quadro);
        long agora = inicio + quadro * 1000L / QPS;
        if (mc.noRender) quadro++;
        return agora;
    }

    public static long nanos(long real) {
        return quadro < 0 ? real : (inicio + quadro * 1000L / QPS) * 1_000_000L;
    }

    private static void evento(Minecraft mc, String e) {
        String[] p = e.split(" ");
        try {
            switch (p[0]) {
                case "bloco" -> mc.level.setBlock(new BlockPos(Integer.parseInt(p[1]), Integer.parseInt(p[2]), Integer.parseInt(p[3])),
                        BlockStateParser.parseForBlock(mc.level.holderLookup(Registries.BLOCK), p[4], false).blockState(), 2 | 16);
                case "particula" -> mc.level.addParticle((ParticleOptions) BuiltInRegistries.PARTICLE_TYPE.get(ResourceLocation.parse(p[1])), true,
                        Double.parseDouble(p[2]), Double.parseDouble(p[3]), Double.parseDouble(p[4]),
                        Double.parseDouble(p[5]), Double.parseDouble(p[6]), Double.parseDouble(p[7]));
                case "item" -> vestir(mc, elenco.get(p[1]), p[2], p[3]);
                case "bau" -> mc.level.getBlockEntity(new BlockPos(Integer.parseInt(p[1]), Integer.parseInt(p[2]), Integer.parseInt(p[3]))).triggerEvent(1, Integer.parseInt(p[4]));
                case "golpe" -> golpe(mc, p);
                case "explosao" -> br.com.gritodepoder.cliente.render.Efeitos.receber(new EfeitoS2C(EfeitoS2C.EXPLOSAO,
                        new Vec3(Double.parseDouble(p[1]), Double.parseDouble(p[2]), Double.parseDouble(p[3])), Float.parseFloat(p[4]), Poder.KAMEHAMEHA.cor));
                case "fala" -> falas.put(p[1], e.substring(6 + p[1].length()));
                case "cala" -> falas.remove(p[1]);
                case "nome" -> nomes.put(p[1], e.substring(6 + p[1].length()));
                case "fogos" -> mc.level.createFireworks(Double.parseDouble(p[1]), Double.parseDouble(p[2]), Double.parseDouble(p[3]), 0, 0, 0,
                        List.of(new FireworkExplosion(FireworkExplosion.Shape.valueOf(p[4]), new IntArrayList(Arrays.stream(p[5].split(",")).mapToInt(x -> Integer.parseInt(x, 16)).toArray()),
                                IntList.of(0xFFFFFF), true, true)));
                case "balancar" -> mc.player.swing(InteractionHand.MAIN_HAND);
                default -> throw new IllegalArgumentException(e);
            }
        } catch (com.mojang.brigadier.exceptions.CommandSyntaxException x) {
            throw new IllegalArgumentException(e, x);
        }
    }

    private static void aplicarCamera(Minecraft mc, Quadro q) {
        var j = mc.player;
        double[] c = q.cam;
        j.setPos(c[0], c[1], c[2]);
        j.setDeltaMovement(0, 0, 0);
        j.xo = j.xOld = c[0]; j.yo = j.yOld = c[1]; j.zo = j.zOld = c[2];
        j.setYRot((float) c[3]); j.yRotO = (float) c[3];
        j.setXRot((float) c[4]); j.xRotO = (float) c[4];
        j.yHeadRot = j.yHeadRotO = j.yBodyRot = j.yBodyRotO = (float) c[3];
    }

    /** Campo de visão exato do quadro (mixin ZoomLiso). */
    public static Float zoom() {
        return quadro < 0 || quadro >= cena.quadros.size() ? null : cena.quadros.get(quadro).fov;
    }

    /** Põe câmera e atores no lugar exato do quadro (de novo antes do desenho, porque o tick mexe neles). */
    public static void posar() {
        if (quadro < 0 || quadro >= cena.quadros.size()) return;
        Minecraft mc = Minecraft.getInstance();
        Quadro q = cena.quadros.get(quadro);
        aplicarCamera(mc, q);
        if (q.fov != null) mc.options.fov().set(Math.clamp(Math.round(q.fov), 30, 110));
        if (q.hora != null) mc.level.setDayTime(q.hora);
        mc.getToasts().clear();
        q.atores.forEach((nome, m) -> {
            LivingEntity e = elenco.get(nome);
            e.setPos(m.p[0], m.p[1], m.p[2]);
            e.setDeltaMovement(0, 0, 0);
            e.xo = e.xOld = m.p[0]; e.yo = e.yOld = m.p[1]; e.zo = e.zOld = m.p[2];
            e.setYRot(m.giro); e.yRotO = m.giro;
            e.yBodyRot = e.yBodyRotO = e.yHeadRot = e.yHeadRotO = m.giro;
            e.setXRot(0); e.xRotO = 0;
            marcas.put(e.getId(), m);
            poses.put(e.getId(), new Pose(m.cabeca, m.direito, m.esquerdo, m.pernas));
        });
    }

    public static Marca marca(Entity e) {
        return marcas.get(e.getId());
    }

    public static Boneco desenhista(Entity e) {
        return bonecos.get(e.getId());
    }

    public static float[] mao() {
        return cena.mao == null ? new float[]{-0.2F, -0.15F, -0.55F} : cena.mao;
    }

    public static Pose pose(Entity e) {
        return poses.get(e.getId());
    }

    public static void salvar() {
        if (quadro < 0 && espera > 10) imagensAntes++;
        if (quadro < 0 || quadro >= cena.quadros.size()) return;
        // no corte, espera o lugar novo terminar de montar (parede que faltava aparecia furada)
        double[] c = cena.quadros.get(quadro).cam;
        boolean longe = camGravada == null || Math.hypot(c[0] - camGravada[0], c[2] - camGravada[2]) > 12;      // mudou de lugar: o mundo de lá ainda está chegando
        var nivel = Minecraft.getInstance().level;
        boolean chegou = nivel != null && nivel.hasChunk(Math.floorDiv((int) c[0], 16), Math.floorDiv((int) c[2], 16));
        if ((cena.quadros.get(quadro).corte || longe) && (repetidos++ < (longe ? 60 : 7) || repetidos < 120 && !(chegou && Minecraft.getInstance().levelRenderer.hasRenderedAllSections()))) return;
        // virada rápida: redesenha, senão a parede e a gente que acabaram de entrar na tela ainda não aparecem
        if (camGravada != null && !longe && !cena.quadros.get(quadro).corte && repetidos++ < 4
                && (Math.abs(((c[3] - camGravada[3]) % 360 + 540) % 360 - 180) > 4 || Math.hypot(c[0] - camGravada[0], c[2] - camGravada[2]) > .7)) return;
        camGravada = c;
        repetidos = 0;
        int n = quadro++;
        var img = Screenshot.takeScreenshot(Minecraft.getInstance().getMainRenderTarget());
        vagas.acquireUninterruptibly();
        gravadores.execute(() -> {
            try (img) {
                img.writeToFile(PASTA.resolve("quadros").resolve(String.format("%05d.png", n)));
            } catch (IOException x) {
                throw new IllegalStateException(x);
            } finally {
                vagas.release();
            }
        });
        if (n % 30 == 0) System.out.println("[pov] quadro " + n);
    }
}
