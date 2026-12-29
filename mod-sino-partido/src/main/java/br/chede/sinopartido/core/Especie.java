package br.chede.sinopartido.core;

import net.minecraft.network.chat.Component;
import net.minecraft.network.chat.MutableComponent;

/** Povos do mundo. Inspirados na fauna brasileira, cada um com um dom passivo. */
public enum Especie {
    HUMANO("humano", 0xD9B08C, 0, 0, 0, 0.00f),
    GUARA("guara", 0xC8642B, 0, 0, 1, 0.12f),
    TATUM("tatum", 0x9A7B5B, 4, 5, 0, -0.06f),
    ARARI("arari", 0x2F7FD1, -2, 0, 0, 0.05f),
    JACARIN("jacarin", 0x4E8B4A, 2, 2, 1, 0.00f),
    CAPIVAR("capivar", 0x9A6A3E, 4, 1, 0, 0.00f),
    CORUJAL("corujal", 0xD8C8A8, -1, 0, 0, 0.03f),
    BANDEIRIM("bandeirim", 0x5A5660, 2, 1, 2, -0.03f);

    public final String id;
    public final int cor;
    public final int vida;
    public final int armadura;
    public final int dano;
    public final float velocidade;

    Especie(String id, int cor, int vida, int armadura, int dano, float velocidade) {
        this.id = id; this.cor = cor; this.vida = vida; this.armadura = armadura; this.dano = dano; this.velocidade = velocidade;
    }

    public MutableComponent nome() { return Component.translatable("especie.sinopartido." + id); }
    public MutableComponent descricao() { return Component.translatable("especie.sinopartido." + id + ".desc"); }

    public static Especie de(int i) { Especie[] v = values(); return v[Math.floorMod(i, v.length)]; }
}
