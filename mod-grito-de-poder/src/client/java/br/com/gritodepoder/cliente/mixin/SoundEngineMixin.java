package br.com.gritodepoder.cliente.mixin;

import br.com.gritodepoder.cliente.fala.VozesPorPerto;
import net.minecraft.client.sounds.SoundEngine;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Shadow;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Avisa o chat de voz quando o jogo abre ou fecha a saída de som. */
@Mixin(SoundEngine.class)
public abstract class SoundEngineMixin {
    @Shadow
    private boolean loaded;

    @Inject(method = "loadLibrary", at = @At("RETURN"))
    private void gritodepoder$abriu(CallbackInfo ci) {
        VozesPorPerto.somLigou(loaded);
    }

    @Inject(method = "destroy", at = @At("HEAD"))
    private void gritodepoder$vaiFechar(CallbackInfo ci) {
        VozesPorPerto.somVaiDesligar();
    }
}
