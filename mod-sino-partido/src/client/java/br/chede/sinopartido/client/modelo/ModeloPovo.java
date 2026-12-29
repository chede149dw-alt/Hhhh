package br.chede.sinopartido.client.modelo;

import br.chede.sinopartido.entidade.Companheiro;
import br.chede.sinopartido.entidade.Morador;
import net.minecraft.client.model.HumanoidModel;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.util.Mth;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.Mob;
import net.minecraft.world.item.Items;

import java.util.Map;

/** Corpo humanoide com caudas, orelhas, asas e capa que se mexem. */
public class ModeloPovo<T extends LivingEntity> extends HumanoidModel<T> {
    private final Map<String, ModelPart> p;

    public ModeloPovo(String nome, ModelPart raiz) { super(raiz); p = Geo.pecas(nome, raiz); }

    @Override public void setupAnim(T e, float a, float f, float i, float y, float x) {
        extras(p, e, a, f, i);
        boolean arco = e instanceof Mob m && m.isAggressive() && m.getMainHandItem().is(Items.BOW);
        rightArmPose = arco ? ArmPose.BOW_AND_ARROW : e.getMainHandItem().isEmpty() ? ArmPose.EMPTY : ArmPose.ITEM;
        super.setupAnim(e, a, f, i, y, x);
        if (e instanceof Companheiro c) {
            if (c.cativo()) { rightArm.xRot = leftArm.xRot = -.75f; rightArm.yRot = -.45f; leftArm.yRot = .45f; head.xRot += .35f; body.xRot = .12f; }
            if (c.ferido()) { rightArm.xRot = -.6f; leftArm.xRot = -.3f; head.xRot = .6f; rightLeg.xRot = -1.5f; leftLeg.xRot = -1.35f; rightLeg.yRot = .25f; leftLeg.yRot = -.25f; }
        } else if (e instanceof Morador m && f < .05f) switch (m.oficio()) {
            case FERREIRO -> rightArm.xRot = -1.2f + Math.max(0, Mth.sin(i * .25f)) * -1.1f;
            case MAGO -> { rightArm.xRot = -1.1f + Mth.sin(i * .06f) * .12f; rightArm.zRot = -.15f; }
            case REI, GUILDA -> { rightArm.xRot = leftArm.xRot = -.65f; rightArm.yRot = -.5f; leftArm.yRot = .5f; }
            default -> { }
        }
        hat.copyFrom(head);
    }

    /** Balanço de caudas, orelhas, cristas e capa. Também usado nos adornos dos jogadores. */
    public static void extras(Map<String, ModelPart> p, LivingEntity e, float a, float f, float i) {
        f = Math.min(1, f);
        for (Map.Entry<String, ModelPart> q : p.entrySet()) {
            String n = q.getKey(); ModelPart m = q.getValue();
            if (n.startsWith("cauda")) { m.resetPose(); m.yRot += Mth.sin(i * .11f - (n.endsWith("2") ? .8f : 0)) * .22f; m.xRot += f * .35f; }
            else if (n.startsWith("orelha")) { m.resetPose(); int piscada = (e.getId() * 37 + (int) i) % 110; if (piscada < 5) m.zRot += Mth.sin(piscada * 1.3f) * .2f; }
            else if (n.startsWith("crista")) { m.resetPose(); m.xRot += Mth.sin(i * .08f + n.charAt(n.length() - 1)) * .06f - f * .15f; }
            else if (n.equals("capa") || n.equals("juba") || n.equals("rabo")) { m.resetPose(); m.xRot += f * (n.equals("capa") ? .75f : .35f) + Mth.sin(i * .07f) * .04f; }
            else if (n.startsWith("asa_")) { m.resetPose(); if (!e.onGround()) m.zRot += Mth.sin(i * .9f) * .5f * (n.endsWith("left") ? -1 : 1); }
        }
    }
}
