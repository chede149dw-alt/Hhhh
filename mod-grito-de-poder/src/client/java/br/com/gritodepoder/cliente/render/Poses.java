package br.com.gritodepoder.cliente.render;

import br.com.gritodepoder.cliente.VisaoLutador;
import br.com.gritodepoder.cliente.Visoes;
import br.com.gritodepoder.poder.Fase;
import net.minecraft.client.model.PlayerModel;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.util.Mth;
import net.minecraft.world.entity.Entity;

public final class Poses {
    private Poses() {
    }

    public static void aplicar(PlayerModel<?> m, Entity e, float idade) {
        VisaoLutador v = Visoes.de(e.getId());
        if (v == null || v.poder == null) return;
        float treme = Mth.sin(idade * 2.4F) * 0.02F;
        switch (v.poder) {
            case KAMEHAMEHA -> {
                if (v.fase == Fase.CARREGANDO) {
                    // Mãos em concha no lado direito do quadril.
                    bracos(m, 0.25F + treme, -0.25F, 0.12F, -0.75F + treme, 0.95F, 0.1F);
                    base(m, 0.32F);
                } else {
                    bracos(m, -Mth.HALF_PI + m.head.xRot + treme, -0.22F + m.head.yRot, 0, -Mth.HALF_PI + m.head.xRot - treme, 0.22F + m.head.yRot, 0);
                    base(m, 0.38F);
                }
            }
            case GENKI_DAMA -> bracos(m, -2.95F + treme, 0, 0.22F, -2.95F - treme, 0, -0.22F);
            case RASENGAN -> {
                m.rightArm.xRot = -1.25F + treme;
                m.rightArm.yRot = -0.1F;
                m.rightArm.zRot = 0;
            }
            case CHIDORI -> {
                if (v.fase == Fase.CARREGANDO) {
                    // Mão esquerda segurando o pulso direito.
                    bracos(m, -1.05F + treme * 2, -0.1F, 0, -0.85F, 0.75F, 0);
                    base(m, 0.35F);
                } else {
                    bracos(m, -Mth.HALF_PI + m.head.xRot, m.head.yRot, 0, 0.9F, 0, -0.35F);
                }
            }
            case SHINRA_TENSEI -> bracos(m, -Mth.HALF_PI, 0.35F, 0, -Mth.HALF_PI, -0.35F, 0);
            case SUPER_SAIYAJIN -> {
                bracos(m, -0.35F + treme * 2, 0, 0.55F, -0.35F - treme * 2, 0, -0.55F);
                m.head.xRot = -0.35F * v.carga(1F);
                m.hat.copyFrom(m.head);
                base(m, 0.12F);
            }
        }
        m.rightSleeve.copyFrom(m.rightArm);
        m.leftSleeve.copyFrom(m.leftArm);
        m.rightPants.copyFrom(m.rightLeg);
        m.leftPants.copyFrom(m.leftLeg);
    }

    private static void bracos(PlayerModel<?> m, float dx, float dy, float dz, float ex, float ey, float ez) {
        girar(m.rightArm, dx, dy, dz);
        girar(m.leftArm, ex, ey, ez);
    }

    /** Pernas afastadas, uma na frente da outra. */
    private static void base(PlayerModel<?> m, float abertura) {
        girar(m.rightLeg, abertura, 0, 0.1F);
        girar(m.leftLeg, -abertura, 0, -0.1F);
    }

    private static void girar(ModelPart p, float x, float y, float z) {
        p.xRot = x;
        p.yRot = y;
        p.zRot = z;
    }
}
