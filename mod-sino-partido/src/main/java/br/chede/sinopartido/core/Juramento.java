package br.chede.sinopartido.core;

import net.minecraft.network.chat.Component;
import net.minecraft.network.chat.MutableComponent;

/** Os quatro juramentos: a classe escolhida ao entrar no mundo. */
public enum Juramento {
    NENHUM("nenhum", 0x888888, 0, 0, 0),
    GUERREIRO("guerreiro", 0xE0703A, 4, 100, 80),
    ARQUEIRO("arqueiro", 0x58B368, 0, 110, 100),
    LANCEIRO("lanceiro", 0x3FA7D6, 2, 120, 80),
    GUARDIAO("guardiao", 0xE3B448, 8, 100, 110);

    public final String id;
    public final int cor;
    public final int vida;
    public final int vigor;
    public final int mana;

    Juramento(String id, int cor, int vida, int vigor, int mana) {
        this.id = id; this.cor = cor; this.vida = vida; this.vigor = vigor; this.mana = mana;
    }

    public MutableComponent nome() { return Component.translatable("juramento.sinopartido." + id); }
    public MutableComponent descricao() { return Component.translatable("juramento.sinopartido." + id + ".desc"); }

    public static Juramento de(int i) { Juramento[] v = values(); return v[Math.floorMod(i, v.length)]; }
}
