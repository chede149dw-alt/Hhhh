package br.com.gritodepoder.entidade;

import br.com.gritodepoder.poder.Invocacao;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.level.Level;

/** O sapo gigante de casaco azul: vive pulando em cima dos inimigos e puxa com a língua quem está longe. */
public class MestreSapo extends Invocado {
    private int proximaLingua = 50;

    public MestreSapo(EntityType<? extends MestreSapo> tipo, Level mundo) {
        super(tipo, mundo);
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
        return 60;
    }

    @Override
    public float danoDaQueda() {
        return 24;
    }

    @Override
    public double raioDaQueda() {
        return 5;
    }

    @Override
    protected void lutar(ServerPlayer dono, LivingEntity alvo, double longe) {
        if (--proximaLingua > 0 || longe < 9 || longe > 30 || !hasLineOfSight(alvo)) return;
        proximaLingua = 70;
        Invocacao.lingua(this, dono, alvo);
    }

    @Override
    protected boolean montavel() {
        return true;
    }
}
