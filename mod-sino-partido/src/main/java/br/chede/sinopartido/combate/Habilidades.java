package br.chede.sinopartido.combate;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.core.Dados;
import br.chede.sinopartido.core.Juramento;
import br.chede.sinopartido.entidade.Projetil;
import br.chede.sinopartido.item.ReliquiaArco;
import br.chede.sinopartido.magia.Agenda;
import br.chede.sinopartido.magia.Fx;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.Mob;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.ClipContext;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;

/** Três habilidades por juramento, liberadas nos níveis 1, 5 e 12. */
public final class Habilidades {
    private Habilidades() {}
    public static final int[] NIVEL = {1, 5, 12};
    public static final int[][] RECARGA = {{0, 0, 0}, {100, 140, 500}, {90, 120, 400}, {90, 180, 360}, {120, 400, 300}};
    public static final int[][] VIGOR = {{0, 0, 0}, {20, 25, 30}, {15, 20, 35}, {20, 30, 35}, {20, 25, 25}};

    public static void usar(ServerPlayer j, Dados d, int i) {
        if (i < 0 || i > 2 || d.recargaHab[i] > 0) return;
        int c = d.juramento.ordinal();
        if (d.nivel < NIVEL[i]) { j.displayClientMessage(Component.translatable("msg.sinopartido.precisa_nivel", NIVEL[i]), true); return; }
        if (j.getMainHandItem().getItem() != Registros.RELIQUIAS.get(d.juramento)) { j.displayClientMessage(Component.translatable("msg.sinopartido.precisa_reliquia"), true); return; }
        if (d.vigor < VIGOR[c][i]) { j.displayClientMessage(Component.translatable("msg.sinopartido.sem_vigor"), true); return; }
        d.vigor -= VIGOR[c][i]; d.recargaHab[i] = RECARGA[c][i] / (i == 1 && d.caminho == br.chede.sinopartido.core.Caminho.AURORA ? 2 : 1); d.recargaHab[i] = (int) (d.recargaHab[i] * (1 - br.chede.sinopartido.core.Arvore.nivel(d, br.chede.sinopartido.core.Arvore.ARMA, 1) * 0.08)); d.sujo = true;
        switch (d.juramento) {
            case GUERREIRO -> guerreiro(j, d, i);
            case ARQUEIRO -> arqueiro(j, d, i);
            case LANCEIRO -> lanceiro(j, d, i);
            case GUARDIAO -> guardiao(j, d, i);
            default -> { }
        }
        j.swing(net.minecraft.world.InteractionHand.MAIN_HAND, true);
    }

    private static void guerreiro(ServerPlayer j, Dados d, int i) {
        ServerLevel l = j.serverLevel();
        float base = Combate.danoBase(j);
        switch (i) {
            case 0 -> { // Corte Crescente: onda de lâmina
                Projetil.lancar(j, Projetil.CRESCENTE, j.getLookAngle(), 1.3f, base * 1.1f, 0xFF9A50);
                Fx.corte(l, j.getEyePosition(), j.getLookAngle(), 2.6, 1.2, 0.5, 0xFFB070);
                Combate.som(j, SoundEvents.PLAYER_ATTACK_SWEEP, 1f, 0.7f);
            }
            case 1 -> { // Investida: avança cortando
                Vec3 v = j.getLookAngle().multiply(1, 0, 1).normalize().scale(1.5);
                Combate.impulso(j, v.add(0, 0.15, 0)); d.esquiva = 6;
                Combate.som(j, Registros.SOM_ESQUIVA, 1f, 0.8f);
                for (int t = 1; t <= 6; t++) Agenda.em(l, t, () -> {
                    Fx.nuvem(l, Fx.cor(0xFF9A50), j.position().add(0, 1, 0), 6, 0.3, 0.02);
                    for (LivingEntity e : Combate.perto(j, 2.2)) if (e.invulnerableTime <= 10) { e.hurt(j.damageSources().playerAttack(j), base * 1.2f); Combate.empurrar(j, e, 0.8); }
                });
            }
            default -> { // Fúria de Bronze
                j.addEffect(new MobEffectInstance(Registros.FURIA, 240, 1 + d.nivel / 25));
                j.addEffect(new MobEffectInstance(MobEffects.DAMAGE_RESISTANCE, 240, 0));
                Fx.coluna(l, j.position(), 3, 0xE0503A, 50); Fx.onda(l, j.position().add(0, 0.2, 0), 0.4, 0xE0503A, 40);
                Combate.som(j, Registros.SOM_RUGIDO, 0.7f, 1.4f);
            }
        }
    }

    private static void arqueiro(ServerPlayer j, Dados d, int i) {
        ServerLevel l = j.serverLevel();
        switch (i) {
            case 0 -> { // Tríade
                for (int k = -1; k <= 1; k++) ReliquiaArco.disparar(j, j.getMainHandItem(), k * 9f, 0, 2.8f, 0.9f, true);
                Combate.som(j, SoundEvents.ARROW_SHOOT, 1f, 0.8f);
            }
            case 1 -> { // Salto Recuado
                Vec3 v = j.getLookAngle().multiply(1, 0, 1).normalize().scale(-1.15);
                Combate.impulso(j, v.add(0, 0.5, 0)); d.esquiva = 10;
                for (LivingEntity e : Combate.perto(j, 4)) { e.addEffect(new MobEffectInstance(Registros.ENRAIZADO, 40), j); Combate.ferir(j, e, 3 * d.poderFisico()); }
                Fx.onda(l, j.position().add(0, 0.2, 0), 0.3, 0x8BE08B, 30);
                Combate.som(j, Registros.SOM_ESQUIVA, 1f, 1.2f);
            }
            default -> { // Chuva de Flechas
                Vec3 c = mira(j, 40);
                Combate.som(j, SoundEvents.CROSSBOW_SHOOT, 1f, 0.6f);
                for (int t = 0; t < 30; t++) {
                    int tt = t;
                    Agenda.em(l, 8 + t, () -> {
                        if (tt % 10 == 0) Fx.anel(l, c.add(0, 0.2, 0), 4.5, 0x8BE08B, 40);
                        double a = l.random.nextDouble() * Math.PI * 2, r = Math.sqrt(l.random.nextDouble()) * 4.5;
                        ReliquiaArco.cair(j, c.add(Math.cos(a) * r, 14, Math.sin(a) * r), 4f * d.poderFisico());
                    });
                }
            }
        }
    }

    private static void lanceiro(ServerPlayer j, Dados d, int i) {
        ServerLevel l = j.serverLevel();
        float base = Combate.danoBase(j);
        switch (i) {
            case 0 -> { // Perfurada
                Vec3 o = j.getEyePosition(), dir = j.getLookAngle();
                Fx.linha(l, o.add(0, -0.3, 0), o.add(dir.scale(9)), 0x7FD8FF, 60);
                for (LivingEntity e : Combate.emLinha(j, 9, 0.8)) { Combate.ferir(j, e, base * 1.6f); e.addEffect(new MobEffectInstance(MobEffects.WEAKNESS, 80), j); }
                Combate.som(j, SoundEvents.TRIDENT_THROW, 1f, 1.2f);
            }
            case 1 -> { // Salto do Falcão
                Combate.impulso(j, j.getLookAngle().multiply(1, 0, 1).normalize().scale(0.7).add(0, 1.0, 0));
                Combate.som(j, SoundEvents.TRIDENT_RIPTIDE_1, 0.8f, 1.2f);
                Agenda.ate(l, 8, 60, () -> {
                    j.fallDistance = 0;
                    if (!j.onGround()) { if (j.getDeltaMovement().y > -1.2) Combate.impulso(j, j.getDeltaMovement().add(0, -0.35, 0)); return false; }
                    Vec3 c = j.position().add(0, 0.2, 0);
                    Fx.onda(l, c, 0.5, 0x7FD8FF, 50); Fx.anel(l, c, 4, 0xBFEFFF, 40);
                    Fx.nuvem(l, ParticleTypes.EXPLOSION, c, 2, 0.6, 0);
                    Combate.som(j, SoundEvents.GENERIC_EXPLODE, 0.7f, 1.3f); Combate.tremer(j, 0.7f);
                    for (LivingEntity e : Combate.perto(j, 4.5)) { Combate.ferir(j, e, base * 1.8f); if (d.caminho == br.chede.sinopartido.core.Caminho.AURORA) e.igniteForSeconds(5); Combate.empurrar(j, e, 0.9); }
                    return true;
                });
            }
            default -> { // Redemoinho
                for (int t = 0; t < 5; t++) { int k = t; Agenda.em(l, 1 + t * 5, () -> {
                    Vec3 olho = j.position().add(0, 1.2, 0);
                    Fx.corte(l, olho, Vec3.directionFromRotation(0, k * 72), 4, Math.PI, 0.1, 0x7FD8FF);
                    Combate.som(j, SoundEvents.PLAYER_ATTACK_SWEEP, 1f, 0.9f + k * 0.1f);
                    for (LivingEntity e : Combate.perto(j, 4.2)) { Combate.ferir(j, e, base * 0.65f); e.setDeltaMovement(j.position().subtract(e.position()).normalize().scale(0.25)); }
                }); }
            }
        }
    }

    private static void guardiao(ServerPlayer j, Dados d, int i) {
        ServerLevel l = j.serverLevel();
        float base = Combate.danoBase(j);
        switch (i) {
            case 0 -> { // Baque
                Combate.impulso(j, j.getLookAngle().multiply(1, 0, 1).normalize().scale(0.8).add(0, 0.1, 0));
                Agenda.em(l, 3, () -> {
                    Vec3 c = j.position().add(j.getLookAngle().multiply(1, 0, 1).normalize().scale(1.5)).add(0, 0.6, 0);
                    Fx.onda(l, c, 0.35, 0xFFE08A, 36); Combate.som(j, Registros.SOM_APARO, 1f, 0.7f); Combate.tremer(j, 0.5f);
                    for (LivingEntity e : Combate.perto(j, 4)) if (Combate.naFrente(j, e, 0.2)) { Combate.ferir(j, e, base * 1.1f); Combate.empurrar(j, e, 1.2); e.addEffect(new MobEffectInstance(Registros.ATORDOADO, 45), j); }
                });
            }
            case 1 -> { // Muralha: protege todo o grupo
                for (LivingEntity e : j.level().getEntitiesOfClass(LivingEntity.class, new AABB(j.blockPosition()).inflate(8), e -> e instanceof Player || e instanceof br.chede.sinopartido.entidade.Companheiro)) {
                    e.addEffect(new MobEffectInstance(MobEffects.ABSORPTION, 300, 1 + d.nivel / 12)); e.addEffect(new MobEffectInstance(MobEffects.DAMAGE_RESISTANCE, 160, 0));
                    Fx.coluna(l, e.position(), 2.2, 0xFFE08A, 30);
                }
                Fx.anel(l, j.position().add(0, 0.2, 0), 8, 0xE3B448, 90);
                Combate.som(j, SoundEvents.BEACON_ACTIVATE, 1f, 1.2f);
            }
            default -> { // Provocação
                for (LivingEntity e : Combate.perto(j, 14)) if (e instanceof Mob m) { m.setTarget(j); e.addEffect(new MobEffectInstance(MobEffects.WEAKNESS, 160), j); e.addEffect(new MobEffectInstance(MobEffects.GLOWING, 100), j); }
                j.addEffect(new MobEffectInstance(MobEffects.DAMAGE_RESISTANCE, 160, 1)); j.addEffect(new MobEffectInstance(MobEffects.REGENERATION, 160, 1));
                Fx.onda(l, j.position().add(0, 1, 0), 0.7, 0xE3B448, 60);
                Combate.som(j, Registros.SOM_BADALADA, 0.8f, 1.8f);
            }
        }
    }

    public static Vec3 mira(LivingEntity j, double alcance) {
        Vec3 a = j.getEyePosition(), b = a.add(j.getLookAngle().scale(alcance));
        Vec3 fim = j.level().clip(new ClipContext(a, b, ClipContext.Block.COLLIDER, ClipContext.Fluid.ANY, j)).getLocation();
        double melhor = a.distanceToSqr(fim);
        for (LivingEntity e : Combate.emLinha(j, alcance, 0.4)) {
            double q = e.distanceToSqr(a);
            if (q < melhor) { melhor = q; fim = e.position(); }
        }
        return fim;
    }
}
