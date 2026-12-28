package br.com.gritodepoder.cliente.mixin;

import br.com.gritodepoder.cliente.GritoDePoderCliente;
import br.com.gritodepoder.cliente.VisaoLutador;
import br.com.gritodepoder.cliente.Visoes;
import br.com.gritodepoder.cliente.render.Tremor;
import br.com.gritodepoder.entidade.Invocado;
import br.com.gritodepoder.entidade.Kurama;
import br.com.gritodepoder.poder.Constelacao;
import net.minecraft.client.Camera;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.ClipContext;
import net.minecraft.world.phys.HitResult;
import net.minecraft.world.phys.Vec3;
import net.minecraft.util.Mth;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Shadow;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.ModifyArg;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Treme a câmera sem mexer na mira de verdade do jogador. */
@Mixin(Camera.class)
public abstract class CameraMixin {
    @Shadow
    private Entity entity;
    @Shadow
    private float xRot;
    @Shadow
    private float yRot;

    @Shadow
    protected abstract void setRotation(float yRot, float xRot);

    /** Montado num gigante, a câmera de fora se afasta para ele caber na tela. */
    @ModifyArg(method = "setup", at = @At(value = "INVOKE", target = "Lnet/minecraft/client/Camera;getMaxZoom(F)F"))
    private float gritodepoder$afastar(float d) {
        return entity != null && entity.getVehicle() instanceof Invocado i ? d + (i instanceof br.com.gritodepoder.entidade.RaposaBoreal ? 0.5F : i instanceof Kurama ? 9 : 14) * i.getScale() : gritodepoder$sacrificio() ? d + 7 : d;
    }

    private boolean gritodepoder$sacrificio() {
        VisaoLutador v = entity == null ? null : Visoes.de(entity.getId());
        return v != null && v.poder == br.com.gritodepoder.poder.Poder.ULTIMA_ESTRELA;
    }

    @Shadow
    protected abstract void setPosition(Vec3 p);

    /** Câmera de cinema do chamado: de baixo, olhando o céu abrir; desce com a estrela e termina na frente de quem vestiu. */
    @Inject(method = "setup", at = @At("TAIL"))
    private void gritodepoder$cinema(BlockGetter mundo, Entity e, boolean terceira, boolean espelhada, float pt, CallbackInfo ci) {
        if (!GritoDePoderCliente.assistindo() || !terceira) return;
        VisaoLutador v = Visoes.de(e.getId());
        if (v == null) return;
        if (v.poder == br.com.gritodepoder.poder.Poder.ULTIMA_ESTRELA) return;
        double alto, longe;
        if (v.transformacao != null && v.transformacao.armadura() && v.poder == null) {
            double t = v.vestindo + pt, cai = Mth.clamp((t - 3) / (Constelacao.CAI - 3), 0, 1), chega = Mth.clamp((t - Constelacao.VEM) / 40, 0, 1);
            alto = Mth.lerp(cai * cai, 9.5, 2.6) - 1.3 * chega;
            longe = 10 - 5.5 * chega * chega * (3 - 2 * chega);
        } else {
            alto = 9.5 * Math.min(1, v.carga(pt) * 3) + 1.5;
            longe = 10;
        }
        double g = Math.toRadians(e.getViewYRot(pt)) + 0.35;
        Vec3 pes = e.getPosition(pt), de = pes.add(0, 1.4, 0), ate = pes.add(-Math.sin(g) * longe, 1.1, Math.cos(g) * longe);
        HitResult b = e.level().clip(new ClipContext(de, ate, ClipContext.Block.VISUAL, ClipContext.Fluid.NONE, e));
        if (b.getType() != HitResult.Type.MISS) ate = de.lerp(b.getLocation(), 0.88);
        Vec3 d = pes.add(0, alto, 0).subtract(ate);
        setPosition(ate);
        setRotation((float) Math.toDegrees(Math.atan2(-d.x, d.z)), (float) -Math.toDegrees(Math.atan2(d.y, d.horizontalDistance())));
    }

    @Inject(method = "setup", at = @At("TAIL"))
    private void gritodepoder$tremer(BlockGetter mundo, Entity entidade, boolean terceira, boolean espelhada, float pt, CallbackInfo ci) {
        float f = Tremor.forca(pt);
        if (f <= 0) return;
        double t = (entidade.tickCount + pt) * 1.9;
        setRotation(yRot + f * (float) (Math.sin(t * 2.3) * 0.6 + Math.sin(t * 3.7) * 0.4), xRot + f * (float) (Math.sin(t * 2.9 + 1) * 0.6 + Math.sin(t * 4.3) * 0.4));
    }
}
