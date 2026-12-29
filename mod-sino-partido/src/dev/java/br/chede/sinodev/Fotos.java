package br.chede.sinodev;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.client.Estado;
import br.chede.sinopartido.client.SinoPartidoClient;
import br.chede.sinopartido.client.tela.*;
import br.chede.sinopartido.core.*;
import br.chede.sinopartido.entidade.*;
import br.chede.sinopartido.horda.Horda;
import br.chede.sinopartido.mundo.ModMundo;
import br.chede.sinopartido.rede.Rede;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.minecraft.client.KeyMapping;
import net.minecraft.client.Minecraft;
import net.minecraft.client.Screenshot;
import net.minecraft.client.gui.screens.TitleScreen;
import net.minecraft.core.BlockPos;
import net.minecraft.core.registries.Registries;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.tags.TagKey;
import net.minecraft.world.Difficulty;
import net.minecraft.world.level.GameRules;
import net.minecraft.world.level.GameType;
import net.minecraft.world.level.LevelSettings;
import net.minecraft.world.level.WorldDataConfiguration;
import net.minecraft.world.level.levelgen.WorldOptions;
import net.minecraft.world.level.levelgen.presets.WorldPresets;

import java.util.ArrayDeque;
import java.util.Deque;
import java.util.function.Consumer;

/** Joga sozinho e tira fotos. -Proteiro escolhe a sequência. */
public class Fotos implements ClientModInitializer {
    private record Passo(int espera, Runnable faz) {}
    private final Deque<Passo> fila = new ArrayDeque<>(); private int espera; private boolean montado, criado; private Minecraft mc;
    private void p(int depois, Runnable r) { fila.add(new Passo(depois, r)); }
    private void s(int depois, Consumer<ServerPlayer> f) { p(depois, () -> mc.getSingleplayerServer().execute(() -> f.accept(mc.getSingleplayerServer().getPlayerList().getPlayers().getFirst()))); }
    private void cmd(int depois, String... c) { s(depois, j -> { for (String x : c) j.server.getCommands().performPrefixedCommand(j.createCommandSourceStack().withPermission(4).withSuppressedOutput(), x); }); }
    private void foto(String n) { p(2, () -> Screenshot.grab(mc.gameDirectory, n + ".png", mc.getMainRenderTarget(), c -> System.out.println("FOTO " + n))); }

    @Override public void onInitializeClient() {
        if (!Boolean.getBoolean("sino.fotos")) return;
        ClientTickEvents.END_CLIENT_TICK.register(m -> {
            mc = m;
            if (!criado) {
                if (!(m.screen instanceof TitleScreen) && !(m.screen instanceof net.minecraft.client.gui.screens.AccessibilityOnboardingScreen)) return;
                criado = true; m.options.renderDistance().set(9); m.options.pauseOnLostFocus = false; m.options.guiScale().set(3); m.resizeDisplay(); m.options.tutorialStep = net.minecraft.client.tutorial.TutorialSteps.NONE;
                String r = System.getProperty("sino.roteiro", "ui"); long sem = Long.getLong("sino.semente", 2026L);
                var regras = new GameRules(); regras.getRule(GameRules.RULE_DOMOBSPAWNING).set(false, null); regras.getRule(GameRules.RULE_DAYLIGHT).set(false, null); regras.getRule(GameRules.RULE_WEATHER_CYCLE).set(false, null);
                boolean plano = !r.startsWith("mundo");
                m.createWorldOpenFlows().createFreshLevel("t" + System.currentTimeMillis(), new LevelSettings("t", GameType.CREATIVE, false, Difficulty.NORMAL, true, regras, WorldDataConfiguration.DEFAULT), new WorldOptions(sem, true, false),
                        a -> plano ? a.registryOrThrow(Registries.WORLD_PRESET).getHolderOrThrow(WorldPresets.FLAT).value().createWorldDimensions() : WorldPresets.createNormalWorldDimensions(a), m.screen);
                return;
            }
            if (m.player == null || m.level == null || m.getSingleplayerServer() == null) return;
            if (!montado) { montado = true; espera = 60; roteiro(System.getProperty("sino.roteiro", "ui")); }
            if (--espera > 0) return;
            Passo q = fila.poll();
            if (q == null) { System.out.println("FIM DO ROTEIRO"); m.stop(); espera = 9999; return; }
            try { q.faz.run(); } catch (Throwable t) { System.out.println("PASSO FALHOU " + t); t.printStackTrace(); }
            espera = q.espera;
        });
    }

    private void jurar(Especie e, Juramento j) { s(10, p -> { p.setAttached(Progresso.DADOS, new Dados()); p.getInventory().clearContent(); Progresso.escolher(p, e, j); p.getInventory().selected = 0; }); p(5, () -> { if (mc.screen instanceof TelaEscolha) mc.setScreen(null); }); }
    private void camera(double x, double y, double z, float yaw, float pitch) { cmd(6, String.format(java.util.Locale.ROOT, "tp @s %.2f %.2f %.2f %.1f %.1f", x, y, z, yaw, pitch)); }
    private void limpa() { cmd(4, "kill @e[type=!player]"); }

    private void roteiro(String lista) { for (String r : lista.split(",")) { p(3, () -> { mc.setScreen(null); mc.options.hideGui = false; mc.options.setCameraType(net.minecraft.client.CameraType.FIRST_PERSON); }); limpa(); cmd(3, "gamemode creative @s", "tp @s 0 -60 0 0 0", "effect clear @s"); um(r); } }

    private void um(String r) {
        cmd(5, "time set 6000", "gamerule sendCommandFeedback false", "gamerule doImmediateRespawn true");
        switch (r) {
            case "testes" -> { jurar(Especie.HUMANO, Juramento.GUERREIRO); cmd(5, "gamerule sendCommandFeedback true"); s(320, j -> j.server.getCommands().performPrefixedCommand(j.createCommandSourceStack().withPermission(4), "test runall")); }
            case "ui" -> ui(); case "bichos" -> bichos(); case "povos" -> povos(); case "combate" -> combate(); case "horda" -> horda(); case "voz" -> voz(); case "dragao" -> dragao();
            case "mundo_reino" -> mundoReino(); case "mundo_lugares" -> mundoLugares();
            default -> System.out.println("roteiro desconhecido " + r);
        }
    }

    private void ui() {
        p(20, () -> { if (!(mc.screen instanceof TelaEscolha)) mc.setScreen(new TelaEscolha()); ((TelaEscolha) mc.screen).especie = 1; }); foto("ui1_especie");
        p(20, () -> { TelaEscolha t = (TelaEscolha) mc.screen; t.juramento = 3; t.etapa = 1; }); foto("ui2_juramento");
        p(20, () -> { TelaEscolha t = (TelaEscolha) mc.screen; t.especie = 1; t.juramento = 0; t.avancar(); });
        s(20, j -> { Dados d = Progresso.de(j); d.nivel = 14; d.pontos = 6; d.forca = 7; d.vitalidade = 5; d.feiticos = 0x3FF; d.veio = 62; d.fragmentos = 3; d.reputacao = new int[]{42, -20, 80, 6}; d.badaladas = 6; d.missao = new Missao(); d.missao.alvo = "sinopartido:rastejo"; d.missao.total = 8; d.missao.feito = 5; Progresso.aplicarAtributos(j, d); d.sujo = true; });
        p(30, () -> Estado.tituloEm = 0); foto("ui3_hud"); p(15, () -> mc.setScreen(new TelaLivro())); foto("ui4_heroi"); p(10, () -> ((TelaLivro) mc.screen).aba = 1); foto("ui5_feiticos"); p(10, () -> ((TelaLivro) mc.screen).aba = 2); foto("ui6_reinos"); p(10, () -> ((TelaLivro) mc.screen).aba = 3); foto("ui7_guia"); p(10, () -> mc.setScreen(new TelaRoda())); foto("ui8_roda");
        p(5, () -> mc.setScreen(null)); s(20, j -> { Morador m = Registros.MORADOR.create(j.serverLevel()).configurar(Morador.Oficio.GUILDA, Especie.ARARI, Reino.IGARAUNA, 0); m.moveTo(j.getX(), j.getY(), j.getZ() + 3, 180, 0); j.serverLevel().addFreshEntity(m); m.mobInteract(j, net.minecraft.world.InteractionHand.MAIN_HAND); });
        p(50, () -> {}); foto("ui9_dialogo"); s(20, j -> j.serverLevel().getEntitiesOfClass(Morador.class, j.getBoundingBox().inflate(9)).getFirst().responder(j, 1)); foto("ui10_loja");
        p(5, () -> mc.player.closeContainer()); s(5, j -> { j.getInventory().clearContent(); Registros.ITENS.values().forEach(i -> j.getInventory().add(new net.minecraft.world.item.ItemStack(i))); }); p(15, () -> mc.setScreen(new net.minecraft.client.gui.screens.inventory.InventoryScreen(mc.player))); foto("ui11_itens");
    }

    private void bichos() {
        jurar(Especie.HUMANO, Juramento.GUERREIRO); limpa(); p(2, () -> mc.options.hideGui = true);
        s(5, j -> { ServerLevel l = j.serverLevel(); int i = 0; for (TipoMonstro t : TipoMonstro.values()) { Monstro m = Registros.MONSTROS.get(t).create(l); m.setNoAi(true); m.moveTo(-5 + i++ * 2.6, -60, 0, 160, 0); m.yBodyRot = m.yHeadRot = 160; l.addFreshEntity(m); } });
        camera(.4, -59.2, -7.4, 0, 4); p(15, () -> {}); foto("b1_monstros"); camera(-5, -60, -3.2, 0, 14); foto("b2_rastejo"); camera(5.4, -59.6, -5, 0, 0); foto("b3_badalo"); limpa(); p(25, () -> {});
        for (TipoChefe t : TipoChefe.values()) { s(20, j -> { Chefe c = Registros.CHEFES.get(t).create(j.serverLevel()); c.setNoAi(true); c.moveTo(0, t == TipoChefe.IGNAROC ? -57 : t.voa ? -58 : -60, 0, 150, 0); c.yBodyRot = c.yHeadRot = 150; j.serverLevel().addFreshEntity(c); }); double z = t == TipoChefe.IGNAROC ? -13 : -8; camera(0, -59.6, z, 0, -8); foto("c_" + t.id); limpa(); p(25, () -> {}); }
        s(5, j -> { Tatuacu t = Registros.TATUACU.create(j.serverLevel()); t.setNoAi(true); t.moveTo(0, -60, 0, 140, 0); t.yBodyRot = t.yHeadRot = 140; j.serverLevel().addFreshEntity(t); }); camera(0, -59.7, -4.4, 0, 12); foto("d_tatuacu");
        cmd(5, "time set 14000"); limpa(); p(25, () -> {}); camera(0, -60, -8, -28, -20); p(20, () -> { if (mc.player != null) { mc.player.setYRot(152); mc.player.setXRot(-24); } }); foto("e_sino_ceu");
    }

    private void povos() {
        jurar(Especie.GUARA, Juramento.GUERREIRO); limpa(); p(2, () -> mc.options.hideGui = true);
        s(5, j -> { ServerLevel l = j.serverLevel(); Morador.Oficio[] of = Morador.Oficio.values(); for (int i = 0; i < 10; i++) { Morador m = Registros.MORADOR.create(l).configurar(of[i % 9], Especie.de(i), Reino.de(i), i / 5); m.setNoAi(true); m.moveTo(-6 + (i % 5) * 1.7 + i / 5 * .8, -60, i / 5 * 2, 170, 0); m.yBodyRot = m.yHeadRot = 170; l.addFreshEntity(m); } });
        camera(-2.4, -59.3, -4.6, 0, 6); foto("p1_oficios"); camera(-5.1, -59.9, -2, 0, 4); foto("p2_perto"); camera(-1, -59.9, -2.1, 0, 4); foto("p3_perto"); limpa(); p(25, () -> {});
        s(5, j -> { ServerLevel l = j.serverLevel(); for (int i = 0; i < 10; i++) { Companheiro m = Registros.COMPANHEIRO.create(l).configurar(Especie.de(i), Companheiro.Papel.values()[i % 4], 1, i >= 5); m.setCustomName(null); m.setNoAi(true); m.moveTo(-6 + (i % 5) * 1.7 + i / 5 * .8, -60, i / 5 * 2.2, i == 2 ? 20 : 200, 0); m.yBodyRot = m.yHeadRot = i == 2 ? 20 : 200; l.addFreshEntity(m); } });
        camera(-2.4, -59.3, -4.6, 0, 6); foto("p4_companheiros"); limpa(); camera(0, -60, 0, 0, 0);
        for (Especie e : Especie.values()) { s(5, j -> { Dados d = Progresso.de(j); d.especie = e; Progresso.aparencia(j, d); }); p(10, () -> { mc.options.setCameraType(net.minecraft.client.CameraType.THIRD_PERSON_BACK); mc.player.yBodyRot = mc.player.yBodyRotO = 40; }); if (e != Especie.HUMANO) foto("j_" + e.id); }
    }

    private void combate() {
        jurar(Especie.ARARI, Juramento.GUERREIRO); limpa(); s(5, j -> { Dados d = Progresso.de(j); d.nivel = 25; d.feiticos = -1; j.setGameMode(GameType.SURVIVAL); j.setInvulnerable(true); Progresso.aplicarAtributos(j, d); }); cmd(5, "time set 13000"); camera(0, -60, 0, 0, 5);
        p(10, () -> mc.options.setCameraType(net.minecraft.client.CameraType.THIRD_PERSON_BACK));
        Juramento[] js = {Juramento.GUERREIRO, Juramento.LANCEIRO, Juramento.GUARDIAO, Juramento.ARQUEIRO};
        for (Juramento q : js) {
            s(12, j -> { Dados d = Progresso.de(j); d.juramento = q; d.recargaHab = new int[3]; d.vigor = 120; j.getInventory().setItem(0, new net.minecraft.world.item.ItemStack(Registros.RELIQUIAS.get(q))); Progresso.aparencia(j, d); d.sujo = true; }); foto("k_" + q.id + "_parado");
            p(6, () -> mc.options.keyUse.setDown(true)); foto("k_" + q.id + "_guarda"); p(6, () -> mc.options.keyUse.setDown(false));
            for (int i = 0; i < 3; i++) { int k = i; cmd(3, "kill @e[type=!player]", "tp @s 0 -60 0 0 5", "summon sinopartido:badalo 0 -60 4 {NoAI:1b}", "summon sinopartido:rastejo 2 -60 3 {NoAI:1b}"); p(q == Juramento.ARQUEIRO && k == 2 ? 26 : q == Juramento.LANCEIRO && k == 1 ? 19 : 3, () -> { mc.player.setYRot(0); mc.player.setXRot(q == Juramento.ARQUEIRO && k == 2 ? 20 : 5); SinoPartidoClient.enviar(Rede.HABILIDADE, k, 0, 0); }); foto("k_" + q.id + "_hab" + k); p(20, () -> {}); }
        }
        int[] fs = {0, 2, 4, 5, 6, 8, 9, 13}; for (int f : fs) { cmd(3, "kill @e[type=!player]", "tp @s 0 -60 0 0 8", "summon sinopartido:badalo 0 -60 9 {NoAI:1b}"); s(2, j -> { Dados d = Progresso.de(j); d.mana = 200; d.veio = 100; }); p(f == 6 ? 32 : f == 13 ? 16 : f == 0 ? 2 : 4, () -> SinoPartidoClient.enviar(Rede.FEITICO, f, 1, 0)); foto("m_" + br.chede.sinopartido.magia.Feitico.de(f).id); p(40, () -> {}); }
        p(4, () -> SinoPartidoClient.enviar(Rede.ESQUIVA, 0, 0, mc.player.getYRot())); foto("k_esquiva"); p(10, () -> mc.options.setCameraType(net.minecraft.client.CameraType.FIRST_PERSON));
        for (Juramento q : js) { s(14, j -> { Progresso.de(j).juramento = q; j.getInventory().setItem(0, new net.minecraft.world.item.ItemStack(Registros.RELIQUIAS.get(q))); }); foto("n_" + q.id); p(12, () -> mc.options.keyUse.setDown(true)); foto("n_" + q.id + "_guarda"); p(8, () -> mc.options.keyUse.setDown(false)); }
    }

    private void dragao() {
        jurar(Especie.HUMANO, Juramento.LANCEIRO); cmd(5, "time set 14000"); p(2, () -> { mc.options.hideGui = true; mc.options.setCameraType(net.minecraft.client.CameraType.THIRD_PERSON_BACK); });
        s(5, j -> { Dados d = Progresso.de(j); d.nivel = 30; d.feiticos = -1; }); foto("x_lanca"); p(5, () -> mc.options.keyUse.setDown(true)); foto("x_lanca_guarda"); p(5, () -> mc.options.keyUse.setDown(false));
        s(3, j -> Progresso.de(j).veio = 100); p(9, () -> SinoPartidoClient.enviar(Rede.FEITICO, 13, 1, 0)); foto("x_dragao1"); p(4, () -> {}); foto("x_dragao2"); s(3, j -> { Dados d = Progresso.de(j); d.mana = 200; }); p(24, () -> SinoPartidoClient.enviar(Rede.FEITICO, 6, 1, 0)); foto("x_meteoro");
        p(5, () -> mc.options.setCameraType(net.minecraft.client.CameraType.FIRST_PERSON)); for (Juramento q : new Juramento[]{Juramento.GUERREIRO, Juramento.LANCEIRO, Juramento.GUARDIAO, Juramento.ARQUEIRO}) { s(14, j -> { Progresso.de(j).juramento = q; j.getInventory().setItem(0, new net.minecraft.world.item.ItemStack(Registros.RELIQUIAS.get(q))); }); p(8, () -> mc.options.hideGui = false); foto("n_" + q.id); p(12, () -> mc.options.keyUse.setDown(true)); foto("n_" + q.id + "_guarda"); p(8, () -> mc.options.keyUse.setDown(false)); }
    }

    private void horda() {
        jurar(Especie.TATUM, Juramento.GUARDIAO); s(5, j -> { Dados d = Progresso.de(j); d.nivel = 10; d.vitalidade = 10; Progresso.aplicarAtributos(j, d); j.setGameMode(GameType.SURVIVAL); j.setInvulnerable(true); Companheiro c = Registros.COMPANHEIRO.create(j.serverLevel()).configurar(Especie.GUARA, Companheiro.Papel.LAMINA, 12, false); c.moveTo(j.position()); j.serverLevel().addFreshEntity(c); c.responder(j, 1); });
        cmd(5, "time set 13500", "sino horda 6"); p(20, () -> mc.options.setCameraType(net.minecraft.client.CameraType.THIRD_PERSON_BACK)); foto("h1_titulo"); p(60, () -> {}); foto("h2_fendas"); p(90, () -> {}); foto("h3_luta"); p(100, () -> {}); foto("h4_luta");
        for (int i = 0; i < 5; i++) { cmd(150, "kill @e[type=!player,type=!sinopartido:companheiro,type=!sinopartido:fenda]"); int k = i; p(2, () -> System.out.println("HORDA onda=" + Estado.onda + "/" + Estado.ondas + " restam=" + Estado.restam + " ativa=" + Estado.hordaAtiva)); cmd(150, "kill @e[type=!player,type=!sinopartido:companheiro,type=!sinopartido:fenda]"); if (k == 2) foto("h5_onda"); }
        s(5, j -> System.out.println("HORDA FIM ativa=" + Horda.ativa() + " vencidas=" + Progresso.de(j).badaladas + " numero=" + Horda.estado(j.server).numero)); foto("h6_fim");
    }

    private void voz() {
        jurar(Especie.HUMANO, Juramento.ARQUEIRO); s(5, j -> Progresso.de(j).feiticos = -1);
        p(200, () -> SinoPartidoClient.FALAR.setDown(true)); p(10, () -> SinoPartidoClient.FALAR.setDown(false));
        for (String f : System.getenv().getOrDefault("SINO_FALAS", "chama acesa").split(",")) { s(1, j -> { Dados d = Progresso.de(j); d.mana = 200; d.veio = 100; d.recargaFeitico = new int[32]; }); p(8, () -> SinoPartidoClient.FALAR.setDown(true)); p(48, () -> { try { new ProcessBuilder("paplay", "--device=fala", System.getenv("SINO_WAVS") + "/" + f.replace(' ', '_') + ".wav").start(); } catch (Exception e) { e.printStackTrace(); } }); if (f.startsWith("chuva")) foto("v_voz"); p(16, () -> SinoPartidoClient.FALAR.setDown(false)); p(2, () -> System.out.println("VOZ dito=[" + f + "] ouvido=[" + Estado.ouvindo + "] feitiço=" + br.chede.sinopartido.magia.Feitico.de(Estado.feiticoAtual).palavras + " recarga=" + Estado.dados.recargaFeitico[Estado.feiticoAtual])); }
    }

    private void mundoReino() {
        jurar(Especie.HUMANO, Juramento.LANCEIRO); p(2, () -> mc.options.hideGui = true); String[] rs = System.getenv().getOrDefault("SINO_REINOS", "valmoria,kessendra,ormhald,igarauna").split(",");
        for (String r : rs) {
            BlockPos[] q = new BlockPos[1];
            s(40, j -> { var reg = j.serverLevel().registryAccess().registryOrThrow(Registries.STRUCTURE); var par = j.serverLevel().getChunkSource().getGenerator().findNearestMapStructure(j.serverLevel(), net.minecraft.core.HolderSet.direct(reg.getHolderOrThrow(net.minecraft.resources.ResourceKey.create(Registries.STRUCTURE, br.chede.sinopartido.SinoPartido.id("reino_" + r)))), j.blockPosition(), 100, false); if (par == null) { System.out.println("REINO " + r + " não achado"); return; } q[0] = par.getFirst(); j.setGameMode(GameType.SPECTATOR); j.serverLevel().getChunk(q[0]); });
            for (int v = 0; v < 6; v++) { int k = v; s(k == 0 ? 160 : 45, j -> { if (q[0] == null) return; var l = j.serverLevel(); BlockPos c = q[0]; if (k == 0) { l.getChunk(c); } var reg = l.registryAccess().registryOrThrow(Registries.STRUCTURE); var st = l.structureManager().getStructureAt(new BlockPos(c.getX() + 8, l.getHeight(net.minecraft.world.level.levelgen.Heightmap.Types.WORLD_SURFACE, c.getX() + 8, c.getZ() + 8), c.getZ() + 8), reg.get(br.chede.sinopartido.SinoPartido.id("reino_" + r))); if (k == 0) System.out.println("REINO " + r + " em " + c + " válido=" + st.isValid()); if (!st.isValid()) return; var bb = st.getPieces().getFirst().getBoundingBox(); double x = (bb.minX() + bb.maxX()) / 2.0, y = bb.minY(), z = (bb.minZ() + bb.maxZ()) / 2.0;
                    double[][] cam = {{x + 52, y + 42, z + 62, 140, 32}, {x, y + 5, z + 58, 180, 4}, {x, y + 3, z + 27, 180, -6}, {x + .5, y + 2.4, z - 16, 180, 2}, {x - 6, y + 2.2, z + 9, 90, 3}, {x + 8, y + 2.4, z + 18, 215, 4}}; j.teleportTo(l, cam[k][0], cam[k][1], cam[k][2], (float) cam[k][3], (float) cam[k][4]); if (k == 5) System.out.println("MORADORES " + r + " " + l.getEntities(Registros.MORADOR, m -> true).size()); }); foto("r_" + r + "_" + k); }
        }
    }

    private void mundoLugares() {
        jurar(Especie.HUMANO, Juramento.LANCEIRO); p(2, () -> mc.options.hideGui = true);
        for (int t = 1; t <= 2; t++) { int tt = t; BlockPos[] q = new BlockPos[1]; String n = t == 1 ? "caravana" : "santuario";
            s(120, j -> { q[0] = j.serverLevel().findNearestMapStructure(TagKey.create(Registries.STRUCTURE, ModMundo.TAGS_BUSSOLA[tt]), j.blockPosition(), 60, false); System.out.println("LUGAR " + n + " " + q[0]); if (q[0] == null) return; j.setGameMode(GameType.SPECTATOR); int y = j.serverLevel().getChunk(q[0]).getHeight(net.minecraft.world.level.levelgen.Heightmap.Types.WORLD_SURFACE, q[0].getX() + 8, q[0].getZ() + 8); j.teleportTo(j.serverLevel(), q[0].getX() + 17, y + 9, q[0].getZ() + 21, 145, 28); });
            foto("l_" + n); s(40, j -> { if (q[0] == null) return; int y = j.serverLevel().getHeight(net.minecraft.world.level.levelgen.Heightmap.Types.MOTION_BLOCKING_NO_LEAVES, q[0].getX() + 8, q[0].getZ() + 15); j.teleportTo(j.serverLevel(), q[0].getX() + 8, y + 1.2, q[0].getZ() + 14, 180, 4); System.out.println("CATIVOS " + j.serverLevel().getEntities(Registros.COMPANHEIRO, m -> m.cativo()).size()); }); foto("l_" + n + "_perto"); }
        BlockPos[] v = new BlockPos[1]; s(140, j -> { long sem = j.serverLevel().getSeed(); busca: for (int raio = 200; raio < 4000; raio += 16) for (int a = 0; a < 64; a++) { int x = (int) (Math.cos(a * .098) * raio), z = (int) (Math.sin(a * .098) * raio); if (br.chede.sinopartido.mundo.Veio.intensidade(sem, x, z) > .97f && j.serverLevel().getChunkSource().getGenerator().getBaseHeight(x, z, net.minecraft.world.level.levelgen.Heightmap.Types.OCEAN_FLOOR_WG, j.serverLevel(), j.serverLevel().getChunkSource().randomState()) > 68) { v[0] = new BlockPos(x, 0, z); break busca; } } System.out.println("VEIO " + v[0]); int y = j.serverLevel().getChunk(v[0]).getHeight(net.minecraft.world.level.levelgen.Heightmap.Types.WORLD_SURFACE, v[0].getX(), v[0].getZ()); j.teleportTo(j.serverLevel(), v[0].getX(), y + 14, v[0].getZ(), 45, 35); }); foto("l_veio");
    }
}
