package br.com.gritodepoder.cliente;

import net.minecraft.client.resources.sounds.AbstractTickableSoundInstance;
import net.minecraft.client.resources.sounds.SoundInstance;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.entity.Entity;

import java.util.function.BooleanSupplier;
import java.util.function.DoubleSupplier;

/** Som em repetição que acompanha um lutador e some suave quando o golpe acaba. */
final class SomSeguindo extends AbstractTickableSoundInstance {
    private final Entity entidade;
    private final BooleanSupplier tocando;
    private final DoubleSupplier tom;
    private final float volumeMax;

    SomSeguindo(Entity entidade, SoundEvent som, float volumeMax, BooleanSupplier tocando, DoubleSupplier tom) {
        super(som, SoundSource.PLAYERS, SoundInstance.createUnseededRandom());
        this.entidade = entidade;
        this.tocando = tocando;
        this.tom = tom;
        this.volumeMax = volumeMax;
        looping = true;
        delay = 0;
        volume = 0.05F;
        mover();
    }

    private void mover() {
        x = entidade.getX();
        y = entidade.getEyeY();
        z = entidade.getZ();
        pitch = (float) tom.getAsDouble();
    }

    @Override
    public void tick() {
        boolean ativo = tocando.getAsBoolean() && !entidade.isRemoved();
        volume += ((ativo ? volumeMax : 0) - volume) * 0.35F;
        if (!ativo && volume < 0.04F) stop();
        else mover();
    }
}
