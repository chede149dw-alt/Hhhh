package br.com.gritodepoder.prova;

import br.com.gritodepoder.GritoDePoder;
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
        // 100 de ki paga dois Shinra Tensei (35 cada); o terceiro não sai.
        h.runAtTickTime(20, () -> voz(p, Poder.SHINRA_TENSEI, VozC2S.SOLTAR, 1F));
        h.runAtTickTime(40, () -> {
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
        Husk e = alvo(h, 3, 5);
        voz(p, Poder.ESTACAS_DE_PEDRA, VozC2S.SOLTAR, 1F);
        h.runAtTickTime(25, () -> {
            h.assertTrue(e.getHealth() < e.getMaxHealth(), "as estacas não feriram");
            h.assertTrue(cheios(h) > 4, "as estacas não apareceram");
        });
        h.runAtTickTime(240, () -> {
            h.assertTrue(cheios(h) == 0, "as estacas deviam ter sumido");
            chaoInteiro(h);
            h.assertTrue(h.getLevel().getEntitiesOfClass(net.minecraft.world.entity.item.ItemEntity.class, h.getBounds().inflate(20)).isEmpty(), "estaca não pode virar item");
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

    /** Cada golpe novo de ataque precisa ferir quem está na frente. */
    @GameTest(template = EMPTY_STRUCTURE, batch = "ataques", timeoutTicks = 3000)
    public void todosOsAtaquesFerem(GameTestHelper h) {
        ServerPlayer p = jogador(h);
        Poder[] quais = {Poder.TERREMOTO, Poder.METEORO, Poder.BOLA_DE_FOGO, Poder.AMATERASU, Poder.DRAGAO_DE_AGUA, Poder.TORNADO, Poder.KIRIN, Poder.FINAL_FLASH,
                Poder.MAKANKOSAPPO, Poder.GETSUGA_TENSHOU, Poder.GOMU_GOMU, Poder.VAZIO_ROXO};
        Vec3 pos = p.position();
        // O jogador falso não carrega o mundo em volta; sem isto o meteoro fica parado no céu.
        for (int x = -4; x <= 4; x++) for (int z = -4; z <= 4; z++) h.getLevel().setChunkForced(p.chunkPosition().x + x, p.chunkPosition().z + z, true);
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
    @GameTest(template = EMPTY_STRUCTURE, batch = "respeita", timeoutTicks = 4000)
    public void regraDesligadaDeixaTudoComoEstava(GameTestHelper h) {
        ServerPlayer p = jogador(h);
        var regra = h.getLevel().getGameRules().getRule(GritoDePoder.QUEBRAM_BLOCOS);
        regra.set(false, h.getLevel().getServer());
        parede(h, Blocks.STONE_BRICKS);
        chao(h);
        Vec3 pos = p.position();
        int i = 0;
        for (Poder poder : Poder.values()) {
            if (poder.ordinal() < Poder.MURALHA_DE_TERRA.ordinal()) continue;
            h.runAtTickTime(1 + 110 * i++, () -> {
                Lutadores.encherKi(p);
                p.teleportTo(h.getLevel(), pos.x, pos.y, pos.z, 0, 15);
                if (poder == Poder.EXPANSAO_DE_DOMINIO) voz(p, poder, VozC2S.INICIAR, 1F);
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
