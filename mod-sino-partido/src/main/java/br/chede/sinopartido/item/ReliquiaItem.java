package br.chede.sinopartido.item;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.SinoPartido;
import br.chede.sinopartido.core.Juramento;
import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.component.DataComponents;
import net.minecraft.network.chat.Component;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResultHolder;
import net.minecraft.world.entity.EquipmentSlotGroup;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.ai.attributes.AttributeModifier;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.*;
import net.minecraft.world.item.component.ItemAttributeModifiers;
import net.minecraft.world.item.component.Unbreakable;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.state.BlockState;

import java.util.List;

/** Arma jurada: nunca quebra, cresce com o dono, aceita uma runa. Botão direito guarda e apara. */
public class ReliquiaItem extends Item {
    public final Juramento juramento;
    private final double dano, vel, alcance;

    public ItemAttributeModifiers atributosDe(double bonus) { return atributos(dano + bonus, vel, alcance); }
    @Override public Component getName(ItemStack s) { return br.chede.sinopartido.core.Tempera.nome(s, juramento); }

    public ReliquiaItem(Juramento j, double dano, double vel, double alcance) {
        super(props().attributes(atributos(dano, vel, alcance)));
        this.juramento = j; this.dano = dano; this.vel = vel; this.alcance = alcance;
    }

    static Properties props() {
        return new Properties().stacksTo(1).rarity(Rarity.EPIC).fireResistant().component(DataComponents.UNBREAKABLE, new Unbreakable(false));
    }

    static ItemAttributeModifiers atributos(double dano, double vel, double alcance) {
        ItemAttributeModifiers.Builder b = ItemAttributeModifiers.builder()
                .add(Attributes.ATTACK_DAMAGE, new AttributeModifier(BASE_ATTACK_DAMAGE_ID, dano, AttributeModifier.Operation.ADD_VALUE), EquipmentSlotGroup.MAINHAND)
                .add(Attributes.ATTACK_SPEED, new AttributeModifier(BASE_ATTACK_SPEED_ID, vel, AttributeModifier.Operation.ADD_VALUE), EquipmentSlotGroup.MAINHAND);
        if (alcance != 0) b.add(Attributes.ENTITY_INTERACTION_RANGE, new AttributeModifier(SinoPartido.id("alcance"), alcance, AttributeModifier.Operation.ADD_VALUE), EquipmentSlotGroup.MAINHAND);
        return b.build();
    }

    @Override public boolean canAttackBlock(BlockState s, Level l, BlockPos p, Player j) { return !j.isCreative(); }
    @Override public UseAnim getUseAnimation(ItemStack s) { return UseAnim.BLOCK; }
    @Override public int getUseDuration(ItemStack s, LivingEntity e) { return 72000; }
    @Override public int getEnchantmentValue() { return 18; }
    @Override public boolean isEnchantable(ItemStack s) { return true; }
    @Override public boolean isFoil(ItemStack s) { return s.has(Registros.RUNA) || super.isFoil(s); }

    @Override public InteractionResultHolder<ItemStack> use(Level l, Player j, InteractionHand m) {
        if (m == InteractionHand.OFF_HAND) return InteractionResultHolder.pass(j.getItemInHand(m));
        j.startUsingItem(m);
        return InteractionResultHolder.consume(j.getItemInHand(m));
    }

    @Override public void appendHoverText(ItemStack s, TooltipContext c, List<Component> t, TooltipFlag f) {
        t.add(Component.translatable("dica.sinopartido.reliquia", juramento.nome()).withColor(juramento.cor));
        t.add(Component.translatable("dica.sinopartido.golpe." + juramento.id).withStyle(ChatFormatting.GRAY));
        int q = br.chede.sinopartido.core.Tempera.de(s);
        t.add(Component.translatable("dica.sinopartido.tempera." + q).withColor(new int[]{0x9AA0B0, 0xE0A850, 0x5FF0D0, 0xFFD98A}[q]));
        var fo = br.chede.sinopartido.core.Forma.de(s);
        if (fo != null) t.add(fo.efeito().copy().withColor(fo.cor));
        int r = s.getOrDefault(Registros.RUNA, 0);
        t.add(r == 0 ? Component.translatable("dica.sinopartido.sem_runa").withStyle(ChatFormatting.DARK_GRAY)
                : Component.translatable("dica.sinopartido.runa." + r).withStyle(ChatFormatting.LIGHT_PURPLE));
    }
}
