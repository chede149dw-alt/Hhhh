package br.chede.sinopartido.core;

import br.chede.sinopartido.Registros;
import net.minecraft.core.Holder;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.effect.MobEffect;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;

import java.util.*;

/** Pratos do fogareiro. A ordem dos ingredientes não importa, e quem erra ganha uma gororoba. */
public enum Receita {
    MOQUECA(8, 0.9f, "file_de_piranha file_de_piranha minecraft:carrot", MobEffects.REGENERATION, 60, 0, MobEffects.WATER_BREATHING, 240, 0),
    CHURRASCO(10, 1f, "carne_de_caca carne_de_caca minecraft:sweet_berries", MobEffects.DAMAGE_BOOST, 180, 0, null, 0, 0),
    CALDO_DE_RAIZ(7, 0.8f, "raiz_brava minecraft:potato minecraft:brown_mushroom", MobEffects.DAMAGE_RESISTANCE, 180, 0, null, 0, 0),
    CUSCUZ(6, 0.7f, "minecraft:wheat minecraft:wheat minecraft:egg", MobEffects.DIG_SPEED, 240, 1, null, 0, 0),
    SORVETE(4, 0.5f, "gelo_doce minecraft:sugar minecraft:apple", MobEffects.FIRE_RESISTANCE, 180, 0, null, 0, 0),
    FAROFA(7, 0.8f, "carne_de_caca minecraft:wheat minecraft:egg", MobEffects.MOVEMENT_SPEED, 180, 1, null, 0, 0),
    PAO_DE_ESPORO(6, 0.7f, "chapeu_de_esporo minecraft:wheat minecraft:wheat", MobEffects.NIGHT_VISION, 300, 0, MobEffects.JUMP, 180, 1),
    ENSOPADO_DE_ASA(8, 0.8f, "asa_de_morcegal minecraft:potato minecraft:carrot", MobEffects.SLOW_FALLING, 120, 0, MobEffects.MOVEMENT_SPEED, 180, 0),
    TORTA_DA_LUA(6, 0.8f, "minecraft:glow_berries minecraft:sugar minecraft:egg", MobEffects.LUCK, 300, 1, MobEffects.ABSORPTION, 180, 1),
    BANQUETE(14, 1.2f, "carne_de_caca file_de_piranha raiz_brava chapeu_de_esporo", MobEffects.HEALTH_BOOST, 300, 2, MobEffects.DAMAGE_BOOST, 240, 1);

    public final int fome; public final float saciedade; public final List<String> itens; public final Holder<MobEffect> a, b; public final int ta, na, tb, nb;
    Receita(int fome, float sac, String itens, Holder<MobEffect> a, int ta, int na, Holder<MobEffect> b, int tb, int nb) {
        this.fome = fome; saciedade = sac; List<String> v = new ArrayList<>(); for (String s : itens.split(" ")) v.add(s.contains(":") ? s : "sinopartido:" + s); Collections.sort(v); this.itens = List.copyOf(v); this.a = a; this.ta = ta; this.na = na; this.b = b; this.tb = tb; this.nb = nb;
    }
    public String id() { return name().toLowerCase(Locale.ROOT); }
    public Item prato() { return Registros.PRATOS.get(ordinal()); }
    public List<ItemStack> mostra() { return itens.stream().map(s -> new ItemStack(BuiltInRegistries.ITEM.get(ResourceLocation.parse(s)))).toList(); }

    public static Receita de(List<ItemStack> panela) {
        List<String> v = new ArrayList<>(); for (ItemStack s : panela) v.add(BuiltInRegistries.ITEM.getKey(s.getItem()).toString()); Collections.sort(v);
        for (Receita r : values()) if (r.itens.equals(v)) return r; return null;
    }
}
