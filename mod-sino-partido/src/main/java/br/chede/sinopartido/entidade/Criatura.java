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
    private static final EntityDataAccessor<Integer> ELITE = SynchedEntityData.defineId(Criatura.class, EntityDataSerializers.INT);
    public static final int VELOZ = 1, EXPLOSIVO = 2, VAMPIRO = 3, BLINDADO = 4;
    public int tempoGolpe;
    protected int recarga = 12;
    public boolean daHorda;

    protected Criatura(EntityType<? extends Monster> t, Level l) { super(t, l); }

    @Override protected void defineSynchedData(SynchedEntityData.Builder b) { super.defineSynchedData(b); b.define(GOLPE, 0); b.define(NIVEL, 1); b.define(ELITE, 0); }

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

    public int elite() { return entityData.get(ELITE); }

    /** Transforma em elite "ressonante": maior, com o dobro de vida e um dom. */
    public void tornarElite(int dom) {
        entityData.set(ELITE, dom);
        soma(Attributes.SCALE, "elite_tam", 0.35); soma(Attributes.MAX_HEALTH, "elite_vida", 1.0); soma(Attributes.ATTACK_DAMAGE, "elite_dano", 0.25);
        if (dom == VELOZ) soma(Attributes.MOVEMENT_SPEED, "elite_vel", 0.35);
        if (dom == BLINDADO) { AttributeInstance i = getAttribute(Attributes.ARMOR); if (i != null) i.addPermanentModifier(new AttributeModifier(SinoPartido.id("elite_arm"), 10, AttributeModifier.Operation.ADD_VALUE)); }
        setHealth(getMaxHealth());
    }
    private void soma(net.minecraft.core.Holder<net.minecraft.world.entity.ai.attributes.Attribute> a, String id, double v) { AttributeInstance i = getAttribute(a); if (i != null && !i.hasModifier(SinoPartido.id(id))) i.addPermanentModifier(new AttributeModifier(SinoPartido.id(id), v, AttributeModifier.Operation.ADD_MULTIPLIED_TOTAL)); }

    @Override protected net.minecraft.network.chat.Component getTypeName() { return elite() == 0 ? super.getTypeName() : net.minecraft.network.chat.Component.translatable("elite.sinopartido." + elite(), super.getTypeName()); }

    @Override public boolean doHurtTarget(Entity e) {
        boolean r = super.doHurtTarget(e);
        if (r && elite() == VAMPIRO) heal(dano() * 0.6f);
        return r;
    }

    @Override public void die(net.minecraft.world.damagesource.DamageSource s) {
        super.die(s);
        if (elite() != EXPLOSIVO || !(level() instanceof net.minecraft.server.level.ServerLevel l)) return;
        net.minecraft.world.phys.Vec3 c = position().add(0, 0.2, 0);
        for (int k = 0; k < 4; k++) br.chede.sinopartido.magia.Agenda.em(l, 1 + k * 6, () -> br.chede.sinopartido.magia.Fx.anel(l, c, 3.2, 0xFF4030, 36));
        br.chede.sinopartido.magia.Agenda.em(l, 26, () -> {
            br.chede.sinopartido.magia.Fx.onda(l, c, 0.4, 0xFF8A40, 50); br.chede.sinopartido.magia.Fx.nuvem(l, net.minecraft.core.particles.ParticleTypes.EXPLOSION, c, 3, 0.8, 0);
            l.playSound(null, c.x, c.y, c.z, net.minecraft.sounds.SoundEvents.GENERIC_EXPLODE.value(), getSoundSource(), 1f, 1f);
            for (LivingEntity v : l.getEntitiesOfClass(LivingEntity.class, new net.minecraft.world.phys.AABB(c, c).inflate(3.2), this::alvoValido)) v.hurt(damageSources().mobAttack(this), dano() * 1.5f);
        });
    }

    /** Fraqueza e resistência a elementos, mais o conhecimento do bestiário. */
    private float ajustar(net.minecraft.world.damagesource.DamageSource s, float q) {
        var tipo = this instanceof Monstro m ? m.tipo : null; var e = br.chede.sinopartido.core.Elemento.de(s); if (e == null) return q;
        var fraco = tipo != null ? tipo.fraco : this instanceof Chefe c ? c.tipo.fraco() : null;
        if (e == fraco) {
            q *= tipo != null ? 1.5f : 1.2f;
            if (level() instanceof net.minecraft.server.level.ServerLevel l && s.getEntity() != null) { br.chede.sinopartido.magia.Fx.nuvem(l, br.chede.sinopartido.magia.Fx.cor(e.cor), getBoundingBox().getCenter(), 10, 0.35, 0.12); br.chede.sinopartido.magia.Fx.nuvem(l, net.minecraft.core.particles.ParticleTypes.CRIT, getBoundingBox().getCenter(), 6, 0.3, 0.2); }
        } else if (tipo != null && e == tipo.forte) q *= 0.6f;
        if (tipo != null && s.getEntity() instanceof net.minecraft.server.level.ServerPlayer j && br.chede.sinopartido.core.Progresso.de(j).abates[tipo.ordinal()] >= 50) q *= 1.1f;
        return q;
    }
    @Override public boolean hurt(net.minecraft.world.damagesource.DamageSource s, float q) { return super.hurt(s, level().isClientSide ? q : ajustar(s, q)); }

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
    @Override public void addAdditionalSaveData(CompoundTag t) { super.addAdditionalSaveData(t); t.putInt("nivel", nivel()); t.putBoolean("horda", daHorda); t.putInt("elite", elite()); }
    @Override public void readAdditionalSaveData(CompoundTag t) { super.readAdditionalSaveData(t); entityData.set(NIVEL, Math.max(1, t.getInt("nivel"))); daHorda = t.getBoolean("horda"); entityData.set(ELITE, t.getInt("elite")); }
}
