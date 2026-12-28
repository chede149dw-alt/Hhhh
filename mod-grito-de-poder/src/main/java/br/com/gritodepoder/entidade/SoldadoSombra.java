package br.com.gritodepoder.entidade;

import net.minecraft.world.entity.EntityType;
import net.minecraft.world.level.Level;

/** Um dos guerreiros de sombra que se levantam do chão. Do tamanho de gente; vêm em grupo. */
public class SoldadoSombra extends Invocado {
    public SoldadoSombra(EntityType<? extends SoldadoSombra> tipo, Level mundo) {
        super(tipo, mundo);
    }

    @Override
    protected int descansoDoSalto() {
        return 100;
    }

    @Override
    public float danoDaQueda() {
        return 5;
    }

    @Override
    public double raioDaQueda() {
        return 1.5;
    }

    @Override
    protected double alcance() {
        return 1.6;
    }
}
