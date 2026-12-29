package br.chede.sinopartido.entidade;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.core.Dados;
import br.chede.sinopartido.core.Progresso;
import br.chede.sinopartido.magia.Fx;
import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.network.syncher.EntityDataAccessor;
import net.minecraft.network.syncher.EntityDataSerializers;
import net.minecraft.network.syncher.SynchedEntityData;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.tags.FluidTags;
import net.minecraft.tags.ItemTags;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.*;
import net.minecraft.world.entity.ai.attributes.AttributeSupplier;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.ai.goal.*;
import net.minecraft.world.entity.ai.goal.target.*;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.LevelReader;
import net.minecraft.world.level.material.FluidState;
import net.minecraft.world.phys.Vec3;
import org.jetbrains.annotations.Nullable;

/** Harpia-Trovão (voa), Boto-Lume (nada) e Cervo do Veio (salta e corre sobre a água). A doma pede calma e a comida certa. */
public class Fera extends TamableAnimal implements PlayerRideable, PlayerRideableJumping {
    private static final EntityDataAccessor<Integer> CONFIANCA = SynchedEntityData.defineId(Fera.class, EntityDataSerializers.INT);
    public final TipoFera tipo; private int paciencia; private float salto;

    public Fera(EntityType<? extends TamableAnimal> t, Level l, TipoFera tipo) {
        super(t, l); this.tipo = tipo; if (!l.isClientSide) objetivos();
        if (tipo == TipoFera.BOTO) setPathfindingMalus(net.minecraft.world.level.pathfinder.PathType.WATER, 0);
    }
    public static AttributeSupplier.Builder atributos(TipoFera t) { return Mob.createMobAttributes().add(Attributes.MAX_HEALTH, t.vida).add(Attributes.MOVEMENT_SPEED, t.vel).add(Attributes.ATTACK_DAMAGE, t.dano).add(Attributes.FOLLOW_RANGE, 24).add(Attributes.ARMOR, 4).add(Attributes.STEP_HEIGHT, 1.2).add(Attributes.JUMP_STRENGTH, 0.95).add(Attributes.SAFE_FALL_DISTANCE, 24).add(Attributes.WATER_MOVEMENT_EFFICIENCY, t == TipoFera.BOTO ? 1 : 0); }
    @Override protected void defineSynchedData(SynchedEntityData.Builder b) { super.defineSynchedData(b); b.define(CONFIANCA, 0); }
    public int confianca() { return entityData.get(CONFIANCA); }

    private void objetivos() {
        if (tipo != TipoFera.BOTO) goalSelector.addGoal(0, new FloatGoal(this));
        goalSelector.addGoal(1, new SitWhenOrderedToGoal(this));
        goalSelector.addGoal(2, new AvoidEntityGoal<>(this, Player.class, 9, 1.1, 1.5, p -> !isTame() && !p.isShiftKeyDown() && !isFood(p.getMainHandItem())));
        goalSelector.addGoal(3, new MeleeAttackGoal(this, 1.4, true)); goalSelector.addGoal(4, tipo == TipoFera.BOTO ? new SeguirNadando() : new FollowOwnerGoal(this, 1.3, 9, 4));
        goalSelector.addGoal(6, tipo == TipoFera.BOTO ? new RandomSwimmingGoal(this, 1, 20) : new WaterAvoidingRandomStrollGoal(this, 0.8)); goalSelector.addGoal(7, new LookAtPlayerGoal(this, Player.class, 8));
        targetSelector.addGoal(1, new OwnerHurtByTargetGoal(this)); targetSelector.addGoal(2, new OwnerHurtTargetGoal(this));
    }
    @Override protected net.minecraft.world.entity.ai.navigation.PathNavigation createNavigation(Level l) { return getType() == Registros.FERAS.get(TipoFera.BOTO) ? new net.minecraft.world.entity.ai.navigation.AmphibiousPathNavigation(this, l) : super.createNavigation(l); }
    @Override public boolean wantsToAttack(LivingEntity a, LivingEntity dono) { return !(a instanceof Companheiro) && !(a instanceof Morador) && !(a instanceof TamableAnimal t && t.isTame()) && !(a instanceof Player); }

    /** O Boto não anda atrás do dono em terra; dentro da água, nada até ele. */
    private class SeguirNadando extends Goal {
        SeguirNadando() { setFlags(java.util.EnumSet.of(Flag.MOVE)); }
        @Override public boolean canUse() { LivingEntity o = getOwner(); return o != null && isInWater() && !isOrderedToSit() && !isVehicle() && distanceToSqr(o) > 36 && (o.isInWater() || distanceToSqr(o) > 100); }
        @Override public boolean requiresUpdateEveryTick() { return true; }
        @Override public void tick() { LivingEntity o = getOwner(); if (o == null) return; Vec3 v = o.position().subtract(position()).normalize(); setDeltaMovement(getDeltaMovement().add(v.x * 0.045, level().getFluidState(blockPosition().above()).is(FluidTags.WATER) || v.y < 0 ? v.y * 0.045 : 0, v.z * 0.045)); setYRot((float) Math.toDegrees(Math.atan2(-v.x, v.z))); yBodyRot = getYRot(); }
    }

    @Override public boolean isFood(ItemStack s) { return switch (tipo) { case HARPIA -> s.is(ItemTags.MEAT) || s.is(Items.RABBIT); case BOTO -> s.is(ItemTags.FISHES); case CERVO -> s.is(Registros.ESTILHACO_VEIO) || s.is(Items.GOLDEN_CARROT) || s.is(Items.GLOW_BERRIES); }; }

    @Override public InteractionResult mobInteract(Player p, InteractionHand m) {
        ItemStack s = p.getItemInHand(m); if (m != InteractionHand.MAIN_HAND) return InteractionResult.PASS;
        if (level().isClientSide) return isFood(s) || isOwnedBy(p) ? InteractionResult.SUCCESS : InteractionResult.PASS;
        if (!isTame()) { if (!isFood(s)) return InteractionResult.PASS; alimentar((ServerPlayer) p, s); return InteractionResult.SUCCESS; }
        if (!isOwnedBy(p)) return InteractionResult.PASS;
        if (isFood(s) && getHealth() < getMaxHealth()) { s.consume(1, p); heal(10); playSound(SoundEvents.GENERIC_EAT, 1f, 1f); return InteractionResult.SUCCESS; }
        if (p.isSecondaryUseActive()) { setOrderedToSit(!isOrderedToSit()); navigation.stop(); return InteractionResult.SUCCESS; }
        if (!isVehicle()) { setOrderedToSit(false); p.startRiding(this); } return InteractionResult.SUCCESS;
    }

    /** Cada refeição rende mais confiança se a pessoa chega devagar, mas a fera precisa de um tempo para mastigar. */
    public void alimentar(ServerPlayer p, ItemStack s) {
        if (paciencia > 0) { p.displayClientMessage(Component.translatable("msg.sinopartido.doma_calma"), true); return; }
        s.consume(1, p); paciencia = 50; playSound(SoundEvents.GENERIC_EAT, 1f, 1f); int n = (p.isShiftKeyDown() ? 26 : 13) + random.nextInt(8) - (tipo == TipoFera.CERVO ? 6 : 0); entityData.set(CONFIANCA, Math.min(100, confianca() + n)); ServerLevel l = (ServerLevel) level();
        Fx.nuvem(l, ParticleTypes.HEART, position().add(0, getBbHeight(), 0), 3, 0.4, 0.02);
        if (confianca() < 100) { p.displayClientMessage(Component.translatable("msg.sinopartido.doma", getName(), confianca()), true); return; }
        tame(p); setPersistenceRequired(); navigation.stop(); setTarget(null); Fx.coluna(l, position(), 3, tipo.cor2, 60); playSound(Registros.SOM_NIVEL, 1f, 1.2f); p.sendSystemMessage(Component.translatable("msg.sinopartido.domada." + tipo.id).withStyle(ChatFormatting.GOLD));
        if (!p.getInventory().contains(new ItemStack(Registros.APITO_OSSO)) && p.getInventory().countItem(Registros.APITO_OSSO) == 0) p.getInventory().placeItemBackInInventory(new ItemStack(Registros.APITO_OSSO));
    }

    // ---------------------------------------------------------------- montaria
    @Override public @Nullable LivingEntity getControllingPassenger() { return isTame() && getFirstPassenger() instanceof Player p ? p : super.getControllingPassenger(); }
    @Override protected void tickRidden(Player p, Vec3 v) {
        super.tickRidden(p, v); setRot(p.getYRot(), p.getXRot() * 0.5f); yRotO = yBodyRot = yHeadRot = getYRot();
        if (tipo == TipoFera.CERVO && salto > 0 && (onGround() || pisaNaAgua())) { Vec3 d = getDeltaMovement(), f = Vec3.directionFromRotation(0, getYRot()).scale(p.zza > 0 ? 0.55 * salto : 0); setDeltaMovement(d.x + f.x, 0.55 + 0.75 * salto, d.z + f.z); hasImpulse = true; }
        salto = 0;
    }
    @Override protected Vec3 getRiddenInput(Player p, Vec3 v) { return new Vec3(p.xxa * 0.5, 0, p.zza > 0 ? p.zza : p.zza * 0.35); }
    @Override protected float getRiddenSpeed(Player p) { return (float) getAttributeValue(Attributes.MOVEMENT_SPEED) * (p.isSprinting() ? 1.3f : 0.95f); }

    @Override public void travel(Vec3 v) {
        LivingEntity c = getControllingPassenger();
        if (c instanceof Player p && isControlledByLocalInstance() && tipo == TipoFera.HARPIA) { // voa para onde se olha; parada, desce devagar
            Vec3 olhar = p.getLookAngle(), alvo = p.zza > 0 ? olhar.scale(p.isSprinting() ? 0.95 : 0.62) : p.zza < 0 ? new Vec3(-olhar.x * 0.2, 0.05, -olhar.z * 0.2) : new Vec3(0, onGround() ? 0 : -0.06, 0);
            setDeltaMovement(getDeltaMovement().scale(0.88).add(alvo.scale(0.12))); move(MoverType.SELF, getDeltaMovement()); resetFallDistance(); calculateEntityAnimation(true); return;
        }
        if (isControlledByLocalInstance() && tipo == TipoFera.BOTO && isInWater()) {
            if (c instanceof Player p) { Vec3 a = p.zza > 0 ? p.getLookAngle().scale(p.isSprinting() ? 0.85 : 0.55) : new Vec3(0, 0.01, 0); setDeltaMovement(getDeltaMovement().scale(0.86).add(a.scale(0.14))); }
            else { moveRelative(0.05f, v); setDeltaMovement(getDeltaMovement().scale(0.9)); if (getTarget() == null && !isTame()) setDeltaMovement(getDeltaMovement().add(0, -0.004, 0)); }
            move(MoverType.SELF, getDeltaMovement()); calculateEntityAnimation(true); return;
        }
        super.travel(v);
    }
    private boolean pisaNaAgua() { return tipo == TipoFera.CERVO && level().getFluidState(BlockPos.containing(position().add(0, -0.1, 0))).is(FluidTags.WATER); }
    @Override public boolean canStandOnFluid(FluidState f) { return tipo == TipoFera.CERVO && f.is(FluidTags.WATER); }
    @Override public void onPlayerJump(int f) { if (tipo == TipoFera.CERVO) salto = f >= 90 ? 1 : 0.4f + 0.4f * f / 90f; }
    @Override public boolean canJump() { return tipo == TipoFera.CERVO && isTame(); }
    @Override public void handleStartJump(int f) { playSound(SoundEvents.GOAT_LONG_JUMP, 0.8f, 1f); }
    @Override public void handleStopJump() { }

    @Override public void tick() {
        boolean voando = tipo == TipoFera.HARPIA && isVehicle(); if (isNoGravity() != voando) setNoGravity(voando);
        super.tick(); if (paciencia > 0) paciencia--;
        if (!(level() instanceof ServerLevel l)) return;
        if (!isTame() && confianca() > 0 && tickCount % 200 == 0) entityData.set(CONFIANCA, Math.max(0, confianca() - 3));
        if (!(getFirstPassenger() instanceof ServerPlayer j)) return;
        j.resetFallDistance();
        if (tipo == TipoFera.BOTO && tickCount % 20 == 0) j.addEffect(new MobEffectInstance(MobEffects.WATER_BREATHING, 60, 0, true, false, false));
        if (tipo == TipoFera.CERVO && tickCount % 20 == 0) { Dados d = Progresso.de(j); d.veio = Math.min(100, d.veio + 0.8f); }
        if (tipo == TipoFera.HARPIA && tickCount % 4 == 0) { double q = getDeltaMovement().length(); for (LivingEntity v : l.getEntitiesOfClass(LivingEntity.class, getBoundingBox().inflate(1), e -> e instanceof net.minecraft.world.entity.monster.Enemy && e.invulnerableTime <= 10)) { v.hurt(damageSources().mobAttack(j), 9); Fx.linha(l, position(), v.getBoundingBox().getCenter(), 0x8FD0FF, 14); br.chede.sinopartido.combate.Combate.empurrar(this, v, 1.2); } }
    }
    @Override public void aiStep() {
        super.aiStep(); if (!level().isClientSide) return;
        if (tipo == TipoFera.CERVO && random.nextInt(4) == 0) level().addParticle(ParticleTypes.GLOW, getRandomX(0.6), getY() + getBbHeight(), getRandomZ(0.6), 0, 0.02, 0);
        if (tipo == TipoFera.BOTO && isInWater() && random.nextInt(3) == 0) level().addParticle(ParticleTypes.BUBBLE, getRandomX(0.6), getRandomY(), getRandomZ(0.6), 0, 0.05, 0);
    }

    @Override public boolean isPushedByFluid() { return tipo != TipoFera.BOTO; }
    @Override public boolean checkSpawnObstruction(LevelReader l) { return tipo == TipoFera.BOTO ? l.isUnobstructed(this) : super.checkSpawnObstruction(l); }
    @Override public boolean dismountsUnderwater() { return false; }
    @Override public boolean causeFallDamage(float a, float b, DamageSource s) { return tipo != TipoFera.HARPIA && super.causeFallDamage(a, b, s); }
    @Override public boolean hurt(DamageSource s, float q) { if (s.getEntity() != null && s.getEntity() == getOwner()) return false; boolean r = super.hurt(s, q); if (r && !isTame() && !level().isClientSide) entityData.set(CONFIANCA, 0); return r; }
    @Override public boolean removeWhenFarAway(double d) { return !isTame() && !isPersistenceRequired() && tickCount > 2400; }
    @Override public @Nullable AgeableMob getBreedOffspring(ServerLevel l, AgeableMob o) { return null; }
    @Override public boolean canMate(net.minecraft.world.entity.animal.Animal a) { return false; }
    @Override public void addAdditionalSaveData(CompoundTag t) { super.addAdditionalSaveData(t); t.putInt("confianca", confianca()); }
    @Override public void readAdditionalSaveData(CompoundTag t) { super.readAdditionalSaveData(t); entityData.set(CONFIANCA, t.getInt("confianca")); }
    @Override protected @Nullable SoundEvent getAmbientSound() { return switch (tipo) { case HARPIA -> SoundEvents.PARROT_AMBIENT; case BOTO -> SoundEvents.DOLPHIN_AMBIENT; case CERVO -> SoundEvents.AMETHYST_BLOCK_CHIME; }; }
    @Override protected @Nullable SoundEvent getHurtSound(DamageSource d) { return switch (tipo) { case HARPIA -> SoundEvents.PARROT_HURT; case BOTO -> SoundEvents.DOLPHIN_HURT; case CERVO -> SoundEvents.HORSE_HURT; }; }
    @Override protected @Nullable SoundEvent getDeathSound() { return switch (tipo) { case HARPIA -> SoundEvents.PARROT_DEATH; case BOTO -> SoundEvents.DOLPHIN_DEATH; case CERVO -> SoundEvents.HORSE_DEATH; }; }
    @Override public float getVoicePitch() { return tipo == TipoFera.HARPIA ? 0.5f : 0.9f; }

    public static boolean podeNascer(EntityType<? extends Mob> t, LevelReader l, MobSpawnType m, BlockPos p, net.minecraft.util.RandomSource r) {
        if (t == Registros.FERAS.get(TipoFera.BOTO)) return l.getFluidState(p).is(FluidTags.WATER) && l.getFluidState(p.above()).is(FluidTags.WATER);
        return l.getBlockState(p.below()).isFaceSturdy(l, p.below(), net.minecraft.core.Direction.UP) && l.getFluidState(p).isEmpty() && l.getRawBrightness(p, 0) > (t == Registros.FERAS.get(TipoFera.CERVO) ? 3 : 7);
    }
}
