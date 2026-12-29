package br.chede.sinopartido;

import net.minecraft.world.effect.MobEffect;
import net.minecraft.world.effect.MobEffectCategory;
import net.minecraft.world.entity.ai.attributes.AttributeModifier;
import net.minecraft.world.entity.ai.attributes.Attributes;

/** Efeitos de status próprios. */
public class Efeitos extends MobEffect {
    protected Efeitos(MobEffectCategory c, int cor) { super(c, cor); }

    static MobEffect atordoado() {
        return new Efeitos(MobEffectCategory.HARMFUL, 0xF2D35B)
                .addAttributeModifier(Attributes.MOVEMENT_SPEED, SinoPartido.id("atordoado_v"), -0.95, AttributeModifier.Operation.ADD_MULTIPLIED_TOTAL)
                .addAttributeModifier(Attributes.ATTACK_DAMAGE, SinoPartido.id("atordoado_d"), -0.6, AttributeModifier.Operation.ADD_MULTIPLIED_TOTAL);
    }

    static MobEffect enraizado() {
        return new Efeitos(MobEffectCategory.HARMFUL, 0x6B8E3A)
                .addAttributeModifier(Attributes.MOVEMENT_SPEED, SinoPartido.id("enraizado_v"), -1.0, AttributeModifier.Operation.ADD_MULTIPLIED_TOTAL)
                .addAttributeModifier(Attributes.JUMP_STRENGTH, SinoPartido.id("enraizado_p"), -1.0, AttributeModifier.Operation.ADD_MULTIPLIED_TOTAL);
    }

    static MobEffect furia() {
        return new Efeitos(MobEffectCategory.BENEFICIAL, 0xE0503A)
                .addAttributeModifier(Attributes.ATTACK_DAMAGE, SinoPartido.id("furia_d"), 0.25, AttributeModifier.Operation.ADD_MULTIPLIED_TOTAL)
                .addAttributeModifier(Attributes.ATTACK_SPEED, SinoPartido.id("furia_a"), 0.2, AttributeModifier.Operation.ADD_MULTIPLIED_TOTAL)
                .addAttributeModifier(Attributes.MOVEMENT_SPEED, SinoPartido.id("furia_v"), 0.1, AttributeModifier.Operation.ADD_MULTIPLIED_TOTAL);
    }
}
