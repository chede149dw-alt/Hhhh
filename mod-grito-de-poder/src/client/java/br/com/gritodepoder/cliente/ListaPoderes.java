package br.com.gritodepoder.cliente;

import br.com.gritodepoder.cliente.render.Brilho;
import br.com.gritodepoder.poder.Poder;
import net.minecraft.client.gui.Font;
import net.minecraft.client.gui.GuiGraphics;

import java.util.List;
import java.util.function.ToIntFunction;

/** Os nomes dos golpes em três colunas, com rolagem quando não cabem. */
final class ListaPoderes {
    private static final int COLUNAS = 3, LARGURA = 106;
    private final List<Poder> itens;
    private int rolou, sobra;

    ListaPoderes(List<Poder> itens) {
        this.itens = itens;
    }

    /** @return o golpe embaixo do mouse, ou null */
    Poder desenhar(GuiGraphics g, Font fonte, int x, int y, int fim, int mx, int my, Poder aceso, ToIntFunction<Poder> cor) {
        int total = (itens.size() + COLUNAS - 1) / COLUNAS;
        int alt = Math.clamp((fim - y) / total, 10, 14), cabem = Math.max(1, Math.min(total, (fim - y) / alt));
        sobra = total - cabem;
        rolou = Math.clamp(rolou, 0, sobra);
        g.fill(x - 5, y - 4, x + 319, y + cabem * alt + 1, 0xA0101018);
        Poder embaixo = null;
        for (int i = 0; i < itens.size(); i++) {
            // Em linhas, da esquerda para a direita: rolar não troca ninguém de coluna.
            int linha = i / COLUNAS - rolou;
            if (linha < 0 || linha >= cabem) continue;
            Poder p = itens.get(i);
            int cx = x + i % COLUNAS * LARGURA, cy = y + linha * alt;
            boolean emCima = mx >= cx && mx < cx + LARGURA - 2 && my >= cy - 1 && my < cy + alt - 1;
            if (emCima) embaixo = p;
            if (p == aceso) g.fill(cx - 2, cy - 1, cx + LARGURA - 3, cy + 9, 0xFF000000 | Brilho.escurecer(p.cor, 0.45));
            else if (emCima) g.fill(cx - 2, cy - 1, cx + LARGURA - 3, cy + 9, 0x50FFFFFF);
            g.drawString(fonte, fonte.plainSubstrByWidth(p.nome.startsWith("Jutsu") ? p.curto() : nome(p), LARGURA), cx, cy, cor.applyAsInt(p));
        }
        if (sobra > 0) {
            int h = cabem * alt, barra = Math.max(8, h * cabem / total), onde = y + (h - barra) * rolou / sobra;
            g.fill(x + 314, y - 2, x + 317, y + h - 1, 0x60000000);
            g.fill(x + 314, onde - 2, x + 317, onde + barra - 1, 0xFFB0B0C0);
        }
        return embaixo;
    }

    boolean rolar(double quanto) {
        int antes = rolou;
        rolou = Math.clamp(rolou - (int) Math.signum(quanto), 0, Math.max(0, sobra));
        return antes != rolou;
    }

    /** Leva a lista até o golpe, para ele ficar à vista. */
    void mostrar(Poder p) {
        int i = itens.indexOf(p);
        if (i >= 0) rolou = Math.max(0, i / COLUNAS - 3);
    }

    /** O que se grita primeiro. */
    static String nome(Poder p) {
        return p == Poder.EXPANSAO_DE_DOMINIO ? "Expansão de Domínio" : p.feitico() ? "✦ " + p.nome : p.nome;
    }
}
