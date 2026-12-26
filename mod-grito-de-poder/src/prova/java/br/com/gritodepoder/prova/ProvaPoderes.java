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
}
