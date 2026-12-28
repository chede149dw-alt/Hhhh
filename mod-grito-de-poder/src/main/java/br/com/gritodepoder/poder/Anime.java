package br.com.gritodepoder.poder;

import br.com.gritodepoder.Sons;
import br.com.gritodepoder.entidade.GolpeSolto;
import br.com.gritodepoder.rede.EfeitoS2C;
import net.minecraft.core.BlockPos;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.util.Mth;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.Mob;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.entity.projectile.Projectile;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.HitResult;
import net.minecraft.world.phys.Vec3;

import java.util.HashSet;
import java.util.Set;

/** Os golpes de anime que não são de elemento. */
final class Anime {
    private static final double ALCANCE_MAKANKOSAPPO = 60, ALCANCE_SOCO = 20;
    private static final int TEMPO_PARADO = 20 * 6;

    private Anime() {
    }

    // ---------------------------------------------------------------- feixes

    static void finalFlash(ServerPlayer p, Lutador l) {
        l.carga = 0.65F + 0.35F * l.volume;
        Lutadores.tocar(p, Sons.FEIXE_INICIO, 3F, 1.25F);
    }

    static void makankosappo(ServerPlayer p, Lutador l) {
        l.alcance = 0;
        Lutadores.tocar(p, Sons.PERFURAR, 3F, 1F);
    }

    /** Atravessa gente e pedra; só para em obsidiana e coisa mais dura. */
    static void perfurar(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        Lutadores.lento(p, 4, 4);
        Vec3 olho = p.getEyePosition(), dir = p.getLookAngle();
        // Rápido demais para andar um bloco por vez: cobre o trecho deste tick em passos curtos.
        for (int i = 0; i < 12 && l.alcance < ALCANCE_MAKANKOSAPPO; i++) {
            Vec3 aqui = olho.add(dir.scale(l.alcance + 0.8));
            BlockPos pos = BlockPos.containing(aqui);
            BlockState b = mundo.getBlockState(pos);
            if (!b.getCollisionShape(mundo, pos).isEmpty()) {
                if (!Mundo.podeQuebrar(p) || !Mundo.quebravel(p, mundo, pos, b)) break;
                if (i % 3 == 0) Mundo.poeira(mundo, aqui, b, 12, 0.4);
                Lutadores.cratera(p, aqui, 1.0);
            }
            l.alcance += 0.8F;
        }
        Vec3 fim = olho.add(dir.scale(l.alcance));
        for (LivingEntity e : mundo.getEntitiesOfClass(LivingEntity.class, new AABB(olho, fim).inflate(1.5))) {
            if (e == p || !e.isAlive() || l.jaAcertados.contains(e.getId())) continue;
            if (Lutadores.distanciaAoSegmento(e.getBoundingBox().getCenter(), olho, fim) > 0.5 + e.getBbWidth() * 0.5 + e.getBbHeight() * 0.25) continue;
            l.jaAcertados.add(e.getId());
            Lutadores.ferir(p, e, 24F * l.forca());
            e.setDeltaMovement(dir.scale(1.2).add(0, 0.25, 0));
            e.hurtMarked = true;
        }
    }

    // ---------------------------------------------------------------- transformações

    /** Já transformado: ignora calado. Nos últimos segundos, gritar de novo renova. */
    static String jaTransformado(Lutador l, Poder qual) {
        return l.com(qual) ? "" : null;
    }

    static void transformar(ServerPlayer p, Lutador l) {
        l.transformar(l.poder, l.poder == Poder.OITAVO_PORTAO ? 20 * 45 : 20 * 60);
        if (l.poder == Poder.OITAVO_PORTAO) {
            Lutadores.efeito(p.serverLevel(), EfeitoS2C.SOCO, p.position(), new Vec3(0, 1, 0), 34F, Poder.OITAVO_PORTAO.cor);
            Lutadores.tocar(p, Sons.EXPLOSAO, 3F, 0.8F);
        }
        if (l.poder == Poder.KAIOKEN) Lutadores.tocar(p, Sons.ONDA, 2F, 1.3F);
        Lutadores.efeito(p.serverLevel(), EfeitoS2C.TRANSFORMACAO, p.position(), 7F, l.poder.cor);
        Lutadores.empurrar(p, p.position(), 5, 0.9, 0);
    }

    // ---------------------------------------------------------------- Teletransporte

    static void teletransporte(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        Vec3 antes = p.position(), dir = p.getLookAngle();
        LivingEntity alvo = Mira.alguem(p, 48);
        Vec3 destino = null;
        float yaw = p.getYRot(), pitch = p.getXRot();
        if (alvo != null) {
            // Aparece nas costas de quem está na mira, já de frente para ele.
            Vec3 costas = alvo.position().subtract(Vec3.directionFromRotation(0, alvo.getYRot()).scale(1.4 + alvo.getBbWidth() * 0.5));
            for (double y = 0; y <= 1.01 && destino == null; y += 0.5) if (cabe(p, costas.add(0, y, 0))) destino = costas.add(0, y, 0);
            if (destino != null) {
                Vec3 d = alvo.position().subtract(destino);
                yaw = (float) Math.toDegrees(Math.atan2(-d.x, d.z));
                pitch = 0;
            }
        }
        if (destino == null) {
            BlockHitResult b = Mira.bloco(p, 48);
            Vec3 fim = b.getLocation();
            if (b.getType() != HitResult.Type.MISS) fim = fim.add(Vec3.atLowerCornerOf(b.getDirection().getNormal()).scale(0.4));
            else fim = fim.add(0, -p.getEyeHeight(), 0);
            double comp = fim.distanceTo(antes);
            // Vem voltando em direção ao jogador até achar um lugar em que ele caiba.
            for (double d = 0; d < comp && destino == null; d += 0.5) {
                Vec3 q = fim.subtract(dir.scale(d));
                for (int y = 0; y <= 1 && destino == null; y++) if (cabe(p, q.add(0, y, 0))) destino = q.add(0, y, 0);
            }
        }
        if (destino == null) return;
        Lutadores.efeito(mundo, EfeitoS2C.TELEPORTE, antes, destino.subtract(antes), 1F, Poder.TELETRANSPORTE.cor, 0, -1);
        Lutadores.tocar(p, Sons.TELEPORTE, 1.5F, 1F);
        p.teleportTo(mundo, destino.x, destino.y, destino.z, yaw, pitch);
        p.fallDistance = 0;
        Lutadores.efeito(mundo, EfeitoS2C.TELEPORTE, destino, antes.subtract(destino), 1F, Poder.TELETRANSPORTE.cor, 0, -1);
        Lutadores.tocar(p, Sons.TELEPORTE, 1.5F, 1.1F);
    }

    private static boolean cabe(ServerPlayer p, Vec3 pes) {
        AABB caixa = p.getDimensions(p.getPose()).makeBoundingBox(pes);
        return p.level().getWorldBorder().isWithinBounds(caixa) && p.level().isInWorldBounds(BlockPos.containing(pes)) && p.level().noCollision(p, caixa);
    }

    // ---------------------------------------------------------------- Getsuga Tenshou

    static void getsugaTenshou(ServerPlayer p, Lutador l) {
        boolean preto = l.com(Poder.BANKAI);
        Vec3 dir = p.getLookAngle();
        p.level().addFreshEntity(new GolpeSolto(p.level(), p, preto ? GolpeSolto.Tipo.GETSUGA_PRETO : GolpeSolto.Tipo.GETSUGA,
                p.getEyePosition().add(dir.scale(1.2)).add(0, -0.4, 0), dir.scale(1.7), (preto ? 2.8F : 1.9F) + l.volume, l.forca()));
        Lutadores.tocar(p, Sons.CORTE, 2.5F, preto ? 0.75F : 1F);
    }

    // ---------------------------------------------------------------- Gomu Gomu no Pistol

    static void gomuGomu(ServerPlayer p, Lutador l) {
        l.alcance = 1;
        l.soltarLogo = false;
        Lutadores.tocar(p, Sons.ESTICAR, 2F, 1F);
    }

    /** O braço vai esticando; depois de bater (ou de chegar ao fim) volta como elástico. */
    static void esticar(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        if (l.soltarLogo) {
            l.alcance = Math.max(0.8F, l.alcance - 4.5F);
            return;
        }
        Vec3 olho = p.getEyePosition(), dir = p.getLookAngle();
        BlockHitResult bloco = Mira.bloco(p, ALCANCE_SOCO);
        double livre = bloco.getType() == HitResult.Type.MISS ? ALCANCE_SOCO : bloco.getLocation().distanceTo(olho);
        double antes = l.alcance;
        l.alcance = (float) Math.min(livre, l.alcance + 5);
        Vec3 a = olho.add(dir.scale(antes)), punho = olho.add(dir.scale(l.alcance));
        for (LivingEntity e : mundo.getEntitiesOfClass(LivingEntity.class, new AABB(a, punho).inflate(1.5))) {
            if (e == p || !e.isAlive() || Lutadores.distanciaAoSegmento(e.getBoundingBox().getCenter(), a, punho) > 0.7 + e.getBbWidth() * 0.5 + e.getBbHeight() * 0.25) continue;
            Lutadores.ferir(p, e, 9F * l.forca());
            e.setDeltaMovement(dir.x * 2.8, 0.4 + Math.max(0, dir.y), dir.z * 2.8);
            e.hurtMarked = true;
            l.soltarLogo = true;
        }
        if (l.alcance >= livre) {
            if (bloco.getType() != HitResult.Type.MISS) Lutadores.cratera(p, bloco.getLocation(), 1.1);
            l.soltarLogo = true;
        }
        if (l.soltarLogo) {
            Lutadores.tocarEm(mundo, punho, Sons.IMPACTO, 2F, 1F);
            Lutadores.efeito(mundo, EfeitoS2C.ESPIRAL, punho, 2F, 0xFFFFFF);
            l.restante = Math.max(3, (int) Math.ceil(l.alcance / 4.5));
        }
    }

    // ---------------------------------------------------------------- Haki do Rei

    /** Quem é fraco desmaia; quem é forte só sente o peso. */
    static void hakiDoRei(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        double raio = 14 + 12 * l.volume;
        Vec3 c = p.position().add(0, 1, 0);
        Lutadores.tocar(p, Sons.HAKI, 4F, 1F);
        Lutadores.efeito(mundo, EfeitoS2C.HAKI, c, Vec3.ZERO, (float) raio, Poder.HAKI_DO_REI.cor, 0, p.getId());
        for (LivingEntity e : Elementos.perto(mundo, c, raio, raio)) {
            if (e == p) continue;
            if (e instanceof Player outro) {
                Lutadores.lento(outro, 3, 80);
                outro.addEffect(new MobEffectInstance(MobEffects.WEAKNESS, 80, 1));
                outro.addEffect(new MobEffectInstance(MobEffects.DARKNESS, 60, 0));
                continue;
            }
            boolean fraco = e.getMaxHealth() <= 60;
            if (!fraco) {
                Lutadores.lento(e, 2, 100);
                e.addEffect(new MobEffectInstance(MobEffects.WEAKNESS, 100, 1));
                continue;
            }
            Parados.atordoar(e, 160);
            if (e instanceof Mob m) {
                m.setTarget(null);
                m.getNavigation().stop();
            }
            Lutadores.efeito(mundo, EfeitoS2C.TONTO, e.position(), new Vec3(e.getBbWidth(), e.getBbHeight(), 0), 1F, Poder.HAKI_DO_REI.cor, 160, e.getId());
        }
    }

    // ---------------------------------------------------------------- Vazio Roxo

    static void vazioRoxo(ServerPlayer p, Lutador l) {
        Vec3 dir = p.getLookAngle();
        float raio = 2F + 1.2F * l.volume;
        p.level().addFreshEntity(new GolpeSolto(p.level(), p, GolpeSolto.Tipo.VAZIO, p.getEyePosition().add(dir.scale(1.5 + raio)).add(0, -0.3, 0),
                dir.scale(0.95), raio, l.forca()));
        Lutadores.tocar(p, Sons.VAZIO, 4F, 1F);
    }

    // ---------------------------------------------------------------- Za Warudo

    static void zaWarudo(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        Vec3 c = p.position().add(0, 1, 0);
        double raio = 18 + 12 * l.volume;
        Lutadores.tocar(p, Sons.TEMPO_PARA, 4F, 1F);
        Lutadores.efeito(mundo, EfeitoS2C.TEMPO, c, Vec3.ZERO, (float) raio, Poder.ZA_WARUDO.cor, TEMPO_PARADO, p.getId());
        Set<Entity> presos = new HashSet<>();
        int[] t = {0};
        Mundo.cena(() -> {
            int k = ++t[0];
            if (k >= TEMPO_PARADO || p.isRemoved() || !p.isAlive()) {
                presos.forEach(Parados::soltar);
                Lutadores.tocarEm(mundo, c, Sons.TEMPO_VOLTA, 4F, 1F);
                return false;
            }
            double r = Math.min(raio, k * 3.0);
            for (Entity e : mundo.getEntities(p, AABB.ofSize(c, r * 2, r * 2, r * 2))) {
                if (e.isSpectator() || e == p.getVehicle() || presos.contains(e) || e.position().distanceTo(c) > r) continue;
                // As flechas de quem parou o tempo andam um pouco e ficam suspensas no ar.
                if (e instanceof Projectile tiro && tiro.getOwner() == p && e.tickCount < 4) continue;
                presos.add(e);
                Parados.congelar(e, TEMPO_PARADO - k + 2);
            }
            return true;
        });
    }
}
