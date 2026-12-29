package br.chede.sinopartido.entidade;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.combate.Combate;
import br.chede.sinopartido.magia.Fx;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.syncher.EntityDataAccessor;
import net.minecraft.network.syncher.EntityDataSerializers;
import net.minecraft.network.syncher.SynchedEntityData;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.projectile.Projectile;
import net.minecraft.world.entity.projectile.ProjectileUtil;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.*;

/** Projétil único para lâminas de vento, chamas, meteoros, orbes e ferrões. */
public class Projetil extends Projectile {
    public static final int CHAMA = 0, CRESCENTE = 1, METEORO = 2, ORBE = 3, FERRAO = 4, FLECHA = 5, TEIA = 6, COMETA = 7;
    private static final EntityDataAccessor<Integer> FORMA = SynchedEntityData.defineId(Projetil.class, EntityDataSerializers.INT);
    private static final EntityDataAccessor<Integer> COR = SynchedEntityData.defineId(Projetil.class, EntityDataSerializers.INT);
    private float dano = 4;
    private final java.util.Set<Integer> feridos = new java.util.HashSet<>();

    public Projetil(EntityType<? extends Projectile> t, Level l) { super(t, l); setNoGravity(true); }

    public static Projetil lancar(LivingEntity dono, int forma, Vec3 dir, float vel, float dano, int cor) {
        return lancarDe(dono, dono.getEyePosition().add(dir.normalize().scale(0.8)).add(0, -0.25, 0), forma, dir, vel, dano, cor);
    }

    public static Projetil lancarDe(LivingEntity dono, Vec3 de, int forma, Vec3 dir, float vel, float dano, int cor) {
        Projetil p = new Projetil(Registros.PROJETIL, dono.level());
        p.setOwner(dono); p.setPos(de); p.dano = dano;
        p.entityData.set(FORMA, forma); p.entityData.set(COR, cor);
        p.setDeltaMovement(dir.normalize().scale(vel));
        p.setYRot((float) Math.toDegrees(Math.atan2(dir.x, dir.z))); p.setXRot((float) Math.toDegrees(Math.atan2(dir.y, dir.horizontalDistance())));
        p.yRotO = p.getYRot(); p.xRotO = p.getXRot();
        dono.level().addFreshEntity(p);
        return p;
    }

    @Override protected void defineSynchedData(SynchedEntityData.Builder b) { b.define(FORMA, 0); b.define(COR, 0xFFFFFF); }
    public int forma() { return entityData.get(FORMA); }
    public int cor() { return entityData.get(COR); }

    @Override protected boolean canHitEntity(Entity e) {
        if (!super.canHitEntity(e) || feridos.contains(e.getId())) return false;
        Entity d = getOwner();
        return d instanceof Criatura c ? c.alvoValido(e) : d instanceof LivingEntity v ? Combate.inimigo(v, e) : e instanceof LivingEntity;
    }

    @Override public void tick() {
        super.tick();
        if (!level().isClientSide) {
            HitResult h = ProjectileUtil.getHitResultOnMoveVector(this, this::canHitEntity);
            if (h.getType() != HitResult.Type.MISS) onHit(h);
            if (forma() == CRESCENTE) for (Entity e : level().getEntities(this, getBoundingBox().inflate(0.9, 0.4, 0.9), this::canHitEntity)) atingir((LivingEntity) e);
            if (tickCount > (forma() == CRESCENTE ? 18 : 90)) discard();
        } else {
            var p = Fx.cor(cor());
            for (int i = 0; i < 2; i++) level().addParticle(p, getX() + random.nextGaussian() * 0.1, getY() + 0.25 + random.nextGaussian() * 0.1, getZ() + random.nextGaussian() * 0.1, 0, 0, 0);
            if (forma() == CHAMA || forma() == METEORO) level().addParticle(ParticleTypes.FLAME, getX(), getY() + 0.25, getZ(), random.nextGaussian() * 0.02, 0.02, random.nextGaussian() * 0.02);
        }
        if (isRemoved()) return;
        Vec3 v = getDeltaMovement();
        setPos(getX() + v.x, getY() + v.y, getZ() + v.z);
    }

    private void atingir(LivingEntity v) {
        feridos.add(v.getId());
        LivingEntity d = getOwner() instanceof LivingEntity x ? x : null;
        if (!(d instanceof Criatura)) v.invulnerableTime = 0;
        boolean ok = v.hurt(d == null ? damageSources().magic() : d instanceof Criatura ? damageSources().mobProjectile(this, d) : forma() == CRESCENTE && d instanceof net.minecraft.world.entity.player.Player p && cor() == 0xFF9A50 ? damageSources().playerAttack(p) : damageSources().indirectMagic(this, d), dano);
        if (!ok) return;
        if (forma() == CHAMA) v.igniteForSeconds(4);
        if (forma() == TEIA) v.addEffect(new MobEffectInstance(Registros.ENRAIZADO, 40), d);
        if (forma() == FERRAO) v.addEffect(new MobEffectInstance(MobEffects.POISON, 60, 0), d);
    }

    @Override protected void onHitEntity(EntityHitResult r) { super.onHitEntity(r); if (r.getEntity() instanceof LivingEntity v && forma() != METEORO && forma() != COMETA) atingir(v); }

    @Override protected void onHit(HitResult r) {
        super.onHit(r);
        if (!(level() instanceof ServerLevel l) || isRemoved()) return;
        if (forma() == CRESCENTE && r.getType() == HitResult.Type.ENTITY) return;
        Vec3 c = r.getLocation();
        if (forma() == METEORO || forma() == COMETA) {
            Fx.onda(l, c.add(0, 0.2, 0), 0.3, cor(), 36); Fx.nuvem(l, ParticleTypes.EXPLOSION, c, 1, 0, 0); Fx.nuvem(l, forma() == COMETA ? Fx.cor(0xFFD98A) : ParticleTypes.LAVA, c, 12, 0.5, 0.1);
            l.playSound(null, c.x, c.y, c.z, SoundEvents.GENERIC_EXPLODE.value(), getSoundSource(), 0.8f, 1.2f);
            if (getOwner() instanceof LivingEntity d) for (LivingEntity v : Combate.perto(d, c, 3)) { Combate.ferirMagico(d, this, v, dano); if (forma() == METEORO) v.igniteForSeconds(4); }
        } else Fx.nuvem(l, Fx.cor(cor()), c, 16, 0.15, 0.12);
        discard();
    }

    @Override protected void addAdditionalSaveData(CompoundTag t) { super.addAdditionalSaveData(t); t.putInt("forma", forma()); t.putInt("cor", cor()); t.putFloat("dano", dano); }
    @Override protected void readAdditionalSaveData(CompoundTag t) { super.readAdditionalSaveData(t); entityData.set(FORMA, t.getInt("forma")); entityData.set(COR, t.getInt("cor")); dano = t.getFloat("dano"); }
}
