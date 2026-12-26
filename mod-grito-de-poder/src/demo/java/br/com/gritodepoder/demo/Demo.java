package br.com.gritodepoder.demo;

import br.com.gritodepoder.cliente.TelaVoz;
import br.com.gritodepoder.poder.Lutadores;
import br.com.gritodepoder.poder.Poder;
import br.com.gritodepoder.rede.VozC2S;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.minecraft.client.CameraType;
import net.minecraft.client.Minecraft;
import net.minecraft.client.Screenshot;
import net.minecraft.client.gui.screens.TitleScreen;
import net.minecraft.core.registries.Registries;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.Difficulty;
import net.minecraft.world.level.GameRules;
import net.minecraft.world.level.GameType;
import net.minecraft.world.level.LevelSettings;
import net.minecraft.world.level.WorldDataConfiguration;
import net.minecraft.world.level.levelgen.WorldOptions;
import net.minecraft.world.level.levelgen.presets.WorldPresets;

import java.util.Map;
import java.util.TreeMap;
import java.util.function.Consumer;

/**
 * Só para desenvolvimento (não vai no .jar): abre um mundo plano, solta os golpes e tira fotos em run/screenshots.
 * Uso: gradle runDemo -Pcena=kamehameha   (com -Pwav=arquivo.wav, quem solta é a voz do arquivo)
 */
public class Demo implements ClientModInitializer {
    private static final String CENA = System.getProperty("demo.cena", "kamehameha");
    private final Map<Integer, Consumer<Minecraft>> roteiro = new TreeMap<>();
    private int tick = -1, fim;
    private boolean criando;
    /** x, y, z, giro, inclinação; null = câmera normal. */
    public static volatile double[] camera;

    @Override
    public void onInitializeClient() {
        ClientTickEvents.END_CLIENT_TICK.register(this::tick);
    }

    private void tick(Minecraft mc) {
        if (!criando && mc.screen instanceof TitleScreen && mc.getOverlay() == null) {
            criando = true;
            mc.options.renderDistance().set(6);
            mc.options.pauseOnLostFocus = false;
            GameRules regras = new GameRules();
            regras.getRule(GameRules.RULE_DAYLIGHT).set(false, null);
            regras.getRule(GameRules.RULE_DOMOBSPAWNING).set(false, null);
            regras.getRule(GameRules.RULE_WEATHER_CYCLE).set(false, null);
            regras.getRule(GameRules.RULE_SENDCOMMANDFEEDBACK).set(false, null);
            regras.getRule(GameRules.RULE_ANNOUNCE_ADVANCEMENTS).set(false, null);
            mc.createWorldOpenFlows().createFreshLevel("demo-" + System.currentTimeMillis(),
                    new LevelSettings("demo", GameType.CREATIVE, false, Difficulty.NORMAL, true, regras, WorldDataConfiguration.DEFAULT),
                    new WorldOptions(1, false, false),
                    r -> r.registryOrThrow(Registries.WORLD_PRESET).getHolderOrThrow(WorldPresets.FLAT).value().createWorldDimensions(), mc.screen);
        }
        if (mc.player == null || mc.level == null || mc.screen != null && !(mc.screen instanceof TelaVoz)) return;
        if (tick++ < 0) montar(mc);
        Consumer<Minecraft> a = roteiro.get(tick);
        if (a != null) a.accept(mc);
        if (tick > fim) mc.stop();
    }

    // ------------------------------------------------------------ cenas

    private void montar(Minecraft mc) {
        cmd(mc, 1, "time set " + System.getProperty("demo.hora", "6000"));
        cmd(mc, 1, "tp @s 0.5 -60 0.5 0 0");
        for (int i = -2; i <= 2; i++) cmd(mc, 2, "summon zombie " + (i * 2 + 0.5) + " -60 " + (17 + i % 2) + " {PersistenceRequired:1b,ArmorItems:[{},{},{},{id:\"stone_button\",count:1}]}");
        cmd(mc, 2, "fill -7 -60 26 8 -52 28 stone_bricks");
        switch (CENA) {
            case "kamehameha" -> {
                camera(20, -2.6, -58.5, 3.6, 0.3, -58.9, 0.5);
                em(30, m -> voz(m, Poder.KAMEHAMEHA, VozC2S.INICIAR));
                gritar(31, 175, Poder.KAMEHAMEHA);
                foto(55, "kame_carga1");
                foto(88, "kame_carga2");
                em(95, m -> voz(m, Poder.KAMEHAMEHA, VozC2S.SOLTAR));
                foto(104, "kame_solta1");
                camera(108, -8, -56, -1, 3, -58.5, 9);
                foto(116, "kame_solta2");
                semCamera(120, CameraType.THIRD_PERSON_BACK);
                foto(128, "kame_atras");
                semCamera(134, CameraType.FIRST_PERSON);
                foto(142, "kame_primeira");
                camera(146, -10, -54, 12, 0.5, -58, 26);
                foto(190, "kame_depois");
                fim = 200;
            }
            case "primeira" -> {
                em(30, m -> voz(m, Poder.KAMEHAMEHA, VozC2S.INICIAR));
                gritar(31, 110, Poder.KAMEHAMEHA);
                foto(70, "p_carga");
                em(80, m -> voz(m, Poder.KAMEHAMEHA, VozC2S.SOLTAR));
                foto(100, "p_feixe");
                em(200, m -> voz(m, Poder.RASENGAN, VozC2S.SOLTAR));
                foto(225, "p_rasengan");
                em(230, m -> voz(m, Poder.CHIDORI, VozC2S.SOLTAR));
                foto(240, "p_chidori");
                em(270, m -> m.setScreen(new TelaVoz()));
                foto(280, "p_tela");
                fim = 290;
            }
            case "genki" -> {
                camera(20, -14, -58, -10, 1, -54, 3);
                em(30, m -> voz(m, Poder.GENKI_DAMA, VozC2S.INICIAR));
                gritar(31, 175, Poder.GENKI_DAMA);
                foto(60, "genki_carga1");
                foto(125, "genki_carga2");
                em(130, m -> voz(m, Poder.GENKI_DAMA, VozC2S.SOLTAR));
                foto(142, "genki_voa");
                for (int i = 0; i < 5; i++) foto(150 + i * 6, "genki_boom" + i);
                foto(215, "genki_cratera");
                fim = 220;
            }
            case "naruto" -> {
                camera(20, -1.6, -58.6, 3.4, 0.4, -59, 0.6);
                em(30, m -> voz(m, Poder.RASENGAN, VozC2S.SOLTAR));
                foto(60, "rasengan");
                cmd(mc, 62, "summon zombie 0.5 -60 3.2 {NoAI:1b}");
                em(70, m -> m.getSingleplayerServer().execute(() -> Lutadores.acertarComRasengan(jogador(m), jogador(m).position().add(0, 1, 2.5))));
                foto(76, "rasengan_bate");
                em(110, m -> voz(m, Poder.CHIDORI, VozC2S.SOLTAR));
                foto(121, "chidori_carga");
                camera(123, -7, -57.6, 6, 0.5, -59, 7);
                foto(131, "chidori_corre");
                fim = 150;
            }
            case "aura" -> {
                camera(20, 1.5, -58.9, 3.4, 0.5, -58.9, 0.5);
                em(30, m -> voz(m, Poder.SUPER_SAIYAJIN, VozC2S.SOLTAR));
                foto(52, "ssj_transforma");
                foto(68, "ssj_estouro");
                foto(110, "ssj_frente");
                camera(112, -1.8, -57.6, -1.9, 0.5, -58.6, 0.5);
                foto(122, "ssj_costas");
                camera(124, -11, -54.5, -10, 0.5, -59, 0.5);
                cmd(mc, 125, "summon zombie 3 -60 3"); cmd(mc, 125, "summon zombie -2 -60 4"); cmd(mc, 125, "summon zombie 2 -60 -3");
                em(140, m -> voz(m, Poder.SHINRA_TENSEI, VozC2S.SOLTAR));
                foto(144, "shinra1");
                foto(149, "shinra2");
                fim = 160;
            }
            case "voz" -> {
                // Quem solta é a gravação passada em -Pwav: teste de ponta a ponta.
                camera(20, -4.5, -57.8, 5.4, 0.6, -58.7, 2);
                for (int i = 0; i < 46; i++) foto(30 + i * 10, String.format("voz_%02d", i));
                fim = 495;
            }
            default -> throw new IllegalArgumentException("Cena desconhecida: " + CENA);
        }
    }

    private void em(int t, Consumer<Minecraft> a) {
        roteiro.merge(t, a, Consumer::andThen);
    }

    private void cmd(Minecraft mc, int t, String c) {
        em(t, m -> m.player.connection.sendCommand(c));
    }

    private void foto(int t, String nome) {
        em(t, m -> Screenshot.grab(m.gameDirectory, nome + ".png", m.getMainRenderTarget(), c -> { }));
    }

    private void gritar(int de, int ate, Poder p) {
        for (int t = de; t < ate; t += 2) em(t, m -> voz(m, p, VozC2S.VOLUME));
    }

    /** Posição do olho da câmera, já olhando para um ponto. */
    private void camera(int t, double x, double y, double z, double ax, double ay, double az) {
        em(t, m -> {
            double dx = ax - x, dy = ay - y, dz = az - z;
            camera = new double[]{x, y, z, Math.toDegrees(Math.atan2(-dx, dz)), -Math.toDegrees(Math.atan2(dy, Math.hypot(dx, dz)))};
            m.options.setCameraType(CameraType.THIRD_PERSON_BACK);
        });
    }

    private void semCamera(int t, CameraType tipo) {
        em(t, m -> {
            camera = null;
            m.options.setCameraType(tipo);
        });
    }

    private static ServerPlayer jogador(Minecraft m) {
        return m.getSingleplayerServer().getPlayerList().getPlayers().getFirst();
    }

    private static void voz(Minecraft m, Poder p, byte acao) {
        m.getSingleplayerServer().execute(() -> Lutadores.ouvir(jogador(m), new VozC2S((byte) p.ordinal(), acao, 0.85F)));
    }
}
