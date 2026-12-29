package br.chede.sinopartido.core;

import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.ResourceLocation;

/** Um contrato da guilda: abater criaturas ou entregar itens. */
public class Missao {
    public boolean entrega;
    public String alvo = "";
    public int total;
    public int feito;
    public int reino;
    public int moedas;
    public int xp;

    public CompoundTag salvar() {
        CompoundTag t = new CompoundTag();
        t.putBoolean("entrega", entrega); t.putString("alvo", alvo); t.putInt("total", total); t.putInt("feito", feito);
        t.putInt("reino", reino); t.putInt("moedas", moedas); t.putInt("xp", xp);
        return t;
    }

    public static Missao ler(CompoundTag t) {
        if (t.getString("alvo").isEmpty()) return null;
        Missao m = new Missao();
        m.entrega = t.getBoolean("entrega"); m.alvo = t.getString("alvo"); m.total = t.getInt("total"); m.feito = t.getInt("feito");
        m.reino = t.getInt("reino"); m.moedas = t.getInt("moedas"); m.xp = t.getInt("xp");
        return m;
    }

    public Component nomeAlvo() {
        ResourceLocation id = ResourceLocation.parse(alvo);
        return entrega ? BuiltInRegistries.ITEM.get(id).getDescription() : BuiltInRegistries.ENTITY_TYPE.get(id).getDescription();
    }

    public Component texto() {
        return Component.translatable(entrega ? "missao.sinopartido.entrega" : "missao.sinopartido.caca", total, nomeAlvo());
    }
}
