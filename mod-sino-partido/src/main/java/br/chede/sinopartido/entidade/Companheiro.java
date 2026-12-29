package br.chede.sinopartido.entidade;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.SinoPartido;
import br.chede.sinopartido.combate.Combate;
import br.chede.sinopartido.core.*;
import br.chede.sinopartido.magia.Fx;
import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.component.DataComponents;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.network.syncher.EntityDataAccessor;
import net.minecraft.network.syncher.EntityDataSerializers;
import net.minecraft.network.syncher.SynchedEntityData;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.tags.DamageTypeTags;
import net.minecraft.tags.ItemTags;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.entity.*;
import net.minecraft.world.entity.ai.attributes.AttributeModifier;
import net.minecraft.world.entity.ai.attributes.AttributeSupplier;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.ai.goal.*;
import net.minecraft.world.entity.monster.Creeper;
import net.minecraft.world.entity.monster.Enemy;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ArmorItem;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.Vec3;
import org.jetbrains.annotations.Nullable;

import java.util.EnumSet;
import java.util.Optional;
import java.util.UUID;

/**
 * Companheiro de jornada. Começa cativo numa caravana de grilhões; pago o resgate (ou vencido o
 * carcereiro) fica livre e escolhe seguir quem o soltou. Nunca morre: cai ferido e se levanta.
 */
public class Companheiro extends PathfinderMob implements Conversavel {
    public enum Papel { LAMINA, LANCA, ARCO, CURA; public String id() { return name().toLowerCase(java.util.Locale.ROOT); } }
    public static final int SEGUIR = 0, GUARDAR = 1, ESPERAR = 2;
    private static final String[][] NOMES = {
            {"Aurélio", "Benta", "Caetano", "Dalva", "Elói", "Firmina"}, {"Anauê", "Capim", "Rubra", "Sorro", "Tição", "Vereda"},
            {"Bigorna", "Cascalho", "Dorna", "Granito", "Marreta", "Quina"}, {"Anil", "Brisa", "Cobalto", "Penacho", "Rubi", "Urucum"},
            {"Aguapé", "Barranco", "Lodo", "Juncal", "Remanso", "Vazante"}};
    private static final EntityDataAccessor<Integer> ESPECIE = SynchedEntityData.defineId(Companheiro.class, EntityDataSerializers.INT);
    private static final EntityDataAccessor<Integer> PAPEL = SynchedEntityData.defineId(Companheiro.class, EntityDataSerializers.INT);
    private static final EntityDataAccessor<Integer> NIVEL = SynchedEntityData.defineId(Companheiro.class, EntityDataSerializers.INT);
    private static final EntityDataAccessor<Integer> VAR = SynchedEntityData.defineId(Companheiro.class, EntityDataSerializers.INT);
    private static final EntityDataAccessor<Boolean> CATIVO = SynchedEntityData.defineId(Companheiro.class, EntityDataSerializers.BOOLEAN);
    private static final EntityDataAccessor<Boolean> FERIDO = SynchedEntityData.defineId(Companheiro.class, EntityDataSerializers.BOOLEAN);
    private static final EntityDataAccessor<Optional<UUID>> DONO = SynchedEntityData.defineId(Companheiro.class, EntityDataSerializers.OPTIONAL_UUID);

    private int xp, lealdade = 20, modo, tempoFerido, recargaGolpe;
    private BlockPos posto = BlockPos.ZERO;

    public Companheiro(EntityType<? extends PathfinderMob> t, Level l) {
        super(t, l);
        setPersistenceRequired();
        for (EquipmentSlot s : EquipmentSlot.values()) setDropChance(s, 0);
    }

    public static AttributeSupplier.Builder atributos() {
        return Mob.createMobAttributes().add(Attributes.MAX_HEALTH, 24).add(Attributes.MOVEMENT_SPEED, 0.31).add(Attributes.ATTACK_DAMAGE, 3).add(Attributes.FOLLOW_RANGE, 32).add(Attributes.ARMOR, 1).add(Attributes.STEP_HEIGHT, 1);
    }

    @Override protected void defineSynchedData(SynchedEntityData.Builder b) {
        super.defineSynchedData(b);
        b.define(ESPECIE, 0); b.define(PAPEL, 0); b.define(NIVEL, 1); b.define(VAR, 0); b.define(CATIVO, false); b.define(FERIDO, false); b.define(DONO, Optional.empty());
    }

    public Especie especie() { return Especie.de(entityData.get(ESPECIE)); }
    public Papel papel() { return Papel.values()[Math.floorMod(entityData.get(PAPEL), 4)]; }
    public int nivel() { return entityData.get(NIVEL); }
    public int variacao() { return entityData.get(VAR); }
    public boolean cativo() { return entityData.get(CATIVO); }
    public boolean ferido() { return entityData.get(FERIDO); }
    public @Nullable UUID donoId() { return entityData.get(DONO).orElse(null); }
    public @Nullable Player dono() { UUID u = donoId(); return u == null ? null : level().getPlayerByUUID(u); }
    public int resgate() { return 14 + nivel() * 5; }

    public Companheiro configurar(Especie e, Papel p, int nivel, boolean cativo) {
        entityData.set(ESPECIE, e.ordinal()); entityData.set(PAPEL, p.ordinal()); entityData.set(NIVEL, nivel); entityData.set(VAR, random.nextInt(2)); entityData.set(CATIVO, cativo);
        String[] n = NOMES[e.ordinal()];
        setCustomName(Component.literal(n[random.nextInt(n.length)]));
        atualizar(); setHealth(getMaxHealth());
        if (!cativo) armar();
        return this;
    }

    private void armar() {
        if (getMainHandItem().isEmpty()) setItemSlot(EquipmentSlot.MAINHAND, new ItemStack(switch (papel()) { case LAMINA -> Items.STONE_SWORD; case LANCA -> Items.TRIDENT; case ARCO -> Items.BOW; case CURA -> Items.BLAZE_ROD; }));
    }

    private void atualizar() {
        int n = nivel() - 1;
        m(Attributes.MAX_HEALTH, "c_vida", n * 2.2 + especie().vida + (papel() == Papel.LANCA ? 8 : 0), AttributeModifier.Operation.ADD_VALUE);
        m(Attributes.ATTACK_DAMAGE, "c_dano", n * 0.45 + especie().dano, AttributeModifier.Operation.ADD_VALUE);
        m(Attributes.ARMOR, "c_arm", especie().armadura + n * 0.15, AttributeModifier.Operation.ADD_VALUE);
        m(Attributes.MOVEMENT_SPEED, "c_vel", especie().velocidade, AttributeModifier.Operation.ADD_MULTIPLIED_BASE);
    }

    private void m(net.minecraft.core.Holder<net.minecraft.world.entity.ai.attributes.Attribute> a, String id, double v, AttributeModifier.Operation op) {
        var i = getAttribute(a);
        if (i == null) return;
        i.removeModifier(SinoPartido.id(id));
        if (v != 0) i.addPermanentModifier(new AttributeModifier(SinoPartido.id(id), v, op));
    }

    @Override protected void registerGoals() {
        goalSelector.addGoal(0, new FloatGoal(this));
        goalSelector.addGoal(1, new Parado());
        goalSelector.addGoal(2, new Lutar());
        goalSelector.addGoal(4, new Seguir());
        goalSelector.addGoal(6, new WaterAvoidingRandomStrollGoal(this, 0.7) { @Override public boolean canUse() { return modo == GUARDAR && super.canUse(); } });
        goalSelector.addGoal(7, new LookAtPlayerGoal(this, Player.class, 8));
        goalSelector.addGoal(8, new RandomLookAroundGoal(this));
    }

    private class Parado extends Goal {
        Parado() { setFlags(EnumSet.of(Flag.MOVE, Flag.JUMP)); }
        @Override public boolean canUse() { return cativo() || ferido() || modo == ESPERAR && getTarget() == null; }
        @Override public void start() { getNavigation().stop(); }
    }

    private class Seguir extends Goal {
        int r;
        Seguir() { setFlags(EnumSet.of(Flag.MOVE, Flag.LOOK)); }
        @Override public boolean canUse() { Player p = dono(); return modo == SEGUIR && p != null && !p.isSpectator() && distanceToSqr(p) > 25; }
        @Override public boolean canContinueToUse() { Player p = dono(); return modo == SEGUIR && p != null && distanceToSqr(p) > 9; }
        @Override public void stop() { getNavigation().stop(); }
        @Override public void tick() {
            Player p = dono();
            if (p == null || --r > 0) return;
            r = 10;
            getLookControl().setLookAt(p, 10, 30);
            getNavigation().moveTo(p, distanceToSqr(p) > 100 ? 1.45 : 1.1);
        }
    }

    private class Lutar extends Goal {
        int r;
        Lutar() { setFlags(EnumSet.of(Flag.MOVE, Flag.LOOK)); }
        @Override public boolean canUse() { return !cativo() && !ferido() && getTarget() != null && getTarget().isAlive(); }
        @Override public boolean requiresUpdateEveryTick() { return true; }
        @Override public void stop() { getNavigation().stop(); setAggressive(false); }
        @Override public void tick() {
            LivingEntity a = getTarget();
            if (a == null) return;
            setAggressive(true);
            getLookControl().setLookAt(a, 30, 30);
            double d = distanceTo(a) - a.getBbWidth() / 2;
            boolean longe = papel() == Papel.ARCO || papel() == Papel.CURA;
            double alc = longe ? 13 : papel() == Papel.LANCA ? 3.4 : 2.2;
            if (recargaGolpe > 0) recargaGolpe--;
            if (d > alc * (longe ? 0.8 : 0.9) || !hasLineOfSight(a)) { if (--r <= 0) { getNavigation().moveTo(a, 1.25); r = 6; } }
            else if (longe && d < 5) { if (--r <= 0) { Vec3 f = position().add(position().subtract(a.position()).normalize().scale(5)); getNavigation().moveTo(f.x, f.y, f.z, 1.2); r = 8; } }
            else getNavigation().stop();
            if (recargaGolpe > 0 || d > alc || !hasLineOfSight(a)) return;
            swing(InteractionHand.MAIN_HAND);
            float dano = (float) getAttributeValue(Attributes.ATTACK_DAMAGE);
            switch (papel()) {
                case LAMINA -> { golpear(a); recargaGolpe = 15; }
                case LANCA -> { for (LivingEntity v : Combate.emLinha(Companheiro.this, 4, 0.7)) if (v instanceof Enemy) golpear(v); recargaGolpe = 22; }
                case ARCO -> { Vec3 v = a.getBoundingBox().getCenter().subtract(getEyePosition()); Projetil.lancar(Companheiro.this, Projetil.FLECHA, v, 1.9f, dano * 1.1f, 0xE8E0C0); playSound(SoundEvents.ARROW_SHOOT, 1f, 1.1f); recargaGolpe = 26; }
                case CURA -> { Projetil.lancar(Companheiro.this, Projetil.ORBE, a.getBoundingBox().getCenter().subtract(getEyePosition()), 1.1f, dano * 0.8f, 0x8BF0C0); recargaGolpe = 30; }
            }
        }
    }

    /** Usa sempre a arma equipada: o dano dela entra pelo atributo. */
    private void golpear(LivingEntity v) { doHurtTarget(v); }

    @Override protected void customServerAiStep() {
        super.customServerAiStep();
        if (cativo()) { if (tickCount % 90 == 0) playSound(Registros.SOM_CORRENTE, 0.4f, 1f); return; }
        if (ferido()) {
            setTarget(null);
            if (--tempoFerido <= 0) { entityData.set(FERIDO, false); setHealth(getMaxHealth() * 0.6f); Fx.coluna((ServerLevel) level(), position(), 2, 0x8BF0C0, 30); }
            return;
        }
        Player p = dono();
        if (p != null && modo == SEGUIR && distanceToSqr(p) > 28 * 28 && p.onGround()) { teleportTo(p.getX() + random.nextDouble() - 0.5, p.getY(), p.getZ() + random.nextDouble() - 0.5); getNavigation().stop(); setTarget(null); }
        if (tickCount % 8 == 0) alvo(p);
        if (tickCount % 60 == 0 && getTarget() == null) heal(1 + nivel() * 0.1f);
        if (papel() == Papel.CURA && tickCount % 90 == 0) {
            LivingEntity q = p != null && p.getHealth() < p.getMaxHealth() * 0.75f && distanceToSqr(p) < 144 ? p : null;
            if (q == null) for (Companheiro c : level().getEntitiesOfClass(Companheiro.class, getBoundingBox().inflate(10), c -> !c.ferido() && c.getHealth() < c.getMaxHealth() * 0.7f)) { q = c; break; }
            if (q != null) { q.heal(3 + nivel() * 0.35f); swing(InteractionHand.MAIN_HAND); Fx.linha((ServerLevel) level(), getEyePosition(), q.getEyePosition(), 0x8BF0C0, 20); Fx.coluna((ServerLevel) level(), q.position(), 2, 0x8BF0C0, 20); }
        }
    }

    private void alvo(@Nullable Player p) {
        LivingEntity a = getTarget();
        if (a != null && (!a.isAlive() || distanceToSqr(a) > 32 * 32 || p != null && modo == SEGUIR && p.distanceToSqr(a) > 24 * 24)) setTarget(a = null);
        if (a != null) return;
        if (p != null) {
            LivingEntity x = p.getLastHurtByMob(), y = p.getLastHurtMob();
            if (x != null && bom(x) && distanceToSqr(x) < 400) { setTarget(x); return; }
            if (y != null && bom(y) && p.tickCount - p.getLastHurtMobTimestamp() < 100 && distanceToSqr(y) < 400) { setTarget(y); return; }
        }
        LivingEntity z = getLastHurtByMob();
        if (z != null && bom(z)) { setTarget(z); return; }
        setTarget(level().getNearestEntity(level().getEntitiesOfClass(Mob.class, getBoundingBox().inflate(modo == GUARDAR ? 14 : 9), m -> m instanceof Enemy && !(m instanceof Creeper) && bom(m)), net.minecraft.world.entity.ai.targeting.TargetingConditions.forCombat().range(16), this, getX(), getY(), getZ()));
    }

    private boolean bom(LivingEntity v) { return v.isAlive() && v != this && !(v instanceof Player) && !(v instanceof Companheiro) && !(v instanceof Tatuacu) && !(v instanceof Morador m && m.oficio() != Morador.Oficio.CARCEREIRO) && !(v instanceof TamableAnimal t && t.isTame()); }

    // ---------------------------------------------------------------- liberdade, xp e conversa
    public void libertar(ServerPlayer j) {
        if (!cativo()) return;
        entityData.set(CATIVO, false);
        ServerLevel l = (ServerLevel) level();
        playSound(Registros.SOM_CORRENTE, 1.4f, 0.8f); playSound(SoundEvents.CHAIN_BREAK, 1.2f, 0.7f);
        Fx.onda(l, position().add(0, 1, 0), 0.25, 0xF2D35B, 36);
        Fx.nuvem(l, new net.minecraft.core.particles.ItemParticleOption(net.minecraft.core.particles.ParticleTypes.ITEM, new ItemStack(Items.CHAIN)), position().add(0, 1, 0), 24, 0.3, 0.2);
        Dados d = Progresso.de(j);
        d.libertos++; d.sujo = true;
        armar();
        // sai da jaula ao lado de quem o soltou
        teleportTo(j.getX() + 1, j.getY(), j.getZ() + 1);
        Progresso.ganharXp(j, 30);
        falar(j);
    }

    private long meus(ServerPlayer j) {
        long n = 0;
        for (ServerLevel l : j.server.getAllLevels()) n += l.getEntities(Registros.COMPANHEIRO, c -> j.getUUID().equals(c.donoId())).size();
        return n;
    }

    @Override public InteractionResult mobInteract(Player p, InteractionHand m) {
        if (m != InteractionHand.MAIN_HAND) return InteractionResult.PASS;
        if (!(p instanceof ServerPlayer j)) return InteractionResult.SUCCESS;
        ItemStack s = p.getItemInHand(m);
        if (!cativo() && j.getUUID().equals(donoId())) {
            if (s.has(DataComponents.FOOD)) {
                float cura = s.get(DataComponents.FOOD).nutrition();
                s.consume(1, p); heal(cura * 1.5f); lealdade = Math.min(100, lealdade + 2);
                playSound(SoundEvents.GENERIC_EAT, 1f, 1f); Fx.nuvem((ServerLevel) level(), net.minecraft.core.particles.ParticleTypes.HEART, position().add(0, 1.8, 0), 3, 0.3, 0);
                return InteractionResult.SUCCESS;
            }
            EquipmentSlot vaga = s.getItem() instanceof ArmorItem a ? a.getEquipmentSlot() : s.is(ItemTags.SWORDS) || s.is(ItemTags.AXES) || s.is(Items.TRIDENT) || s.is(Items.BOW) ? EquipmentSlot.MAINHAND : null;
            if (vaga != null && !(s.getItem() instanceof br.chede.sinopartido.item.ReliquiaItem)) {
                ItemStack velho = getItemBySlot(vaga).copy();
                setItemSlot(vaga, s.copyWithCount(1)); s.consume(1, p);
                if (!velho.isEmpty()) j.getInventory().placeItemBackInInventory(velho);
                playSound(SoundEvents.ARMOR_EQUIP_IRON.value(), 1f, 1f);
                return InteractionResult.SUCCESS;
            }
        }
        falar(j);
        return InteractionResult.SUCCESS;
    }

    private void falar(ServerPlayer j) {
        Fala f;
        if (cativo()) f = new Fala(Component.translatable("fala.sinopartido.cativo." + especie().id, getName()));
        else if (donoId() == null) f = new Fala(Component.translatable("fala.sinopartido.livre", j.getDisplayName(), getName(), Component.translatable("papel.sinopartido." + papel().id()))).op(1, "jornada").op(2, "partir");
        else if (!j.getUUID().equals(donoId())) f = new Fala(Component.translatable("fala.sinopartido.de_outro"));
        else f = new Fala(Component.translatable("fala.sinopartido.companheiro", getName(), nivel(), especie().nome(), Component.translatable("papel.sinopartido." + papel().id()), (int) getHealth(), (int) getMaxHealth(), lealdade, xp, xpProximo())
                    .append("\n").append(Component.translatable("modo.sinopartido." + modo)))
                    .op(3, "seguir").op(4, "guardar").op(5, "esperar").op(6, "despedir");
        Conversavel.mostrar(j, this, f.op(0, "sair"));
    }

    @Override public void responder(ServerPlayer j, int o) {
        if (o == 0 || cativo()) { Conversavel.fechar(j); return; }
        if (donoId() == null) {
            if (o == 1) {
                if (meus(j) >= Config.ATUAL.maximoDeCompanheiros) { Conversavel.mostrar(j, this, new Fala(Component.translatable("fala.sinopartido.cheio", Config.ATUAL.maximoDeCompanheiros)).op(0, "sair")); return; }
                entityData.set(DONO, Optional.of(j.getUUID())); modo = SEGUIR;
                j.sendSystemMessage(Component.translatable("msg.sinopartido.companheiro", getName()).withStyle(ChatFormatting.GREEN));
                Fx.coluna((ServerLevel) level(), position(), 2, 0xF2D35B, 40);
            } else if (o == 2) { j.getInventory().placeItemBackInInventory(new ItemStack(Registros.ESTILHACO_VEIO, 6)); Progresso.reputacao(j, Reino.de(especie().ordinal() % 4), 8); Fx.nuvem((ServerLevel) level(), net.minecraft.core.particles.ParticleTypes.CLOUD, position().add(0, 1, 0), 16, 0.3, 0.05); discard(); }
            Conversavel.fechar(j);
            return;
        }
        if (!j.getUUID().equals(donoId())) return;
        switch (o) {
            case 3 -> modo = SEGUIR;
            case 4 -> { modo = GUARDAR; posto = blockPosition(); restrictTo(posto, 12); }
            case 5 -> modo = ESPERAR;
            case 6 -> { for (EquipmentSlot s : EquipmentSlot.values()) { ItemStack i = getItemBySlot(s); if (!i.isEmpty()) j.getInventory().placeItemBackInInventory(i.copy()); } Fx.nuvem((ServerLevel) level(), net.minecraft.core.particles.ParticleTypes.CLOUD, position().add(0, 1, 0), 16, 0.3, 0.05); discard(); Conversavel.fechar(j); return; }
            default -> { return; }
        }
        if (modo != GUARDAR) clearRestriction();
        j.displayClientMessage(Component.translatable("modo.sinopartido." + modo), true);
        Conversavel.fechar(j);
    }

    public int xpProximo() { return 30 + nivel() * 18; }

    public void ganharXp(int q) {
        if (cativo() || donoId() == null) return;
        xp += q; lealdade = Math.min(100, lealdade + (random.nextInt(4) == 0 ? 1 : 0));
        while (xp >= xpProximo() && nivel() < Dados.NIVEL_MAX) {
            xp -= xpProximo(); entityData.set(NIVEL, nivel() + 1); atualizar(); setHealth(getMaxHealth());
            Fx.anel((ServerLevel) level(), position().add(0, 0.2, 0), 1, 0xF2D35B, 24); playSound(Registros.SOM_NIVEL, 0.5f, 1.3f);
            if (dono() instanceof ServerPlayer j) j.displayClientMessage(Component.translatable("msg.sinopartido.comp_subiu", getName(), nivel()), true);
        }
    }

    @Override public boolean hurt(DamageSource s, float q) {
        if (!s.is(DamageTypeTags.BYPASSES_INVULNERABILITY)) {
            if (cativo() || ferido()) return false;
            if (s.getEntity() instanceof Player p && (p.getUUID().equals(donoId()) || donoId() == null)) return false;
        }
        return super.hurt(s, q * (1 - lealdade * 0.002f));
    }

    @Override public void die(DamageSource s) {
        if (!level().isClientSide && !s.is(DamageTypeTags.BYPASSES_INVULNERABILITY)) {
            setHealth(1); entityData.set(FERIDO, true); tempoFerido = 20 * 45; setTarget(null); getNavigation().stop(); removeAllEffects();
            if (dono() instanceof ServerPlayer j) j.sendSystemMessage(Component.translatable("msg.sinopartido.ferido", getName()).withStyle(ChatFormatting.RED));
            return;
        }
        super.die(s);
    }

    @Override public boolean isDeadOrDying() { return super.isDeadOrDying(); }
    @Override public boolean isPushable() { return !cativo() && super.isPushable(); }
    @Override public boolean removeWhenFarAway(double d) { return false; }
    @Override public boolean canBeLeashed() { return false; }
    @Override public boolean causeFallDamage(float a, float b, DamageSource s) { return especie() != Especie.ARARI && super.causeFallDamage(a, b, s); }
    @Override protected int decreaseAirSupply(int ar) { return especie() == Especie.JACARIN ? ar : super.decreaseAirSupply(ar); }
    @Override protected @Nullable SoundEvent getHurtSound(DamageSource d) { return SoundEvents.PLAYER_HURT; }

    @Override public void addAdditionalSaveData(CompoundTag t) {
        super.addAdditionalSaveData(t);
        t.putInt("especie", especie().ordinal()); t.putInt("papel", papel().ordinal()); t.putInt("nivel", nivel()); t.putInt("var", variacao());
        t.putBoolean("cativo", cativo()); t.putBoolean("ferido", ferido()); t.putInt("tempoFerido", tempoFerido);
        t.putInt("xpc", xp); t.putInt("lealdade", lealdade); t.putInt("modo", modo); t.putLong("posto", posto.asLong());
        if (donoId() != null) t.putUUID("dono", donoId());
    }

    @Override public void readAdditionalSaveData(CompoundTag t) {
        super.readAdditionalSaveData(t);
        entityData.set(ESPECIE, t.getInt("especie")); entityData.set(PAPEL, t.getInt("papel")); entityData.set(NIVEL, Math.max(1, t.getInt("nivel"))); entityData.set(VAR, t.getInt("var"));
        entityData.set(CATIVO, t.getBoolean("cativo")); entityData.set(FERIDO, t.getBoolean("ferido")); tempoFerido = t.getInt("tempoFerido");
        xp = t.getInt("xpc"); lealdade = t.getInt("lealdade"); modo = t.getInt("modo"); posto = BlockPos.of(t.getLong("posto"));
        entityData.set(DONO, t.hasUUID("dono") ? Optional.of(t.getUUID("dono")) : Optional.empty());
        if (modo == GUARDAR) restrictTo(posto, 12);
    }
}
