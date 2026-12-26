package br.com.gritodepoder.cliente.mixin;

import br.com.gritodepoder.cliente.render.Poses;
import net.minecraft.client.model.PlayerModel;
import net.minecraft.world.entity.LivingEntity;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Coloca o corpo do jogador na pose do golpe. */
@Mixin(PlayerModel.class)
public abstract class ModeloJogadorMixin<T extends LivingEntity> {
    @Inject(method = "setupAnim(Lnet/minecraft/world/entity/LivingEntity;FFFFF)V", at = @At("TAIL"))
    private void gritodepoder$pose(T entidade, float passo, float velocidade, float idade, float yaw, float pitch, CallbackInfo ci) {
        Poses.aplicar((PlayerModel<?>) (Object) this, entidade, idade);
    }
}
