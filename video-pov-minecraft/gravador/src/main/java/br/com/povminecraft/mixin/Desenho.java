package br.com.povminecraft.mixin;

import br.com.povminecraft.Gravador;
import net.minecraft.client.DeltaTracker;
import net.minecraft.client.renderer.GameRenderer;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(GameRenderer.class)
public abstract class Desenho {
    @Inject(method = "render", at = @At("HEAD"))
    private void pov$antes(DeltaTracker t, boolean mundo, CallbackInfo ci) {
        Gravador.posar();
    }

    @Inject(method = "render", at = @At("TAIL"))
    private void pov$depois(DeltaTracker t, boolean mundo, CallbackInfo ci) {
        Gravador.salvar();
    }
}
