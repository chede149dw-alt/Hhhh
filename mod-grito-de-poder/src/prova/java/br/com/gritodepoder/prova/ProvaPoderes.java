package br.com.gritodepoder.prova;

import br.com.gritodepoder.GritoDePoder;
import br.com.gritodepoder.fala.ChatDeVoz;
import br.com.gritodepoder.poder.Lutadores;
import br.com.gritodepoder.poder.Poder;
import br.com.gritodepoder.rede.VozC2S;
import com.mojang.authlib.GameProfile;
import io.netty.channel.embedded.EmbeddedChannel;
import net.fabricmc.fabric.api.gametest.v1.FabricGameTest;
import net.minecraft.core.BlockPos;
import net.minecraft.gametest.framework.GameTest;
import net.minecraft.gametest.framework.GameTestHelper;
import net.minecraft.network.Connection;
import net.minecraft.network.protocol.PacketFlow;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.server.network.CommonListenerCookie;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.monster.Husk;
import net.minecraft.world.level.GameType;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.phys.Vec3;

import java.util.UUID;

/** Regras dos golpes num servidor dedicado de verdade, sem tela. Cada prova roda sozinha (batch), porque os golpes vazam da arena. */
public class ProvaPoderes implements FabricGameTest {
    private static ServerPlayer jogador(GameTestHelper h) {
        // O jogador falso do próprio jogo diz sempre que está no criativo, e aí o ki nunca acaba.
        var servidor = h.getLevel().getServer();
        CommonListenerCookie c = CommonListenerCookie.createInitial(new GameProfile(UUID.randomUUID(), "prova"), false);
        ServerPlayer p = new ServerPlayer(servidor, h.getLevel(), c.gameProfile(), c.clientInformation());
        Connection rede = new Connection(PacketFlow.SERVERBOUND);
        new EmbeddedChannel(rede);
        servidor.getPlayerList().placeNewPlayer(rede, p, c);
        p.setGameMode(GameType.SURVIVAL);
        Vec3 pos = h.absoluteVec(new Vec3(3.5, 2, 0.5));
        p.moveTo(pos.x, pos.y, pos.z, 0, 0);
        Lutadores.esquecer(p);
        return p;
    }

    private static Husk alvo(GameTestHelper h, int x, int z) {
        Husk e = h.spawnWithNoFreeWill(EntityType.HUSK, new BlockPos(x, 2, z));
        e.setNoGravity(true);
        return e;
    }

    private static void voz(ServerPlayer p, Poder poder, byte acao, float volume) {
        Lutadores.ouvir(p, new VozC2S((byte) poder.ordinal(), acao, volume));
    }

    private static void parede(GameTestHelper h, Block b) {
        for (int x = 1; x <= 6; x++) for (int y = 1; y <= 6; y++) h.setBlock(x, y, 6, b);
    }

    private static int blocos(GameTestHelper h, Block b) {
        int n = 0;
        for (int x = 1; x <= 6; x++) for (int y = 1; y <= 6; y++) if (h.getBlockState(new BlockPos(x, y, 6)).is(b)) n++;
        return n;
    }

    private static void fim(GameTestHelper h, ServerPlayer p) {
        h.getLevel().getServer().getPlayerList().remove(p);
        h.succeed();
    }

    /** Grita de verdade: avisa o volume a cada 2 ticks até a hora do HAAA. */
    private static void kamehameha(GameTestHelper h, ServerPlayer p, float volume, int carga) {
        voz(p, Poder.KAMEHAMEHA, VozC2S.INICIAR, volume);
        for (int t = 2; t < carga; t += 2) h.runAtTickTime(t, () -> voz(p, Poder.KAMEHAMEHA, VozC2S.VOLUME, volume));
        h.runAtTickTime(carga, () -> voz(p, Poder.KAMEHAMEHA, VozC2S.SOLTAR, volume));
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "kame", timeoutTicks = 260)
    public void kamehamehaAcertaEFuraPedra(GameTestHelper h) {
        ServerPlayer p = jogador(h);
        Husk e = alvo(h, 3, 4);
        parede(h, Blocks.STONE_BRICKS);
        kamehameha(h, p, 1F, 30);
        h.runAtTickTime(28, () -> h.assertTrue(e.getHealth() == e.getMaxHealth(), "não pode ferir antes do HAAA"));
        h.runAtTickTime(200, () -> {
            h.assertTrue(!e.isAlive(), "o alvo devia ter caído, vida " + e.getHealth());
            h.assertTrue(blocos(h, Blocks.STONE_BRICKS) < 30, "a parede devia ter furado");
            fim(h, p);
        });
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "obsidiana", timeoutTicks = 260)
    public void obsidianaAguenta(GameTestHelper h) {
        ServerPlayer p = jogador(h);
        parede(h, Blocks.OBSIDIAN);
        kamehameha(h, p, 1F, 30);
        h.runAtTickTime(200, () -> {
            h.assertTrue(blocos(h, Blocks.OBSIDIAN) == 36, "obsidiana não pode quebrar");
            fim(h, p);
        });
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "protegido", timeoutTicks = 260)
    public void regraProtegeConstrucoes(GameTestHelper h) {
        ServerPlayer p = jogador(h);
        var regra = h.getLevel().getGameRules().getRule(GritoDePoder.QUEBRAM_BLOCOS);
        regra.set(false, h.getLevel().getServer());
        parede(h, Blocks.STONE_BRICKS);
        kamehameha(h, p, 1F, 30);
        h.runAtTickTime(200, () -> {
            int n = blocos(h, Blocks.STONE_BRICKS);
            regra.set(true, h.getLevel().getServer());
            h.assertTrue(n == 36, "com a regra desligada nada quebra, sobraram " + n);
            fim(h, p);
        });
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "shinra", timeoutTicks = 100)
    public void shinraEmpurraESemKiNaoSai(GameTestHelper h) {
        ServerPlayer p = jogador(h);
        Husk e = alvo(h, 3, 3);
        e.setNoAi(false);
        double antes = e.distanceToSqr(p);
        voz(p, Poder.SHINRA_TENSEI, VozC2S.SOLTAR, 1F);
        h.runAtTickTime(12, () -> h.assertTrue(e.distanceToSqr(p) > antes + 4, "devia ter empurrado"));
        // 100 de ki paga dois Shinra Tensei (35 cada); o terceiro não sai, nem sem o tempo de espera.
        h.runAtTickTime(20, () -> {
            Lutadores.liberar(p);
            voz(p, Poder.SHINRA_TENSEI, VozC2S.SOLTAR, 1F);
        });
        h.runAtTickTime(40, () -> {
            Lutadores.liberar(p);
            Husk novo = alvo(h, 3, 3);
            voz(p, Poder.SHINRA_TENSEI, VozC2S.SOLTAR, 1F);
            h.runAfterDelay(5, () -> {
                h.assertTrue(novo.getHealth() == novo.getMaxHealth(), "sem ki não podia sair");
                fim(h, p);
            });
        });
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "resto", timeoutTicks = 400)
    public void rasenganGenkiESaiyajin(GameTestHelper h) {
        ServerPlayer p = jogador(h);
        p.setGameMode(GameType.CREATIVE);
        Husk a = alvo(h, 3, 3);
        voz(p, Poder.RASENGAN, VozC2S.SOLTAR, 1F);
        h.runAtTickTime(30, () -> h.assertTrue(Lutadores.acertarComRasengan(p, a.position()), "o Rasengan devia estar pronto"));
        h.runAtTickTime(31, () -> {
            h.assertTrue(a.getHealth() < a.getMaxHealth(), "Rasengan não feriu");
            h.assertTrue(!Lutadores.acertarComRasengan(p, a.position()), "só vale uma vez");
            voz(p, Poder.SUPER_SAIYAJIN, VozC2S.SOLTAR, 1F);
        });
        h.runAtTickTime(80, () -> voz(p, Poder.GENKI_DAMA, VozC2S.INICIAR, 1F));
        for (int t = 82; t < 140; t += 2) h.runAtTickTime(t, () -> voz(p, Poder.GENKI_DAMA, VozC2S.VOLUME, 1F));
        h.runAtTickTime(140, () -> {
            parede(h, Blocks.STONE_BRICKS);
            p.setXRot(25);
            voz(p, Poder.GENKI_DAMA, VozC2S.SOLTAR, 1F);
        });
        h.runAtTickTime(320, () -> {
            h.assertTrue(blocos(h, Blocks.STONE_BRICKS) < 36, "a Genki Dama devia ter aberto um rombo");
            fim(h, p);
        });
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "espera", timeoutTicks = 700)
    public void mesmoGolpeEsperaMasOutroSai(GameTestHelper h) {
        ServerPlayer p = jogador(h);
        p.setGameMode(GameType.CREATIVE);
        // Começar a carregar e desistir não custa espera nenhuma.
        voz(p, Poder.KAMEHAMEHA, VozC2S.INICIAR, 1F);
        h.runAtTickTime(150, () -> {
            h.assertTrue(Lutadores.faltam(p, Poder.KAMEHAMEHA) == 0, "desistir do Kamehameha não devia custar espera");
            voz(p, Poder.SHINRA_TENSEI, VozC2S.SOLTAR, 1F);
        });
        h.runAtTickTime(180, () -> {
            h.assertTrue(Lutadores.faltam(p, Poder.SHINRA_TENSEI) > 10, "o Shinra Tensei devia estar em espera");
            Husk e = alvo(h, 3, 3);
            voz(p, Poder.SHINRA_TENSEI, VozC2S.SOLTAR, 1F);
            h.runAfterDelay(5, () -> h.assertTrue(e.getHealth() == e.getMaxHealth(), "o mesmo golpe não podia sair de novo"));
            h.runAfterDelay(6, () -> voz(p, Poder.CHIDORI, VozC2S.SOLTAR, 1F));
            h.runAfterDelay(60, () -> h.assertTrue(Lutadores.faltam(p, Poder.CHIDORI) > 0, "outro golpe devia ter saído"));
        });
        h.runAtTickTime(250, () -> {
            Lutadores.sair(p);
            h.assertTrue(Lutadores.faltam(p, Poder.SHINRA_TENSEI) > 5, "sair e voltar não pode zerar a espera");
            voz(p, Poder.SUPER_SAIYAJIN, VozC2S.SOLTAR, 1F);
        });
        h.runAtTickTime(300, () -> {
            h.assertTrue(Lutadores.faltam(p, Poder.SUPER_SAIYAJIN) == 0, "a espera da transformação só começa quando ela acaba");
            voz(p, Poder.KAIOKEN, VozC2S.SOLTAR, 1F);
        });
        h.runAtTickTime(330, () -> h.assertTrue(Lutadores.faltam(p, Poder.SUPER_SAIYAJIN) > 25, "trocar de transformação encerra a anterior"));
        h.runAtTickTime(480, () -> {
            h.assertTrue(Lutadores.faltam(p, Poder.SHINRA_TENSEI) == 0, "a espera devia ter acabado");
            Husk e = alvo(h, 3, 3);
            voz(p, Poder.SHINRA_TENSEI, VozC2S.SOLTAR, 1F);
            h.runAfterDelay(5, () -> {
                h.assertTrue(e.getHealth() < e.getMaxHealth(), "depois da espera o golpe sai de novo");
                fim(h, p);
            });
        });
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "chat", timeoutTicks = 60)
    public void vozSoChegaEmQuemEstaPerto(GameTestHelper h) {
        ServerPlayer p = jogador(h), amigo = jogador(h);
        amigo.moveTo(p.getX() + 40, p.getY(), p.getZ());
        h.assertTrue(ChatDeVoz.ouvintes(p).equals(java.util.List.of(amigo)), "a 40 blocos ainda se escuta (e ninguém ouve a si mesmo)");
        amigo.moveTo(p.getX() + 50, p.getY(), p.getZ());
        h.assertTrue(ChatDeVoz.ouvintes(p).isEmpty(), "a 50 blocos não se escuta mais");
        amigo.moveTo(p.getX() + 5, p.getY(), p.getZ());
        p.setGameMode(GameType.SPECTATOR);
        h.assertTrue(ChatDeVoz.ouvintes(p).isEmpty(), "espectador não pode ser ouvido por quem está jogando");
        h.assertTrue(ChatDeVoz.ouvintes(amigo).equals(java.util.List.of(p)), "mas ele escuta");
        h.getLevel().getServer().getPlayerList().remove(amigo);
        fim(h, p);
    }

    // ---------------------------------------------------------------- terra, elementos e o resto do anime

    /** Chão de terra com um minério no meio, para ver se tudo volta ao lugar. */
    private static void chao(GameTestHelper h) {
        for (int x = 0; x < 8; x++) for (int z = 0; z < 8; z++) h.setBlock(x, 1, z, Blocks.DIRT);
        h.setBlock(3, 1, 4, Blocks.DIAMOND_ORE);
    }

    private static int cheios(GameTestHelper h) {
        int n = 0;
        for (int x = 0; x < 8; x++) for (int y = 2; y < 8; y++) for (int z = 0; z < 8; z++) if (!h.getBlockState(new BlockPos(x, y, z)).isAir()) n++;
        return n;
    }

    private static void chaoInteiro(GameTestHelper h) {
        for (int x = 0; x < 8; x++) for (int z = 0; z < 8; z++)
            h.assertBlockPresent(x == 3 && z == 4 ? Blocks.DIAMOND_ORE : Blocks.DIRT, new BlockPos(x, 1, z));
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "muralha", timeoutTicks = 800)
    public void muralhaSobeESomeSemDeixarRastro(GameTestHelper h) {
        ServerPlayer p = jogador(h);
        chao(h);
        voz(p, Poder.MURALHA_DE_TERRA, VozC2S.SOLTAR, 1F);
        h.runAtTickTime(40, () -> {
            int n = cheios(h);
            h.assertTrue(n >= 24, "a parede devia ter subido, só " + n + " blocos");
            for (int x = 0; x < 8; x++) for (int y = 2; y < 8; y++) for (int z = 0; z < 8; z++)
                h.assertTrue(!h.getBlockState(new BlockPos(x, y, z)).is(Blocks.DIAMOND_ORE), "minério não pode ser copiado");
            h.assertTrue(!h.getBlockState(new BlockPos(3, 2, 4)).isAir(), "a parede devia fechar a frente");
        });
        h.runAtTickTime(700, () -> {
            h.assertTrue(cheios(h) == 0, "a parede devia ter sumido, sobraram " + cheios(h));
            chaoInteiro(h);
            fim(h, p);
        });
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "estacas", timeoutTicks = 300)
    public void estacasFeremESomem(GameTestHelper h) {
        ServerPlayer p = jogador(h);
        chao(h);
        // Sobras das explosões das outras provas.
        h.getLevel().getEntitiesOfClass(net.minecraft.world.entity.item.ItemEntity.class, h.getBounds().inflate(20)).forEach(net.minecraft.world.entity.Entity::discard);
        Husk e = alvo(h, 3, 5);
        voz(p, Poder.ESTACAS_DE_PEDRA, VozC2S.SOLTAR, 1F);
        h.runAtTickTime(25, () -> {
            h.assertTrue(e.getHealth() < e.getMaxHealth(), "as estacas não feriram");
            h.assertTrue(cheios(h) > 4, "as estacas não apareceram");
        });
        h.runAtTickTime(240, () -> {
            h.assertTrue(cheios(h) == 0, "as estacas deviam ter sumido");
            chaoInteiro(h);
            // O zumbi pode morrer e largar as coisas dele; o que não pode é sobrar pedaço de estaca ou de chão.
            var itens = h.getLevel().getEntitiesOfClass(net.minecraft.world.entity.item.ItemEntity.class, h.getBounds().inflate(20)).stream()
                    .map(i -> i.getItem().getItem().toString()).toList();
            h.assertTrue(itens.stream().noneMatch(i -> i.contains("dripstone") || i.contains("dirt") || i.contains("stone")), "estaca não pode virar item: " + itens);
            fim(h, p);
        });
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "prisao", timeoutTicks = 200)
    public void prisaoSeguraEEsmaga(GameTestHelper h) {
        ServerPlayer p = jogador(h);
        chao(h);
        // Sem ninguém na mira o golpe nem começa e não gasta ki.
        voz(p, Poder.PRISAO_DE_TERRA, VozC2S.SOLTAR, 1F);
        h.runAtTickTime(20, () -> {
            h.assertTrue(cheios(h) == 0, "sem alvo não pode sair");
            Husk e = alvo(h, 3, 4);
            voz(p, Poder.PRISAO_DE_TERRA, VozC2S.SOLTAR, 1F);
            h.runAfterDelay(35, () -> h.assertTrue(cheios(h) >= 8, "o alvo devia estar fechado na terra"));
            h.runAfterDelay(120, () -> {
                h.assertTrue(e.getHealth() < e.getMaxHealth(), "não esmagou");
                h.assertTrue(cheios(h) == 0, "a prisão devia ter se desfeito");
                chaoInteiro(h);
                fim(h, p);
            });
        });
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "gelo", timeoutTicks = 400)
    public void geloCongelaEDerrete(GameTestHelper h) {
        ServerPlayer p = jogador(h);
        chao(h);
        Husk e = alvo(h, 3, 5);
        int[] idade = {0};
        voz(p, Poder.ERA_DO_GELO, VozC2S.SOLTAR, 1F);
        h.runAtTickTime(40, () -> idade[0] = e.tickCount);
        h.runAtTickTime(70, () -> h.assertTrue(e.tickCount == idade[0], "congelado não pode se mexer"));
        h.runAtTickTime(200, () -> h.assertTrue(e.tickCount > idade[0], "devia ter descongelado"));
        h.runAtTickTime(380, () -> {
            h.assertTrue(cheios(h) == 0, "o gelo devia ter derretido");
            chaoInteiro(h);
            fim(h, p);
        });
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "tempo", timeoutTicks = 300)
    public void zaWarudoParaOTempo(GameTestHelper h) {
        ServerPlayer p = jogador(h);
        chao(h);
        Husk e = alvo(h, 3, 5);
        int[] idade = {0};
        voz(p, Poder.ZA_WARUDO, VozC2S.SOLTAR, 1F);
        h.runAtTickTime(30, () -> idade[0] = e.tickCount);
        h.runAtTickTime(90, () -> h.assertTrue(e.tickCount == idade[0], "o tempo devia estar parado"));
        h.runAtTickTime(180, () -> {
            h.assertTrue(e.tickCount > idade[0], "o tempo devia ter voltado");
            fim(h, p);
        });
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "teleporte", timeoutTicks = 100)
    public void teletransporteCaiNasCostas(GameTestHelper h) {
        ServerPlayer p = jogador(h);
        chao(h);
        Husk e = alvo(h, 3, 4);
        e.setYRot(180);
        voz(p, Poder.TELETRANSPORTE, VozC2S.SOLTAR, 1F);
        h.runAtTickTime(15, () -> {
            h.assertTrue(p.getZ() > e.getZ() + 1, "devia estar atrás do alvo");
            h.assertTrue(p.level().noCollision(p), "não pode aparecer dentro de bloco");
            fim(h, p);
        });
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "dominio", timeoutTicks = 500)
    public void dominioSoAbreComSantuario(GameTestHelper h) {
        ServerPlayer p = jogador(h);
        chao(h);
        Husk e = alvo(h, 3, 5);
        voz(p, Poder.EXPANSAO_DE_DOMINIO, VozC2S.INICIAR, 1F);
        for (int t = 2; t < 60; t += 2) h.runAtTickTime(t, () -> voz(p, Poder.EXPANSAO_DE_DOMINIO, VozC2S.VOLUME, 1F));
        h.runAtTickTime(59, () -> h.assertTrue(e.getHealth() == e.getMaxHealth(), "sem gritar Santuário não pode abrir"));
        h.runAtTickTime(60, () -> voz(p, Poder.EXPANSAO_DE_DOMINIO, VozC2S.SOLTAR, 1F));
        h.runAtTickTime(130, () -> {
            h.assertTrue(e.getHealth() < e.getMaxHealth(), "o domínio não cortou");
            h.assertTrue(p.getHealth() == p.getMaxHealth(), "não pode cortar quem abriu");
        });
        h.runAtTickTime(420, () -> fim(h, p));
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "haki", timeoutTicks = 300)
    public void hakiDesmaiaOsFracos(GameTestHelper h) {
        ServerPlayer p = jogador(h);
        chao(h);
        Husk e = h.spawn(EntityType.HUSK, new BlockPos(3, 2, 6));
        voz(p, Poder.HAKI_DO_REI, VozC2S.SOLTAR, 1F);
        Vec3[] onde = new Vec3[1];
        h.runAtTickTime(40, () -> onde[0] = e.position());
        h.runAtTickTime(60, () -> {
            h.assertTrue(e.position().distanceTo(onde[0]) < 0.3, "desmaiado não anda");
            fim(h, p);
        });
    }

    private static void verso(ServerPlayer p, Poder poder, int n) {
        voz(p, poder, n == 1 ? VozC2S.INICIAR : n == Poder.VERSOS ? VozC2S.SOLTAR : (byte) (VozC2S.VERSO + n), 1F);
    }

    private static boolean solto(GameTestHelper h) {
        return !h.getLevel().getEntitiesOfClass(br.com.gritodepoder.entidade.GolpeSolto.class, h.getBounds().inflate(60)).isEmpty();
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "feitico_ordem", timeoutTicks = 700)
    public void feiticoSoSaiComOsVersosNaOrdem(GameTestHelper h) {
        ServerPlayer p = jogador(h);
        acordar(h, p);
        chao(h);
        // Só o nome não faz nada.
        verso(p, Poder.TROVAO, 5);
        h.runAtTickTime(30, () -> {
            h.assertTrue(!solto(h), "só falar Trovão não pode soltar");
            // Dois versos perdidos: também não.
            verso(p, Poder.TROVAO, 1);
            verso(p, Poder.TROVAO, 4);
            verso(p, Poder.TROVAO, 5);
        });
        h.runAtTickTime(60, () -> h.assertTrue(!solto(h), "sem os versos do meio não pode soltar"));
        // Parou de falar: se desfaz, e o ki fica inteiro.
        h.runAtTickTime(260, () -> {
            for (int n = 2; n <= 5; n++) verso(p, Poder.TROVAO, n);
        });
        h.runAtTickTime(290, () -> {
            h.assertTrue(!solto(h), "o feitiço devia ter se desfeito");
            h.assertTrue(Lutadores.ki(p) > 99, "feitiço desfeito não pode gastar ki, tem " + Lutadores.ki(p));
            // Um verso que o microfone não pegou é perdoado.
            for (int n : new int[]{1, 2, 4, 5}) verso(p, Poder.TROVAO, n);
        });
        h.runAtTickTime(320, () -> {
            h.assertTrue(solto(h), "com quatro versos em ordem devia sair");
            h.assertTrue(Lutadores.ki(p) < 20, "feitiço gasta todo o ki, sobrou " + Lutadores.ki(p));
            h.getLevel().getEntitiesOfClass(br.com.gritodepoder.entidade.GolpeSolto.class, h.getBounds().inflate(60)).forEach(net.minecraft.world.entity.Entity::discard);
            fim(h, p);
        });
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "nuvem", timeoutTicks = 700)
    public void nuvemPersegueEDepoisProcuraOutro(GameTestHelper h) {
        ServerPlayer p = jogador(h);
        acordar(h, p);
        chao(h);
        Husk e = alvo(h, 3, 5);
        for (int n = 1; n <= 5; n++) verso(p, Poder.TROVAO, n);
        Husk[] longe = new Husk[1];
        // O alvo foge vinte blocos, e a nuvem vai atrás.
        h.runAtTickTime(60, () -> {
            h.assertTrue(solto(h), "a nuvem não apareceu");
            if (e.isAlive()) e.teleportTo(e.getX() + 20, e.getY(), e.getZ());
        });
        h.runAtTickTime(260, () -> {
            h.assertTrue(!e.isAlive(), "a nuvem não alcançou o alvo, vida " + e.getHealth());
            longe[0] = alvo(h, 3, 7);
            longe[0].teleportTo(longe[0].getX(), longe[0].getY(), longe[0].getZ() + 12);
        });
        h.runAtTickTime(480, () -> h.assertTrue(!longe[0].isAlive(), "a nuvem devia procurar o próximo inimigo"));
        h.runAtTickTime(600, () -> {
            h.assertTrue(!solto(h), "a nuvem devia ter ido embora");
            h.assertTrue(p.getHealth() == p.getMaxHealth(), "a nuvem não fere quem chamou, vida " + p.getHealth());
            fim(h, p);
        });
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "abismo", timeoutTicks = 500)
    public void abismoPuxaEAcabaComTudo(GameTestHelper h) {
        ServerPlayer p = jogador(h);
        acordar(h, p);
        chao(h);
        Husk e = h.spawn(EntityType.HUSK, new BlockPos(3, 2, 6));
        e.getAttribute(net.minecraft.world.entity.ai.attributes.Attributes.MAX_HEALTH).setBaseValue(60);
        e.setHealth(60);
        for (int n = 1; n <= 5; n++) verso(p, Poder.ABISMO, n);
        h.runAtTickTime(300, () -> {
            h.assertTrue(!e.isAlive(), "ninguém sobrevive ao abismo com 60 de vida, tem " + e.getHealth());
            h.assertTrue(p.isAlive() && p.getHealth() == p.getMaxHealth(), "quem chamou não se fere");
            h.assertTrue(!solto(h), "o abismo devia ter fechado");
            fim(h, p);
        });
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "defesas", timeoutTicks = 700)
    public void instintoDesviaESusanooProtege(GameTestHelper h) {
        ServerPlayer p = jogador(h);
        chao(h);
        Husk e = alvo(h, 6, 7);
        var fonte = h.getLevel().damageSources().mobAttack(e);
        voz(p, Poder.INSTINTO_SUPERIOR, VozC2S.SOLTAR, 1F);
        int[] levou = {0};
        for (int i = 0; i < 20; i++) h.runAtTickTime(60 + i * 12, () -> {
            p.setHealth(20);
            p.invulnerableTime = 0;
            p.hurt(fonte, 2);
            if (p.getHealth() < 20) levou[0]++;
        });
        h.runAtTickTime(320, () -> {
            h.assertTrue(levou[0] < 13, "devia ter desviado da maioria, levou " + levou[0] + " de 20");
            Lutadores.liberar(p);
            Lutadores.encherKi(p);
            voz(p, Poder.SUSANOO, VozC2S.SOLTAR, 1F);
        });
        h.runAtTickTime(400, () -> {
            p.setHealth(20);
            p.invulnerableTime = 0;
            p.hurt(fonte, 10);
            h.assertTrue(p.getHealth() < 20 && p.getHealth() > 14, "o Susanoo segura mais da metade, ficou com " + p.getHealth());
            fim(h, p);
        });
    }

    /** Atira uma flecha do alvo no jogador e devolve quanto de vida ele tinha antes. */
    private static net.minecraft.world.entity.projectile.Arrow flecha(GameTestHelper h, Husk de, ServerPlayer p) {
        var f = new net.minecraft.world.entity.projectile.Arrow(h.getLevel(), de, new net.minecraft.world.item.ItemStack(net.minecraft.world.item.Items.ARROW), null);
        Vec3 onde = de.getEyePosition(), d = p.getEyePosition().add(0, -0.4, 0).subtract(onde).normalize();
        f.setPos(onde.add(d.scale(0.8)));
        f.setNoGravity(true);
        f.shoot(d.x, d.y, d.z, 1.6F, 0);
        h.getLevel().addFreshEntity(f);
        return f;
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "escudos", timeoutTicks = 700)
    public void escudosSeguramGolpeFlechaEMonstro(GameTestHelper h) {
        ServerPlayer p = jogador(h);
        acordar(h, p);
        chao(h);
        p.setXRot(0);
        Husk e = alvo(h, 3, 5);
        voz(p, Poder.ESCUDO_AEREO, VozC2S.SOLTAR, 1F);
        h.runAtTickTime(30, () -> {
            h.assertTrue(solto(h), "o escudo não apareceu");
            p.invulnerableTime = 0;
            p.hurt(h.getLevel().damageSources().mobAttack(e), 6);
            h.assertTrue(p.getHealth() == 20, "o escudo devia segurar o golpe, vida " + p.getHealth());
            flecha(h, e, p);
        });
        h.runAtTickTime(60, () -> {
            h.assertTrue(p.getHealth() == 20, "o escudo devia segurar a flecha, vida " + p.getHealth());
            // Pelas costas não tem escudo.
            e.teleportTo(p.getX(), p.getY(), p.getZ() - 4);
            p.invulnerableTime = 0;
            p.hurt(h.getLevel().damageSources().mobAttack(e), 6);
            h.assertTrue(p.getHealth() < 20, "pelas costas o golpe devia entrar");
            // O próprio dono atira através dele.
            e.teleportTo(p.getX(), p.getY(), p.getZ() + 5);
            Lutadores.encherKi(p);
            voz(p, Poder.HADOUKEN, VozC2S.SOLTAR, 1F);
        });
        h.runAtTickTime(130, () -> h.assertTrue(e.getHealth() < e.getMaxHealth(), "o golpe do dono devia atravessar o escudo dele"));
        h.runAtTickTime(260, () -> {
            h.assertTrue(!solto(h), "o escudo devia ter sumido em 10 segundos");
            p.setHealth(20);
            e.discard();
            Lutadores.encherKi(p);
            voz(p, Poder.ESCUDO_EM_AREA, VozC2S.SOLTAR, 1F);
        });
        Husk[] m = new Husk[1];
        h.runAtTickTime(290, () -> {
            // Um zumbi solto de verdade, querendo entrar.
            m[0] = h.spawn(EntityType.HUSK, new BlockPos(3, 2, 7));
            m[0].setTarget(p);
            flecha(h, m[0], p);
            p.invulnerableTime = 0;
            p.hurt(h.getLevel().damageSources().mobAttack(m[0]), 6);
        });
        for (int i = 0; i < 20; i++) h.runAtTickTime(330 + i * 8, () -> h.assertTrue(m[0].distanceTo(p) > 3.5, "o monstro entrou na redoma, está a " + m[0].distanceTo(p)));
        h.runAtTickTime(485, () -> h.assertTrue(p.getHealth() == 20, "dentro da redoma nada devia ferir, vida " + p.getHealth()));
        h.runAtTickTime(540, () -> {
            h.assertTrue(!solto(h), "a redoma devia ter sumido em 12 segundos");
            fim(h, p);
        });
    }

    private static br.com.gritodepoder.entidade.Invocado invocado(GameTestHelper h) {
        var l = h.getLevel().getEntitiesOfClass(br.com.gritodepoder.entidade.Invocado.class, h.getBounds().inflate(60));
        h.assertTrue(l.size() <= 1, "só pode ter uma invocação por vez, tem " + l.size());
        return l.isEmpty() ? null : l.get(0);
    }

    private static void invocar(GameTestHelper h, Poder poder) {
        ServerPlayer p = jogador(h);
        acordar(h, p);
        // Chão grande: eles são enormes e pulam.
        for (int x = -14; x <= 20; x++) for (int z = -14; z <= 24; z++) {
            h.setBlock(x, 1, z, Blocks.OBSIDIAN);
            // A sala de prova tem paredes invisíveis.
            for (int y = 2; y <= 22; y++) h.setBlock(x, y, z, Blocks.AIR);
        }
        // Um muro da altura do gigante no caminho.
        if (poder != Poder.MAHORAGA) for (int x = -14; x <= 20; x++) for (int y = 2; y <= 10; y++) h.setBlock(x, y, 14, Blocks.OBSIDIAN);
        voz(p, poder, VozC2S.SOLTAR, 1F);
        Husk[] e = new Husk[2];
        h.runAtTickTime(60, () -> {
            var m = invocado(h);
            h.assertTrue(m != null, poder + " não apareceu");
            h.assertTrue(m.distanceTo(p) < 12, "apareceu longe demais");
            h.assertTrue(poder == Poder.MAHORAGA || m.getBbHeight() > 9, poder + " devia ser gigante, tem " + m.getBbHeight());
            // O dono não consegue ferir a criatura.
            m.hurt(h.getLevel().damageSources().playerAttack(p), 30);
            h.assertTrue(m.getHealth() == m.getMaxHealth(), "o dono feriu a própria invocação");
            for (int i = 0; i < 2; i++) {
                e[i] = h.spawn(EntityType.HUSK, new BlockPos(i * 6, 2, 21));
                e[i].getAttribute(net.minecraft.world.entity.ai.attributes.Attributes.MAX_HEALTH).setBaseValue(50);
                e[i].setHealth(50);
                e[i].setTarget(p);
            }
        });
        h.runAtTickTime(560, () -> {
            h.assertTrue(!e[0].isAlive() && !e[1].isAlive(), poder + " devia ter acabado com os dois, sobrou " + e[0].getHealth() + " e " + e[1].getHealth());
            h.assertTrue(p.isAlive(), "o dono morreu");
        });
        h.runAtTickTime(20 * 60 + 80, () -> {
            h.assertTrue(invocado(h) == null, poder + " devia ter ido embora depois de um minuto");
            fim(h, p);
        });
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "invoca_mahoraga", timeoutTicks = 1400)
    public void mahoragaLutaPeloDono(GameTestHelper h) {
        invocar(h, Poder.MAHORAGA);
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "invoca_sapo", timeoutTicks = 1400)
    public void mestreSapoLutaPeloDono(GameTestHelper h) {
        invocar(h, Poder.MESTRE_SAPO);
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "invoca_kurama", timeoutTicks = 1400)
    public void kuramaLutaPeloDono(GameTestHelper h) {
        invocar(h, Poder.KURAMA);
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "invoca_boreal", timeoutTicks = 1400)
    public void raposaBorealLutaPeloDono(GameTestHelper h) {
        invocar(h, Poder.RAPOSA_BOREAL);
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "adapta", timeoutTicks = 400)
    public void mahoragaSeAdaptaETrocaDeInvocacao(GameTestHelper h) {
        ServerPlayer p = jogador(h);
        acordar(h, p);
        chao(h);
        voz(p, Poder.MAHORAGA, VozC2S.SOLTAR, 1F);
        h.runAtTickTime(80, () -> {
            Husk e = alvo(h, 6, 7);
            var m = (br.com.gritodepoder.entidade.Mahoraga) invocado(h);
            float[] perdeu = new float[4];
            for (int i = 0; i < 4; i++) {
                m.setHealth(200);
                m.invulnerableTime = 0;
                m.hurt(h.getLevel().damageSources().mobAttack(e), 30);
                perdeu[i] = 200 - m.getHealth();
            }
            h.assertTrue(perdeu[0] > perdeu[1] && perdeu[1] > 0, "o segundo golpe igual devia doer menos: " + java.util.Arrays.toString(perdeu));
            h.assertTrue(m.voltas() == 1, "a roda devia ter girado uma vez, girou " + m.voltas());
            h.assertTrue(perdeu[3] == 0, "depois de se adaptar não devia doer: " + java.util.Arrays.toString(perdeu));
            m.invulnerableTime = 0;
            m.setHealth(200);
            m.hurt(h.getLevel().damageSources().explosion(null, e), 30);
            h.assertTrue(m.getHealth() < 200, "golpe de outro tipo ainda devia ferir");
            e.discard();
            Lutadores.encherKi(p);
            voz(p, Poder.KURAMA, VozC2S.SOLTAR, 1F);
        });
        h.runAtTickTime(200, () -> {
            var m = invocado(h);
            h.assertTrue(m instanceof br.com.gritodepoder.entidade.Kurama, "chamar a Kurama devia trocar a invocação, veio " + m);
            h.assertTrue(m.interact(p, net.minecraft.world.InteractionHand.MAIN_HAND).consumesAction() && p.getVehicle() == m, "o dono devia conseguir montar");
            m.discard();
            fim(h, p);
        });
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "portao", timeoutTicks = 1100)
    public void oitavoPortaoDaForcaECobraCaro(GameTestHelper h) {
        ServerPlayer p = jogador(h);
        chao(h);
        voz(p, Poder.OITAVO_PORTAO, VozC2S.SOLTAR, 1F);
        h.runAtTickTime(100, () -> {
            var forca = p.getEffect(net.minecraft.world.effect.MobEffects.DAMAGE_BOOST);
            h.assertTrue(forca != null && forca.getAmplifier() == 5, "devia estar com muita força: " + forca);
            h.assertTrue(p.getHealth() == 20, "abrir o portão não fere, vida " + p.getHealth());
        });
        h.runAtTickTime(980, () -> {
            h.assertTrue(p.isAlive() && p.getHealth() <= 4, "no fim devia sobrar quase nada, vida " + p.getHealth());
            h.assertTrue(p.hasEffect(net.minecraft.world.effect.MobEffects.WEAKNESS), "no fim devia estar fraco");
            fim(h, p);
        });
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "apoio", timeoutTicks = 300)
    public void shamblesTrocaClaraoCegaPlusUltraCura(GameTestHelper h) {
        ServerPlayer p = jogador(h);
        chao(h);
        Husk e = alvo(h, 3, 6);
        Vec3 eu = p.position(), ele = e.position();
        voz(p, Poder.SHAMBLES, VozC2S.SOLTAR, 1F);
        h.runAtTickTime(15, () -> {
            h.assertTrue(p.position().distanceTo(ele) < 0.7 && e.position().distanceTo(eu) < 0.7, "deviam ter trocado de lugar");
            p.teleportTo(h.getLevel(), eu.x, eu.y, eu.z, 0, 0);
            e.teleportTo(ele.x, ele.y, ele.z);
            Lutadores.liberar(p);
        });
        h.runAtTickTime(40, () -> voz(p, Poder.CLARAO_SOLAR, VozC2S.SOLTAR, 1F));
        h.runAtTickTime(70, () -> {
            h.assertTrue(e.hasEffect(net.minecraft.world.effect.MobEffects.BLINDNESS), "o clarão devia cegar");
            p.setHealth(4);
            Lutadores.liberar(p);
        });
        h.runAtTickTime(80, () -> voz(p, Poder.PLUS_ULTRA, VozC2S.SOLTAR, 1F));
        h.runAtTickTime(110, () -> {
            h.assertTrue(p.getHealth() >= 16, "devia ter curado, vida " + p.getHealth());
            fim(h, p);
        });
    }

    /** Cada golpe novo de ataque precisa ferir quem está na frente. */
    @GameTest(template = EMPTY_STRUCTURE, batch = "ataques", timeoutTicks = 3000)
    public void todosOsAtaquesFerem(GameTestHelper h) {
        ferem(h, Poder.TERREMOTO, Poder.METEORO, Poder.BOLA_DE_FOGO, Poder.AMATERASU, Poder.DRAGAO_DE_AGUA, Poder.TORNADO, Poder.KIRIN, Poder.FINAL_FLASH,
                Poder.MAKANKOSAPPO, Poder.GETSUGA_TENSHOU, Poder.GOMU_GOMU, Poder.VAZIO_ROXO);
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "ataques2", timeoutTicks = 4200)
    public void osAtaquesDaVersao02Ferem(GameTestHelper h) {
        ferem(h, Poder.HADOUKEN, Poder.KIENZAN, Poder.BIG_BANG_ATTACK, Poder.MASENKO, Poder.TSUKUYOMI, Poder.CLONES_DAS_SOMBRAS, Poder.SOCO_SERIO, Poder.GRAN_REY_CERO,
                Poder.SENBONZAKURA, Poder.SANTORYU, Poder.DIABLE_JAMBE, Poder.PUNHO_DE_FOGO,
                Poder.DETROIT_SMASH, Poder.KOKUSEN, Poder.TECNICA_AZUL, Poder.PO_DE_DIAMANTE);
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "ataques3", timeoutTicks = 4400)
    public void osAtaquesDaVersao03Ferem(GameTestHelper h) {
        ferem(h, Poder.SHORYUKEN, Poder.LEIGAN, Poder.CHAMAS_NEGRAS, Poder.FORCA_PEGASO, Poder.COLERA_DO_DRAGAO, Poder.EXCALIBUR, Poder.EXECUCAO_AURORA, Poder.OUTRA_DIMENSAO, Poder.EXPLOSAO_GALACTICA,
                Poder.CORRENTE_DE_ANDROMEDA, Poder.AVE_FENIX, Poder.AGULHA_ESCARLATE, Poder.RELAMPAGO_DE_PLASMA, Poder.PUNHOS_ESPECTRAIS, Poder.ZOLTRAAK, Poder.SESSENTA_E_QUATRO_PALMAS, Poder.LOTUS_PRIMARIA,
                Poder.CAIXAO_DE_AREIA, Poder.KIKOHO);
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "signos", timeoutTicks = 2700)
    public void osGolpesDeSignoFerem(GameTestHelper h) {
        ferem(h, Poder.CHIFRADA_SOLAR, Poder.ESTOURO_DA_MANADA, Poder.ESPELHO_PARTIDO, Poder.MARE_DE_PRATA, Poder.RUGIDO_DO_MEIO_DIA, Poder.JARDIM_DE_LUZ, Poder.PESO_DO_MUNDO, Poder.FERRAO_DO_CREPUSCULO,
                Poder.FLECHA_DO_INFINITO, Poder.SALTO_DA_MONTANHA, Poder.RIO_DE_ESTRELAS, Poder.CARDUME_CELESTE);
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "ultima", timeoutTicks = 500)
    public void ultimaEstrelaLevaOsDoisEDeixaOsItensNoLugar(GameTestHelper h) {
        ServerPlayer p = jogador(h);
        acordar(h, p);
        chao(h);
        for (int x = -4; x <= 12; x++) for (int z = -4; z <= 12; z++) for (int y = 5; y <= 90; y++) if (y < 14) h.setBlock(x, y, z, Blocks.AIR);
        Vec3 pos = p.position();
        p.getInventory().add(new net.minecraft.world.item.ItemStack(net.minecraft.world.item.Items.DIAMOND, 3));
        Husk e = h.spawn(EntityType.HUSK, new BlockPos(3, 2, 5));
        voz(p, Poder.ULTIMA_ESTRELA, VozC2S.SOLTAR, 1F);
        h.runAtTickTime(20, () -> h.assertTrue(p.isAlive() && e.isAlive(), "ainda está abrindo o céu"));
        h.runAtTickTime(240, () -> {
            h.assertTrue(!e.isAlive(), "o alvo devia ter caído, vida " + e.getHealth());
            h.assertTrue(p.isDeadOrDying(), "é um sacrifício: quem chama também cai, vida " + p.getHealth());
            var itens = h.getLevel().getEntitiesOfClass(net.minecraft.world.entity.item.ItemEntity.class, new net.minecraft.world.phys.AABB(pos, pos).inflate(8), i -> i.getItem().is(net.minecraft.world.item.Items.DIAMOND));
            h.assertTrue(!itens.isEmpty(), "os diamantes deviam cair onde a pessoa estava");
            fim(h, p);
        });
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "cristal", timeoutTicks = 500)
    public void muralhaDeCristalDevolveAFlecha(GameTestHelper h) {
        ServerPlayer p = jogador(h);
        acordar(h, p);
        chao(h);
        Husk e = alvo(h, 3, 7);
        voz(p, Poder.MURALHA_DE_CRISTAL, VozC2S.SOLTAR, 1F);
        h.runAtTickTime(20, () -> {
            h.assertTrue(solto(h), "a muralha não apareceu");
            flecha(h, e, p);
        });
        h.runAtTickTime(70, () -> {
            h.assertTrue(p.getHealth() == 20, "a flecha passou, vida " + p.getHealth());
            h.assertTrue(e.getHealth() < e.getMaxHealth(), "a flecha devia ter voltado em quem atirou");
        });
        h.runAtTickTime(320, () -> {
            h.assertTrue(!solto(h), "a muralha devia ter sumido");
            fim(h, p);
        });
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "sombras", timeoutTicks = 1500)
    public void sombrasLutamPeloDonoESomem(GameTestHelper h) {
        ServerPlayer p = jogador(h);
        acordar(h, p);
        for (int x = -10; x <= 16; x++) for (int z = -10; z <= 18; z++) {
            h.setBlock(x, 1, z, Blocks.OBSIDIAN);
            for (int y = 2; y <= 10; y++) h.setBlock(x, y, z, Blocks.AIR);
        }
        voz(p, Poder.ERGA_SE, VozC2S.SOLTAR, 1F);
        Husk[] e = new Husk[2];
        h.runAtTickTime(70, () -> {
            h.assertTrue(h.getLevel().getEntitiesOfClass(br.com.gritodepoder.entidade.SoldadoSombra.class, h.getBounds().inflate(40)).size() == 6, "deviam ser seis");
            for (int i = 0; i < 2; i++) e[i] = h.spawn(EntityType.HUSK, new BlockPos(2 + i * 3, 2, 12));
        });
        h.runAtTickTime(400, () -> h.assertTrue(!e[0].isAlive() && !e[1].isAlive(), "as sombras deviam ter vencido, sobrou " + e[0].getHealth() + " e " + e[1].getHealth()));
        h.runAtTickTime(1300, () -> {
            h.assertTrue(h.getLevel().getEntitiesOfClass(br.com.gritodepoder.entidade.SoldadoSombra.class, h.getBounds().inflate(40)).isEmpty(), "deviam ter ido embora");
            fim(h, p);
        });
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "armaduras", timeoutTicks = 2200)
    public void armaduraVesteTrocaEAcaba(GameTestHelper h) {
        ServerPlayer p = jogador(h);
        chao(h);
        voz(p, Poder.ARMADURA_ARIES, VozC2S.SOLTAR, 1F);
        h.runAtTickTime(100, () -> {
            var f = p.getEffect(net.minecraft.world.effect.MobEffects.DAMAGE_BOOST);
            h.assertTrue(f != null && f.getAmplifier() == 3, "Áries devia dar força 4: " + f);
            Lutadores.encherKi(p);
            voz(p, Poder.ARMADURA_TOURO, VozC2S.SOLTAR, 1F);
        });
        h.runAtTickTime(240, () -> {
            var r = p.getEffect(net.minecraft.world.effect.MobEffects.DAMAGE_RESISTANCE);
            h.assertTrue(r != null && r.getAmplifier() == 2, "Touro devia proteger: " + r);
        });
        // O jogador falso não gasta poção: tira tudo e vê se a armadura põe de novo.
        h.runAtTickTime(1990, () -> p.removeAllEffects());
        h.runAtTickTime(2060, () -> {
            h.assertTrue(!p.hasEffect(net.minecraft.world.effect.MobEffects.DAMAGE_RESISTANCE), "a armadura devia ter acabado em 90 segundos");
            fim(h, p);
        });
    }

    /** O jogador falso não carrega o mundo em volta; sem isto o meteoro fica parado no céu. */
    private static void acordar(GameTestHelper h, ServerPlayer p) {
        for (int x = -4; x <= 4; x++) for (int z = -4; z <= 4; z++) h.getLevel().setChunkForced(p.chunkPosition().x + x, p.chunkPosition().z + z, true);
    }

    private static void ferem(GameTestHelper h, Poder... quais) {
        ServerPlayer p = jogador(h);
        Vec3 pos = p.position();
        acordar(h, p);
        for (int i = 0; i < quais.length; i++) {
            Poder poder = quais[i];
            int t = 1 + i * 200;
            Husk[] e = new Husk[1];
            h.runAtTickTime(t, () -> {
                chao(h);
                Lutadores.encherKi(p);
                p.teleportTo(h.getLevel(), pos.x, pos.y, pos.z, 0, 0);
                e[0] = h.spawnWithNoFreeWill(EntityType.HUSK, new BlockPos(3, 2, 5));
                e[0].setOnGround(true);
                voz(p, poder, VozC2S.SOLTAR, 1F);
            });
            h.runAtTickTime(t + 160, () -> {
                h.assertTrue(e[0].getHealth() < e[0].getMaxHealth(), poder + " não feriu, alvo em " + e[0].position().subtract(p.position()) + " vida " + e[0].getHealth());
                e[0].discard();
            });
        }
        h.runAtTickTime(1 + quais.length * 200, () -> fim(h, p));
    }

    /** Com a regra desligada, nada do que os golpes fazem pode mudar o cenário para sempre. */
    @GameTest(template = EMPTY_STRUCTURE, batch = "respeita", timeoutTicks = 13500)
    public void regraDesligadaDeixaTudoComoEstava(GameTestHelper h) {
        ServerPlayer p = jogador(h);
        var regra = h.getLevel().getGameRules().getRule(GritoDePoder.QUEBRAM_BLOCOS);
        regra.set(false, h.getLevel().getServer());
        parede(h, Blocks.STONE_BRICKS);
        chao(h);
        Vec3 pos = p.position();
        int i = 0;
        for (Poder poder : Poder.values()) {
            // A Última Estrela mata quem chama; tem prova só dela.
            if (poder.ordinal() < Poder.MURALHA_DE_TERRA.ordinal() || poder == Poder.ULTIMA_ESTRELA) continue;
            h.runAtTickTime(1 + 110 * i++, () -> {
                Lutadores.encherKi(p);
                p.teleportTo(h.getLevel(), pos.x, pos.y, pos.z, 0, 15);
                if (poder == Poder.EXPANSAO_DE_DOMINIO || poder.feitico()) voz(p, poder, VozC2S.INICIAR, 1F);
                if (poder.feitico()) for (int v = 2; v < Poder.VERSOS; v++) voz(p, poder, (byte) (VozC2S.VERSO + v), 1F);
                voz(p, poder, VozC2S.SOLTAR, 1F);
            });
        }
        h.runAtTickTime(110 * i + 700, () -> {
            regra.set(true, h.getLevel().getServer());
            chaoInteiro(h);
            h.assertTrue(blocos(h, Blocks.STONE_BRICKS) == 30, "a parede mudou: " + blocos(h, Blocks.STONE_BRICKS));
            h.assertTrue(cheios(h) == 30, "sobrou coisa no cenário: " + cheios(h));
            fim(h, p);
        });
    }
}
