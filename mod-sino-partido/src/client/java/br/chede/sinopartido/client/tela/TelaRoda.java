package br.chede.sinopartido.client.tela;

import br.chede.sinopartido.client.Estado;
import br.chede.sinopartido.client.SinoPartidoClient;
import br.chede.sinopartido.magia.Feitico;
import br.chede.sinopartido.rede.Rede;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.client.gui.screens.Screen;
import net.minecraft.network.chat.Component;

import java.util.ArrayList;
import java.util.List;

/** Roda de feitiços: segure a tecla, aponte e solte para conjurar sem falar. */
public class TelaRoda extends Screen {
    private final List<Feitico> sei = new ArrayList<>(); private int alvo = -1;
    public TelaRoda() { super(Component.empty()); for (Feitico f : Feitico.values()) if (Estado.dados.sabe(f.ordinal())) sei.add(f); }
    @Override public boolean isPauseScreen() { return false; }
    @Override public void renderBackground(GuiGraphics g, int mx, int my, float p) { g.fill(0, 0, width, height, 0x70060A14); }

    @Override public void render(GuiGraphics g, int mx, int my, float p) {
        super.render(g, mx, my, p);
        int cx = width / 2, cy = height / 2, n = sei.size(); float r = Math.min(86, height * .34f); double dx = mx - cx, dy = my - cy;
        alvo = n > 0 && dx * dx + dy * dy > 400 ? Math.floorMod((int) Math.round((Math.atan2(dy, dx) + Math.PI / 2) / (Math.PI * 2) * n), n) : -1;
        for (int i = 0; i < n; i++) {
            Feitico f = sei.get(i); double a = i * Math.PI * 2 / n - Math.PI / 2; int x = (int) (cx + Math.cos(a) * r) - 15, y = (int) (cy + Math.sin(a) * r) - 15; boolean em = i == alvo;
            Ui.painel(g, x, y, 30, 30); if (em) Ui.moldura(g, x - 1, y - 1, 32, 32, 0xFF000000 | f.cor); Ui.icone(g, "feitico_" + f.id, x + 3, y + 3, 24);
            if (Estado.dados.recargaFeitico[f.ordinal()] > 0 || Estado.dados.mana < f.mana || Estado.dados.veio < f.veio) g.fill(x + 2, y + 2, x + 28, y + 28, 0xA0101420);
        }
        if (alvo >= 0) {
            Feitico f = sei.get(alvo); Component c = f.nome(), q = Component.literal("« " + f.palavras + " »"), k = f.veio > 0 ? Component.translatable("tela.sinopartido.custo_veio", f.veio) : Component.translatable("tela.sinopartido.custo_mana", f.mana);
            g.drawString(font, c, cx - font.width(c) / 2, cy - 16, 0xFF000000 | f.cor); g.drawString(font, q, cx - font.width(q) / 2, cy - 4, Ui.TEXTO); g.drawString(font, k, cx - font.width(k) / 2, cy + 8, Ui.APAGADO);
        }
    }

    @Override public boolean keyReleased(int k, int s, int m) { if (SinoPartidoClient.RODA.matches(k, s)) { conjurar(); return true; } return super.keyReleased(k, s, m); }
    @Override public boolean mouseClicked(double x, double y, int b) { if (b == 1 && alvo >= 0) { Estado.feiticoAtual = sei.get(alvo).ordinal(); onClose(); } else conjurar(); return true; }
    private void conjurar() { if (alvo >= 0) { Estado.feiticoAtual = sei.get(alvo).ordinal(); SinoPartidoClient.enviar(Rede.FEITICO, Estado.feiticoAtual, 0, 0); } onClose(); }
}
