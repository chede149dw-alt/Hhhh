package br.com.gritodepoder.entidade;

import br.com.gritodepoder.poder.Invocacao;
import net.minecraft.network.syncher.EntityDataAccessor;
import net.minecraft.network.syncher.EntityDataSerializers;
import net.minecraft.network.syncher.SynchedEntityData;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.level.Level;

/** A raposa de nove caudas: patadas de perto, e de longe junta uma esfera preta na boca e atira. */
public class Kurama extends Invocado {
    /** Ticks juntando a esfera antes de atirar. */
    public static final int JUNTAR = 26;
    private static final EntityDataAccessor<Integer> JUNTANDO = SynchedEntityData.defineId(Kurama.class, EntityDataSerializers.INT);
    private int proximaEsfera = 50;

    public Kurama(EntityType<? extends Kurama> tipo, Level mundo) {
        super(tipo, mundo);
    }

    @Override
    protected void defineSynchedData(SynchedEntityData.Builder b) {
        super.defineSynchedData(b);
        b.define(JUNTANDO, 0);
    }

    @Override
    protected boolean parado() {
        return entityData.get(JUNTANDO) > 0;
    }

    /** De 0 a 1: quanto da esfera já está na boca. */
    public float esfera() {
        return entityData.get(JUNTANDO) / (float) JUNTAR;
    }

    @Override
    protected double alcance() {
        return 7 * getScale();
    }

    @Override
    protected int golpeDemora() {
        return 9;
    }

    @Override
    protected int descansoDoSalto() {
        return 110;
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
        // O alvo caiu no meio: a esfera se desfaz.
        if (entityData.get(JUNTANDO) > 0 && (getTarget() == null || !getTarget().isAlive())) entityData.set(JUNTANDO, 0);
    }

    @Override
    protected void lutar(ServerPlayer dono, LivingEntity alvo, double longe) {
        int n = entityData.get(JUNTANDO);
        if (n > 0) {
            getLookControl().setLookAt(alvo, 30, 30);
            entityData.set(JUNTANDO, n >= JUNTAR ? 0 : n + 1);
            if (n >= JUNTAR) Invocacao.esfera(this, dono, alvo);
            return;
        }
        if (--proximaEsfera > 0 || longe < 12 || !hasLineOfSight(alvo)) return;
        proximaEsfera = 100;
        entityData.set(JUNTANDO, 1);
        Invocacao.juntar(this);
    }

    @Override
    protected boolean montavel() {
        return true;
    }
}
