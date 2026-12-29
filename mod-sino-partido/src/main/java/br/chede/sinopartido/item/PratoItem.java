package br.chede.sinopartido.item;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.core.*;
import net.minecraft.ChatFormatting;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.food.FoodProperties;
import net.minecraft.world.item.*;
import net.minecraft.world.level.Level;

import java.util.List;

/** Prato pronto. A qualidade (0 a 2) alonga os efeitos; o Banquete alcança o grupo inteiro. */
public class PratoItem extends Item {
    public final Receita receita;
    public PratoItem(Receita r) { super(new Properties().stacksTo(16).rarity(r == Receita.BANQUETE ? Rarity.EPIC : Rarity.UNCOMMON).food(new FoodProperties.Builder().nutrition(r.fome).saturationModifier(r.saciedade).alwaysEdible().build())); receita = r; }
    private static double tempo(ItemStack s) { return 1 + s.getOrDefault(Registros.QUALIDADE, 0) * 0.35; }

    @Override public ItemStack finishUsingItem(ItemStack s, Level l, LivingEntity e) {
        double t = tempo(s);
        if (e instanceof ServerPlayer j) {
            servir(j, t); Dados d = Progresso.de(j); if (receita == Receita.SORVETE) { d.mana = Math.min(d.manaMax(), d.mana + 60); d.sujo = true; }
            if (receita == Receita.BANQUETE) for (LivingEntity o : l.getEntitiesOfClass(LivingEntity.class, j.getBoundingBox().inflate(12), x -> x != j && (x instanceof ServerPlayer p && !p.isSpectator() || x instanceof br.chede.sinopartido.entidade.Companheiro c && c.dono() == j))) servir(o, t);
        }
        return super.finishUsingItem(s, l, e);
    }
    private void servir(LivingEntity e, double t) { e.addEffect(new MobEffectInstance(receita.a, (int) (receita.ta * 20 * t), receita.na)); if (receita.b != null) e.addEffect(new MobEffectInstance(receita.b, (int) (receita.tb * 20 * t), receita.nb)); if (receita == Receita.BANQUETE) e.heal(20); }

    @Override public Component getName(ItemStack s) { int q = s.getOrDefault(Registros.QUALIDADE, 0); return q == 0 ? super.getName(s) : Component.translatable("qualidade.sinopartido." + q, super.getName(s)); }
    @Override public void appendHoverText(ItemStack s, TooltipContext c, List<Component> t, TooltipFlag f) {
        t.add(linha(receita.a, receita.na, (int) (receita.ta * tempo(s)))); if (receita.b != null) t.add(linha(receita.b, receita.nb, (int) (receita.tb * tempo(s)))); if (receita == Receita.SORVETE || receita == Receita.BANQUETE) t.add(Component.translatable("dica.sinopartido." + receita.id()).withStyle(ChatFormatting.GRAY));
    }
    private static Component linha(net.minecraft.core.Holder<net.minecraft.world.effect.MobEffect> e, int n, int seg) { return Component.translatable(e.value().getDescriptionId()).append(n > 0 ? " " + "I".repeat(n + 1) : "").append(String.format(" (%d:%02d)", seg / 60, seg % 60)).withStyle(ChatFormatting.BLUE); }
}
