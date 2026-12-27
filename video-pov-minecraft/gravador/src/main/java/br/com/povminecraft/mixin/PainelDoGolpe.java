package br.com.povminecraft.mixin;

import br.com.gritodepoder.cliente.VisaoLutador;
import br.com.gritodepoder.cliente.Visoes;
import net.minecraft.client.DeltaTracker;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.GuiGraphics;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Shadow;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Do painel do mod, no vídeo só aparece o nome do golpe na hora em que ele sai (sem ki nem microfone). */
@Mixin(targets = "br.com.gritodepoder.cliente.Hud")
public abstract class PainelDoGolpe {
    @Shadow
    private static void golpe(GuiGraphics g, Minecraft mc, VisaoLutador v, float pt) {
    }

    @Inject(method = "desenhar", at = @At("HEAD"), cancellable = true)
    private static void pov$soGolpe(GuiGraphics g, DeltaTracker delta, CallbackInfo ci) {
        ci.cancel();
        Minecraft mc = Minecraft.getInstance();
        VisaoLutador v = mc.player == null ? null : Visoes.de(mc.player.getId());
        if (v != null && v.poder != null) golpe(g, mc, v, delta.getGameTimeDeltaPartialTick(false));
    }
}
