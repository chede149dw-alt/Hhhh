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
        if (tipo == TipoMonstro.VITRALHO) setNoGravity(true);
        // o construtor de Mob chama registerGoals antes de "tipo" existir
        if (!l.isClientSide) objetivos();
    }

    public static AttributeSupplier.Builder atributos(TipoMonstro t) {
        return Monster.createMonsterAttributes().add(Attributes.MAX_HEALTH, t.vida).add(Attributes.ATTACK_DAMAGE, t.dano).add(Attributes.MOVEMENT_SPEED, t.vel)
                .add(Attributes.FOLLOW_RANGE, 40).add(Attributes.KNOCKBACK_RESISTANCE, t == TipoMonstro.BADALO ? 0.8 : t == TipoMonstro.ESCUDEIRO ? 0.7 : 0).add(Attributes.ARMOR, t == TipoMonstro.BADALO ? 6 : t == TipoMonstro.ESCUDEIRO ? 10 : 1).add(Attributes.STEP_HEIGHT, 1.0);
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
        return switch (tipo) { case RASTEJO -> 1.9; case ESTILHACO -> 5.5; case LAMPARINO -> 15; case CORNETEIRO -> 11; case BADALO -> 3.6; case FIANDEIRA -> 12; case ESCUDEIRO -> 2.6; case VITRALHO -> 6; case CEIFADOR -> 3.4; case TOUPEIRA -> 9; };
    }
    private int momento() { return switch (tipo) { case RASTEJO -> 7; case ESTILHACO -> 10; case LAMPARINO -> 16; case CORNETEIRO -> 18; case BADALO -> 20; case FIANDEIRA -> 14; case ESCUDEIRO -> 14; case VITRALHO -> 9; case CEIFADOR -> 16; case TOUPEIRA -> 30; }; }
    public int duracao() { return switch (tipo) { case RASTEJO -> 14; case ESTILHACO -> 24; case LAMPARINO -> 26; case CORNETEIRO -> 34; case BADALO -> 36; case FIANDEIRA -> 24; case ESCUDEIRO -> 26; case VITRALHO -> 20; case CEIFADOR -> 30; case TOUPEIRA -> 44; }; }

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
                if (tipo == TipoMonstro.TOUPEIRA) cavar(a);
                if (tipo == TipoMonstro.CEIFADOR && tempoGolpe == 2) Fx.anel((ServerLevel) level(), position().add(0, 0.15, 0), 3.4, 0xB48AFF, 34);
                if (tempoGolpe == momento()) acertar(a);
                if ((tipo == TipoMonstro.ESTILHACO || tipo == TipoMonstro.VITRALHO) && tempoGolpe > 9 && tempoGolpe < 20 && getBoundingBox().inflate(0.4).intersects(a.getBoundingBox())) { if (a.invulnerableTime <= 10) doHurtTarget(a); }
                if (tempoGolpe >= duracao()) { iniciarGolpe(0); recarga = tipo == TipoMonstro.CORNETEIRO ? 120 : tipo == TipoMonstro.LAMPARINO || tipo == TipoMonstro.FIANDEIRA ? 40 : tipo == TipoMonstro.TOUPEIRA ? 60 : 16 + random.nextInt(14); }
                return;
            }
            if (recarga > 0) recarga--;
            if (tipo == TipoMonstro.CEIFADOR && d > 6 && d < 26 && --salto <= 0 && surgir(a)) { salto = 110; return; }
            boolean longe = tipo == TipoMonstro.FIANDEIRA || tipo == TipoMonstro.LAMPARINO || tipo == TipoMonstro.CORNETEIRO;
            if (d <= alcance() && hasLineOfSight(a) && recarga <= 0) { iniciarGolpe(1); return; }
            if (longe && d < 6) {
                Vec3 f = position().subtract(a.position()).normalize().scale(5).add(position());
                if (--recalc <= 0) { getNavigation().moveTo(f.x, f.y, f.z, 1.1); recalc = 10; }
            } else if (d > alcance() * 0.8 && --recalc <= 0) { getNavigation().moveTo(a, 1.15); recalc = 8; }
            else if (longe && d <= alcance() * 0.8) getNavigation().stop();
        }
    }

    private int salto = 40; private Vec3 toca = Vec3.ZERO;

    /** Toupeirão: afunda, marca o chão e emerge debaixo do alvo. */
    private void cavar(LivingEntity a) {
        ServerLevel l = (ServerLevel) level();
        if (tempoGolpe == 8) { setInvisible(true); playSound(SoundEvents.ROOTED_DIRT_PLACE, 1.3f, 0.6f); }
        if (tempoGolpe < 8 || tempoGolpe % 3 == 0 && tempoGolpe < 30) Fx.nuvem(l, new net.minecraft.core.particles.BlockParticleOption(ParticleTypes.BLOCK, net.minecraft.world.level.block.Blocks.DIRT.defaultBlockState()), position().add(0, 0.2, 0), 10, 0.4, 0.1);
        if (tempoGolpe == 16) { toca = a.position(); if (l.noCollision(this, getBoundingBox().move(toca.subtract(position())))) teleportTo(toca.x, toca.y, toca.z); }
        if (tempoGolpe >= 16 && tempoGolpe < 30 && tempoGolpe % 4 == 0) Fx.anel(l, position().add(0, 0.15, 0), 1.9, 0xFF4030, 26);
        if (tempoGolpe == 29) setInvisible(false);
    }
    private boolean enterrado() { return tipo == TipoMonstro.TOUPEIRA && golpe() != 0 && tempoGolpe >= 8 && tempoGolpe < 30; }

    /** Ceifador: some na bruma e surge atrás da vítima. */
    private boolean surgir(LivingEntity a) {
        ServerLevel l = (ServerLevel) level(); Vec3 p = a.position().subtract(Vec3.directionFromRotation(0, a.getYRot()).scale(2.4));
        if (!l.noCollision(this, getBoundingBox().move(p.subtract(position())))) return false;
        Fx.nuvem(l, ParticleTypes.LARGE_SMOKE, position().add(0, 1, 0), 24, 0.4, 0.02); teleportTo(p.x, p.y, p.z); Fx.nuvem(l, ParticleTypes.LARGE_SMOKE, p.add(0, 1, 0), 24, 0.4, 0.02);
        playSound(SoundEvents.ENDERMAN_TELEPORT, 0.8f, 0.6f); recarga = 12; return true;
    }

    @Override public boolean hurt(DamageSource s, float q) {
        if (enterrado() && !s.is(net.minecraft.tags.DamageTypeTags.BYPASSES_INVULNERABILITY)) return false;
        // a porta do Escudeiro segura golpes frontais, menos quando ele ataca ou está atordoado
        if (tipo == TipoMonstro.ESCUDEIRO && !level().isClientSide && golpe() == 0 && !hasEffect(Registros.ATORDOADO) && s.getDirectEntity() != null && !s.is(net.minecraft.tags.DamageTypeTags.BYPASSES_SHIELD)) {
            Vec3 p = s.getDirectEntity().position().subtract(position());
            if (new Vec3(p.x, 0, p.z).normalize().dot(Vec3.directionFromRotation(0, yBodyRot)) > 0.35) { playSound(SoundEvents.SHIELD_BLOCK, 1f, 0.7f); q *= 0.25f; }
        }
        return super.hurt(s, q);
    }

    @Override public void travel(Vec3 v) {
        if (tipo != TipoMonstro.VITRALHO) { super.travel(v); return; }
        if (isControlledByLocalInstance()) {
            LivingEntity a = getTarget();
            if (!level().isClientSide && golpe() == 0) {
                Vec3 p = a != null ? a.position().add(Math.cos(tickCount * 0.07 + getId()) * 3.4, 2.3 + Math.sin(tickCount * 0.11 + getId()) * 0.7, Math.sin(tickCount * 0.07 + getId()) * 3.4) : position().add(Math.cos(tickCount * 0.05) * 2, level().getBlockState(blockPosition().below(3)).isAir() ? -0.6 : 0.3, Math.sin(tickCount * 0.05) * 2);
                Vec3 q = p.subtract(position()); setDeltaMovement(getDeltaMovement().scale(0.86).add(q.normalize().scale(Math.min(0.075, q.length() * 0.03))));
                Vec3 m = getDeltaMovement(); if (a == null && m.horizontalDistance() > 0.02) { setYRot((float) Math.toDegrees(Math.atan2(-m.x, m.z))); yBodyRot = getYRot(); }
            }
            move(net.minecraft.world.entity.MoverType.SELF, getDeltaMovement()); setDeltaMovement(getDeltaMovement().scale(0.95));
        }
        calculateEntityAnimation(true);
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
            case FIANDEIRA -> {
                Vec3 de = getEyePosition(), v = a.getBoundingBox().getCenter().subtract(de).normalize();
                Projetil.lancarDe(this, de.add(v.scale(0.9)), Projetil.TEIA, v, 1.0f, dano() * 0.8f, 0xF0E4FF); playSound(SoundEvents.SPIDER_HURT, 0.9f, 1.4f);
            }
            case ESCUDEIRO -> { if (distanceTo(a) < 3.6 && Combate.naFrente(this, a, 0.2)) { doHurtTarget(a); Combate.empurrar(this, a, 1.0); } playSound(SoundEvents.SHIELD_BLOCK, 1f, 0.6f); }
            case VITRALHO -> { Vec3 v = a.getEyePosition().subtract(position()); setDeltaMovement(v.normalize().scale(Math.min(1.1, 0.3 + v.length() * 0.14))); playSound(SoundEvents.GLASS_HIT, 0.8f, 1.6f); }
            case CEIFADOR -> {
                Fx.corte(l, position().add(0, 1.4, 0), Vec3.directionFromRotation(0, yBodyRot), 3.4, 2.4, 0.2, 0xB48AFF); playSound(SoundEvents.PLAYER_ATTACK_SWEEP, 1f, 0.6f);
                for (LivingEntity v : l.getEntitiesOfClass(LivingEntity.class, getBoundingBox().inflate(3), this::alvoValido)) if (Combate.naFrente(this, v, -0.3) && v.hurt(damageSources().mobAttack(this), dano())) v.addEffect(new MobEffectInstance(MobEffects.BLINDNESS, 30, 0), this);
            }
            case TOUPEIRA -> {
                Fx.onda(l, position().add(0, 0.2, 0), 0.3, 0xFFB040, 34); Fx.nuvem(l, ParticleTypes.CAMPFIRE_COSY_SMOKE, position(), 12, 0.7, 0.03); playSound(SoundEvents.ROOTED_DIRT_BREAK, 1.5f, 0.5f); Combate.tremerArea(l, position(), 10, 0.4f);
                for (LivingEntity v : l.getEntitiesOfClass(LivingEntity.class, getBoundingBox().inflate(1.3), this::alvoValido)) if (v.hurt(damageSources().mobAttack(this), dano())) { v.setDeltaMovement(v.getDeltaMovement().add(0, 0.75, 0)); v.hurtMarked = true; }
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

    @Override public boolean causeFallDamage(float a, float b, DamageSource s) { return tipo != TipoMonstro.LAMPARINO && tipo != TipoMonstro.ESTILHACO && tipo != TipoMonstro.VITRALHO && super.causeFallDamage(a, b, s); }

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
        if (elite() > 0) { m += 6 + nivel() / 3; spawnAtLocation(new ItemStack(Registros.ESSENCIA, 2)); if (random.nextInt(6) == 0) spawnAtLocation(new ItemStack(Registros.FERRO_CADENTE)); if (random.nextInt(8) == 0) spawnAtLocation(new ItemStack(br.chede.sinopartido.item.RunaItem.doTipo(1 + random.nextInt(4)))); }
        if (m > 0) spawnAtLocation(new ItemStack(Registros.DOBRAO, Math.min(64, m)));
        if (random.nextInt(3) == 0) spawnAtLocation(new ItemStack(Registros.ESSENCIA));
    }

    @Override protected @Nullable SoundEvent getAmbientSound() {
        return switch (tipo) { case RASTEJO -> SoundEvents.SILVERFISH_AMBIENT; case ESTILHACO -> SoundEvents.AMETHYST_CLUSTER_STEP; case LAMPARINO -> SoundEvents.ALLAY_AMBIENT_WITHOUT_ITEM; case CORNETEIRO -> SoundEvents.PILLAGER_AMBIENT; case BADALO -> SoundEvents.IRON_GOLEM_STEP; case FIANDEIRA -> SoundEvents.SPIDER_AMBIENT; case ESCUDEIRO -> SoundEvents.CHAIN_STEP; case VITRALHO -> SoundEvents.GLASS_STEP; case CEIFADOR -> SoundEvents.SOUL_ESCAPE.value(); case TOUPEIRA -> SoundEvents.SNIFFER_SCENTING; };
    }
    @Override protected SoundEvent getHurtSound(DamageSource d) { return switch (tipo) { case ESTILHACO, VITRALHO -> SoundEvents.GLASS_HIT; case BADALO, ESCUDEIRO -> SoundEvents.IRON_GOLEM_HURT; case LAMPARINO -> SoundEvents.LANTERN_HIT; default -> SoundEvents.ZOMBIE_VILLAGER_HURT; }; }
    @Override protected SoundEvent getDeathSound() { return switch (tipo) { case ESTILHACO, VITRALHO -> SoundEvents.GLASS_BREAK; case BADALO, ESCUDEIRO -> SoundEvents.IRON_GOLEM_DEATH; case LAMPARINO -> SoundEvents.LANTERN_BREAK; default -> SoundEvents.SILVERFISH_DEATH; }; }
    @Override public float getVoicePitch() { return super.getVoicePitch() * 0.75f; }
}
