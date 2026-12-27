package br.com.gritodepoder.poder;

import br.com.gritodepoder.Sons;
import br.com.gritodepoder.entidade.GolpeSolto;
import br.com.gritodepoder.rede.EfeitoS2C;
import net.minecraft.core.BlockPos;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.util.Mth;
import net.minecraft.util.RandomSource;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.LightningBolt;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;

/** Fogo, água, gelo, vento e raio. */
final class Elementos {
    private Elementos() {
    }

    static void bolaDeFogo(ServerPlayer p, Lutador l) {
        Vec3 dir = p.getLookAngle();
        p.level().addFreshEntity(new GolpeSolto(p.level(), p, GolpeSolto.Tipo.FOGO, p.getEyePosition().add(dir.scale(2)).add(0, -0.2, 0),
                dir.scale(1.15), 1.2F + 1.1F * l.volume, l.forca()));
        Lutadores.tocar(p, Sons.FOGO, 2.5F, 1F);
    }

    // ---------------------------------------------------------------- Amaterasu

    /** Chamas negras no que o jogador está olhando. Não apagam com água nem com resistência a fogo. */
    static void amaterasu(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        LivingEntity alvo = Mira.alguem(p, 48);
        float dano = 2.6F * l.forca();
        int vida = 160;
        int[] t = {0};
        if (alvo != null) {
            Lutadores.tocarEm(mundo, alvo.position(), Sons.FOGO, 2F, 0.65F);
            Lutadores.efeito(mundo, EfeitoS2C.CHAMAS_NEGRAS, alvo.position(), Vec3.ZERO, Math.max(alvo.getBbWidth(), 0.6F), 0, vida, alvo.getId());
            Mundo.cena(() -> {
                if (!alvo.isAlive() || p.isRemoved()) return false;
                if (t[0]++ % 10 == 5) Lutadores.ferir(p, alvo, dano);
                return t[0] < vida;
            });
            return;
        }
        Vec3 onde = Mira.ponto(p, 48);
        double raio = 2.2 + 1.5 * l.volume;
        Lutadores.tocarEm(mundo, onde, Sons.FOGO, 2F, 0.65F);
        Lutadores.efeito(mundo, EfeitoS2C.CHAMAS_NEGRAS, onde, Vec3.ZERO, (float) raio, 0, vida, -1);
        Mundo.cena(() -> {
            if (p.isRemoved()) return false;
            if (t[0]++ % 10 == 5) for (LivingEntity e : perto(mundo, onde, raio, 2.5)) if (e != p) Lutadores.ferir(p, e, dano);
            return t[0] < vida;
        });
    }

    static Iterable<LivingEntity> perto(ServerLevel mundo, Vec3 c, double raio, double altura) {
        return mundo.getEntitiesOfClass(LivingEntity.class, AABB.ofSize(c, raio * 2, altura * 2, raio * 2),
                e -> e.isAlive() && !e.isSpectator() && Mth.square(e.getX() - c.x) + Mth.square(e.getZ() - c.z) <= Mth.square(raio + e.getBbWidth() * 0.5));
    }

    // ---------------------------------------------------------------- Dragão de Água

    static void dragaoDeAgua(ServerPlayer p, Lutador l) {
        Vec3 frente = Mira.frentePlana(p), lado = new Vec3(-frente.z, 0, frente.x);
        GolpeSolto d = new GolpeSolto(p.level(), p, GolpeSolto.Tipo.DRAGAO, p.position().add(lado.scale(2.2)).add(0, 0.2, 0),
                new Vec3(0, 1.0, 0).add(frente.scale(0.25)), 1.0F + 0.5F * l.volume, l.forca());
        d.perseguir(Mira.alguem(p, 56), Mira.ponto(p, 56));
        p.level().addFreshEntity(d);
        Lutadores.tocar(p, Sons.AGUA, 3F, 0.85F);
    }

    // ---------------------------------------------------------------- Era do Gelo

    static void eraDoGelo(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        RandomSource r = mundo.random;
        Vec3 c = p.position();
        double longe = 8 + 6 * l.volume;
        float dano = 7F * l.forca();
        Lutadores.tocar(p, Sons.GELO, 3F, 1F);
        Lutadores.efeito(mundo, EfeitoS2C.ONDA_GELO, c, (float) longe, Poder.ERA_DO_GELO.cor);
        double[] raio = {0.8};
        Mundo.cena(() -> {
            double de = raio[0], ate = raio[0] += 1.0;
            int m = Mth.ceil(ate);
            for (int x = -m; x <= m; x++) for (int z = -m; z <= m; z++) {
                double d = Math.sqrt(x * x + z * z);
                if (d < de || d >= ate) continue;
                BlockPos chao = Mundo.chao(mundo, c.x + x, c.y, c.z + z, 3, 5);
                BlockPos agua = BlockPos.containing(c.x + x, c.y - 0.6, c.z + z);
                if (mundo.getBlockState(agua).is(Blocks.WATER)) chao = agua;
                if (chao == null) continue;
                int vida = 180 + r.nextInt(50) - (int) (d * 3);
                int n = r.nextInt(10);
                BlockState gelo = (n < 5 ? Blocks.SNOW_BLOCK : n < 9 ? Blocks.PACKED_ICE : Blocks.BLUE_ICE).defaultBlockState();
                if (chao != agua && !mundo.getBlockState(chao.above()).isAir()) Mundo.por(p, chao.above(), Blocks.AIR.defaultBlockState(), vida);
                Mundo.cobrir(p, chao, gelo, vida);
                // Pontas de gelo, mais altas longe do centro.
                if (d > 3 && r.nextInt(13) == 0 && mundo.getEntitiesOfClass(LivingEntity.class, new AABB(chao.above()).inflate(1.2)).isEmpty()) {
                    int h = 1 + r.nextInt(1 + (int) (3.2 * d / longe));
                    for (int k = 1; k <= h; k++) Mundo.por(p, chao.above(k), (k == h || r.nextBoolean() ? Blocks.BLUE_ICE : Blocks.PACKED_ICE).defaultBlockState(), vida - k * 3);
                }
            }
            for (LivingEntity e : perto(mundo, c, ate, 5)) {
                if (e == p || !l.jaAcertados.add(e.getId())) continue;
                Lutadores.ferir(p, e, dano);
                if (!e.isAlive()) continue;
                Parados.congelar(e, 90);
                Lutadores.lento(e, 2, 160);
                e.clearFire();
                Lutadores.efeito(mundo, EfeitoS2C.GELO, e.position(), new Vec3(e.getBbWidth(), e.getBbHeight(), 0), 1F, Poder.ERA_DO_GELO.cor, 90, e.getId());
            }
            return ate < longe;
        });
    }

    // ---------------------------------------------------------------- Tornado

    static void tornado(ServerPlayer p, Lutador l) {
        Vec3 dir = Mira.frentePlana(p);
        p.level().addFreshEntity(new GolpeSolto(p.level(), p, GolpeSolto.Tipo.TORNADO, p.position().add(dir.scale(4)), dir.scale(0.3),
                3.2F + 2F * l.volume, l.forca()));
    }

    // ---------------------------------------------------------------- Kirin

    static void kirin(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        LivingEntity preso = Mira.alguem(p, 64);
        Vec3 onde = Mira.ponto(p, 64);
        float forca = l.forca(), grito = l.volume;
        Lutadores.efeito(mundo, EfeitoS2C.KIRIN, onde, Vec3.ZERO, 5F, Poder.KIRIN.cor, 0, -1);
        int[] t = {0};
        Mundo.cena(() -> {
            if (++t[0] < 12) return true;
            Lutadores.tocarEm(mundo, onde, Sons.TROVAO, 6F, 0.9F);
            for (int i = 0; i < 3; i++) {
                LightningBolt raio = EntityType.LIGHTNING_BOLT.create(mundo);
                if (raio == null) break;
                raio.moveTo(onde.add(i == 0 ? 0 : mundo.random.nextGaussian() * 2, 0, i == 0 ? 0 : mundo.random.nextGaussian() * 2));
                raio.setVisualOnly(true);
                mundo.addFreshEntity(raio);
            }
            for (LivingEntity e : perto(mundo, onde, 7, 5)) {
                if (e == p) continue;
                double d = e.position().distanceTo(onde);
                Lutadores.ferir(p, e, (float) ((e == preso ? 30 : 26 * Math.max(0.3, 1 - d / 8)) * forca * (0.85 + 0.3 * grito)));
            }
            Lutadores.cratera(p, onde, 3.2 + 1.2 * grito);
            Lutadores.explodir(p, onde, 4F, 1F);
            Lutadores.efeito(mundo, EfeitoS2C.EXPLOSAO, onde, 8F, Poder.KIRIN.cor);
            return false;
        });
    }
}
