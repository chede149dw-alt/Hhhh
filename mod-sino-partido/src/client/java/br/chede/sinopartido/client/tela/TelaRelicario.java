package br.chede.sinopartido.client.tela;

import br.chede.sinopartido.client.Estado;
import br.chede.sinopartido.client.SinoPartidoClient;
import br.chede.sinopartido.core.Dados;
import br.chede.sinopartido.core.Forma;
import br.chede.sinopartido.entidade.MenuRelicario;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.client.gui.screens.inventory.AbstractContainerScreen;
import net.minecraft.network.chat.Component;
import net.minecraft.util.Mth;
import net.minecraft.world.entity.player.Inventory;
import net.minecraft.world.inventory.Slot;
import net.minecraft.world.item.ItemStack;

import java.util.ArrayList;
import java.util.List;

/** Relicário: a relíquia no centro, a oferenda embaixo e as dezesseis formas à direita. */
public class TelaRelicario extends AbstractContainerScreen<MenuRelicario> {
    private static final int[] RARO = {0xFFB0B8C8, 0xFF6AA8FF, 0xFFC08AF0, 0xFFFFD98A};
    public TelaRelicario(MenuRelicario m, Inventory i, Component t) { super(m, i, t); imageWidth = 340; imageHeight = 216; }
    private static Component tr(String k, Object... a) { return Component.translatable(k, a); }
    @Override protected void renderLabels(GuiGraphics g, int mx, int my) { }
    private int fx(int i) { return leftPos + 89 + (i % 8) * 30; } private int fy(int i) { return topPos + 24 + (i / 8) * 48; }
    private ItemStack reliquia() { var j = minecraft.player; var r = br.chede.sinopartido.Registros.RELIQUIAS.get(Estado.dados.juramento); if (j.getMainHandItem().is(r)) return j.getMainHandItem(); for (ItemStack s : j.getInventory().items) if (s.is(r)) return s; return ItemStack.EMPTY; }

    @Override protected void renderBg(GuiGraphics g, float p, int mx, int my) {
        int x = leftPos, y = topPos; Dados d = Estado.dados; Ui.painel(g, x, y, imageWidth, imageHeight); g.drawString(font, title, x + 10, y + 8, Ui.OURO);
        Component c = tr("tela.sinopartido.formas", Integer.bitCount(d.formas), Forma.values().length); g.drawString(font, c, x + imageWidth - 10 - font.width(c), y + 8, Ui.APAGADO);
        ItemStack s = reliquia(); Forma at = Forma.de(s); Ui.painel(g, x + 9, y + 22, 72, 70); float t = minecraft.level.getGameTime() + p; int cor = at == null ? d.juramento.cor : at.cor;
        for (int i = 0; i < 14; i++) { double a = i * .449 + t * .02; int px = (int) (x + 45 + Math.cos(a) * 29), py = (int) (y + 57 + Math.sin(a) * 28); g.fill(px, py, px + 2, py + 2, (int) (120 + 80 * Mth.sin(t * .1f + i)) << 24 | cor); }
        g.pose().pushPose(); g.pose().translate(x + 21, y + 33 + Mth.sin(t * .06f) * 1.5f, 0); g.pose().scale(3, 3, 1); g.renderFakeItem(s, 0, 0); g.pose().popPose();
        for (Slot q : menu.slots) { g.fill(x + q.x - 1, y + q.y - 1, x + q.x + 17, y + q.y + 17, q.index == 0 ? Ui.TURQUESA : 0xFF6E5424); g.fill(x + q.x, y + q.y, x + q.x + 16, y + q.y + 16, 0xFF1C2436); }
        botao(g, mx, my, x + 9, y + 122, 72, tr("tela.sinopartido.oferecer")); botao(g, mx, my, x + 9, y + 140, 72, tr("tela.sinopartido.sem_forma"));
        g.drawString(font, tr("tela.sinopartido.oferenda"), x + 44, y + 104, Ui.APAGADO);
        int n = 0; for (var l : font.split(tr("tela.sinopartido.relicario_dica"), 92)) { g.pose().pushPose(); g.pose().translate(x + 10, y + 163 + n++ * 8, 0); g.pose().scale(.8f, .8f, 1); g.drawString(font, l, 0, 0, Ui.APAGADO); g.pose().popPose(); }
        for (Forma f : Forma.values()) {
            int i = f.ordinal(), ax = fx(i), ay = fy(i); boolean tem = d.descobriu(f); Ui.painel(g, ax, ay, 28, 28); if (tem) Ui.icone(g, "forma_" + f.id(), ax + 3, ay + 3, 22); else g.drawString(font, "?", ax + 12, ay + 10, RARO[f.raridade]);
            if (f == at) Ui.moldura(g, ax - 1, ay - 1, 30, 30, Ui.TURQUESA); else if (Ui.dentro(mx, my, ax, ay, 28, 28)) Ui.moldura(g, ax, ay, 28, 28, RARO[f.raridade]);
            g.fill(ax, ay + 31, ax + 28, ay + 35, 0xFF0A0E18); if (tem) g.fill(ax + 1, ay + 32, ax + 1 + 26 * d.dominio[i] / Forma.MESTRE, ay + 34, d.dominou(f) ? Ui.OURO : 0xFF000000 | f.cor);
        }
    }

    private void botao(GuiGraphics g, int mx, int my, int x, int y, int w, Component c) { Ui.painel(g, x, y, w, 15); if (Ui.dentro(mx, my, x, y, w, 15)) Ui.moldura(g, x, y, w, 15, Ui.TURQUESA); g.drawString(font, c, x + w / 2 - font.width(c) / 2, y + 4, Ui.OURO); }

    @Override public void render(GuiGraphics g, int mx, int my, float p) {
        super.render(g, mx, my, p); renderTooltip(g, mx, my); Dados d = Estado.dados;
        for (Forma f : Forma.values()) if (Ui.dentro(mx, my, fx(f.ordinal()), fy(f.ordinal()), 28, 28)) {
            List<net.minecraft.util.FormattedCharSequence> l = new ArrayList<>(); boolean tem = d.descobriu(f);
            l.addAll(font.split((tem ? f.nome().copy() : Component.literal("???")).withColor(RARO[f.raridade] & 0xFFFFFF), 190)); l.addAll(font.split(tem ? f.efeito() : f.pista().copy().withStyle(net.minecraft.ChatFormatting.ITALIC, net.minecraft.ChatFormatting.GRAY), 190));
            if (tem) { l.addAll(font.split(tr("tela.sinopartido.dominio", d.dominio[f.ordinal()], Forma.MESTRE).copy().withStyle(net.minecraft.ChatFormatting.GOLD), 190)); l.addAll(font.split(tr("tela.sinopartido.dom", f.dom()).copy().withStyle(net.minecraft.ChatFormatting.AQUA), 190)); } else l.addAll(font.split(tr("dica.sinopartido.nivel", f.nivel).copy().withStyle(net.minecraft.ChatFormatting.DARK_GRAY), 190));
            g.renderTooltip(font, l, mx, my);
        }
    }

    private boolean clicar(int b) { minecraft.gameMode.handleInventoryButtonClick(menu.containerId, b); return true; }
    @Override public boolean mouseClicked(double mx, double my, int b) {
        if (Ui.dentro(mx, my, leftPos + 9, topPos + 122, 72, 15)) return clicar(MenuRelicario.OFERECER); if (Ui.dentro(mx, my, leftPos + 9, topPos + 140, 72, 15)) return clicar(MenuRelicario.NENHUMA);
        for (Forma f : Forma.values()) if (Estado.dados.descobriu(f) && Ui.dentro(mx, my, fx(f.ordinal()), fy(f.ordinal()), 28, 28)) return clicar(MenuRelicario.FORMA + f.ordinal());
        return super.mouseClicked(mx, my, b);
    }
    @Override public boolean keyPressed(int k, int s, int m) { if (SinoPartidoClient.RELICARIO.matches(k, s)) { onClose(); return true; } return super.keyPressed(k, s, m); }
}
