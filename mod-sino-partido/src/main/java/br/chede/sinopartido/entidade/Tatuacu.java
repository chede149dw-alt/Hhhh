package br.chede.sinopartido.entidade;

import br.chede.sinopartido.combate.Combate;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.network.syncher.EntityDataAccessor;
import net.minecraft.network.syncher.EntityDataSerializers;
import net.minecraft.network.syncher.SynchedEntityData;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.entity.*;
import net.minecraft.world.entity.ai.attributes.AttributeSupplier;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.ai.goal.*;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.Vec3;
import org.jetbrains.annotations.Nullable;

/** Montaria: um tatu gigante. Correndo (tecla de corrida) ele vira bola e atropela inimigos. */
public class Tatuacu extends TamableAnimal implements PlayerRideable {
    private static final EntityDataAccessor<Boolean> ROLANDO = SynchedEntityData.defineId(Tatuacu.class, EntityDataSerializers.BOOLEAN);

    public Tatuacu(EntityType<? extends TamableAnimal> t, Level l) { super(t, l); setPersistenceRequired(); }

    public static AttributeSupplier.Builder atributos() {
        return Mob.createMobAttributes().add(Attributes.MAX_HEALTH, 60).add(Attributes.MOVEMENT_SPEED, 0.28).add(Attributes.ARMOR, 12).add(Attributes.STEP_HEIGHT, 1.2).add(Attributes.KNOCKBACK_RESISTANCE, 0.8).add(Attributes.SAFE_FALL_DISTANCE, 8);
    }

    @Override protected void defineSynchedData(SynchedEntityData.Builder b) { super.defineSynchedData(b); b.define(ROLANDO, false); }
    public boolean rolando() { return entityData.get(ROLANDO); }

    @Override protected void registerGoals() {
        goalSelector.addGoal(0, new FloatGoal(this));
        goalSelector.addGoal(3, new FollowOwnerGoal(this, 1.2, 9, 3));
        goalSelector.addGoal(5, new WaterAvoidingRandomStrollGoal(this, 0.8));
        goalSelector.addGoal(6, new LookAtPlayerGoal(this, Player.class, 6));
    }

    @Override public InteractionResult mobInteract(Player p, InteractionHand m) {
        ItemStack s = p.getItemInHand(m);
        if (isFood(s) && getHealth() < getMaxHealth()) { if (!level().isClientSide) { s.consume(1, p); heal(12); } return InteractionResult.sidedSuccess(level().isClientSide); }
        if (isOwnedBy(p) && !isVehicle() && !p.isSecondaryUseActive()) { if (!level().isClientSide) p.startRiding(this); return InteractionResult.sidedSuccess(level().isClientSide); }
        return InteractionResult.PASS;
    }

    @Override public @Nullable LivingEntity getControllingPassenger() { return getFirstPassenger() instanceof Player p ? p : super.getControllingPassenger(); }

    @Override protected void tickRidden(Player p, Vec3 v) {
        super.tickRidden(p, v);
        setRot(p.getYRot(), p.getXRot() * 0.3f);
        yRotO = yBodyRot = yHeadRot = getYRot();
    }

    @Override protected Vec3 getRiddenInput(Player p, Vec3 v) { return new Vec3(p.xxa * 0.4, 0, p.zza > 0 ? p.zza : p.zza * 0.4); }
    @Override protected float getRiddenSpeed(Player p) { return (float) getAttributeValue(Attributes.MOVEMENT_SPEED) * (p.isSprinting() ? 1.75f : 1f); }

    @Override public void tick() {
        super.tick();
        if (!(level() instanceof ServerLevel l)) return;
        LivingEntity p = getControllingPassenger();
        boolean r = p != null && p.isSprinting();
        if (r != rolando()) entityData.set(ROLANDO, r);
        if (!r) return;
        if (tickCount % 3 == 0) l.sendParticles(ParticleTypes.CAMPFIRE_COSY_SMOKE, getX(), getY() + 0.2, getZ(), 1, 0.3, 0, 0.3, 0.01);
        for (LivingEntity v : l.getEntitiesOfClass(LivingEntity.class, getBoundingBox().inflate(0.6), v -> v instanceof net.minecraft.world.entity.monster.Enemy && v.invulnerableTime <= 10)) { v.hurt(damageSources().mobAttack(p), 8); Combate.empurrar(this, v, 1.3); }
    }

    @Override public boolean isFood(ItemStack s) { return s.is(net.minecraft.world.item.Items.SWEET_BERRIES) || s.is(net.minecraft.world.item.Items.MELON_SLICE) || s.is(net.minecraft.world.item.Items.APPLE); }
    @Override public boolean hurt(DamageSource s, float q) { return !(s.getEntity() != null && s.getEntity() == getOwner()) && super.hurt(s, q); }
    @Override public @Nullable AgeableMob getBreedOffspring(ServerLevel l, AgeableMob o) { return null; }
    @Override protected @Nullable SoundEvent getAmbientSound() { return SoundEvents.ARMADILLO_AMBIENT; }
    @Override protected @Nullable SoundEvent getHurtSound(DamageSource d) { return SoundEvents.ARMADILLO_HURT; }
    @Override protected @Nullable SoundEvent getDeathSound() { return SoundEvents.ARMADILLO_DEATH; }
    @Override public float getVoicePitch() { return 0.6f; }
}
