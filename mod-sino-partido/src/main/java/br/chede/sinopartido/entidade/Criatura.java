package br.chede.sinopartido.entidade;

import br.chede.sinopartido.SinoPartido;
import br.chede.sinopartido.horda.Horda;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.syncher.EntityDataAccessor;
import net.minecraft.network.syncher.EntityDataSerializers;
import net.minecraft.network.syncher.SynchedEntityData;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.ai.attributes.AttributeInstance;
import net.minecraft.world.entity.ai.attributes.AttributeModifier;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.ai.goal.target.HurtByTargetGoal;
import net.minecraft.world.entity.ai.goal.target.NearestAttackableTargetGoal;
import net.minecraft.world.entity.monster.Monster;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.Level;

/** Base de monstros e chefes: nível, golpe com aviso visual e vínculo com a horda. */
public abstract class Criatura extends Monster {
    private static final EntityDataAccessor<Integer> GOLPE = SynchedEntityData.defineId(Criatura.class, EntityDataSerializers.INT);
    private static final EntityDataAccessor<Integer> NIVEL = SynchedEntityData.defineId(Criatura.class, EntityDataSerializers.INT);
    public int tempoGolpe;
    protected int recarga = 12;
    public boolean daHorda;

    protected Criatura(EntityType<? extends Monster> t, Level l) { super(t, l); }

    @Override protected void defineSynchedData(SynchedEntityData.Builder b) { super.defineSynchedData(b); b.define(GOLPE, 0); b.define(NIVEL, 1); }

    protected void mirar() {
        targetSelector.addGoal(1, new HurtByTargetGoal(this, Criatura.class));
        targetSelector.addGoal(2, new NearestAttackableTargetGoal<>(this, Player.class, true));
        targetSelector.addGoal(3, new NearestAttackableTargetGoal<>(this, Companheiro.class, 10, true, false, e -> e instanceof Companheiro c && c.dono() != null && !c.ferido()));
        targetSelector.addGoal(4, new NearestAttackableTargetGoal<>(this, Morador.class, true));
    }

    public int golpe() { return entityData.get(GOLPE); }
    public int nivel() { return entityData.get(NIVEL); }

    public void iniciarGolpe(int g) { entityData.set(GOLPE, g); tempoGolpe = 0; }

    @Override public void onSyncedDataUpdated(EntityDataAccessor<?> k) { super.onSyncedDataUpdated(k); if (GOLPE.equals(k)) tempoGolpe = 0; }

    public void definirNivel(int n) {
        entityData.set(NIVEL, Math.max(1, n));
        mod(Attributes.MAX_HEALTH, "nivel_vida", (n - 1) * (this instanceof Chefe ? 0.06 : 0.09));
        mod(Attributes.ATTACK_DAMAGE, "nivel_dano", (n - 1) * 0.045);
        setHealth(getMaxHealth());
    }

    private void mod(net.minecraft.core.Holder<net.minecraft.world.entity.ai.attributes.Attribute> a, String id, double v) {
        AttributeInstance i = getAttribute(a);
        if (i == null) return;
        i.removeModifier(SinoPartido.id(id));
        if (v > 0) i.addPermanentModifier(new AttributeModifier(SinoPartido.id(id), v, AttributeModifier.Operation.ADD_MULTIPLIED_BASE));
    }

    public float dano() { return (float) getAttributeValue(Attributes.ATTACK_DAMAGE); }

    @Override public void tick() {
        super.tick();
        if (golpe() != 0) tempoGolpe++;
        if (!level().isClientSide && daHorda && tickCount % 40 == 0) {
            if (!Horda.contem(this)) { discard(); return; }
            if (getTarget() == null) { Player p = level().getNearestPlayer(this, 96); if (p != null && !p.isCreative() && !p.isSpectator()) setTarget(p); }
        }
    }

    /** Inimigos da criatura: jogadores, companheiros livres e moradores. */
    public boolean alvoValido(Entity e) {
        return e instanceof LivingEntity v && v.isAlive() && (v instanceof Player p ? !p.isCreative() && !p.isSpectator() : v instanceof Companheiro c ? !c.cativo() && !c.ferido() : v instanceof Morador || v instanceof Tatuacu || v == getTarget());
    }

    @Override public boolean removeWhenFarAway(double d) { return !daHorda && !(this instanceof Chefe); }
    @Override public boolean isAlliedTo(Entity e) { return e instanceof Criatura || super.isAlliedTo(e); }
    @Override public void addAdditionalSaveData(CompoundTag t) { super.addAdditionalSaveData(t); t.putInt("nivel", nivel()); t.putBoolean("horda", daHorda); }
    @Override public void readAdditionalSaveData(CompoundTag t) { super.readAdditionalSaveData(t); entityData.set(NIVEL, Math.max(1, t.getInt("nivel"))); daHorda = t.getBoolean("horda"); }
}
