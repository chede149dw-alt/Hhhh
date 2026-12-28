package br.com.povminecraft.mixin;

import net.minecraft.client.DeltaTracker;
import net.minecraft.client.gui.Gui;
import net.minecraft.client.gui.GuiGraphics;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** No modo espectador a mira aparece quando a câmera aponta para um barril ou baú. */
@Mixin(Gui.class)
abstract class SemMira {
    @Inject(method = "renderCrosshair", at = @At("HEAD"), cancellable = true)
    private void esconde(GuiGraphics g, DeltaTracker d, CallbackInfo c) {
        c.cancel();
    }
}
