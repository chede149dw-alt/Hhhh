package br.com.povminecraft.mixin;

import br.com.povminecraft.Gravador;
import net.minecraft.client.player.AbstractClientPlayer;
import net.minecraft.client.resources.PlayerSkin;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

@Mixin(AbstractClientPlayer.class)
public abstract class MinhaSkin {
    @Inject(method = "getSkin", at = @At("HEAD"), cancellable = true)
    private void pov$skin(CallbackInfoReturnable<PlayerSkin> ci) {
        if (Gravador.skin != null) ci.setReturnValue(new PlayerSkin(Gravador.skin, null, null, null, PlayerSkin.Model.WIDE, true));
    }
}
