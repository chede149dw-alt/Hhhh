package br.com.povminecraft.mixin;

import br.com.povminecraft.Gravador;
import net.minecraft.client.renderer.entity.EntityRenderDispatcher;
import net.minecraft.client.renderer.entity.EntityRenderer;
import net.minecraft.world.entity.Entity;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

@Mixin(EntityRenderDispatcher.class)
public abstract class QuemDesenha {
    @Inject(method = "getRenderer", at = @At("HEAD"), cancellable = true)
    private <T extends Entity> void pov$boneco(T e, CallbackInfoReturnable<EntityRenderer<? super T>> ci) {
        var r = Gravador.desenhista(e);
        if (r != null) ci.setReturnValue((EntityRenderer<? super T>) (EntityRenderer<?>) r);
    }
}
