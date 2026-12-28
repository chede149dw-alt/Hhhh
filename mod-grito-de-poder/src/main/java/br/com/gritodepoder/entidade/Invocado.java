package br.com.gritodepoder.entidade;

import br.com.gritodepoder.Sons;
import br.com.gritodepoder.poder.Invocacao;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.tags.DamageTypeTags;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.Mob;
import net.minecraft.world.entity.PathfinderMob;
import net.minecraft.world.entity.ai.attributes.AttributeSupplier;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;

import java.util.UUID;

/** Criatura chamada por um jogador: segue o dono, luta por ele durante um minuto e some. Nunca é gravada no mundo. */
public abstract class Invocado extends PathfinderMob {
    /** Ticks aparecendo (parado e sem levar dano) e ticks até ir embora. */
    public static final int NASCER = 40, FICA = 20 * 60;
    private static final byte GOLPE = 70;
    /** Só no cliente: 0 no chão, 1 no ar. */
    public float voo, vooAntes;
    private int golpeEm = -100, proximoGolpe, bate, preso;
    private UUID dono;
    private int proximoSalto = 60;
    private boolean noAr;
    private double rumoX, rumoZ;

    protected Invocado(EntityType<? extends Invocado> tipo, Level mundo) {
        super(tipo, mundo);
        setPersistenceRequired();
        xpReward = 0;
    }

    public static AttributeSupplier.Builder atributos(double vida, double veloz, double dano) {
        return Mob.createMobAttributes().add(Attributes.MAX_HEALTH, vida).add(Attributes.MOVEMENT_SPEED, veloz).add(Attributes.ATTACK_DAMAGE, dano)
                .add(Attributes.KNOCKBACK_RESISTANCE, 1).add(Attributes.FOLLOW_RANGE, 40).add(Attributes.ARMOR, 8).add(Attributes.STEP_HEIGHT, 2.1).add(Attributes.SAFE_FALL_DISTANCE, 100);
    }

    public void seguir(ServerPlayer p) {
        dono = p.getUUID();
    }

    protected ServerPlayer dono() {
        return dono != null && level().getPlayerByUUID(dono) instanceof ServerPlayer p ? p : null;
    }

    public boolean meuDono(ServerPlayer p) {
        return ehDono(p);
    }

    protected boolean ehDono(Entity e) {
        return e != null && e.getUUID().equals(dono);
    }

    /** Ticks entre um salto e outro. */
    protected abstract int descansoDoSalto();

    /** Dano e raio de quando cai do salto. */
    public abstract float danoDaQueda();

    public abstract double raioDaQueda();

    /** Dano do golpe de perto neste alvo. */
    public float dano(LivingEntity e) {
        return (float) getAttributeValue(Attributes.ATTACK_DAMAGE);
    }

    /** O que mais ele faz enquanto luta. */
    protected void lutar(ServerPlayer dono, LivingEntity alvo, double longe) {
    }

    @Override
    protected boolean isImmobile() {
        return tickCount < NASCER || super.isImmobile();
    }

    @Override
    protected void customServerAiStep() {
        super.customServerAiStep();
        ServerPlayer p = dono();
        if (p == null || !p.isAlive() || tickCount > FICA) {
            Invocacao.despedir(this);
            return;
        }
        // Quem bate no dono, ou apanha dele, vira o alvo.
        for (LivingEntity e : new LivingEntity[]{p.getLastHurtByMob(), p.getLastHurtMob()})
            if (e != null && e != p && e.isAlive() && !(e instanceof Invocado i && i.ehDono(p)) && e.distanceToSqr(this) < 40 * 40 && (getTarget() == null || !getTarget().isAlive())) setTarget(e);
        if (tickCount % 10 == 0 && (getTarget() == null || !getTarget().isAlive() || getTarget().distanceToSqr(this) > 48 * 48)) setTarget(Invocacao.inimigo(this));
        LivingEntity alvo = getTarget();
        boolean montado = hasPassenger(p);
        double meio = getBbWidth() * 0.5;
        if (!montado && distanceToSqr(p) > 48 * 48) {
            teleportTo(p.getX(), p.getY(), p.getZ());
            setTarget(null);
        } else if (!montado && alvo == null && distanceToSqr(p) > (meio + 8) * (meio + 8)) andar(p);
        if (tickCount % 3 == 0) Invocacao.abrirMato(this, p);

        if (noAr) {
            if (onGround() || isInWater()) {
                noAr = false;
                Invocacao.pisar(this, p);
            } else {
                // Encostar num muro zera o impulso; assim ele passa por cima quando chega à altura.
                setDeltaMovement(rumoX, getDeltaMovement().y, rumoZ);
                hasImpulse = true;
            }
            return;
        }
        proximoSalto--;
        // Bateu num muro alto: pula por cima.
        preso = horizontalCollision && onGround() ? preso + 1 : 0;
        Entity rumo = getTarget() != null && getTarget().isAlive() ? getTarget() : montado ? null : p;
        if (preso > 12 && rumo != null && !parado()) {
            Vec3 r = rumo.position().subtract(position()), h = new Vec3(r.x, 0, r.z).normalize();
            saltar(h.x * 0.5, getBbHeight() > 3 ? 1.55 : 0.75, h.z * 0.5);
            return;
        }
        if (alvo == null || !alvo.isAlive()) return;
        Vec3 d = alvo.position().subtract(position());
        double longe = d.horizontalDistance();
        getLookControl().setLookAt(alvo, 20, 30);
        if (bate > 0 && --bate == 0) Invocacao.golpear(this, p, alvo);
        if (longe > meio + alcance()) {
            if (!parado()) andar(alvo);
        } else if (--proximoGolpe <= 0) {
            proximoGolpe = 24;
            bate = golpeDemora();
            level().broadcastEntityEvent(this, GOLPE);
            swing(InteractionHand.MAIN_HAND);
        }
        lutar(p, alvo, longe);
        if (proximoSalto > 0 || !onGround()) return;
        if (parado() || longe < meio + 5 || longe > 26) {
            proximoSalto = 15;
            return;
        }
        // Salto em arco que cai em cima do alvo.
        double voo = 9 + longe * 0.45;
        saltar(d.x / voo, 0.045 * voo, d.z / voo);
        proximoSalto = descansoDoSalto();
    }

    private void saltar(double x, double y, double z) {
        rumoX = x;
        rumoZ = z;
        setDeltaMovement(x, y, z);
        hasImpulse = true;
        setOnGround(false);
        noAr = true;
        preso = 0;
    }

    private void andar(Entity para) {
        getMoveControl().setWantedPosition(para.getX(), para.getY(), para.getZ(), 1);
        if (getTarget() == null) getLookControl().setLookAt(para, 20, 30);
    }

    /** Até onde o golpe chega, a partir da beira do corpo. */
    protected double alcance() {
        return 3;
    }

    /** Ticks entre começar o golpe e acertar. */
    protected int golpeDemora() {
        return 3;
    }

    /** Plantado no lugar, fazendo outra coisa. */
    protected boolean parado() {
        return false;
    }

    @Override
    public void tick() {
        super.tick();
        if (!level().isClientSide) return;
        vooAntes = voo;
        voo += ((onGround() || isInWater() ? 0 : 1) - voo) * 0.3F;
    }

    @Override
    public void handleEntityEvent(byte b) {
        if (b == GOLPE) golpeEm = tickCount;
        else super.handleEntityEvent(b);
    }

    /** Só no cliente: de 0 a 1 durante o golpe, 0 fora dele. */
    public float golpe(float pt, float duracao) {
        float f = (tickCount + pt - golpeEm) / duracao;
        return f < 0 || f >= 1 ? 0 : f;
    }

    @Override
    public boolean isPushable() {
        return false;
    }

    @Override
    protected void doPush(Entity e) {
    }

    @Override
    public AABB getBoundingBoxForCulling() {
        return getBoundingBox().inflate(getBbWidth() * 1.6, getBbHeight() * 0.8, getBbWidth() * 1.6);
    }

    @Override
    public boolean hurt(DamageSource fonte, float quanto) {
        if (!level().isClientSide && !fonte.is(DamageTypeTags.BYPASSES_INVULNERABILITY)
                && (tickCount < NASCER || fonte.is(DamageTypeTags.IS_FALL) || fonte.getEntity() == this || ehDono(fonte.getEntity()) || fonte.getEntity() instanceof Invocado i && i.dono != null && i.dono.equals(dono)))
            return false;
        return super.hurt(fonte, quanto);
    }

    /** Botão direito: o dono sobe nas costas. A criatura continua lutando sozinha. */
    @Override
    protected InteractionResult mobInteract(Player p, InteractionHand mao) {
        if (!montavel() || isVehicle() || p.isShiftKeyDown()) return super.mobInteract(p, mao);
        if (!level().isClientSide) {
            if (!ehDono(p)) return InteractionResult.PASS;
            p.startRiding(this);
        }
        return InteractionResult.sidedSuccess(level().isClientSide);
    }

    protected boolean montavel() {
        return false;
    }

    /** Quem está em cima não dirige. */
    @Override
    public LivingEntity getControllingPassenger() {
        return null;
    }

    @Override
    public boolean canAttack(LivingEntity e) {
        return !ehDono(e) && super.canAttack(e);
    }

    @Override
    public boolean shouldBeSaved() {
        return false;
    }

    @Override
    public boolean removeWhenFarAway(double d) {
        return false;
    }

    @Override
    protected boolean shouldDropLoot() {
        return false;
    }

    @Override
    protected SoundEvent getHurtSound(DamageSource f) {
        return Sons.IMPACTO;
    }

    @Override
    protected SoundEvent getDeathSound() {
        return Sons.VAZIO;
    }

    @Override
    public float getVoicePitch() {
        return 0.55F;
    }
}
