package br.com.povminecraft.mixin;

import br.com.povminecraft.Gravador;
import net.minecraft.client.Camera;
import net.minecraft.client.renderer.GameRenderer;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

/** A opção de campo de visão só aceita número inteiro de 30 a 110, e o zoom andava em degraus. Aqui vale o número exato do roteiro. */
@Mixin(GameRenderer.class)
abstract class ZoomLiso {
    @Inject(method = "getFov", at = @At("RETURN"), cancellable = true)
    private void exato(Camera c, float pt, boolean usaOpcao, CallbackInfoReturnable<Double> r) {
        Float f = Gravador.zoom();
        if (usaOpcao && f != null) r.setReturnValue((double) f);
    }
}
