package br.chede.sinopartido.entidade;

import br.chede.sinopartido.SinoPartido;
import br.chede.sinopartido.magia.Fx;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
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
import net.minecraft.world.entity.ai.attributes.AttributeModifier;
import net.minecraft.world.entity.ai.attributes.AttributeSupplier;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.ai.goal.*;
import net.minecraft.world.entity.ai.goal.target.*;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.Vec3;
import org.jetbrains.annotations.Nullable;

/** Onça-Brasa: nasce filhote, cresce com carne e batalhas, luta ao lado do dono e vira montaria quando adulta. */
public class Onca extends TamableAnimal implements PlayerRideable {
    private static final EntityDataAccessor<Integer> CRESCIDA = SynchedEntityData.defineId(Onca.class, EntityDataSerializers.INT);
    public static final int ADULTA = 100;
    public Onca(EntityType<? extends TamableAnimal> t, Level l) { super(t, l); setPersistenceRequired(); }
    public static AttributeSupplier.Builder atributos() { return Mob.createMobAttributes().add(Attributes.MAX_HEALTH, 50).add(Attributes.MOVEMENT_SPEED, 0.32).add(Attributes.ATTACK_DAMAGE, 8).add(Attributes.FOLLOW_RANGE, 24).add(Attributes.ARMOR, 4).add(Attributes.STEP_HEIGHT, 1.2).add(Attributes.SAFE_FALL_DISTANCE, 10); }
    @Override protected void defineSynchedData(SynchedEntityData.Builder b) { super.defineSynchedData(b); b.define(CRESCIDA, 0); }
    public int crescida() { return entityData.get(CRESCIDA); }
    public boolean adulta() { return crescida() >= ADULTA; }

    public void crescer(int n) {
        boolean antes = adulta(); entityData.set(CRESCIDA, Math.clamp(crescida() + n, 0, ADULTA)); double f = (ADULTA - crescida()) / 100.0;
        for (var p : java.util.List.of(new Object[]{Attributes.SCALE, -0.6}, new Object[]{Attributes.MAX_HEALTH, -0.65}, new Object[]{Attributes.ATTACK_DAMAGE, -0.6})) { @SuppressWarnings("unchecked") var i = getAttribute((net.minecraft.core.Holder<net.minecraft.world.entity.ai.attributes.Attribute>) p[0]); if (i == null) continue; i.removeModifier(SinoPartido.id("filhote")); if (f > 0) i.addPermanentModifier(new AttributeModifier(SinoPartido.id("filhote"), (double) p[1] * f, AttributeModifier.Operation.ADD_MULTIPLIED_TOTAL)); }
        if (n >= 0) heal(6);
        if (getHealth() > getMaxHealth()) setHealth(getMaxHealth());
        if (!antes && adulta() && level() instanceof ServerLevel l) { Fx.coluna(l, position(), 3, 0xFF8A3A, 50); if (getOwner() instanceof Player p) p.displayClientMessage(Component.translatable("msg.sinopartido.onca_adulta"), false); }
    }

    @Override protected void registerGoals() {
        goalSelector.addGoal(0, new FloatGoal(this)); goalSelector.addGoal(1, new SitWhenOrderedToGoal(this)); goalSelector.addGoal(2, new LeapAtTargetGoal(this, 0.42f)); goalSelector.addGoal(3, new MeleeAttackGoal(this, 1.35, true));
        goalSelector.addGoal(4, new FollowOwnerGoal(this, 1.25, 8, 3)); goalSelector.addGoal(6, new WaterAvoidingRandomStrollGoal(this, 0.8)); goalSelector.addGoal(7, new LookAtPlayerGoal(this, Player.class, 7));
        targetSelector.addGoal(1, new OwnerHurtByTargetGoal(this)); targetSelector.addGoal(2, new OwnerHurtTargetGoal(this)); targetSelector.addGoal(3, new HurtByTargetGoal(this));
    }
    @Override public boolean wantsToAttack(LivingEntity a, LivingEntity dono) { return !(a instanceof Companheiro) && !(a instanceof Tatuacu) && !(a instanceof Morador) && !(a instanceof TamableAnimal t && t.isTame()) && !(a instanceof Player); }

    @Override public InteractionResult mobInteract(Player p, InteractionHand m) {
        ItemStack s = p.getItemInHand(m);
        if (!isOwnedBy(p)) return InteractionResult.PASS;
        if (level().isClientSide) return InteractionResult.SUCCESS;
        if (isFood(s)) { s.consume(1, p); crescer(8); playSound(SoundEvents.CAT_EAT, 1f, 0.7f); p.displayClientMessage(Component.translatable("msg.sinopartido.onca_cresce", crescida()), true); return InteractionResult.SUCCESS; }
        if (p.isSecondaryUseActive()) { setOrderedToSit(!isOrderedToSit()); navigation.stop(); return InteractionResult.SUCCESS; }
        if (adulta() && !isVehicle()) { setOrderedToSit(false); p.startRiding(this); }
        return InteractionResult.SUCCESS;
    }

    @Override public boolean doHurtTarget(Entity e) { boolean r = super.doHurtTarget(e); if (r) { e.igniteForSeconds(4); playSound(SoundEvents.CAT_HISS, 1f, 0.6f); if (e instanceof LivingEntity v && !v.isAlive() && getOwner() instanceof net.minecraft.server.level.ServerPlayer j) { crescer(2); br.chede.sinopartido.core.Progresso.ganharXp(j, br.chede.sinopartido.core.Progresso.xpDe(v)); } } return r; }
    @Override public void aiStep() { super.aiStep(); if (level().isClientSide && random.nextInt(3) == 0) level().addParticle(ParticleTypes.FLAME, getRandomX(0.6), getY() + getBbHeight() * 0.9, getRandomZ(0.6), 0, 0.03, 0); }
    @Override public @Nullable LivingEntity getControllingPassenger() { return getFirstPassenger() instanceof Player p ? p : super.getControllingPassenger(); }
    @Override protected void tickRidden(Player p, Vec3 v) { super.tickRidden(p, v); setRot(p.getYRot(), p.getXRot() * 0.4f); yRotO = yBodyRot = yHeadRot = getYRot(); }
    @Override protected Vec3 getRiddenInput(Player p, Vec3 v) { return new Vec3(p.xxa * 0.5, 0, p.zza > 0 ? p.zza : p.zza * 0.4); }
    @Override protected float getRiddenSpeed(Player p) { return (float) getAttributeValue(Attributes.MOVEMENT_SPEED) * (p.isSprinting() ? 1.35f : 0.95f); }
    @Override public boolean isFood(ItemStack s) { return s.is(net.minecraft.tags.ItemTags.MEAT); }
    @Override public boolean hurt(DamageSource s, float q) { return !(s.getEntity() != null && s.getEntity() == getOwner()) && super.hurt(s, q); }
    @Override public @Nullable AgeableMob getBreedOffspring(ServerLevel l, AgeableMob o) { return null; }
    @Override public boolean canMate(net.minecraft.world.entity.animal.Animal a) { return false; }
    @Override public void addAdditionalSaveData(CompoundTag t) { super.addAdditionalSaveData(t); t.putInt("crescida", crescida()); }
    @Override public void readAdditionalSaveData(CompoundTag t) { super.readAdditionalSaveData(t); entityData.set(CRESCIDA, t.getInt("crescida")); }
    @Override protected @Nullable SoundEvent getAmbientSound() { return SoundEvents.OCELOT_AMBIENT; }
    @Override protected @Nullable SoundEvent getHurtSound(DamageSource d) { return SoundEvents.OCELOT_HURT; }
    @Override protected @Nullable SoundEvent getDeathSound() { return SoundEvents.OCELOT_DEATH; }
    @Override public float getVoicePitch() { return adulta() ? 0.55f : 1.1f; }
}
