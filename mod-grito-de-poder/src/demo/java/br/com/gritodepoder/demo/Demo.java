package br.com.gritodepoder.demo;

import br.com.gritodepoder.cliente.GritoDePoderCliente;
import br.com.gritodepoder.cliente.TelaEnsinar;
import br.com.gritodepoder.cliente.TelaVoz;
import br.com.gritodepoder.poder.Lutadores;
import br.com.gritodepoder.poder.Poder;
import br.com.gritodepoder.rede.VozC2S;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.minecraft.client.CameraType;
import net.minecraft.client.Minecraft;
import net.minecraft.client.Screenshot;
import net.minecraft.client.gui.screens.ConnectScreen;
import net.minecraft.client.gui.screens.TitleScreen;
import net.minecraft.client.multiplayer.ServerData;
import net.minecraft.client.multiplayer.resolver.ServerAddress;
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
    /** Endereço de um servidor já aberto, para testar com mais de um jogador; vazio = mundo novo. */
    private static final String SERVIDOR = System.getProperty("demo.servidor", "");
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
            if (!SERVIDOR.isEmpty()) {
                ConnectScreen.startConnecting(mc.screen, mc, ServerAddress.parseString(SERVIDOR), new ServerData("teste", SERVIDOR, ServerData.Type.OTHER), false, null);
                return;
            }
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
        if (mc.player == null || mc.level == null || mc.screen != null && !(mc.screen instanceof TelaVoz) && !(mc.screen instanceof TelaEnsinar)) return;
        if (tick++ < 0) montar(mc);
        Consumer<Minecraft> a = roteiro.get(tick);
        if (a != null) a.accept(mc);
        if (tick > fim) mc.stop();
    }

    // ------------------------------------------------------------ cenas

    private void montar(Minecraft mc) {
        if (!SERVIDOR.isEmpty()) {
            for (int t = 40; t < 12000; t += 60) foto(t, "conversa_" + t / 60);
            fim = 12000;
            return;
        }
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
            case "terra" -> {
                camera(20, -9, -55.5, -5, 1.5, -58.5, 5);
                golpe(30, Poder.MURALHA_DE_TERRA);
                foto(35, "terra_muralha0");
                foto(40, "terra_muralha1");
                camera(42, -7.5, -57.5, -4, 1, -58, 4);
                foto(56, "terra_muralha2");
                cmd(mc, 58, "fill -9 -60 2 9 -50 7 air");
                camera(60, -8, -56, 1, 1, -59, 11);
                golpe(62, Poder.ESTACAS_DE_PEDRA);
                foto(76, "terra_estacas1");
                foto(84, "terra_estacas2");
                fim = 190; foto(188, "terra_estacas3");
            }
            case "prisao" -> {
                cmd(mc, 27, "tick rate 8");
                cmd(mc, 21, "kill @e[type=zombie]"); cmd(mc, 23, "summon zombie 0.5 -60 9 {PersistenceRequired:1b,Health:20f}");
                camera(20, -5, -57.5, 4, 0.5, -58.6, 9);
                golpe(35, Poder.PRISAO_DE_TERRA);
                foto(42, "prisao1"); foto(48, "prisao2"); foto(80, "prisao3"); foto(101, "prisao4"); foto(104, "prisao5");
                fim = 112;
            }
            case "terremoto" -> {
                camera(20, -12, -53, -10, 0.5, -59, 1);
                golpe(30, Poder.TERREMOTO);
                foto(38, "tremor0"); foto(52, "tremor1"); foto(70, "tremor2"); foto(110, "tremor3");
                fim = 115;
            }
            case "meteoro" -> {
                camera(20, -14, -56, -6, 1, -50, 12);
                golpe(30, Poder.METEORO);
                foto(42, "met_carga");
                foto(70, "met_cai1"); foto(80, "met_cai2"); foto(88, "met_bate1"); foto(94, "met_bate2"); foto(102, "met_bate3");
                camera(130, -14, -50, 4, 0, -60, 18);
                foto(160, "met_cratera");
                fim = 165;
            }
            case "fogo" -> {
                cmd(mc, 27, "tick rate 5");
                camera(20, -3.4, -58, 4.2, 0.4, -58.8, 0.8);
                golpe(30, Poder.BOLA_DE_FOGO);
                foto(40, "fogo_carga");
                camera(42, -9, -56, 2, 1, -58.5, 9);
                foto(48, "fogo_voa"); foto(56, "fogo_bate"); foto(62, "fogo_bate2");
                camera(100, -2, -58.3, 3, 0.4, -58.6, 0.6);
                cmd(mc, 101, "kill @e[type=zombie]"); cmd(mc, 103, "summon zombie 0.5 -60 12 {PersistenceRequired:1b,NoAI:1b,Health:200f}");
                golpe(110, Poder.AMATERASU);
                foto(119, "amat_olho");
                camera(123, -3, -58, 8, 0.5, -58.8, 12);
                foto(135, "amat_alvo");
                fim = 140;
            }
            case "agua" -> {
                camera(20, -8, -56.5, -4, 0.5, -57.5, 3);
                golpe(30, Poder.DRAGAO_DE_AGUA);
                foto(42, "agua_carga"); foto(56, "agua_sobe");
                camera(50, -21, -57, 6, 0, -54.5, 8);
                foto(62, "agua_voa1"); foto(66, "agua_voa2"); foto(70, "agua_voa3"); foto(75, "agua_voa4"); foto(80, "agua_voa5"); camera(81, 9, -58, 4, 0, -57, 11); foto(86, "agua_bate");
                fim = 95;
            }
            case "gelo" -> {
                for (int i = 0; i < 4; i++) cmd(mc, 21, "summon " + new String[]{"zombie", "cow", "creeper", "spider"}[i] + " " + (i * 3 - 4) + " -60 " + (4 + i % 2 * 2) + " {PersistenceRequired:1b}");
                camera(20, -9, -55, -5, 0.5, -59, 3);
                golpe(30, Poder.ERA_DO_GELO);
                foto(39, "gelo_carga"); foto(46, "gelo_onda"); foto(54, "gelo_onda2"); 
                camera(60, -5.5, -57.8, 1, -1, -59, 6);
                foto(80, "gelo_perto"); foto(126, "gelo_racha");
                fim = 135;
            }
            case "vento" -> {
                cmd(mc, 27, "tick rate 5");
                camera(20, -4, -57.5, -3, 0.5, -58.7, 0.8); camera(43, -15, -56, -4, 1, -54, 9);
                golpe(30, Poder.TORNADO);
                foto(38, "vento_carga0"); foto(41, "vento_carga"); foto(60, "vento1"); foto(80, "vento2"); foto(105, "vento3");
                fim = 110;
            }
            case "kirin" -> {
                cmd(mc, 27, "tick rate 5");
                camera(20, -24, -58, -8, 0, -43, 14);
                golpe(30, Poder.KIRIN);
                foto(48, "kirin_carga"); foto(61, "kirin_nuvem"); foto(64, "kirin_desce1"); foto(66, "kirin_desce2"); foto(68, "kirin_bate"); foto(73, "kirin_bate2"); foto(82, "kirin_fim");
                fim = 90;
            }
            case "feixes" -> {
                cmd(mc, 27, "tick rate 5");
                camera(20, -2.8, -58.3, 3.8, 0.4, -58.7, 0.5);
                golpe(30, Poder.FINAL_FLASH);
                foto(44, "ff_carga1"); foto(54, "ff_carga2");
                camera(57, -8, -56, -1, 3, -58.5, 9);
                foto(66, "ff_feixe");
                camera(120, -1.7, -58, 3.2, 0.4, -58.4, 0.5);
                golpe(130, Poder.MAKANKOSAPPO);
                foto(150, "mk_carga");
                camera(159, -7, -56.5, 0, 2, -58.6, 8);
                foto(166, "mk_feixe");
                semCamera(168, CameraType.FIRST_PERSON);
                foto(171, "mk_primeira");
                fim = 175;
            }
            case "bankai" -> {
                cmd(mc, 27, "tick rate 5");
                camera(20, -2.6, -58, 3.4, 0.4, -58.8, 0.5);
                golpe(30, Poder.KAIOKEN);
                foto(42, "kaio_transforma"); foto(75, "kaio_aura");
                golpe(80, Poder.GETSUGA_TENSHOU);
                camera(86, -7, -57, 2, 1, -58.5, 9);
                foto(91, "getsuga_azul"); foto(93, "getsuga_azul2");
                camera(100, -2.6, -58, 3.4, 0.4, -58.8, 0.5);
                golpe(105, Poder.BANKAI);
                foto(125, "bankai_transforma"); foto(160, "bankai_aura");
                golpe(165, Poder.GETSUGA_TENSHOU);
                camera(170, -7, -57, 2, 1, -58.5, 9);
                foto(176, "getsuga_preto"); foto(178, "getsuga_preto2");
                semCamera(200, CameraType.THIRD_PERSON_BACK);
                golpe(205, Poder.GETSUGA_TENSHOU);
                foto(214, "getsuga_costas");
                fim = 220;
            }
            case "gomu" -> {
                cmd(mc, 27, "tick rate 5");
                camera(20, -4, -57.6, 2, 1, -58.8, 4);
                cmd(mc, 21, "summon zombie 0.5 -60 9 {PersistenceRequired:1b}");
                golpe(30, Poder.GOMU_GOMU);
                foto(36, "gomu_puxa"); foto(39, "gomu1"); foto(40, "gomu2"); foto(42, "gomu3"); foto(44, "gomu4");
                semCamera(60, CameraType.FIRST_PERSON);
                golpe(80, Poder.GOMU_GOMU);
                foto(91, "gomu_primeira");
                cmd(mc, 100, "summon husk 0.5 -60 13 {PersistenceRequired:1b,NoAI:1b}");
                camera(101, -7, -56, 4, 1, -59, 8);
                golpe(110, Poder.TELETRANSPORTE);
                foto(115, "tele0"); foto(118, "tele1"); foto(121, "tele2");
                fim = 126;
            }
            case "haki" -> {
                cmd(mc, 27, "tick rate 5");
                for (int i = 0; i < 6; i++) cmd(mc, 21, "summon " + (i % 2 == 0 ? "zombie" : "husk") + " " + (i * 2 - 5) + " -60 " + (4 + i % 3) + " {PersistenceRequired:1b}");
                camera(20, -7, -56.5, -5, 0.5, -58.8, 3);
                golpe(30, Poder.HAKI_DO_REI);
                foto(39, "haki_carga"); foto(44, "haki1"); foto(50, "haki2");
                camera(60, -5, -57.5, 2, 0, -58.8, 6);
                foto(75, "haki_tontos");
                fim = 80;
            }
            case "vazio" -> {
                cmd(mc, 27, "tick rate 5");
                camera(20, -2.6, -58.2, 3.8, 0.4, -58.6, 0.8);
                golpe(30, Poder.VAZIO_ROXO);
                foto(45, "vazio_c1"); foto(58, "vazio_c2"); foto(65, "vazio_c3");
                camera(67, -10, -55.5, 6, 2, -58, 14);
                foto(74, "vazio_voa"); foto(82, "vazio_voa2"); foto(92, "vazio_depois"); foto(110, "vazio_fim");
                fim = 112;
            }
            case "tempo" -> {
                cmd(mc, 27, "tick rate 5");
                for (int i = 0; i < 5; i++) cmd(mc, 21, "summon " + new String[]{"zombie", "chicken", "cow", "skeleton", "wolf"}[i] + " " + (i * 3 - 6) + " -60 " + (5 + i % 2 * 2) + " {PersistenceRequired:1b}");
                camera(20, -9, -55.5, -6, 0.5, -58.5, 3);
                golpe(40, Poder.ZA_WARUDO);
                foto(52, "tempo_carga"); foto(58, "tempo1"); foto(61, "tempo2"); foto(66, "tempo3"); foto(90, "tempo4"); foto(120, "tempo5");
                fim = 180;
                foto(178, "tempo_fim");
            }
            case "dominio" -> {
                cmd(mc, 27, "tick rate 5");
                for (int i = 0; i < 6; i++) cmd(mc, 21, "summon husk " + (i * 3 - 7) + " -60 " + (7 + i % 3 * 2) + " {PersistenceRequired:1b,Health:20f}");
                camera(20, -2.4, -58.6, 5, 0.4, -58.6, 0.5);
                em(30, m -> voz(m, Poder.EXPANSAO_DE_DOMINIO, VozC2S.INICIAR));
                foto(52, "dom_carga");
                em(60, m -> voz(m, Poder.EXPANSAO_DE_DOMINIO, VozC2S.SOLTAR));
                camera(62, -5, -57, 14, 0, -54.5, -6);
                foto(66, "dom_abre1"); foto(72, "dom_abre2"); foto(82, "dom1"); foto(100, "dom2");
                camera(84, 6, -58.6, 4, -1, -53.5, -9);
                foto(90, "dom_perto"); camera(102, -1, -58.5, 16, 0, -54, 0);
                foto(115, "dom3");
                semCamera(118, CameraType.FIRST_PERSON);
                foto(130, "dom_primeira");
                camera(135, -40, -40, 40, 0, -52, 0);
                foto(145, "dom_fora");
                fim = 150;
            }
            case "telas" -> {
                em(20, m -> m.setScreen(new TelaVoz()));
                foto(30, "tela");
                em(35, m -> m.setScreen(new TelaEnsinar()));
                foto(45, "ensinar");
                em(50, m -> m.setScreen(new TelaVoz()));
                em(55, m -> {
                    for (int i = 0; i < 20; i++) m.screen.mouseScrolled(0, 0, 0, -1);
                });
                foto(60, "tela_fim");
                fim = 65;
            }
            // Com -Pwav: ensina a voz na tela e depois fala os golpes de novo, já no mundo.
            case "ensinar" -> {
                em(20, m -> {
                    m.setScreen(new TelaEnsinar());
                    GritoDePoderCliente.voz().motor().ensinado.esquecerTudo();
                    GritoDePoderCliente.voz().motor().trocarMicrofone();
                });
                foto(390, "ensinar_meio");
                foto(795, "ensinar_fim");
                em(800, m -> m.setScreen(null));
                fim = 1340;
            }
            case "novos1" -> {
                cmd(mc, 27, "tick rate 5");
                camera(20, -3, -58, 4, 0.4, -58.6, 0.8);
                golpe(30, Poder.HADOUKEN); foto(37, "n_hadouken1"); camera(39, -6, -57.5, 1, 0.5, -58.5, 6); foto(42, "n_hadouken2");
                golpe(60, Poder.KIENZAN); foto(77, "n_kienzan");
                camera(85, -8, -56, -1, 2, -58.5, 9); golpe(90, Poder.BIG_BANG_ATTACK); foto(111, "n_bigbang1"); foto(122, "n_bigbang2");
                golpe(140, Poder.MASENKO); foto(161, "n_masenko");
                golpe(190, Poder.GRAN_REY_CERO); foto(222, "n_cero");
                camera(255, 0.5, -58, 9, 0.5, -58.5, 0); golpe(260, Poder.CLARAO_SOLAR); foto(272, "n_clarao1"); foto(279, "n_clarao2");
                fim = 285;
            }
            case "novos2" -> {
                cmd(mc, 27, "tick rate 5");
                cmd(mc, 21, "kill @e[type=zombie]"); cmd(mc, 23, "summon husk 0.5 -60 9 {PersistenceRequired:1b,NoAI:1b,Health:20f,Silent:1b,attributes:[{id:\"minecraft:generic.max_health\",base:900}]}"); cmd(mc, 24, "data merge entity @e[type=husk,limit=1] {Health:900f}");
                camera(20, -6, -57, 3, 0.5, -58, 8.5);
                golpe(30, Poder.TSUKUYOMI); foto(60, "n_tsukuyomi");
                golpe(215, Poder.CLONES_DAS_SOMBRAS); foto(234, "n_clones1"); foto(245, "n_clones2");
                camera(290, -5, -56.5, 0, 1, -58, 6);
                golpe(300, Poder.SENBONZAKURA); foto(340, "n_senbon");
                golpe(500, Poder.SANTORYU); foto(511, "n_santoryu");
                fim = 515;
            }
            case "novos3" -> {
                cmd(mc, 27, "tick rate 5");
                camera(20, 2.2, -58.2, 4.6, 0.5, -57.9, 0.5);
                golpe(30, Poder.INSTINTO_SUPERIOR); foto(80, "n_instinto");
                golpe(85, Poder.QUINTA_MARCHA); foto(135, "n_quinta");
                camera(136, 5, -57, 8, 0.5, -57.6, 0.5);
                golpe(140, Poder.SUSANOO); foto(190, "n_susanoo");
                semCamera(192, CameraType.FIRST_PERSON); foto(200, "n_susanoo_dentro");
                camera(205, -9, -56, -3, 1, -58.5, 8); golpe(210, Poder.DIABLE_JAMBE); foto(220, "n_diable");
                cmd(mc, 225, "tp @s 0.5 -60 0.5 0 0"); golpe(230, Poder.PUNHO_DE_FOGO); foto(249, "n_punho");
                fim = 260;
            }
            case "defesa" -> {
                cmd(mc, 27, "tick rate 5");
                camera(20, -4.5, -57.5, 6, 0.5, -58.6, 1.5);
                golpe(30, Poder.ESCUDO_AEREO); foto(50, "d_escudo1");
                semCamera(52, CameraType.FIRST_PERSON); foto(60, "d_escudo2");
                camera(65, -9, -56, 9, 0.5, -58.6, 0.5);
                golpe(75, Poder.ESCUDO_EM_AREA); foto(100, "d_redoma1");
                semCamera(102, CameraType.FIRST_PERSON); foto(110, "d_redoma2");
                camera(112, 1.6, -58.4, 4.2, 0.5, -58.8, 0.5);
                golpe(350, Poder.OITAVO_PORTAO); foto(362, "d_portao0"); foto(400, "d_portao1");
                camera(402, -4, -57, 6, 0.5, -58, 0.5); foto(410, "d_portao2");
                semCamera(412, CameraType.FIRST_PERSON); foto(420, "d_portao3");
                fim = 425;
            }
            case "mahoraga", "mestre_sapo", "kurama", "raposa_boreal" -> {
                Poder f = Poder.porId(CENA);
                boolean g = f != Poder.MAHORAGA;
                cmd(mc, 27, "tick rate 6");
                cmd(mc, 21, "kill @e[type=zombie]");
                camera(20, g ? -17 : -5.5, g ? -50 : -57, g ? 28 : 12, 0.5, g ? -53 : -57.6, g ? 8 : 4);
                golpe(30, f); foto(42, CENA + "0"); foto(62, CENA + "1"); foto(80, CENA + "2");
                camera(100, g ? -7 : -2.2, g ? -48 : -56.6, g ? 30 : 10.5, 0.5, g ? -49 : -56.6, g ? 10 : 5.5); foto(108, CENA + "3");
                camera(110, g ? 26 : 9, g ? -48 : -56.5, g ? -8 : 1, 0.5, g ? -53 : -57.5, g ? 8 : 6); foto(118, CENA + "4");
                if (g) {
                    em(121, m -> m.gameMode.interact(m.player, m.level.getEntitiesOfClass(br.com.gritodepoder.entidade.Invocado.class, m.player.getBoundingBox().inflate(30)).get(0), net.minecraft.world.InteractionHand.MAIN_HAND));
                    semCamera(124, CameraType.FIRST_PERSON); foto(130, CENA + "_montado"); semCamera(131, CameraType.THIRD_PERSON_BACK); foto(137, CENA + "_costas");
                }
                cmd(mc, 138, "summon husk -3 -60 " + (g ? 40 : 18) + " {PersistenceRequired:1b,Health:20f}"); cmd(mc, 138, "summon husk 4 -60 " + (g ? 42 : 19) + " {PersistenceRequired:1b,Health:20f}");
                camera(138, g ? -32 : -13, g ? -48 : -55, g ? 12 : 4, 1, g ? -54 : -58, g ? 26 : 11);
                for (int i = 0; i < 12; i++) foto(146 + i * 8, CENA + "_luta" + i);
                fim = 240;
            }
            case "armadura" -> {
                cmd(mc, 27, "tick rate 6");
                cmd(mc, 21, "kill @e[type=zombie]");
                camera(20, 2.5, -58.5, 13, 0.5, -51, 0.5);
                golpe(30, Poder.ARMADURA_LEAO);
                foto(42, "a_ceu1"); foto(52, "a_ceu2"); foto(66, "a_ceu3");
                foto(76, "a_cai1"); foto(82, "a_cai2"); foto(86, "a_bate");
                camera(88, 1.2, -57.6, 8.5, 0.5, -56.9, 0.5);
                foto(92, "a_forma1"); foto(100, "a_forma2"); foto(112, "a_vem1"); foto(122, "a_vem2"); foto(134, "a_vem3"); foto(148, "a_fim"); 
                camera(165, 1.6, -58, 4, 0.5, -58.8, 0.5); foto(172, "a_leao");
                camera(174, -2.4, -58, -2.6, 0.5, -58.8, 0.5); foto(180, "a_leao_costas");
                Poder[] outras = {Poder.ARMADURA_ARIES, Poder.ARMADURA_TOURO, Poder.ARMADURA_GEMEOS, Poder.ARMADURA_CANCER, Poder.ARMADURA_ESCORPIAO, Poder.ARMADURA_SAGITARIO};
                camera(182, 1.6, -58, 4, 0.5, -58.8, 0.5);
                for (int i = 0; i < outras.length; i++) {
                    golpe(185 + i * 150, outras[i]);
                    foto(185 + i * 150 + 140, "a_" + outras[i].id);
                }
                fim = 185 + outras.length * 150;
            }
            case "armadura2" -> {
                cmd(mc, 27, "tick rate 5");
                cmd(mc, 21, "kill @e[type=zombie]");
                semCamera(20, CameraType.FIRST_PERSON);
                golpe(30, Poder.ARMADURA_SAGITARIO);
                int[] q = {40, 55, 68, 76, 81, 86, 94, 104, 116, 128, 146, 175};
                for (int i = 0; i < q.length; i++) foto(q[i], "b_" + (i < 10 ? "0" : "") + i);
                fim = 180;
            }
            case "signos1", "signos2" -> {
                boolean um = CENA.equals("signos1");
                cmd(mc, 27, "tick rate 5");
                camera(20, -9, -55.5, 0, 0.5, -58, 6);
                cmd(mc, 21, "kill @e[type=zombie]");
                cmd(mc, 22, "summon husk 0.5 -60 7 {NoAI:1b,PersistenceRequired:1b,attributes:[{id:\"minecraft:generic.max_health\",base:900}]}"); cmd(mc, 23, "data merge entity @e[type=husk,limit=1] {Health:900f}");
                Poder[] l = um ? new Poder[]{Poder.CHIFRADA_SOLAR, Poder.ESTOURO_DA_MANADA, Poder.ESPELHO_PARTIDO, Poder.MARE_DE_PRATA, Poder.RUGIDO_DO_MEIO_DIA, Poder.JARDIM_DE_LUZ}
                        : new Poder[]{Poder.PESO_DO_MUNDO, Poder.FERRAO_DO_CREPUSCULO, Poder.FLECHA_DO_INFINITO, Poder.SALTO_DA_MONTANHA, Poder.RIO_DE_ESTRELAS, Poder.CARDUME_CELESTE};
                int[][] em = um ? new int[][]{{14, 18}, {26, 34}, {40, 74}, {24, 32}, {19, 26}, {50, 100}} : new int[][]{{26, 38}, {18, 24}, {20, 50}, {24, 34}, {30, 46}, {34, 60}};
                for (int i = 0; i < l.length; i++) {
                    int t = 25 + i * 110;
                    cmd(mc, t, "tp @e[type=husk] 0.5 -60 7"); cmd(mc, t, "tp @s 0.5 -60 0.5 0 0");
                    golpe(t + 5, l[i]);
                    for (int k = 0; k < 2; k++) foto(t + 5 + em[i][k], "s_" + l[i].id + k);
                }
                fim = 30 + l.length * 110;
            }
            case "ultima" -> {
                cmd(mc, 27, "tick rate 5");
                cmd(mc, 21, "kill @e[type=zombie]"); cmd(mc, 22, "summon husk 0.5 -60 5 {PersistenceRequired:1b}");
                camera(20, -13, -57, -6, 0.5, -52, 2.5);
                golpe(30, Poder.ULTIMA_ESTRELA);
                foto(50, "u_0"); foto(78, "u_1"); foto(96, "u_2"); foto(116, "u_3");
                camera(118, -26, -40, -20, 0.5, -22, 2.5); foto(140, "u_4"); foto(160, "u_5"); foto(180, "u_6");
                camera(190, -34, -10, -30, 0.5, 8, 2.5); foto(198, "u_7"); foto(203, "u_8"); foto(212, "u_9");
                camera(222, 0.5, -58.4, -6, 0.5, -20, 8); foto(236, "u_a"); foto(300, "u_b");
                fim = 305;
            }
            case "estrelas1" -> {
                cmd(mc, 27, "tick rate 5");
                camera(20, -9, -55.5, 0, 0.5, -58, 6);
                cmd(mc, 21, "kill @e[type=zombie]");
                cmd(mc, 22, "summon husk 0.5 -60 8 {NoAI:1b,PersistenceRequired:1b,attributes:[{id:\"minecraft:generic.max_health\",base:900}]}"); cmd(mc, 23, "data merge entity @e[type=husk,limit=1] {Health:900f}");
                Poder[] l = {Poder.LEIGAN, Poder.CHAMAS_NEGRAS, Poder.FORCA_PEGASO, Poder.COLERA_DO_DRAGAO, Poder.EXCALIBUR, Poder.EXECUCAO_AURORA, Poder.EXPLOSAO_GALACTICA, Poder.CORRENTE_DE_ANDROMEDA, Poder.AVE_FENIX, Poder.AGULHA_ESCARLATE};
                int[] em = {17, 32, 30, 28, 18, 34, 48, 26, 20, 34};
                for (int i = 0; i < l.length; i++) { cmd(mc, 25 + i * 70, "tp @e[type=husk] 0.5 -60 8"); golpe(30 + i * 70, l[i]); foto(30 + i * 70 + em[i], "e_" + l[i].id); }
                fim = 30 + l.length * 70;
            }
            case "estrelas2" -> {
                cmd(mc, 27, "tick rate 5");
                camera(20, -8, -56, 0, 0.5, -58, 4.5);
                cmd(mc, 21, "kill @e[type=zombie]");
                cmd(mc, 22, "summon husk 0.5 -60 6 {NoAI:1b,PersistenceRequired:1b,attributes:[{id:\"minecraft:generic.max_health\",base:900}]}"); cmd(mc, 23, "data merge entity @e[type=husk,limit=1] {Health:900f}");
                Poder[] l = {Poder.SHORYUKEN, Poder.RELAMPAGO_DE_PLASMA, Poder.PUNHOS_ESPECTRAIS, Poder.ZOLTRAAK, Poder.SESSENTA_E_QUATRO_PALMAS, Poder.LOTUS_PRIMARIA, Poder.CAIXAO_DE_AREIA, Poder.OUTRA_DIMENSAO, Poder.MURALHA_DE_CRISTAL, Poder.ERGA_SE, Poder.KIKOHO};
                int[] em = {12, 34, 30, 9, 40, 20, 40, 34, 30, 60, 22};
                for (int i = 0; i < l.length; i++) { cmd(mc, 25 + i * 90, "tp @e[type=husk] 0.5 -60 5.5"); cmd(mc, 25 + i * 90, "tp @s 0.5 -60 0.5 0 0"); golpe(30 + i * 90, l[i]); foto(30 + i * 90 + em[i], "e_" + l[i].id); }
                fim = 30 + l.length * 90;
            }
            case "novos4" -> {
                cmd(mc, 27, "tick rate 5");
                camera(20, -7, -56.5, 0, 0.5, -58.5, 5);
                cmd(mc, 25, "summon husk 0.5 -60 4 {NoAI:1b}");
                golpe(30, Poder.KOKUSEN); foto(39, "n_kokusen1"); foto(44, "n_kokusen2");
                camera(65, -12, -54, 0, 1, -58, 10);
                golpe(70, Poder.TECNICA_AZUL); foto(110, "n_azul");
                golpe(160, Poder.PO_DE_DIAMANTE); foto(178, "n_diamante");
                golpe(200, Poder.DETROIT_SMASH); foto(226, "n_detroit");
                golpe(260, Poder.SOCO_SERIO); foto(280, "n_soco0"); foto(294, "n_soco1"); foto(303, "n_soco2");
                fim = 308;
            }
            case "trovao", "abismo" -> {
                Poder f = Poder.porId(CENA);
                cmd(mc, 27, "tick rate 6");
                cmd(mc, 21, "kill @e[type=zombie]"); cmd(mc, 23, "summon husk 0.5 -60 20 {PersistenceRequired:1b}"); cmd(mc, 23, "summon husk 6 -60 24 {PersistenceRequired:1b}"); cmd(mc, 23, "summon husk -7 -60 17 {PersistenceRequired:1b}");
                semCamera(28, CameraType.THIRD_PERSON_BACK);
                em(30, m -> voz(m, f, VozC2S.INICIAR));
                for (int n = 2; n < Poder.VERSOS; n++) {
                    byte acao = (byte) (VozC2S.VERSO + n);
                    em(30 + 35 * (n - 1), m -> voz(m, f, acao));
                }
                camera(50, -8, -57, -9, 0.5, -55, 1);
                foto(62, CENA + "_verso1"); foto(100, CENA + "_verso3"); foto(160, CENA + "_verso4");
                semCamera(162, CameraType.FIRST_PERSON); foto(168, CENA + "_dentro");
                camera(170, -26, -52, -6, 0, -52, 16);
                em(175, m -> voz(m, f, VozC2S.SOLTAR));
                foto(215, CENA + "1"); foto(250, CENA + "2"); foto(300, CENA + "3");
                semCamera(305, CameraType.FIRST_PERSON); foto(330, CENA + "4");
                camera(340, -26, -52, -6, 0, -52, 16);
                if (f == Poder.ABISMO) { foto(394, CENA + "5"); foto(400, CENA + "6"); foto(408, CENA + "7"); fim = 412; }
                else { foto(360, CENA + "5"); fim = 365; }
            }
            default -> throw new IllegalArgumentException("Cena desconhecida: " + CENA);
        }
    }

    private void golpe(int t, Poder p) {
        em(t, m -> jogador(m).setXRot(0));
        em(t, m -> voz(m, p, VozC2S.SOLTAR));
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
        m.getSingleplayerServer().execute(() -> {
            Lutadores.liberar(jogador(m));
            Lutadores.ouvir(jogador(m), new VozC2S((byte) p.ordinal(), acao, 0.85F));
        });
    }
}
