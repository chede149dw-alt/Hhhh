package br.com.povminecraft.mixin;

import br.com.povminecraft.Gravador;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Pseudo;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.ModifyVariable;

/** A água e as nuvens do shader seguem o relógio do vídeo. Sem o Iris instalado, não faz nada. */
@Pseudo
@Mixin(targets = "net.irisshaders.iris.uniforms.SystemTimeUniforms$Timer", remap = false)
public abstract class RelogioDoShader {
    @ModifyVariable(method = "beginFrame(J)V", at = @At("HEAD"), argsOnly = true, remap = false, require = 0)
    private long pov$relogio(long real) {
        return Gravador.nanos(real);
    }
}
