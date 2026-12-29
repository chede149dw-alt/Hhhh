package br.chede.sinopartido.client.tela;

import br.chede.sinopartido.client.Estado;
import br.chede.sinopartido.client.SinoPartidoClient;
import br.chede.sinopartido.core.Arvore;
import br.chede.sinopartido.core.Dados;
import br.chede.sinopartido.rede.Rede;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.client.gui.screens.Screen;
import net.minecraft.network.chat.Component;
import net.minecraft.util.FormattedCharSequence;
import net.minecraft.util.Mth;

/** Árvore de talentos: quatro galhos que sobem do mesmo tronco até um ápice. */
public class TelaArvore extends Screen {
    private int foco = -1;
    public TelaArvore() { super(Component.translatable("tela.sinopartido.arvore")); }
    @Override public boolean isPauseScreen() { return false; }
    @Override public void renderBackground(GuiGraphics g, int mx, int my, float p) { g.fill(0, 0, width, height, 0x90060A14); }
    private static final int W = 356, H = 220;
    private int x0() { return width / 2 - W / 2; } private int y0() { return Math.max(4, height / 2 - H / 2); }
    private int nx(int r, int n) { double abre = (r - 1.5) * (26 + n * 9.5), onda = Math.sin(n * 1.5 + r) * 5; return (int) (x0() + W / 2.0 + abre * (n == 5 ? 1.02 : 1) * 1.18 + onda); }
    private int ny(int n) { return y0() + H - 72 - n * 21 - (n == Arvore.APICE ? 3 : 0); }
    private static int tam(int n) { return n == Arvore.APICE ? 24 : 18; }

    @Override public void render(GuiGraphics g, int mx, int my, float p) {
        super.render(g, mx, my, p); Dados d = Estado.dados; int x = x0(), y = y0(); Ui.painel(g, x, y, W, H); foco = -1;
        g.drawString(font, title, x + 10, y + 8, Ui.OURO); Component l = Component.translatable("tela.sinopartido.talentos", Arvore.livres(d)); g.drawString(font, l, x + W - 10 - font.width(l), y + 8, Arvore.livres(d) > 0 ? Ui.TURQUESA : Ui.APAGADO);
        int bx = x + W / 2, by = ny(0) + 26;
        for (int r = 0; r < 4; r++) for (int n = 0; n < 6; n++) { int ax = nx(r, n), ay = ny(n), qx = n == 0 ? bx : nx(r, n - 1), qy = n == 0 ? by : ny(n - 1); galho(g, qx, qy, ax, ay, Arvore.nivel(d, r, n) > 0 ? 0xFF000000 | Arvore.COR[r] : 0xFF3A3348, n == 0 ? 3 : 2); }
        g.fill(bx - 4, by - 2, bx + 4, by + 8, 0xFF5A4232); g.fill(bx - 2, by - 2, bx + 1, by + 8, 0xFF7A5A42);
        for (int r = 0; r < 4; r++) {
            for (int n = 0; n < 6; n++) {
                int t = tam(n), ax = nx(r, n) - t / 2, ay = ny(n) - t / 2, nv = Arvore.nivel(d, r, n); boolean pode = Arvore.pode(d, r, n), em = Ui.dentro(mx, my, ax, ay, t, t); if (em) foco = r * 6 + n;
                g.fill(ax - 1, ay - 1, ax + t + 1, ay + t + 1, nv > 0 ? 0xFF000000 | Arvore.COR[r] : pode ? Ui.LATAO : 0xFF2A2E40); g.fillGradient(ax, ay, ax + t, ay + t, nv > 0 ? 0xFF2A3248 : 0xFF161B2A, 0xFF10141F);
                if (pode && nv == 0) { int a = (int) (50 + 40 * Mth.sin((minecraft.level.getGameTime() + p) * .2f)); g.fill(ax, ay, ax + t, ay + t, a << 24 | Arvore.COR[r]); }
                Ui.icone(g, "ramo_" + r, ax + 2, ay + 2, t - 4); if (nv == 0) g.fill(ax, ay, ax + t, ay + t, pode ? 0x60101420 : 0xB0101420); if (em) Ui.moldura(g, ax - 2, ay - 2, t + 4, t + 4, Ui.TURQUESA);
                for (int k = 0; k < Arvore.maximo(n); k++) { int px = ax + t / 2 - Arvore.maximo(n) * 2 + k * 4; g.fill(px, ay + t + 2, px + 3, ay + t + 4, k < nv ? Ui.OURO : 0xFF3A4258); }
            }
        }
        Ui.painel(g, x + 6, y + H - 40, W - 12, 34);
        if (foco >= 0) {
            int r = foco / 6, n = foco % 6; g.drawString(font, Arvore.nome(r, n).copy().append("  " + Arvore.nivel(d, r, n) + "/" + Arvore.maximo(n)), x + 13, y + H - 35, 0xFF000000 | Arvore.COR[r]);
            Component c = Arvore.descricao(r, n); if (n == Arvore.APICE && Arvore.nivel(d, r, n) == 0) c = c.copy().append(" ").append(Component.translatable("tela.sinopartido.apice", Arvore.noRamo(d, r), Arvore.PARA_APICE)); int k = 0; for (FormattedCharSequence s : font.split(c, (int) ((W - 28) / .8f))) { g.pose().pushPose(); g.pose().translate(x + 13, y + H - 24 + k++ * 8, 0); g.pose().scale(.8f, .8f, 1); g.drawString(font, s, 0, 0, Ui.TEXTO); g.pose().popPose(); }
        } else for (int r = 0; r < 4; r++) { Component c = Component.translatable("arvore.sinopartido." + r); g.drawString(font, c, x + 14 + r * 85, y + H - 27, 0xFF000000 | Arvore.COR[r]); g.drawString(font, "" + Arvore.noRamo(d, r), x + 18 + r * 85 + font.width(c), y + H - 27, Ui.APAGADO); }
    }

    private static void galho(GuiGraphics g, int x1, int y1, int x2, int y2, int cor, int e) { int n = Math.max(Math.abs(x2 - x1), Math.abs(y2 - y1)); for (int i = 0; i <= n; i++) { double t = i / (double) Math.max(1, n), s = t * t * (3 - 2 * t); int x = (int) Math.round(x1 + (x2 - x1) * s), y = (int) Math.round(y1 + (y2 - y1) * t); g.fill(x - e / 2, y - e / 2, x - e / 2 + e, y - e / 2 + e, cor); } }
    @Override public boolean mouseClicked(double mx, double my, int b) { if (foco >= 0 && Arvore.pode(Estado.dados, foco / 6, foco % 6)) { SinoPartidoClient.enviar(Rede.TALENTO, foco, 0, 0); return true; } return super.mouseClicked(mx, my, b); }
    @Override public boolean keyPressed(int k, int s, int m) { if (SinoPartidoClient.ARVORE.matches(k, s)) { onClose(); return true; } return super.keyPressed(k, s, m); }
}
