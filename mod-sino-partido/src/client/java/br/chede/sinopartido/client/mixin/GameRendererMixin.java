package br.chede.sinopartido.client.mixin;

import br.chede.sinopartido.client.Estado;
import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.math.Axis;
import net.minecraft.client.Minecraft;
import net.minecraft.client.renderer.GameRenderer;
import net.minecraft.util.Mth;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Tremor de câmera nos impactos. Respeita a opção de acessibilidade "inclinação ao sofrer dano". */
@Mixin(GameRenderer.class)
abstract class GameRendererMixin {
    @Inject(method = "bobHurt", at = @At("HEAD"))
    private void sinopartido$tremer(PoseStack p, float parc, CallbackInfo ci) {
        Minecraft mc = Minecraft.getInstance();
        float f = Estado.tremor * mc.options.damageTiltStrength().get().floatValue();
        if (f < .01f || mc.level == null) return;
        float t = mc.level.getGameTime() + parc;
        p.mulPose(Axis.ZP.rotationDegrees(Mth.sin(t * 2.3f) * f * 2.2f));
        p.mulPose(Axis.XP.rotationDegrees(Mth.cos(t * 2.9f) * f * 1.6f));
    }
}
