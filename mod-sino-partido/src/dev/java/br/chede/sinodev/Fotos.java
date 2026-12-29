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
                if (System.getProperty("sino.roteiro", "ui").equals("reabrir")) { m.createWorldOpenFlows().openWorld("antigo", () -> System.out.println("NAO ABRIU")); return; }
                String r = System.getProperty("sino.roteiro", "ui"); long sem = Long.getLong("sino.semente", 2026L);
                var regras = new GameRules(); regras.getRule(GameRules.RULE_DOMOBSPAWNING).set(false, null); regras.getRule(GameRules.RULE_DAYLIGHT).set(false, null); regras.getRule(GameRules.RULE_WEATHER_CYCLE).set(false, null);
                boolean plano = !r.startsWith("mundo");
                m.createWorldOpenFlows().createFreshLevel("t" + System.currentTimeMillis(), new LevelSettings("t", GameType.CREATIVE, false, Difficulty.NORMAL, true, regras, WorldDataConfiguration.DEFAULT), new WorldOptions(sem, true, false),
                        a -> plano ? a.registryOrThrow(Registries.WORLD_PRESET).getHolderOrThrow(WorldPresets.FLAT).value().createWorldDimensions() : WorldPresets.createNormalWorldDimensions(a), m.screen);
                return;
            }
            if (m.player == null && m.screen != null && m.screen != ultima) { ultima = m.screen; System.out.println("TELA " + m.screen.getClass().getSimpleName() + " | " + m.screen.getTitle().getString()); // avisos do jogo: aceita o primeiro botão, como a pessoa faria
                if (m.screen instanceof net.minecraft.client.gui.screens.ConfirmScreen || m.screen instanceof net.minecraft.client.gui.screens.BackupConfirmScreen) for (var w : m.screen.children()) if (w instanceof net.minecraft.client.gui.components.Button b) { System.out.println("BOTAO " + b.getMessage().getString()); if (!b.getMessage().getString().toLowerCase().contains("backup")) { b.onPress(); break; } } }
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

    private void roteiro(String lista) { if (lista.equals("reabrir")) { reabrir(); return; } for (String r : lista.split(",")) { p(3, () -> { mc.setScreen(null); mc.options.hideGui = false; mc.options.setCameraType(net.minecraft.client.CameraType.FIRST_PERSON); }); limpa(); cmd(3, "gamemode creative @s", "tp @s 0 -60 0 0 0", "effect clear @s"); um(r); } }

    private void um(String r) {
        cmd(5, "time set 6000", "gamerule sendCommandFeedback false", "gamerule doImmediateRespawn true");
        switch (r) {
            case "testes" -> { jurar(Especie.HUMANO, Juramento.GUERREIRO); cmd(5, "gamerule sendCommandFeedback true"); s(900, j -> j.server.getCommands().performPrefixedCommand(j.createCommandSourceStack().withPermission(4), "test runall")); }
            case "ui" -> ui(); case "bichos" -> bichos(); case "povos" -> povos(); case "combate" -> combate(); case "horda" -> horda(); case "voz" -> voz(); case "dragao" -> dragao(); case "novos" -> novos(); case "telas" -> telas(); case "poder" -> poder(); case "gente" -> gente(); case "feras" -> feras(); case "perigo" -> perigo(); case "oficios" -> oficios(); case "musica" -> musica(); case "mundo_novos" -> mundoNovos();
            case "mundo_reino" -> mundoReino(); case "mundo_lugares" -> mundoLugares(); case "mundo_masmorra" -> mundoMasmorra(); case "mundo_busca" -> mundoBusca(); case "mundo_outros" -> mundoOutros(); case "mundo_aldeias" -> mundoAldeias(); case "naufraga" -> naufraga();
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

    private void novos() {
        jurar(Especie.HUMANO, Juramento.GUERREIRO); limpa(); p(2, () -> mc.options.hideGui = true);
        s(5, j -> { ServerLevel l = j.serverLevel(); int i = 0; for (TipoMonstro t : new TipoMonstro[]{TipoMonstro.FIANDEIRA, TipoMonstro.ESCUDEIRO, TipoMonstro.VITRALHO, TipoMonstro.CEIFADOR, TipoMonstro.TOUPEIRA}) { Monstro m = Registros.MONSTROS.get(t).create(l); m.setNoAi(true); m.moveTo(-5 + i++ * 2.5, t == TipoMonstro.VITRALHO ? -59 : -60, 0, 155, 0); m.yBodyRot = m.yHeadRot = 155; l.addFreshEntity(m); } });
        camera(0, -59.3, -6.4, 0, 5); p(25, () -> {}); foto("N1_monstros"); limpa(); p(25, () -> {});
        s(5, j -> { Chefe c = Registros.CHEFES.get(TipoChefe.MAPINGUARI).create(j.serverLevel()); c.setNoAi(true); c.moveTo(0, -60, 0, 160, 0); c.yBodyRot = c.yHeadRot = 160; j.serverLevel().addFreshEntity(c); }); camera(0, -58.6, -9.5, 0, -8); p(25, () -> {}); foto("N2_mapinguari"); limpa(); p(25, () -> {});
        s(5, j -> { for (int i = 0; i < 2; i++) { Onca o = Registros.ONCA.create(j.serverLevel()); o.setNoAi(true); o.crescer(i * 100); o.moveTo(-1.6 + i * 2.6, -60, 0, 130, 0); o.yBodyRot = o.yHeadRot = 130; j.serverLevel().addFreshEntity(o); } }); camera(0, -59.7, -4.4, 0, 10); p(20, () -> {}); foto("N3_onca"); limpa(); p(25, () -> {});
        cmd(5, "time set 13500"); p(5, () -> mc.options.setCameraType(net.minecraft.client.CameraType.THIRD_PERSON_BACK));
        for (Juramento q : new Juramento[]{Juramento.GUERREIRO, Juramento.ARQUEIRO, Juramento.LANCEIRO, Juramento.GUARDIAO}) { cmd(3, "kill @e[type=!player]", "tp @s 0 -60 0 0 6", "summon sinopartido:badalo 0 -60 7 {NoAI:1b}", "summon sinopartido:estilhaco 4 -60 8 {NoAI:1b}", "summon sinopartido:estilhaco -4 -60 6 {NoAI:1b}"); s(8, j -> { Dados d = Progresso.de(j); d.nivel = 30; d.juramento = q; d.recargaSuprema = 0; net.minecraft.world.item.ItemStack i = new net.minecraft.world.item.ItemStack(Registros.RELIQUIAS.get(q)); Tempera.aplicar(i, 3, 10); j.getInventory().setItem(0, i); d.sujo = true; }); p(q == Juramento.GUERREIRO ? 12 : 20, () -> { mc.player.setYRot(0); SinoPartidoClient.enviar(Rede.SUPREMA, 0, 0, 0); }); foto("N4_" + q.id); p(35, () -> {}); }
        for (String[] e : new String[][]{{"0", "2", "tornado"}, {"8", "11", "eclipse"}}) { cmd(3, "kill @e[type=!player]", "tp @s 0 -60 0 0 6", "summon sinopartido:badalo 0 -60 9 {NoAI:1b}"); s(20, j -> { Dados d = Progresso.de(j); d.feiticos = -1; d.mana = 200; d.recargaDupla = 0; Companheiro c = Registros.COMPANHEIRO.create(j.serverLevel()); c.configurar(Especie.GUARA, Companheiro.Papel.CURA, 60, true); c.moveTo(1.6, -60, 0.6); j.serverLevel().addFreshEntity(c); c.libertar(j); c.responder(j, 1); j.getInventory().add(new net.minecraft.world.item.ItemStack(Registros.ESSENCIA, 9)); c.botao(j, MenuCompanheiro.ESQUECER + 1); c.botao(j, MenuCompanheiro.ENSINAR + Integer.parseInt(e[1])); }); p(2, () -> mc.setScreen(null)); p(e[2].equals("eclipse") ? 48 : 34, () -> SinoPartidoClient.enviar(Rede.DUPLA, e[2].equals("eclipse") ? 9 : 0, 1, 0)); foto("N5_" + e[2]); p(40, () -> {}); }
    }

    private void musica() {
        jurar(Especie.HUMANO, Juramento.GUERREIRO); limpa(); p(2, () -> { for (var x : net.minecraft.sounds.SoundSource.values()) if (x != net.minecraft.sounds.SoundSource.MASTER && x != net.minecraft.sounds.SoundSource.MUSIC) mc.options.getSoundSourceOptionInstance(x).set(0.0); mc.getMusicManager().stopPlaying(); }); p(70, () -> System.out.println("TRECHO silencio " + System.currentTimeMillis())); s(100, j -> { j.setInvulnerable(true); br.chede.sinopartido.horda.Horda.estado(j.server).numero = 0; br.chede.sinopartido.horda.Horda.comecar(j.server); }); p(90, () -> System.out.println("TRECHO badalada " + System.currentTimeMillis())); p(100, () -> { SinoPartidoClient.FALAR.setDown(true); }); p(20, () -> System.out.println("TRECHO falando " + System.currentTimeMillis())); p(50, () -> SinoPartidoClient.FALAR.setDown(false));
        s(20, j -> { br.chede.sinopartido.horda.Horda.encerrar(j.server, false); Chefe c = Registros.CHEFES.get(TipoChefe.OSSAMENTA).create(j.serverLevel()); c.moveTo(14, -60, 14); c.setSilent(true); j.serverLevel().addFreshEntity(c); }); p(160, () -> System.out.println("TRECHO chefe " + System.currentTimeMillis())); p(100, () -> System.out.println("TRECHO fim " + System.currentTimeMillis()));
    }

    private void oficios() {
        jurar(Especie.HUMANO, Juramento.GUERREIRO); limpa(); s(5, j -> { Dados d = Progresso.de(j); d.tutorial = Tutorial.FIM; d.nivel = 52; d.badaladas = 12; d.oficios = new int[]{400, 900, 90, 1400}; d.receitas = 0b1001101101; d.missoesFeitas = 17; d.libertos = 11; d.titulo = Conquista.DEZ_BADALADAS.ordinal(); d.sujo = true; j.getInventory().clearContent(); Registros.INGREDIENTES.forEach(i -> j.getInventory().add(new net.minecraft.world.item.ItemStack(i))); Registros.PRATOS.forEach(i -> j.getInventory().add(new net.minecraft.world.item.ItemStack(i))); j.getInventory().add(new net.minecraft.world.item.ItemStack(Registros.GOROROBA)); j.getInventory().add(new net.minecraft.world.item.ItemStack(Registros.FOGAREIRO)); j.serverLevel().setBlockAndUpdate(new BlockPos(0, -60, 2), Registros.FOGAREIRO.defaultBlockState()); j.serverLevel().setBlockAndUpdate(new BlockPos(2, -60, 2), Registros.AMPULHETA.defaultBlockState()); });
        s(5, j -> { var e = (br.chede.sinopartido.bloco.FogareiroEntidade) j.serverLevel().getBlockEntity(new BlockPos(0, -60, 2)); Receita.MOQUECA.mostra().forEach(i -> e.por(j, i)); e.acender(j); }); camera(.5, -60, 0, 0, 32); p(20, () -> {}); foto("O1_fogareiro");
        p(5, () -> { net.minecraft.nbt.ListTag l = new net.minecraft.nbt.ListTag(); String[] n = {"Ana", "Bento", "Clara"}; for (int i = 0; i < 3; i++) { net.minecraft.nbt.CompoundTag t = new net.minecraft.nbt.CompoundTag(); t.putString("nome", n[i]); t.putFloat("vida", i == 1 ? .25f : 1 - i * .2f); t.putFloat("mana", .7f - i * .2f); t.putInt("nivel", 40 + i * 5); t.putInt("juramento", i + 2); t.putInt("dist", i == 2 ? -1 : 12 * i + 4); l.add(t); } Estado.grupo = l; }); foto("O2_grupo");
        p(5, () -> { mc.setScreen(new TelaLivro()); ((TelaLivro) mc.screen).aba = 6; }); foto("O3_oficios"); p(5, () -> mc.setScreen(new net.minecraft.client.gui.screens.inventory.InventoryScreen(mc.player))); foto("O4_itens"); p(110, () -> mc.setScreen(new net.minecraft.client.gui.screens.advancements.AdvancementsScreen(mc.player.connection.getAdvancements()))); foto("O5_conquistas"); p(3, () -> { mc.setScreen(null); System.out.println("NOME " + mc.player.getDisplayName().getString()); });
    }

    private void perigo() {
        jurar(Especie.HUMANO, Juramento.GUERREIRO); limpa(); p(2, () -> mc.options.hideGui = true);
        for (TipoChefe t : TipoChefe.values()) { if (t.ordinal() < TipoChefe.OSSAMENTA.ordinal()) continue; s(5, j -> { Chefe c = Registros.CHEFES.get(t).create(j.serverLevel()); c.setNoAi(true); c.moveTo(0, t.voa ? -58.4 : -60, 0, 150, 0); c.yBodyRot = c.yHeadRot = 150; j.serverLevel().addFreshEntity(c); }); camera(0, -59, -7.4, 0, -4); p(20, () -> {}); foto("D1_" + t.id); limpa(); p(20, () -> {}); }
        for (int tema = 0; tema < 4; tema++) { int q = tema, ox = 300 * (tema + 1); s(30, j -> { j.setGameMode(GameType.SPECTATOR); j.teleportTo(j.serverLevel(), ox + .5, 101, .5, 0, 20); }); s(40, j -> br.chede.sinopartido.mundo.Masmorra.construir(j.serverLevel(), new BlockPos(ox, 100, 0), q, 40 + q)); if (q == 0) { s(5, j -> j.teleportTo(j.serverLevel(), ox - 9, 105, 12, -145, 22)); p(20, () -> {}); foto("D2_entrada"); }
            s(5, j -> { for (int c = 0; c < 9; c++) { BlockPos b = new BlockPos(ox + (c % 3 - 1) * 16, 77, c / 3 * 16); if (j.serverLevel().getBlockEntity(b) instanceof br.chede.sinopartido.bloco.SeloEntidade e && e.tipo == (q % 2 == 0 ? br.chede.sinopartido.mundo.Masmorra.ENIGMA : br.chede.sinopartido.mundo.Masmorra.COMBATE)) { j.teleportTo(j.serverLevel(), b.getX() + .5, 81.2, b.getZ() - 4.4, 0, 28); return; } } }); p(25, () -> {}); foto("D3_sala_" + tema); s(5, j -> j.teleportTo(j.serverLevel(), ox + .5, 83, 43, 0, 16)); p(25, () -> {}); foto("D4_salao_" + tema); }
        p(3, () -> mc.options.hideGui = false); s(5, j -> { j.setGameMode(GameType.SURVIVAL); j.addEffect(new net.minecraft.world.effect.MobEffectInstance(net.minecraft.world.effect.MobEffects.DAMAGE_RESISTANCE, 9999, 4, true, false, false)); Dados d = Progresso.de(j); d.nivel = 20; d.tutorial = Tutorial.FIM; d.sujo = true; j.teleportTo(j.serverLevel(), 300.5, 78, 48.5, 0, 0); }); p(110, () -> {}); foto("D5_luta"); p(60, () -> {}); foto("D6_luta");
        s(5, j -> { j.getInventory().clearContent(); Registros.TALISMAS.forEach(i -> j.getInventory().add(new net.minecraft.world.item.ItemStack(i))); for (var b : java.util.List.of(Registros.SELO, Registros.SINETA, Registros.PORTA_TRANCADA, Registros.BARREIRA, Registros.AMPULHETA)) j.getInventory().add(new net.minecraft.world.item.ItemStack(b)); j.getInventory().add(new net.minecraft.world.item.ItemStack(Registros.CHAVE_PARTIDA)); }); p(10, () -> mc.setScreen(new net.minecraft.client.gui.screens.inventory.InventoryScreen(mc.player))); foto("D7_itens"); p(3, () -> mc.setScreen(null));
    }

    private void feras() {
        jurar(Especie.CORUJAL, Juramento.GUERREIRO); limpa(); p(2, () -> mc.options.hideGui = true);
        for (int parte = 0; parte < 2; parte++) { int q = parte; s(5, j -> { ServerLevel l = j.serverLevel(); for (int i = 0; i < 6 - q; i++) { TipoMonstro t = TipoMonstro.values()[10 + q * 6 + i]; Monstro m = Registros.MONSTROS.get(t).create(l); m.setNoAi(true); m.moveTo(-5 + i * 2.1, -60 + (t.voa() ? 1.2 : t.nada() ? .8 : 0), 0, 155, 0); m.yBodyRot = m.yHeadRot = 155; l.addFreshEntity(m); } }); camera(0, -59.4, -4.6, 0, 5); p(20, () -> {}); foto("F" + (q + 1) + "_monstros"); limpa(); p(25, () -> {}); }
        for (TipoFera t : TipoFera.values()) { s(5, j -> { for (int i = 0; i < 2; i++) { Fera f = Registros.FERAS.get(t).create(j.serverLevel()); f.setNoAi(true); f.setNoGravity(true); if (i == 1) f.tame(j); f.moveTo(-1.8 + i * 3.4, -60 + (i == 1 && t == TipoFera.HARPIA ? 1.4 : 0), i * .6, 130 + i * 60, 0); f.yBodyRot = f.yHeadRot = 130 + i * 60; j.serverLevel().addFreshEntity(f); } }); camera(0, -59.5, -4.4, 0, 6); p(20, () -> {}); foto("F3_" + t.id); limpa(); p(25, () -> {}); }
        s(5, j -> { ServerLevel l = j.serverLevel(); for (int i = 0; i < 6; i++) { Morador m = Registros.MORADOR.create(l).configurar(i % 2 == 0 ? Morador.Oficio.CIDADAO : Morador.Oficio.values()[i], Especie.de(5 + i / 2), Reino.VALMORIA, i % 2); m.setNoAi(true); m.moveTo(-3.4 + i * 1.4, -60, 0, i == 4 ? 20 : 190, 0); m.yBodyRot = m.yHeadRot = i == 4 ? 20 : 190; l.addFreshEntity(m); } }); camera(0, -59.7, -3.2, 0, 6); p(20, () -> {}); foto("F4_povos"); limpa(); p(25, () -> {}); camera(0, -60, 0, 0, 5);
        for (Especie e : new Especie[]{Especie.CORUJAL, Especie.BANDEIRIM, Especie.CAPIVAR, Especie.GUARA}) { s(5, j -> { Dados d = Progresso.de(j); d.especie = e; d.nivel = 36; d.dom = 0; d.recargaDom = 0; Ancestral.usar(j, d); }); p(14, () -> { mc.options.setCameraType(net.minecraft.client.CameraType.THIRD_PERSON_BACK); mc.player.yBodyRot = mc.player.yBodyRotO = 40; }); foto("F5_dom_" + e.id); }
        p(5, () -> { mc.options.setCameraType(net.minecraft.client.CameraType.FIRST_PERSON); mc.options.hideGui = false; }); s(5, j -> { Dados d = Progresso.de(j); d.tutorial = Tutorial.FIM; for (int i = 0; i < 21; i++) d.abates[i] = i % 4 == 3 ? 0 : i * 5; d.sujo = true; }); foto("F6_hud"); p(5, () -> { mc.setScreen(new TelaLivro()); ((TelaLivro) mc.screen).aba = 5; ((TelaLivro) mc.screen).fera = 10; }); foto("F7_bestiario"); p(5, () -> { TelaEscolha t = new TelaEscolha(); t.especie = 6; mc.setScreen(t); }); p(10, () -> {}); foto("F8_escolha"); p(3, () -> mc.setScreen(null));
    }

    private void gente() {
        jurar(Especie.HUMANO, Juramento.GUARDIAO); limpa(); p(2, () -> mc.options.hideGui = true);
        for (int parte = 0; parte < 2; parte++) { int q = parte; s(5, j -> { ServerLevel l = j.serverLevel(); for (int i = 0; i < 8; i++) { Personagem e = Personagem.values()[q * 8 + i]; net.minecraft.world.entity.Mob m = e.companheiro() ? Registros.COMPANHEIRO.create(l).encarnar(e, 10) : Registros.MORADOR.create(l).encarnar(e, Reino.VALMORIA); m.setNoAi(true); m.moveTo(-5.2 + i * 1.5, -60, i % 2 * .8, 175, 0); m.yBodyRot = m.yHeadRot = 175; l.addFreshEntity(m); } }); camera(0, -59.4, -5, 0, 5); p(20, () -> {}); foto("G" + (q + 1) + "_elenco"); limpa(); p(25, () -> {}); }
        s(5, j -> { Chefe c = Registros.CHEFES.get(TipoChefe.BADALADOR).create(j.serverLevel()); c.setNoAi(true); c.moveTo(0, -58, 0, 165, 0); c.yBodyRot = c.yHeadRot = 165; j.serverLevel().addFreshEntity(c); }); camera(0, -58, -11, 0, -8); p(25, () -> {}); foto("G3_badalador"); limpa(); p(25, () -> {}); p(2, () -> mc.options.hideGui = false);
        s(5, j -> { Dados d = Progresso.de(j); d.tutorial = Tutorial.FIM; d.nivel = 18; d.historia = 5; d.recrutados = Personagem.LUA.bit() | Personagem.PIPO.bit(); d.assinaturas = Personagem.PIPO.bit(); d.sujo = true; Morador m = Registros.MORADOR.create(j.serverLevel()).encarnar(Personagem.BALTAZAR, Reino.ORMHALD); m.moveTo(j.getX(), j.getY(), j.getZ() + 2.5, 180, 0); j.serverLevel().addFreshEntity(m); m.responder(j, 90); }); p(70, () -> {}); foto("G4_dialogo");
        p(5, () -> mc.setScreen(null)); p(10, () -> { mc.setScreen(new TelaLivro()); ((TelaLivro) mc.screen).aba = 2; }); foto("G5_historia"); p(3, () -> mc.setScreen(null)); p(170, () -> {}); foto("G6_duelo"); p(60, () -> {}); foto("G7_duelo");
    }

    private void poder() {
        jurar(Especie.GUARA, Juramento.GUERREIRO); p(15, () -> mc.setScreen(null)); foto("P1_comeco");
        s(8, j -> { Dados d = Progresso.de(j); d.nivel = 40; d.tutorial = Tutorial.FIM; d.feiticos = 0xFFBFFF; d.usos[0] = 120; d.usos[1] = 40; d.usos[3] = 260; d.formas = 0b0110_1011_0110_1111; for (int i = 0; i < 16; i++) d.dominio[i] = (i * 37) % 101; d.dominio[1] = 100; for (int i : new int[]{0, 0, 0, 1, 1, 2, 2, 2, 5, 6, 6, 7, 12, 13, 13, 18}) d.arvore[i]++; var r = j.getInventory().getItem(0); r.set(Registros.FORMA, Forma.BRASEIRO.ordinal() + 1); Progresso.aplicarAtributos(j, d); d.sujo = true; });
        p(10, () -> SinoPartidoClient.enviar(Rede.RELICARIO, 0, 0, 0)); foto("P2_relicario"); p(3, () -> mc.player.closeContainer()); p(12, () -> mc.setScreen(new TelaArvore())); foto("P3_arvore"); p(10, () -> { mc.setScreen(new TelaLivro()); ((TelaLivro) mc.screen).aba = 1; }); foto("P4_feiticos"); p(12, () -> mc.setScreen(new TelaRoda())); foto("P5_roda"); p(3, () -> mc.setScreen(null)); p(2, () -> mc.options.hideGui = true);
        s(5, j -> { ServerLevel l = j.serverLevel(); int k = 0; for (Forma f : Forma.values()) { var a = net.minecraft.world.entity.EntityType.ARMOR_STAND.create(l); var t = new net.minecraft.nbt.CompoundTag(); a.saveWithoutId(t); t.putBoolean("ShowArms", true); a.load(t); a.moveTo(-6.4 + (k % 8) * 1.8, -60, 4 + (k / 8) * 2.4, 180, 0); var i = new net.minecraft.world.item.ItemStack(new net.minecraft.world.item.Item[]{Registros.LAMINA, Registros.LANCA, Registros.ARCO, Registros.BALUARTE}[k % 4]); i.set(Registros.FORMA, f.ordinal() + 1); a.setItemSlot(net.minecraft.world.entity.EquipmentSlot.MAINHAND, i); l.addFreshEntity(a); k++; } });
        camera(0, -59, -1.6, 0, 12); p(20, () -> {}); foto("P6_formas"); limpa(); cmd(4, "time set 13500"); p(5, () -> mc.options.setCameraType(net.minecraft.client.CameraType.THIRD_PERSON_BACK));
        for (int f : new int[]{18, 21, 22}) { cmd(3, "kill @e[type=!player]", "tp @s 0 -60 0 0 6", "summon sinopartido:badalo 0 -60 8 {NoAI:1b}", "summon sinopartido:estilhaco 4 -60 9 {NoAI:1b}", "summon sinopartido:escudeiro -3 -60 7 {NoAI:1b}"); s(4, j -> { Dados d = Progresso.de(j); d.feiticos = -1; d.mana = 200; d.veio = 100; }); p(f == 18 ? 3 : 20, () -> SinoPartidoClient.enviar(Rede.FEITICO, f, 0, 0)); foto("P7_" + br.chede.sinopartido.magia.Feitico.de(f).id); p(30, () -> {}); }
    }

    private void telas() {
        jurar(Especie.ARARI, Juramento.LANCEIRO); s(5, j -> { Dados d = Progresso.de(j); d.nivel = 22; d.feiticos = 0x7FF; d.campanha = new int[]{3, 1, 0, 5}; d.missaoReal = Campanha.capitulo(Reino.VALMORIA, 3); d.missao = new Missao(); d.missao.alvo = "sinopartido:rastejo"; d.missao.total = 8; d.missao.feito = 3; d.rachadura = 45; net.minecraft.world.item.ItemStack i = new net.minecraft.world.item.ItemStack(Registros.LANCA); Tempera.aplicar(i, 3, 7); j.getInventory().setItem(0, i); d.sujo = true; Progresso.aplicarAtributos(j, d); });
        p(15, () -> mc.setScreen(null)); foto("T1_hud"); p(10, () -> mc.setScreen(new TelaLivro())); foto("T2_caminho"); p(10, () -> ((TelaLivro) mc.screen).aba = 2); foto("T3_missoes"); p(5, () -> mc.setScreen(null));
        s(20, j -> { Morador m = Registros.MORADOR.create(j.serverLevel()).configurar(Morador.Oficio.SOMBRA, Especie.GUARA, Reino.VALMORIA, 0); m.moveTo(j.getX() + 1.5, j.getY(), j.getZ() + 3, 180, 0); j.serverLevel().addFreshEntity(m); Companheiro c = Registros.COMPANHEIRO.create(j.serverLevel()); c.configurar(Especie.JACARIN, Companheiro.Papel.LANCA, 6, true); c.moveTo(j.getX() - 1, j.getY(), j.getZ() + 3, 180, 0); j.serverLevel().addFreshEntity(c); m.mobInteract(j, net.minecraft.world.InteractionHand.MAIN_HAND); });
        p(30, () -> {}); foto("T4_sombra"); s(50, j -> j.serverLevel().getEntitiesOfClass(Companheiro.class, j.getBoundingBox().inflate(9)).getFirst().audicao(j)); foto("T5_audicao");
        s(20, j -> { Companheiro c = j.serverLevel().getEntitiesOfClass(Companheiro.class, j.getBoundingBox().inflate(9)).getFirst(); Carteira.dar(j, 200); c.responder(j, 23); c.responder(j, 1); c.setItemSlot(net.minecraft.world.entity.EquipmentSlot.CHEST, new net.minecraft.world.item.ItemStack(Registros.PEITORAL_CADENTE)); c.setItemSlot(net.minecraft.world.entity.EquipmentSlot.HEAD, new net.minecraft.world.item.ItemStack(Registros.ELMO_CADENTE)); c.abrirFicha(j); }); foto("T6_ficha");
        p(5, () -> mc.player.closeContainer()); s(40, j -> { Morador m = Registros.MORADOR.create(j.serverLevel()).configurar(Morador.Oficio.REI, Especie.HUMANO, Reino.VALMORIA, 0); m.moveTo(j.getX(), j.getY(), j.getZ() + 2.5, 180, 0); j.serverLevel().addFreshEntity(m); Progresso.de(j).missaoReal = null; Progresso.de(j).campanha[0] = 2; m.responder(j, 10); }); p(40, () -> {}); foto("T7_missao_real");
    }

    private void mundoNovos() {
        jurar(Especie.HUMANO, Juramento.LANCEIRO); p(2, () -> mc.options.hideGui = true); BlockPos[] q = new BlockPos[1];
        s(150, j -> { q[0] = j.serverLevel().findNearestMapStructure(TagKey.create(Registries.STRUCTURE, ModMundo.TAGS_BUSSOLA[3]), j.blockPosition(), 60, false); System.out.println("MERCADO " + q[0]); if (q[0] == null) return; j.setGameMode(GameType.SPECTATOR); int y = j.serverLevel().getChunk(q[0]).getHeight(net.minecraft.world.level.levelgen.Heightmap.Types.WORLD_SURFACE, q[0].getX() + 8, q[0].getZ() + 14); j.teleportTo(j.serverLevel(), q[0].getX() + 17, y + 7, q[0].getZ() + 24, 145, 24); }); foto("W1_mercado");
        s(40, j -> { var c = j.serverLevel().getEntities(Registros.COMPANHEIRO, m -> m.cativo()); System.out.println("PALCO " + c.size()); if (!c.isEmpty()) { double x = q[0].getX() + 8.5, z = q[0].getZ() + 8; j.teleportTo(j.serverLevel(), x, c.getFirst().getY() + 0.6, z + 3.5, 180, 8); } }); foto("W2_palco");
        s(60, j -> { j.setGameMode(GameType.CREATIVE); br.chede.sinopartido.mundo.Avesso.atravessar(j); System.out.println("DIMENSAO " + j.level().dimension().location()); }); p(120, () -> {}); foto("W3_avesso"); s(40, j -> { j.setGameMode(GameType.SPECTATOR); j.teleportTo(j.serverLevel(), j.getX() - 14, j.getY() + 14, j.getZ() - 14, -45, 24); }); foto("W4_avesso");
        s(60, j -> { j.setGameMode(GameType.CREATIVE); br.chede.sinopartido.mundo.Avesso.atravessar(j); System.out.println("DE VOLTA " + j.level().dimension().location()); });
        s(60, j -> System.out.println("ESTRELA " + br.chede.sinopartido.mundo.Eventos.estrela(j.serverLevel(), j)));
        s(60, j -> { var l = j.serverLevel(); BlockPos n = null; for (BlockPos b : BlockPos.betweenClosed(j.blockPosition().offset(-100, -30, -100), j.blockPosition().offset(100, 40, 100))) if (l.isLoaded(b) && l.getBlockState(b).is(Registros.NUCLEO_CADENTE)) { n = b.immutable(); break; } System.out.println("CRATERA " + n); if (n != null) { j.setGameMode(GameType.SPECTATOR); j.teleportTo(l, n.getX() + 7, n.getY() + 9, n.getZ() + 8, 138, 38); } }); foto("W5_cratera");
        s(120, j -> { var l = j.serverLevel(); var par = l.findNearestMapStructure(TagKey.create(Registries.STRUCTURE, ModMundo.TAGS_BUSSOLA[0]), j.blockPosition(), 80, false); q[0] = par; System.out.println("CIDADE " + par); if (par == null) return; l.getChunk(par); j.teleportTo(l, par.getX() + 8, 120, par.getZ() + 8, 0, 0); });
        s(5, j -> { var l = j.serverLevel(); BlockPos c = null; for (int y = 60; y < 200 && c == null; y += 4) c = ModMundo.centroDaCidade(l, new BlockPos(q[0].getX() + 8, y, q[0].getZ() + 8)); q[0] = c; System.out.println("CENTRO " + c); if (c != null) j.teleportTo(l, c.getX() + 1, c.getY() + 4, c.getZ() + 31, 180, 10); });
        java.util.Map<Integer, net.minecraft.world.phys.Vec3> antes = new java.util.HashMap<>(); s(40, j -> { for (Morador m : j.serverLevel().getEntities(Registros.MORADOR, m -> true)) antes.put(m.getId(), m.position()); }); foto("W6_rua1");
        s(500, j -> {}); foto("W7_rua2"); s(5, j -> { int n = 0, t = 0, b = 0; for (Morador m : j.serverLevel().getEntities(Registros.MORADOR, m -> true)) if (m.oficio() == Morador.Oficio.CIDADAO) { t++; if (antes.containsKey(m.getId()) && antes.get(m.getId()).distanceTo(m.position()) > 8) n++; if (m.pede()) b++; } System.out.println("ROTINA andaram=" + n + " de " + t + " pedidos=" + b + " total=" + j.serverLevel().getEntities(Registros.MORADOR, m -> true).size()); if (q[0] != null) j.teleportTo(j.serverLevel(), q[0].getX() + 25, q[0].getY() + 3, q[0].getZ() - 8, 90, 8); }); p(30, () -> {}); foto("W8_arsenal");
        s(5, j -> { if (q[0] == null) return; BlockPos o = q[0].offset(90, 40, 0); var l = j.serverLevel(); for (BlockPos b : BlockPos.betweenClosed(o.offset(-14, -1, -14), o.offset(14, -1, 14))) l.setBlock(b, net.minecraft.world.level.block.Blocks.GRASS_BLOCK.defaultBlockState(), 2); j.setGameMode(GameType.CREATIVE); j.teleportTo(l, o.getX(), o.getY(), o.getZ() + 8, 180, 60); var i = new net.minecraft.world.item.ItemStack(Registros.PLANTAS.get("casa")); j.setItemInHand(net.minecraft.world.InteractionHand.MAIN_HAND, i); var r = i.useOn(new net.minecraft.world.item.context.UseOnContext(j, net.minecraft.world.InteractionHand.MAIN_HAND, new net.minecraft.world.phys.BlockHitResult(net.minecraft.world.phys.Vec3.atCenterOf(o.offset(0, -1, 6)), net.minecraft.core.Direction.UP, o.offset(0, -1, 6), false))); System.out.println("PLANTA " + r + " casas=" + br.chede.sinopartido.mundo.Eventos.casas(j)); j.teleportTo(l, o.getX() + 7, o.getY() + 2, o.getZ() + 12, 155, 8); }); p(40, () -> {}); foto("W9_planta");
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

    private volatile boolean pronto;
    /** Segura o roteiro até o servidor terminar o passo anterior. */
    private net.minecraft.client.gui.screens.Screen ultima;
    private void aguarda() { p(1, () -> { for (int i = 0; i < 1200 && !pronto; i++) try { Thread.sleep(50); } catch (InterruptedException e) { return; } pronto = false; }); }
    private static BlockPos achar(ServerLevel l, String n, int raio) {
        long t = System.nanoTime(); var e = l.registryAccess().registryOrThrow(Registries.STRUCTURE).getHolderOrThrow(net.minecraft.resources.ResourceKey.create(Registries.STRUCTURE, br.chede.sinopartido.SinoPartido.id(n))); var r = l.getChunkSource().getGenerator().findNearestMapStructure(l, net.minecraft.core.HolderSet.direct(e), new BlockPos(0, 64, 0), raio, false);
        System.out.println("BUSCA " + n + " " + (System.nanoTime() - t) / 1000000 + " ms -> " + (r == null ? "nada" : r.getFirst())); return r == null ? null : r.getFirst();
    }
    private void mundoBusca() { jurar(Especie.HUMANO, Juramento.LANCEIRO); for (String n : new String[]{"reino_valmoria", "reino_kessendra", "reino_ormhald", "reino_igarauna"}) { s(1, j -> { ServerLevel l = j.serverLevel(); long t = System.nanoTime(); int t0 = l.getServer().getTickCount(); var e = l.registryAccess().registryOrThrow(Registries.STRUCTURE).getHolderOrThrow(net.minecraft.resources.ResourceKey.create(Registries.STRUCTURE, br.chede.sinopartido.SinoPartido.id(n)));
            br.chede.sinopartido.mundo.Busca.procurar(l, net.minecraft.core.HolderSet.direct(e), new BlockPos(0, 64, 0), 90, r -> { long ms = (System.nanoTime() - t) / 1000000; int ticks = l.getServer().getTickCount() - t0; System.out.println("BUSCA AOS POUCOS " + n + " " + ms + " ms em " + ticks + " ticks, pior tick " + pior + " ms -> " + r); achar(l, n, 90); pronto = true; }); medir = true; pior = 0; }); aguarda(); } }
    private static volatile boolean medir; private static volatile long pior; private static long antes;
    static { net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents.START_SERVER_TICK.register(x -> antes = System.nanoTime()); net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents.END_SERVER_TICK.register(x -> { if (medir) pior = Math.max(pior, (System.nanoTime() - antes) / 1000000); }); }

    /** Abre um mundo criado por uma versão anterior e confere o que o jogador tinha. */
    private void reabrir() {
        s(60, j -> { ServerLevel l = j.serverLevel(); Dados d = Progresso.de(j); System.out.println("NOVO " + d.salvar()); System.out.println("ITENS relíquia=" + j.getInventory().getItem(3) + " tempera=" + Tempera.de(j.getInventory().getItem(3)) + " coroas=" + j.getInventory().getItem(4) + " horda=" + br.chede.sinopartido.horda.Horda.estado(j.server).numero + " dificuldade=" + br.chede.sinopartido.horda.Horda.estado(j.server).dificuldade);
            var a = j.getBoundingBox().inflate(40); System.out.println("AMIGOS companheiros=" + l.getEntitiesOfClass(Companheiro.class, a).stream().map(c -> c.getName().getString() + " nv" + c.nivel() + " dono=" + (c.dono() == j)).toList() + " onças=" + l.getEntitiesOfClass(Onca.class, a).stream().map(o -> o.crescida() + " dono=" + o.isOwnedBy(j)).toList()); for (var x : br.chede.sinopartido.mundo.Avesso.Destino.values()) System.out.println("MUNDO NOVO " + x + " existe=" + (j.server.getLevel(x.mundo) != null)); j.setGameMode(GameType.SURVIVAL); System.out.println("VIAGEM " + br.chede.sinopartido.mundo.Avesso.atravessar(j, br.chede.sinopartido.mundo.Avesso.Destino.CINZAL) + " " + j.level().dimension().location()); });
        p(40, () -> { if (mc.screen instanceof TelaEscolha) System.out.println("PEDIU ESCOLHA DE NOVO"); }); foto("R_atualizado");
    }

    private void naufraga() { jurar(Especie.HUMANO, Juramento.GUERREIRO); limpa(); p(2, () -> mc.options.hideGui = true); for (int k = 0; k < 2; k++) { int q = k; s(5, j -> { Chefe c = Registros.CHEFES.get(TipoChefe.NAUFRAGA).create(j.serverLevel()); c.setNoAi(true); c.moveTo(0, -60, 0, 150 - q * 100, 0); c.yBodyRot = c.yHeadRot = 150 - q * 100; j.serverLevel().addFreshEntity(c); }); camera(0, -58.6, -8, 0, 4); p(20, () -> {}); foto("H0_naufraga_" + k); limpa(); p(20, () -> {}); } }

    /** Atravessa para cada mundo, confere se o jogador cai em pé e procura o altar do Avesso. */
    private void mundoOutros() {
        jurar(Especie.HUMANO, Juramento.LANCEIRO); p(2, () -> mc.options.hideGui = true); s(5, j -> { Progresso.de(j).nivel = 35; j.setInvulnerable(true); j.setGameMode(GameType.SURVIVAL); });
        for (var d : br.chede.sinopartido.mundo.Avesso.Destino.values()) {
            s(5, j -> { long t = System.nanoTime(); boolean ok = br.chede.sinopartido.mundo.Avesso.atravessar(j, d); ServerLevel l = j.serverLevel(); System.out.println("MUNDO " + d + " ok=" + ok + " em " + (System.nanoTime() - t) / 1000000 + " ms, mundo " + l.dimension().location() + " pos " + j.blockPosition() + " chão " + l.getBlockState(j.blockPosition().below()).getBlock() + " livre=" + l.noCollision(j)); pronto = true; }); aguarda(); p(100, () -> { mc.player.setXRot(8); mc.player.setYRot(30); }); foto("H1_" + d); s(5, j -> j.setGameMode(GameType.SPECTATOR)); s(2, j -> { if (d != br.chede.sinopartido.mundo.Avesso.Destino.FUNDURA) j.teleportTo(j.serverLevel(), j.getX(), j.getY() + 22, j.getZ(), 120, 30); }); p(40, () -> {}); foto("H2_" + d);
            if (d == br.chede.sinopartido.mundo.Avesso.Destino.AVESSO) { s(1, j -> { try { BlockPos q = achar(j.serverLevel(), "santuario", 12); if (q == null) return; ServerLevel l = j.serverLevel(); var st = l.getChunk(q).getStartForStructure(l.registryAccess().registryOrThrow(Registries.STRUCTURE).get(br.chede.sinopartido.SinoPartido.id("santuario"))); var b = st.getBoundingBox(); int altares = 0; for (BlockPos x : BlockPos.betweenClosed(b.minX(), b.minY(), b.minZ(), b.maxX(), b.maxY(), b.maxZ())) if (l.getBlockState(x).is(Registros.ALTAR_SINO)) altares++; System.out.println("ALTAR NO AVESSO " + altares + " em " + q); j.teleportTo(l, b.getCenter().getX(), b.minY() + 9, b.maxZ() + 8, 180, 28); } finally { pronto = true; } }); aguarda(); p(50, () -> {}); foto("H3_altar"); }
            s(5, j -> { j.setGameMode(GameType.SURVIVAL); br.chede.sinopartido.mundo.Avesso.atravessar(j); System.out.println("VOLTA " + j.blockPosition() + " em " + j.serverLevel().getBlockState(j.blockPosition()).getBlock() + " " + j.level().dimension().location() + " livre=" + j.serverLevel().noCollision(j)); pronto = true; }); aguarda(); p(20, () -> {});
        }
    }

    private void mundoAldeias() {
        jurar(Especie.HUMANO, Juramento.LANCEIRO); p(2, () -> mc.options.hideGui = true);
        for (String n : System.getenv().getOrDefault("SINO_LUGARES", "porto,aldeia_capivar,aldeia_corujal,aldeia_bandeirim").split(",")) {
            s(1, j -> { try { ServerLevel l = j.serverLevel(); BlockPos q = achar(l, n, n.equals("porto") ? 20 : 14); if (q == null) return; j.setGameMode(GameType.SPECTATOR); var st = l.getChunk(q).getStartForStructure(l.registryAccess().registryOrThrow(Registries.STRUCTURE).get(br.chede.sinopartido.SinoPartido.id(n))); var b = st.getPieces().getFirst().getBoundingBox(); int x = (b.minX() + b.maxX()) / 2, z = (b.minZ() + b.maxZ()) / 2, y = n.equals("porto") ? b.maxY() - 24 : b.minY(); boolean altar = l.getBlockState(new BlockPos(x + 4, y, z + 4)).is(Registros.ALTAR_SINO), fogo = l.getBlockState(new BlockPos(x - 5, y, z + 2)).is(Registros.FOGAREIRO);
                j.teleportTo(l, x + 24, y + 17, z + 24, 135, 30); System.out.println("LUGAR " + n + " em " + x + " " + y + " " + z + " altar=" + altar + " fogareiro=" + fogo); q0 = new BlockPos(x, y, z); } finally { pronto = true; } }); aguarda(); p(260, () -> {}); foto("V1_" + n);
            s(5, j -> { if (q0 == null) return; ServerLevel l = j.serverLevel(); var v = l.getEntitiesOfClass(Morador.class, new net.minecraft.world.phys.AABB(q0).inflate(30)); System.out.println("GENTE " + n + " " + v.size() + " " + v.stream().map(m -> m.povo().id).distinct().toList()); j.teleportTo(l, q0.getX() + .5, q0.getY() + 1.4, q0.getZ() + 8.5, 180, 6); }); p(40, () -> {}); foto("V2_" + n);
        }
    }
    private BlockPos q0;

    /** Procura masmorras geradas pelo próprio mundo e confere se os selos e a porta estão lá. */
    private void mundoMasmorra() {
        jurar(Especie.HUMANO, Juramento.LANCEIRO); p(2, () -> mc.options.hideGui = true); BlockPos[] q = new BlockPos[1];
        for (String n : new String[]{"forja", "raiz"}) {
            s(1, j -> { try { ServerLevel l = j.serverLevel(); q[0] = achar(l, "masmorra_" + n, 25); if (q[0] == null) return; j.setGameMode(GameType.SPECTATOR); var e = l.registryAccess().registryOrThrow(Registries.STRUCTURE).get(br.chede.sinopartido.SinoPartido.id("masmorra_" + n));
                var b = l.getChunk(q[0]).getStartForStructure(e).getPieces().get(1).getBoundingBox(); int x = (b.minX() + b.maxX()) / 2, z = (b.minZ() + b.maxZ()) / 2, y = b.minY() + 2; q[0] = new BlockPos(x, y, z);
                int selos = 0; for (int c = 0; c < 9; c++) if (l.getBlockEntity(q[0].offset((c % 3 - 1) * 16, -1, c / 3 * 16)) instanceof br.chede.sinopartido.bloco.SeloEntidade k && k.tipo > 0 && k.portas > 0) selos++; boolean chefe = l.getBlockEntity(q[0].offset(0, -1, 54)) instanceof br.chede.sinopartido.bloco.SeloEntidade k && k.tipo == br.chede.sinopartido.mundo.Masmorra.CHEFE, porta = l.getBlockState(q[0].offset(0, 0, 40)).is(Registros.PORTA_TRANCADA);
                System.out.println("MASMORRA " + n + " em " + q[0] + " selos=" + selos + " chefe=" + chefe + " porta=" + porta); j.teleportTo(l, x + 9, y + 30, z + 13, 145, 28); } finally { pronto = true; } });
            aguarda(); p(60, () -> {}); foto("W_" + n);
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
