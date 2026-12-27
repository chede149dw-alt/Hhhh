package br.com.gritodepoder.poder;

import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.level.ClipContext;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.HitResult;
import net.minecraft.world.phys.Vec3;

/** Para onde e para quem o jogador está olhando. */
final class Mira {
    private Mira() {
    }

    static BlockHitResult bloco(ServerPlayer p, double alcance) {
        Vec3 olho = p.getEyePosition();
        return p.level().clip(new ClipContext(olho, olho.add(p.getLookAngle().scale(alcance)), ClipContext.Block.COLLIDER, ClipContext.Fluid.NONE, p));
    }

    /** Quem está mais perto do centro da mira, com folga para não exigir pontaria perfeita. Paredes escondem. */
    static LivingEntity alguem(ServerPlayer p, double alcance) {
        Vec3 olho = p.getEyePosition(), dir = p.getLookAngle();
        LivingEntity melhor = null;
        double nota = Double.MAX_VALUE;
        for (LivingEntity e : p.serverLevel().getEntitiesOfClass(LivingEntity.class, new AABB(olho, olho.add(dir.scale(alcance))).inflate(4))) {
            if (e == p || !e.isAlive() || e.isSpectator()) continue;
            Vec3 d = e.getBoundingBox().getCenter().subtract(olho);
            double frente = d.dot(dir), dist = d.length();
            if (frente <= 0 || dist > alcance) continue;
            double fora = Math.max(0, Math.sqrt(Math.max(0, dist * dist - frente * frente)) - Math.max(e.getBbWidth(), e.getBbHeight()) * 0.5);
            if (fora > 0.4 + frente * 0.12 || !p.hasLineOfSight(e)) continue;
            double n = fora * 6 + dist * 0.15;
            if (n < nota) {
                nota = n;
                melhor = e;
            }
        }
        return melhor;
    }

    /** O ponto para onde o golpe vai: a pessoa na mira ou, sem ninguém, o lugar olhado. */
    static Vec3 ponto(ServerPlayer p, double alcance) {
        LivingEntity e = alguem(p, alcance);
        if (e != null) return e.position();
        BlockHitResult b = bloco(p, alcance);
        return b.getType() == HitResult.Type.MISS ? b.getLocation() : b.getLocation().add(Vec3.atLowerCornerOf(b.getDirection().getNormal()).scale(0.05));
    }

    static Vec3 frentePlana(ServerPlayer p) {
        double g = Math.toRadians(p.getYRot());
        return new Vec3(-Math.sin(g), 0, Math.cos(g));
    }
}
