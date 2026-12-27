package br.com.povminecraft.mixin;

import br.com.povminecraft.Gravador;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.ModifyVariable;

/** Troca o relógio do jogo pelo do vídeo: cada quadro desenhado vale exatos 1/30 s, demore o quanto demorar. */
@Mixin(targets = "net.minecraft.client.DeltaTracker$Timer")
public abstract class Relogio {
    @ModifyVariable(method = "advanceTime(JZ)I", at = @At("HEAD"), argsOnly = true)
    private long pov$relogio(long real) {
        return Gravador.relogio(real);
    }
}
