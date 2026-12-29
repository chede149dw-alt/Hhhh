package br.chede.sinopartido.client.tela;

import br.chede.sinopartido.client.Estado;
import br.chede.sinopartido.client.SinoPartidoClient;
import br.chede.sinopartido.combate.Habilidades;
import br.chede.sinopartido.core.Dados;
import br.chede.sinopartido.core.Reino;
import br.chede.sinopartido.entidade.TipoChefe;
import br.chede.sinopartido.magia.Feitico;
import br.chede.sinopartido.rede.Rede;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.client.gui.screens.Screen;
import net.minecraft.network.chat.Component;
import net.minecraft.network.chat.MutableComponent;
import net.minecraft.util.FormattedCharSequence;
import net.minecraft.util.Mth;

/** Livro do Juramentado: atributos, feitiços, reinos, chefes e guia. */
public class TelaLivro extends Screen {
    private static final String[] ABAS = {"heroi", "feiticos", "reinos", "guia"};
    public int aba; private double rola; private int fimTexto;
    public TelaLivro() { super(Component.translatable("tela.sinopartido.livro")); }
    @Override public boolean isPauseScreen() { return false; }
    @Override public void renderBackground(GuiGraphics g, int mx, int my, float p) { g.fill(0, 0, width, height, 0x80060A14); }

    private static final int W = 340, H = 206;
    private int x() { return width / 2 - W / 2; } private int y() { return Math.max(24, height / 2 - H / 2 + 6); }
    private static Component tr(String k, Object... a) { return Component.translatable(k, a); }

    @Override public void render(GuiGraphics g, int mx, int my, float p) {
        super.render(g, mx, my, p);
        int x = x(), y = y();
        for (int i = 0; i < 4; i++) { int ax = x + 6 + i * 83; boolean s = i == aba; Ui.painel(g, ax, y - 17, 79, 18); Component c = tr("tela.sinopartido.aba." + ABAS[i]); if (s) g.fill(ax + 1, y - 16, ax + 78, y - 14, Ui.TURQUESA); g.drawString(font, c, ax + 39 - font.width(c) / 2, y - 11, s ? Ui.TURQUESA : Ui.dentro(mx, my, ax, y - 17, 79, 17) ? Ui.OURO : Ui.APAGADO); }
        Ui.painel(g, x, y, W, H);
        switch (aba) { case 0 -> heroi(g, x, y, mx, my); case 1 -> feiticos(g, x, y, mx, my); case 2 -> reinos(g, x, y); default -> guia(g, x, y); }
    }

    private void heroi(GuiGraphics g, int x, int y, int mx, int my) {
        Dados d = Estado.dados;
        Ui.painel(g, x + 8, y + 8, 92, 126); g.enableScissor(x + 9, y + 9, x + 99, y + 133); Ui.boneco(g, minecraft.player, x + 54, y + 122, 52, Mth.clamp((x + 54 - mx) * -.4f, -50, 50)); g.disableScissor();
        g.pose().pushPose(); g.pose().translate(0, 0, 300);
        Component n = d.juramento.nome(), e = d.especie.nome();
        Ui.icone(g, "juramento_" + d.juramento.id, x + 10, y + 138, 28); g.drawString(font, n, x + 42, y + 142, 0xFF000000 | d.juramento.cor); g.drawString(font, e, x + 42, y + 153, Ui.TEXTO);
        g.drawString(font, tr("tela.sinopartido.nivel", d.nivel, d.xp, d.xpProximo()), x + 110, y + 10, Ui.OURO); g.drawString(font, tr("tela.sinopartido.pontos", d.pontos), x + 110, y + 22, d.pontos > 0 ? Ui.TURQUESA : Ui.APAGADO);
        int[] v = {d.forca, d.vitalidade, d.destreza, d.espirito};
        for (int i = 0; i < 4; i++) { int ay = y + 38 + i * 17; g.drawString(font, tr("atributo.sinopartido." + i), x + 110, ay, Ui.TEXTO); g.drawString(font, "" + v[i], x + 178, ay, Ui.OURO); if (d.pontos > 0) { boolean em = Ui.dentro(mx, my, x + 194, ay - 3, 14, 13); Ui.painel(g, x + 194, ay - 3, 14, 13); g.drawString(font, "+", x + 198, ay, em ? Ui.TURQUESA : Ui.OURO); } }
        g.drawString(font, tr("tela.sinopartido.feitos", d.badaladas), x + 220, y + 38, Ui.APAGADO); g.drawString(font, tr("tela.sinopartido.libertos", d.libertos), x + 220, y + 50, Ui.APAGADO); g.drawString(font, tr("tela.sinopartido.missoes", d.missoesFeitas), x + 220, y + 62, Ui.APAGADO);
        for (int i = 0; i < 4; i++) { boolean tem = (d.fragmentos & 1 << i) != 0; Ui.painel(g, x + 220 + i * 28, y + 76, 25, 25); Ui.icone(g, "chefe_" + TipoChefe.values()[i].id, x + 222 + i * 28, y + 78, 21); if (!tem) g.fill(x + 222 + i * 28, y + 78, x + 243 + i * 28, y + 99, 0xD0101420); }
        for (int i = 0; i < 3; i++) {
            int hy = y + 112 + i * 30; boolean ok = d.nivel >= Habilidades.NIVEL[i]; Ui.icone(g, "hab_" + d.juramento.id + "_" + i, x + 110, hy, 24); String k = "habilidade.sinopartido." + d.juramento.id + "." + i;
            g.drawString(font, tr(k).copy().append(ok ? "  [" + SinoPartidoClient.HABS[i].getTranslatedKeyMessage().getString() + "]" : "  (" + Habilidades.NIVEL[i] + ")"), x + 138, hy + 1, ok ? Ui.OURO : Ui.APAGADO); pequeno(g, tr(k + ".desc"), x + 138, hy + 12, 194, Ui.TEXTO);
        }
        g.pose().popPose();
    }

    private void pequeno(GuiGraphics g, Component c, int x, int y, int larg, int cor) { g.pose().pushPose(); g.pose().translate(x, y, 0); g.pose().scale(.8f, .8f, 1); int i = 0; for (FormattedCharSequence s : font.split(c, (int) (larg / .8f))) g.drawString(font, s, 0, i++ * 10, cor); g.pose().popPose(); }

    private void feiticos(GuiGraphics g, int x, int y, int mx, int my) {
        Dados d = Estado.dados; pequeno(g, tr("tela.sinopartido.dica_voz", SinoPartidoClient.FALAR.getTranslatedKeyMessage(), SinoPartidoClient.LANCAR.getTranslatedKeyMessage(), SinoPartidoClient.RODA.getTranslatedKeyMessage()), x + 8, y + 7, W - 16, Ui.TURQUESA);
        for (Feitico f : Feitico.values()) {
            int i = f.ordinal(), fx = x + 8 + (i % 2) * 164, fy = y + 26 + (i / 2) * 25; boolean s = d.sabe(i), em = Ui.dentro(mx, my, fx, fy, 160, 23);
            Ui.painel(g, fx, fy, 160, 23); if (i == Estado.feiticoAtual) Ui.moldura(g, fx, fy, 160, 23, 0xFF000000 | f.cor); Ui.icone(g, "feitico_" + f.id, fx + 2, fy + 2, 19); if (!s) g.fill(fx + 2, fy + 2, fx + 21, fy + 21, 0xC0101420);
            g.drawString(font, s ? Component.literal("« " + f.palavras + " »") : f.nome(), fx + 25, fy + 3, s ? 0xFF000000 | f.cor : Ui.APAGADO);
            pequeno(g, s ? (f.veio > 0 ? tr("tela.sinopartido.custo_veio", f.veio) : tr("tela.sinopartido.custo_mana", f.mana)) : f.porNivel ? tr("tela.sinopartido.no_nivel", f.nivel) : tr("tela.sinopartido.no_pergaminho", f.nivel), fx + 25, fy + 13, 130, Ui.APAGADO);
            if (em) { g.renderTooltip(font, font.split(f.descricao(), 180), mx, my); }
        }
    }

    private void reinos(GuiGraphics g, int x, int y) {
        for (Reino r : Reino.values()) {
            int ry = y + 10 + r.ordinal() * 48, rep = Estado.dados.reputacao[r.ordinal()]; Ui.icone(g, "reino_" + r.id, x + 10, ry, 36);
            g.drawString(font, r.nome(), x + 54, ry, 0xFF000000 | r.cor); pequeno(g, r.lema(), x + 54, ry + 11, 270, Ui.APAGADO);
            int bx = x + 54, by = ry + 24, w = 200; g.fill(bx - 1, by - 1, bx + w + 1, by + 7, 0xFF0A0E18); g.fill(bx, by, bx + w, by + 6, 0xFF232B40); int m = bx + w / 2, q = m + rep; g.fill(Math.min(m, q), by, Math.max(m, q), by + 6, rep >= 0 ? 0xFF000000 | r.cor : 0xFFC04040); g.fill(m, by - 2, m + 1, by + 8, Ui.LATAO);
            g.drawString(font, tr("rep.sinopartido." + (rep <= -50 ? 0 : rep < 0 ? 1 : rep < 15 ? 2 : rep < 40 ? 3 : rep < 75 ? 4 : 5)).copy().append(" " + rep), bx + w + 8, by - 1, Ui.TEXTO);
        }
    }

    private void guia(GuiGraphics g, int x, int y) {
        g.enableScissor(x + 4, y + 4, x + W - 4, y + H - 4); int ty = y + 10 - (int) rola, y0 = ty;
        for (int i = 0; i < 9; i++) {
            g.drawString(font, tr("guia.sinopartido." + i + ".t"), x + 12, ty, Ui.OURO); ty += 12;
            for (FormattedCharSequence s : font.split(tr("guia.sinopartido." + i, SinoPartidoClient.FALAR.getTranslatedKeyMessage(), SinoPartidoClient.ESQUIVA.getTranslatedKeyMessage(), SinoPartidoClient.RODA.getTranslatedKeyMessage()), W - 30)) { g.drawString(font, s, x + 12, ty, Ui.TEXTO); ty += 10; } ty += 7;
        }
        fimTexto = ty - y0 - H + 20; g.disableScissor(); int bh = Math.max(16, (H - 16) * H / Math.max(H, ty - y0)), by = y + 8 + (int) ((H - 16 - bh) * rola / Math.max(1, fimTexto)); g.fill(x + W - 6, by, x + W - 4, by + bh, Ui.LATAO);
    }

    @Override public boolean mouseScrolled(double mx, double my, double h, double v) { rola = Mth.clamp(rola - v * 14, 0, Math.max(0, fimTexto)); return true; }
    @Override public boolean mouseClicked(double mx, double my, int b) {
        int x = x(), y = y();
        for (int i = 0; i < 4; i++) if (Ui.dentro(mx, my, x + 6 + i * 83, y - 17, 79, 17)) { aba = i; rola = 0; return true; }
        if (aba == 0) for (int i = 0; i < 4; i++) if (Ui.dentro(mx, my, x + 194, y + 35 + i * 17, 14, 13)) { SinoPartidoClient.enviar(Rede.ATRIBUTO, i, 0, 0); return true; }
        if (aba == 1) for (Feitico f : Feitico.values()) if (Estado.dados.sabe(f.ordinal()) && Ui.dentro(mx, my, x + 8 + (f.ordinal() % 2) * 164, y + 26 + (f.ordinal() / 2) * 25, 160, 23)) { Estado.feiticoAtual = f.ordinal(); return true; }
        return super.mouseClicked(mx, my, b);
    }
    @Override public boolean keyPressed(int k, int s, int m) { if (SinoPartidoClient.LIVRO.matches(k, s)) { onClose(); return true; } return super.keyPressed(k, s, m); }
}
