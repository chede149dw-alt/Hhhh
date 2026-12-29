package br.chede.sinopartido.core;

import net.minecraft.network.chat.Component;

/** Árvore de talentos: quatro ramos com cinco talentos de três níveis e um ápice. Um ponto a cada dois níveis. */
public final class Arvore {
    private Arvore() {}
    public static final int RAMOS = 4, NOS = 6, ARMA = 0, CORPO = 1, MAGIA = 2, ALMA = 3, APICE = 5, PARA_APICE = 8;
    public static final int[] COR = {0xE0703A, 0x7BC64A, 0x4FA8F0, 0xF0A0C0};

    public static int nivel(Dados d, int ramo, int no) { return d.arvore[ramo * NOS + no]; }
    public static int maximo(int no) { return no == APICE ? 1 : 3; }
    public static int gastos(Dados d) { int n = 0; for (int x : d.arvore) n += x; return n; }
    public static int noRamo(Dados d, int ramo) { int n = 0; for (int i = 0; i < NOS; i++) n += nivel(d, ramo, i); return n; }
    public static int livres(Dados d) { return Math.max(0, d.nivel / 2 + d.talentosBonus - gastos(d)); }
    public static boolean pode(Dados d, int ramo, int no) { return livres(d) > 0 && nivel(d, ramo, no) < maximo(no) && (no == 0 || (no == APICE ? noRamo(d, ramo) >= PARA_APICE : nivel(d, ramo, no - 1) > 0)); }
    public static Component nome(int r, int n) { return Component.translatable("arvore.sinopartido." + r + "." + n); }
    public static Component descricao(int r, int n) { return Component.translatable("arvore.sinopartido." + r + "." + n + ".desc"); }
}
