package br.chede.sinopartido.client.mixin;

import br.chede.sinopartido.client.Estado;
import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.math.Axis;
import net.minecraft.client.player.AbstractClientPlayer;
import net.minecraft.client.renderer.entity.player.PlayerRenderer;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Cambalhota da esquiva em terceira pessoa. */
@Mixin(PlayerRenderer.class)
abstract class PlayerRendererMixin {
    @Inject(method = "setupRotations(Lnet/minecraft/client/player/AbstractClientPlayer;Lcom/mojang/blaze3d/vertex/PoseStack;FFFF)V", at = @At("TAIL"))
    private void sinopartido$rolar(AbstractClientPlayer j, PoseStack p, float idade, float yaw, float parc, float escala, CallbackInfo ci) {
        float[] r = Estado.ROLANDO.get(j.getId());
        if (r == null) return;
        float t = (j.level().getGameTime() - r[0] + parc) / 9f;
        if (t < 0 || t > 1) { Estado.ROLANDO.remove(j.getId()); return; }
        float k = t * t * (3 - 2 * t);
        p.translate(0, .8, 0); p.mulPose(Axis.YP.rotationDegrees(-r[1])); p.mulPose(Axis.XP.rotationDegrees(-360 * k)); p.mulPose(Axis.YP.rotationDegrees(r[1])); p.translate(0, -.8, 0);
    }
}
