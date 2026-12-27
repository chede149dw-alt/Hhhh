package br.com.gritodepoder.poder;

import br.com.gritodepoder.Sons;
import br.com.gritodepoder.rede.EfeitoS2C;
import net.minecraft.core.BlockPos;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.util.RandomSource;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.Vec3;

/** Expansão de Domínio: Santuário. Dentro dele, tudo é cortado sem parar. */
final class Dominio {
    private static final int VIDA = 20 * 9, ABRINDO = 16;

    private Dominio() {
    }

    static void abrir(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        Lutadores.pagar(p, l, Poder.EXPANSAO_DE_DOMINIO, Poder.EXPANSAO_DE_DOMINIO.custo);
        double raio = 16 + 8 * l.volume;
        float dano = 3.2F * l.forca();
        Vec3 c = p.position(), frente = Mira.frentePlana(p);
        Lutadores.tocar(p, Sons.DOMINIO, 5F, 1F);
        // O santuário aparece atrás de quem abriu, virado para a frente.
        Lutadores.efeito(mundo, EfeitoS2C.DOMINIO, c, frente, (float) raio, Poder.EXPANSAO_DE_DOMINIO.cor, VIDA, p.getId());
        int[] t = {0};
        Mundo.cena(() -> {
            int k = ++t[0];
            if (k >= VIDA || p.isRemoved() || !p.isAlive()) return false;
            if (k < ABRINDO) return true;
            RandomSource r = mundo.random;
            if (k % 8 == 0) Lutadores.tocarEm(mundo, c.add(r.nextGaussian() * raio * 0.4, 1, r.nextGaussian() * raio * 0.4), Sons.CORTE, 1.6F, 1.1F + 0.5F * r.nextFloat());
            if (k % 6 == 0) for (LivingEntity e : Elementos.perto(mundo, c, raio, raio)) {
                if (e == p) continue;
                Vec3 v = e.getDeltaMovement();
                Lutadores.ferir(p, e, dano);
                // Os cortes não empurram: quem está dentro não sai voando para fora.
                e.setDeltaMovement(v.scale(0.4));
                Lutadores.lento(e, 1, 12);
                Lutadores.efeito(mundo, EfeitoS2C.CORTE, e.getBoundingBox().getCenter(), Math.max(1.2F, e.getBbHeight()), 0xFFFFFF);
            }
            if (Mundo.podeQuebrar(p)) for (int i = 0; i < 2; i++) corteNoChao(p, mundo, c, raio, r);
            return true;
        });
    }

    /** Um risco fino no cenário. Longe do santuário e dos pés de quem abriu. */
    private static void corteNoChao(ServerPlayer p, ServerLevel mundo, Vec3 c, double raio, RandomSource r) {
        double g = r.nextDouble() * Math.PI * 2, d = raio * (0.35 + 0.6 * r.nextDouble()), giro = r.nextDouble() * Math.PI, comp = 2 + r.nextDouble() * 3;
        double x = c.x + Math.cos(g) * d, z = c.z + Math.sin(g) * d;
        for (double s = -comp / 2; s <= comp / 2; s += 0.5) {
            BlockPos b = Mundo.chao(mundo, x + Math.cos(giro) * s, c.y, z + Math.sin(giro) * s, 10, 5);
            if (b == null || b.getY() < c.y - 3) continue;
            BlockState estado = mundo.getBlockState(b);
            if (!Mundo.quebravel(p, mundo, b, estado)) continue;
            Mundo.poeira(mundo, Vec3.atCenterOf(b), estado, 4, 0.3);
            mundo.setBlock(b, Blocks.AIR.defaultBlockState(), Block.UPDATE_ALL);
        }
        Lutadores.efeito(mundo, EfeitoS2C.CORTE, new Vec3(x, c.y + 0.6, z), (float) comp, 0xFFFFFF);
    }
}
