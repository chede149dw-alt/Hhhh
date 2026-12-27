package br.com.povminecraft.mixin;

import br.com.gritodepoder.cliente.GritoDePoderCliente;
import br.com.gritodepoder.rede.EstadoS2C;
import br.com.povminecraft.Gravador;
import net.minecraft.client.Minecraft;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(GritoDePoderCliente.class)
public abstract class EstadoDoRoteiro {
    @Inject(method = "receberEstado", at = @At("HEAD"), cancellable = true)
    private static void pov$soRoteiro(Minecraft mc, EstadoS2C e, CallbackInfo ci) {
        if (!Gravador.estadoDoRoteiro) ci.cancel();
    }
}
