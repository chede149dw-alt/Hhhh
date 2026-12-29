package br.chede.sinopartido.core;

import net.minecraft.network.chat.Component;

/** Segundo Juramento, no nível 20: dois caminhos por classe. */
public enum Caminho {
    NENHUM(Juramento.NENHUM), TEMPESTADE(Juramento.GUERREIRO), DUELISTA(Juramento.GUERREIRO), FALCOEIRO(Juramento.ARQUEIRO), BRUMA(Juramento.ARQUEIRO),
    AURORA(Juramento.LANCEIRO), VANGUARDA(Juramento.LANCEIRO), BASTIAO(Juramento.GUARDIAO), RETALIADOR(Juramento.GUARDIAO);
    public static final int NIVEL = 20;
    public final Juramento de;
    Caminho(Juramento j) { de = j; }
    public String id() { return name().toLowerCase(java.util.Locale.ROOT); }
    public Component nome() { return Component.translatable("caminho.sinopartido." + id()); }
    public Component descricao() { return Component.translatable("caminho.sinopartido." + id() + ".desc"); }
    public static Caminho de(int i) { return i >= 0 && i < values().length ? values()[i] : NENHUM; }
    public static Caminho[] opcoes(Juramento j) { return java.util.Arrays.stream(values()).filter(c -> c.de == j && c != NENHUM).toArray(Caminho[]::new); }
}
