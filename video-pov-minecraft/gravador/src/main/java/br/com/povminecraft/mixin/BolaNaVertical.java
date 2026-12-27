package br.com.povminecraft.mixin;

import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.Constant;
import org.spongepowered.asm.mixin.injection.ModifyConstant;

/** Na tela em pé, a bola de energia carregando ficaria fora do quadro. */
@Mixin(targets = "br.com.gritodepoder.cliente.render.DesenhoPoderes", remap = false)
public abstract class BolaNaVertical {
    @ModifyConstant(method = "maosNoQuadril", constant = @Constant(doubleValue = 0.55), remap = false)
    private static double pov$perto(double v) {
        return 0.24;
    }
}
