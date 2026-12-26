package br.com.gritodepoder.entidade;

import br.com.gritodepoder.GritoDePoder;
import br.com.gritodepoder.poder.Lutadores;
import br.com.gritodepoder.poder.Poder;
import br.com.gritodepoder.rede.EfeitoS2C;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.syncher.EntityDataAccessor;
import net.minecraft.network.syncher.EntityDataSerializers;
import net.minecraft.network.syncher.SynchedEntityData;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.projectile.Projectile;
import net.minecraft.world.level.ClipContext;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.HitResult;
import net.minecraft.world.phys.Vec3;

/** A Genki Dama depois de arremessada. */
public class EsferaEnergia extends Projectile {
    private static final EntityDataAccessor<Float> RAIO = SynchedEntityData.defineId(EsferaEnergia.class, EntityDataSerializers.FLOAT);
    private static final int VIDA_MAXIMA = 20 * 8;

    private float forca = 1F;

    public EsferaEnergia(EntityType<? extends EsferaEnergia> tipo, Level mundo) {
        super(tipo, mundo);
        noPhysics = true;
    }

    public EsferaEnergia(Level mundo, LivingEntity dono, Vec3 pos, Vec3 velocidade, float raio, float forca) {
        this(GritoDePoder.ESFERA, mundo);
        setOwner(dono);
        setPos(pos);
        setDeltaMovement(velocidade);
        entityData.set(RAIO, raio);
        this.forca = forca;
    }

    public float raio() {
        return entityData.get(RAIO);
    }

    @Override
    protected void defineSynchedData(SynchedEntityData.Builder b) {
        b.define(RAIO, 1F);
    }

    @Override
    public void tick() {
        super.tick();
        Vec3 de = position();
        Vec3 para = de.add(getDeltaMovement());
        if (level() instanceof ServerLevel mundo) {
            // Sem dono (saiu do jogo) ou solta no mundo salvo: some sem explodir.
            if (!(getOwner() instanceof ServerPlayer dono) || tickCount > VIDA_MAXIMA) {
                discard();
                return;
            }
            // A esfera afunda metade do raio no chão antes de estourar.
            Vec3 ponta = para.add(getDeltaMovement().normalize().scale(raio() * 0.5));
            HitResult hit = mundo.clip(new ClipContext(de, ponta, ClipContext.Block.COLLIDER, ClipContext.Fluid.NONE, this));
            boolean tocouAlguem = false;
            for (LivingEntity e : mundo.getEntitiesOfClass(LivingEntity.class, AABB.ofSize(para, raio() * 2, raio() * 2, raio() * 2))) {
                if (e != dono && e.isAlive() && e.getBoundingBox().distanceToSqr(para) < raio() * raio()) tocouAlguem = true;
            }
            if (hit.getType() != HitResult.Type.MISS || tocouAlguem) {
                estourar(mundo, dono, hit.getType() != HitResult.Type.MISS ? hit.getLocation() : para);
                return;
            }
        }
        setPos(para);
    }

    private void estourar(ServerLevel mundo, ServerPlayer dono, Vec3 onde) {
        float r = raio();
        double alcance = r * 2.6 + 2;
        for (LivingEntity e : mundo.getEntitiesOfClass(LivingEntity.class, AABB.ofSize(onde, alcance * 2, alcance * 2, alcance * 2))) {
            double dist = e.getBoundingBox().getCenter().distanceTo(onde);
            if (e == dono || dist > alcance) continue;
            Lutadores.ferir(dono, e, (float) ((14 + 9 * r) * (1 - 0.6 * dist / alcance)) * forca);
        }
        Lutadores.cratera(dono, onde, 1.5 + 1.5 * r);
        Lutadores.explodir(dono, onde, 2.5F + 1.6F * r, 1.4F);
        Lutadores.efeito(mundo, EfeitoS2C.EXPLOSAO, onde, r * 3.2F + 3, Poder.GENKI_DAMA.cor);
        discard();
    }

    @Override
    public boolean shouldRenderAtSqrDistance(double d) {
        return d < 200 * 200;
    }

    @Override
    protected void addAdditionalSaveData(CompoundTag t) {
        super.addAdditionalSaveData(t);
        t.putFloat("Raio", raio());
        t.putFloat("Forca", forca);
    }

    @Override
    protected void readAdditionalSaveData(CompoundTag t) {
        super.readAdditionalSaveData(t);
        entityData.set(RAIO, t.getFloat("Raio"));
        forca = t.getFloat("Forca");
    }

    @Override
    public boolean isPickable() {
        return false;
    }

    @Override
    public boolean hurt(net.minecraft.world.damagesource.DamageSource fonte, float dano) {
        return false;
    }

    @Override
    protected boolean canHitEntity(Entity e) {
        return false;
    }
}
