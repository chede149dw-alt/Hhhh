package br.chede.sinopartido.core;

import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.ResourceLocation;

/** Um contrato da guilda ou um capítulo da campanha de um soberano. */
public class Missao {
    public static final int CACA = 0, ENTREGA = 1, LIBERTAR = 2, BADALADA = 3, SANTUARIO = 4, MENSAGEIRO = 5, ARENA = 6, FALAR = 7, DUELO = 8, AVESSO = 9, ELITE = 10, MASMORRA = 11;
    public boolean entrega;
    public int tipo;
    public int capitulo; // 0 = contrato da guilda
    public String alvo = "";
    public int total;
    public int feito;
    public int reino;
    public int moedas;
    public int xp;

    public CompoundTag salvar() {
        CompoundTag t = new CompoundTag();
        t.putBoolean("entrega", entrega); t.putInt("tipo", tipo); t.putInt("cap", capitulo); t.putString("alvo", alvo); t.putInt("total", total); t.putInt("feito", feito);
        t.putInt("reino", reino); t.putInt("moedas", moedas); t.putInt("xp", xp);
        return t;
    }

    public static Missao ler(CompoundTag t) {
        if (t.getString("alvo").isEmpty()) return null;
        Missao m = new Missao();
        m.entrega = t.getBoolean("entrega"); m.tipo = t.contains("tipo") ? t.getInt("tipo") : m.entrega ? ENTREGA : CACA; m.capitulo = t.getInt("cap"); m.alvo = t.getString("alvo"); m.total = t.getInt("total"); m.feito = t.getInt("feito");
        m.reino = t.getInt("reino"); m.moedas = t.getInt("moedas"); m.xp = t.getInt("xp");
        return m;
    }

    public Component nomeAlvo() {
        if (tipo == FALAR) return Component.translatable("personagem.sinopartido." + alvo);
        if (tipo > ENTREGA) return tipo == MENSAGEIRO ? Component.translatable("reino.sinopartido." + alvo) : Component.empty();
        ResourceLocation id = ResourceLocation.parse(alvo);
        return entrega ? BuiltInRegistries.ITEM.get(id).getDescription() : BuiltInRegistries.ENTITY_TYPE.get(id).getDescription();
    }

    public Component texto() {
        return tipo > ENTREGA ? Component.translatable("missao.sinopartido." + tipo, total, nomeAlvo()) : Component.translatable(entrega ? "missao.sinopartido.entrega" : "missao.sinopartido.caca", total, nomeAlvo());
    }
}
