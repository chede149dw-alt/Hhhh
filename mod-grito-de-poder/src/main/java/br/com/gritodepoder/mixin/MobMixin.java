package br.com.gritodepoder.mixin;

import br.com.gritodepoder.poder.Parados;
import net.minecraft.world.entity.Mob;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Desmaiado pelo Haki do Rei: continua caindo e apanhando, mas não pensa nem ataca. */
@Mixin(Mob.class)
public abstract class MobMixin {
    @Inject(method = "serverAiStep", at = @At("HEAD"), cancellable = true)
    private void gritodepoder$tonto(CallbackInfo ci) {
        Mob eu = (Mob) (Object) this;
        if (!Parados.semReacao(eu)) return;
        eu.xxa = 0;
        eu.zza = 0;
        eu.setJumping(false);
        eu.setXRot(55);
        ci.cancel();
    }
}
