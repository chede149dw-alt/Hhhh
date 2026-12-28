package br.com.gritodepoder.entidade;

import br.com.gritodepoder.poder.Invocacao;
import net.minecraft.network.syncher.EntityDataAccessor;
import net.minecraft.network.syncher.EntityDataSerializers;
import net.minecraft.network.syncher.SynchedEntityData;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.level.Level;

/** Raposa de cristal: corre, empina e sopra uma aurora que congela. Onde ela está, o dono se cura aos poucos. */
public class RaposaBoreal extends Invocado {
    public static final int JUNTAR = 22;
    private static final EntityDataAccessor<Integer> SOPRO = SynchedEntityData.defineId(RaposaBoreal.class, EntityDataSerializers.INT);
    private int proximoSopro = 40;

    public RaposaBoreal(EntityType<? extends RaposaBoreal> tipo, Level mundo) {
        super(tipo, mundo);
    }

    @Override
    protected void defineSynchedData(SynchedEntityData.Builder b) {
        super.defineSynchedData(b);
        b.define(SOPRO, 0);
    }

    /** De 0 a 1: quanto do sopro já está na boca. */
    public float sopro() {
        return entityData.get(SOPRO) / (float) JUNTAR;
    }

    @Override
    protected double alcance() {
        return 6 * getScale();
    }

    @Override
    protected int golpeDemora() {
        return 11;
    }

    @Override
    protected boolean parado() {
        return entityData.get(SOPRO) > 0;
    }

    @Override
    protected int descansoDoSalto() {
        return 90;
    }

    @Override
    public float danoDaQueda() {
        return 16;
    }

    @Override
    public double raioDaQueda() {
        return 5;
    }

    @Override
    protected void customServerAiStep() {
        super.customServerAiStep();
        if (entityData.get(SOPRO) > 0 && (getTarget() == null || !getTarget().isAlive())) entityData.set(SOPRO, 0);
        ServerPlayer p = dono();
        if (p != null && tickCount % 40 == 0 && distanceToSqr(p) < 24 * 24) p.heal(1);
    }

    @Override
    protected void lutar(ServerPlayer dono, LivingEntity alvo, double longe) {
        int n = entityData.get(SOPRO);
        if (n > 0) {
            getLookControl().setLookAt(alvo, 30, 30);
            entityData.set(SOPRO, n >= JUNTAR ? 0 : n + 1);
            if (n >= JUNTAR) Invocacao.aurora(this, dono, alvo);
            return;
        }
        if (--proximoSopro > 0 || longe < 7 || longe > 34 || !hasLineOfSight(alvo)) return;
        proximoSopro = 90;
        entityData.set(SOPRO, 1);
    }

    @Override
    protected boolean montavel() {
        return true;
    }
}
