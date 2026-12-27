package br.com.povminecraft.mixin;

import br.com.povminecraft.Gravador;
import net.minecraft.client.model.AbstractZombieModel;
import net.minecraft.client.model.HumanoidModel;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.world.entity.monster.Monster;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Os braços, pernas e cabeça do ator seguem o roteiro, não a animação padrão. */
@Mixin(AbstractZombieModel.class)
public abstract class PoseZumbi<T extends Monster> extends HumanoidModel<T> {
    private PoseZumbi(ModelPart raiz) {
        super(raiz);
    }

    @Inject(method = "setupAnim(Lnet/minecraft/world/entity/monster/Monster;FFFFF)V", at = @At("TAIL"))
    private void pov$pose(T e, float a, float b, float c, float d, float f, CallbackInfo ci) {
        Gravador.Pose p = Gravador.pose(e);
        if (p == null) return;
        girar(head, p.cabeca());
        girar(rightArm, p.direito());
        girar(leftArm, p.esquerdo());
        rightLeg.xRot = (float) Math.toRadians(p.pernas()[0]);
        leftLeg.xRot = (float) Math.toRadians(p.pernas()[1]);
        hat.copyFrom(head);
    }

    private static void girar(ModelPart m, float[] g) {
        m.setRotation((float) Math.toRadians(g[0]), (float) Math.toRadians(g[1]), (float) Math.toRadians(g[2]));
    }
}
