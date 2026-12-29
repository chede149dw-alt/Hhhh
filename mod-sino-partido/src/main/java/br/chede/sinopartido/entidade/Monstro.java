package br.chede.sinopartido.entidade;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.combate.Combate;
import br.chede.sinopartido.magia.Fx;
import net.minecraft.core.BlockPos;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.DifficultyInstance;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.*;
import net.minecraft.world.entity.ai.attributes.AttributeSupplier;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.ai.goal.*;
import net.minecraft.world.entity.monster.Monster;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.ServerLevelAccessor;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;
import org.jetbrains.annotations.Nullable;

import java.util.EnumSet;

/** As cinco criaturas comuns das fendas. Cada tipo tem um golpe próprio, sempre anunciado. */
public class Monstro extends Criatura {
    public final TipoMonstro tipo;

    public Monstro(EntityType<? extends Monster> t, Level l, TipoMonstro tipo) {
        super(t, l);
        this.tipo = tipo;
        xpReward = 5;
        // o construtor de Mob chama registerGoals antes de "tipo" existir
        if (!l.isClientSide) objetivos();
    }

    public static AttributeSupplier.Builder atributos(TipoMonstro t) {
        return Monster.createMonsterAttributes().add(Attributes.MAX_HEALTH, t.vida).add(Attributes.ATTACK_DAMAGE, t.dano).add(Attributes.MOVEMENT_SPEED, t.vel)
                .add(Attributes.FOLLOW_RANGE, 40).add(Attributes.KNOCKBACK_RESISTANCE, t == TipoMonstro.BADALO ? 0.8 : 0).add(Attributes.ARMOR, t == TipoMonstro.BADALO ? 6 : 1).add(Attributes.STEP_HEIGHT, 1.0);
    }

    private void objetivos() {
        goalSelector.addGoal(0, new FloatGoal(this));
        goalSelector.addGoal(2, new Atacar());
        goalSelector.addGoal(6, new WaterAvoidingRandomStrollGoal(this, 0.8));
        goalSelector.addGoal(7, new LookAtPlayerGoal(this, Player.class, 10));
        goalSelector.addGoal(8, new RandomLookAroundGoal(this));
        mirar();
    }

    private double alcance() {
        return switch (tipo) { case RASTEJO -> 1.9; case ESTILHACO -> 5.5; case LAMPARINO -> 15; case CORNETEIRO -> 11; case BADALO -> 3.6; };
    }
    private int momento() { return switch (tipo) { case RASTEJO -> 7; case ESTILHACO -> 10; case LAMPARINO -> 16; case CORNETEIRO -> 18; case BADALO -> 20; }; }
    public int duracao() { return switch (tipo) { case RASTEJO -> 14; case ESTILHACO -> 24; case LAMPARINO -> 26; case CORNETEIRO -> 34; case BADALO -> 36; }; }

    private class Atacar extends Goal {
        int recalc;
        Atacar() { setFlags(EnumSet.of(Flag.MOVE, Flag.LOOK)); }
        @Override public boolean canUse() { LivingEntity a = getTarget(); return a != null && a.isAlive(); }
        @Override public boolean requiresUpdateEveryTick() { return true; }
        @Override public void stop() { getNavigation().stop(); iniciarGolpe(0); }
        @Override public void tick() {
            LivingEntity a = getTarget();
            if (a == null) return;
            getLookControl().setLookAt(a, 30, 30);
            if (hasEffect(Registros.ATORDOADO)) { iniciarGolpe(0); getNavigation().stop(); return; }
            double d = distanceTo(a) - a.getBbWidth() / 2 - getBbWidth() / 2 + 0.3;
            if (golpe() != 0) {
                getNavigation().stop();
                if (tempoGolpe == 1 && tipo == TipoMonstro.BADALO) Fx.anel((ServerLevel) level(), pontoImpacto(), 3, 0xFF5030, 30);
                if (tempoGolpe == momento()) acertar(a);
                if (tipo == TipoMonstro.ESTILHACO && tempoGolpe > 10 && tempoGolpe < 20 && getBoundingBox().inflate(0.4).intersects(a.getBoundingBox())) { if (a.invulnerableTime <= 10) doHurtTarget(a); }
                if (tempoGolpe >= duracao()) { iniciarGolpe(0); recarga = tipo == TipoMonstro.CORNETEIRO ? 120 : tipo == TipoMonstro.LAMPARINO ? 40 : 16 + random.nextInt(14); }
                return;
            }
            if (recarga > 0) recarga--;
            boolean longe = tipo == TipoMonstro.LAMPARINO || tipo == TipoMonstro.CORNETEIRO;
            if (d <= alcance() && hasLineOfSight(a) && recarga <= 0) { iniciarGolpe(1); return; }
            if (longe && d < 6) {
                Vec3 f = position().subtract(a.position()).normalize().scale(5).add(position());
                if (--recalc <= 0) { getNavigation().moveTo(f.x, f.y, f.z, 1.1); recalc = 10; }
            } else if (d > alcance() * 0.8 && --recalc <= 0) { getNavigation().moveTo(a, 1.15); recalc = 8; }
            else if (longe && d <= alcance() * 0.8) getNavigation().stop();
        }
    }

    private Vec3 pontoImpacto() { return position().add(Vec3.directionFromRotation(0, yBodyRot).scale(2)).add(0, 0.15, 0); }

    private void acertar(LivingEntity a) {
        ServerLevel l = (ServerLevel) level();
        switch (tipo) {
            case RASTEJO -> { if (distanceTo(a) < 2.6) doHurtTarget(a); playSound(SoundEvents.SPIDER_AMBIENT, 0.7f, 1.7f); }
            case ESTILHACO -> {
                Vec3 v = a.position().subtract(position());
                setDeltaMovement(new Vec3(v.x, 0, v.z).normalize().scale(Math.min(1.25, 0.35 + v.horizontalDistance() * 0.18)).add(0, 0.38, 0));
                playSound(SoundEvents.AMETHYST_BLOCK_CHIME, 1f, 0.6f);
            }
            case LAMPARINO -> {
                Vec3 de = getEyePosition(), v = a.getEyePosition().subtract(0, 0.3, 0).subtract(de).normalize();
                Projetil.lancarDe(this, de.add(v.scale(0.7)), Projetil.ORBE, v, 0.85f, dano(), 0xFFB040);
                playSound(SoundEvents.FIRECHARGE_USE, 0.8f, 1.4f);
            }
            case CORNETEIRO -> {
                playSound(Registros.SOM_RUGIDO, 0.8f, 1.6f);
                Fx.onda(l, position().add(0, 1.6, 0), 0.4, 0xE3C070, 40);
                for (Criatura c : l.getEntitiesOfClass(Criatura.class, getBoundingBox().inflate(14))) { c.addEffect(new MobEffectInstance(MobEffects.MOVEMENT_SPEED, 120, 0)); c.addEffect(new MobEffectInstance(MobEffects.DAMAGE_BOOST, 120, 0)); c.heal(6); }
            }
            case BADALO -> {
                Vec3 c = pontoImpacto();
                Fx.onda(l, c, 0.35, 0xE0B050, 40); Fx.nuvem(l, ParticleTypes.CAMPFIRE_COSY_SMOKE, c, 14, 1, 0.02);
                Combate.tremerArea(l, c, 14, 0.6f);
                playSound(Registros.SOM_BADALADA, 0.8f, 0.8f);
                for (LivingEntity v : l.getEntitiesOfClass(LivingEntity.class, new AABB(c, c).inflate(3.2, 2, 3.2), this::alvoValido)) if (v.hurt(damageSources().mobAttack(this), dano())) Combate.empurrar(this, v, 1.1);
            }
        }
    }

    @Override public void aiStep() {
        super.aiStep();
        if (level().isClientSide) {
            if (tipo == TipoMonstro.LAMPARINO && random.nextInt(3) == 0) level().addParticle(ParticleTypes.SMALL_FLAME, getRandomX(0.4), getY() + 1.2, getRandomZ(0.4), 0, 0.02, 0);
            if (tipo == TipoMonstro.ESTILHACO && random.nextInt(8) == 0) level().addParticle(ParticleTypes.END_ROD, getRandomX(0.5), getRandomY(), getRandomZ(0.5), 0, 0, 0);
        } else if (tipo == TipoMonstro.LAMPARINO && getDeltaMovement().y < 0) setDeltaMovement(getDeltaMovement().multiply(1, 0.6, 1));
    }

    @Override public boolean causeFallDamage(float a, float b, DamageSource s) { return tipo != TipoMonstro.LAMPARINO && tipo != TipoMonstro.ESTILHACO && super.causeFallDamage(a, b, s); }

    @Override public @Nullable SpawnGroupData finalizeSpawn(ServerLevelAccessor l, DifficultyInstance d, MobSpawnType m, @Nullable SpawnGroupData g) {
        SpawnGroupData r = super.finalizeSpawn(l, d, m, g);
        if (m == MobSpawnType.NATURAL) {
            Player p = l.getNearestPlayer(this, 128);
            if (p != null) definirNivel(Math.max(1, br.chede.sinopartido.core.Progresso.de(p).nivel * 2 / 3));
        }
        return r;
    }

    public static boolean podeNascer(EntityType<? extends Monster> t, ServerLevelAccessor l, MobSpawnType m, BlockPos p, net.minecraft.util.RandomSource r) {
        return Monster.checkMonsterSpawnRules(t, l, m, p, r);
    }

    @Override protected void dropCustomDeathLoot(ServerLevel l, DamageSource s, boolean porJogador) {
        super.dropCustomDeathLoot(l, s, porJogador);
        if (!porJogador && !(s.getEntity() instanceof Companheiro)) return;
        int m = tipo == TipoMonstro.BADALO ? 3 + random.nextInt(4) : random.nextInt(3);
        if (m > 0) spawnAtLocation(new ItemStack(Registros.DOBRAO, m));
        if (random.nextInt(3) == 0) spawnAtLocation(new ItemStack(Registros.ESSENCIA));
    }

    @Override protected @Nullable SoundEvent getAmbientSound() {
        return switch (tipo) { case RASTEJO -> SoundEvents.SILVERFISH_AMBIENT; case ESTILHACO -> SoundEvents.AMETHYST_CLUSTER_STEP; case LAMPARINO -> SoundEvents.ALLAY_AMBIENT_WITHOUT_ITEM; case CORNETEIRO -> SoundEvents.PILLAGER_AMBIENT; case BADALO -> SoundEvents.IRON_GOLEM_STEP; };
    }
    @Override protected SoundEvent getHurtSound(DamageSource d) { return switch (tipo) { case ESTILHACO -> SoundEvents.GLASS_HIT; case BADALO -> SoundEvents.IRON_GOLEM_HURT; case LAMPARINO -> SoundEvents.LANTERN_HIT; default -> SoundEvents.ZOMBIE_VILLAGER_HURT; }; }
    @Override protected SoundEvent getDeathSound() { return switch (tipo) { case ESTILHACO -> SoundEvents.GLASS_BREAK; case BADALO -> SoundEvents.IRON_GOLEM_DEATH; case LAMPARINO -> SoundEvents.LANTERN_BREAK; default -> SoundEvents.SILVERFISH_DEATH; }; }
    @Override public float getVoicePitch() { return super.getVoicePitch() * 0.75f; }
}
