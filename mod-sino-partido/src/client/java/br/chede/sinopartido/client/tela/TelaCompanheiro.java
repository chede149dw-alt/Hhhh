package br.chede.sinopartido.client.tela;

import br.chede.sinopartido.client.Estado;
import br.chede.sinopartido.entidade.Companheiro;
import br.chede.sinopartido.entidade.MenuCompanheiro;
import br.chede.sinopartido.magia.Feitico;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.client.gui.screens.inventory.AbstractContainerScreen;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.util.Mth;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.player.Inventory;
import net.minecraft.world.inventory.Slot;

/** Ficha do companheiro: talento, treino, traço, ordens, equipamento e feitiços. */
public class TelaCompanheiro extends AbstractContainerScreen<MenuCompanheiro> {
    public TelaCompanheiro(MenuCompanheiro m, Inventory i, Component t) { super(m, i, t); imageWidth = 340; imageHeight = 216; }
    private static Component tr(String k, Object... a) { return Component.translatable(k, a); }
    @Override protected void renderLabels(GuiGraphics g, int mx, int my) { }
    private int fx(int i) { return leftPos + 178 + (i % 5) * 31; } private int fy(int i) { return topPos + 134 + (i / 5) * 33; }

    @Override protected void renderBg(GuiGraphics g, float p, int mx, int my) {
        int x = leftPos, y = topPos; Ui.painel(g, x, y, imageWidth, imageHeight); Companheiro c = menu.quem; if (c == null) return;
        for (Slot s : menu.slots) { g.fill(x + s.x - 1, y + s.y - 1, x + s.x + 17, y + s.y + 17, 0xFF6E5424); g.fill(x + s.x, y + s.y, x + s.x + 16, y + s.y + 16, 0xFF1C2436); }
        Ui.painel(g, x + 27, y + 18, 50, 74); g.enableScissor(x + 28, y + 19, x + 76, y + 91); Ui.boneco(g, c, x + 52, y + 87, 33, Mth.clamp((x + 52 - mx) * -.4f, -45, 45)); g.disableScissor();
        g.pose().pushPose(); g.pose().translate(0, 0, 200);
        CompoundTag f = c.ficha(); int[] t = f.getIntArray("t"), a = f.getIntArray("a"); int pts = f.getInt("p");
        g.drawString(font, c.getName(), x + 8, y + 7, Ui.OURO);
        g.drawString(font, tr("tela.sinopartido.comp.nivel", c.nivel()), x + 102, y + 20, Ui.TEXTO); g.drawString(font, c.especie().nome(), x + 102, y + 31, 0xFF000000 | c.especie().cor); g.drawString(font, tr("papel.sinopartido." + c.papel().id()), x + 102, y + 42, Ui.APAGADO);
        g.drawString(font, tr("tela.sinopartido.comp.nota"), x + 102, y + 58, Ui.APAGADO); String n = c.nota(); g.pose().pushPose(); g.pose().translate(x + 144, y + 53, 0); g.pose().scale(2, 2, 1); g.drawString(font, n, 0, 0, switch (n) { case "S" -> 0xFFFFD98A; case "A" -> 0xFF5FF0D0; case "B" -> 0xFF8FB8FF; default -> 0xFFB0B8C8; }); g.pose().popPose();
        g.drawString(font, tr("tela.sinopartido.comp.vida", (int) c.getHealth(), (int) c.getMaxHealth()), x + 8, y + 97, 0xFFE07070); g.drawString(font, tr("tela.sinopartido.comp.lealdade", f.getInt("l")), x + 84, y + 97, 0xFFF0A0C0);
        // coluna direita: atributos
        for (int i = 0; i < 4 && t.length == 4 && a.length == 4; i++) {
            int ay = y + 9 + i * 16; g.drawString(font, tr("atributo.sinopartido." + i), x + 178, ay, Ui.TEXTO);
            for (int k = 0; k < 6; k++) { int ex = x + 236 + k * 7; g.fill(ex, ay + 1, ex + 5, ay + 6, k < t[i] ? 0xFFF2D35B : 0xFF2A3348); } g.drawString(font, "+" + a[i], x + 282, ay, Ui.TURQUESA);
            if (menu.meu() && pts > 0) { boolean em = Ui.dentro(mx, my, x + 312, ay - 3, 14, 13); Ui.painel(g, x + 312, ay - 3, 14, 13); g.drawString(font, "+", x + 316, ay, em ? Ui.TURQUESA : Ui.OURO); }
        }
        if (menu.meu()) g.drawString(font, tr("tela.sinopartido.pontos", pts), x + 178, y + 74, pts > 0 ? Ui.TURQUESA : Ui.APAGADO);
        String tc = Companheiro.Traco.values()[Math.floorMod(f.getInt("tr"), 8)].id(); g.drawString(font, tr("traco.sinopartido." + tc), x + 178, y + 87, Ui.OURO); int l = 0; for (var s : font.split(tr("traco.sinopartido." + tc + ".desc"), 190)) { g.pose().pushPose(); g.pose().translate(x + 178, y + 98 + l++ * 8, 0); g.pose().scale(.8f, .8f, 1); g.drawString(font, s, 0, 0, Ui.APAGADO); g.pose().popPose(); }
        if (menu.meu()) for (int i = 0; i < 3; i++) { int ox = x + 8 + i * 54; boolean at = f.getInt("m") == i; Ui.painel(g, ox, y + 110, 52, 15); if (at || Ui.dentro(mx, my, ox, y + 110, 52, 15)) Ui.moldura(g, ox, y + 110, 52, 15, at ? Ui.TURQUESA : Ui.LATAO); Component o = tr("tela.sinopartido.ordem." + i); g.drawString(font, o, ox + 26 - font.width(o) / 2, y + 114, at ? Ui.TURQUESA : Ui.TEXTO); }
        // feitiços
        g.drawString(font, tr("tela.sinopartido.comp.feiticos", Integer.bitCount(c.feiticos()), c.vagasDeFeitico()), x + 178, y + 122, Ui.OURO); int i = 0;
        for (Feitico q : Companheiro.ENSINAVEIS) { int qx = fx(i), qy = fy(i++); boolean sabe = c.sabe(q), eu = Estado.dados.sabe(q.ordinal()); Ui.painel(g, qx, qy, 28, 28); if (sabe) Ui.moldura(g, qx, qy, 28, 28, 0xFF000000 | q.cor); Ui.icone(g, "feitico_" + q.id, qx + 3, qy + 3, 22); if (!sabe) g.fill(qx + 2, qy + 2, qx + 26, qy + 26, eu && menu.meu() ? 0x90101420 : 0xD0101420); }
        g.pose().popPose();
    }

    @Override public void render(GuiGraphics g, int mx, int my, float p) {
        super.render(g, mx, my, p); renderTooltip(g, mx, my); int i = 0; if (menu.quem == null) return;
        for (Feitico q : Companheiro.ENSINAVEIS) { if (Ui.dentro(mx, my, fx(i), fy(i), 28, 28)) { boolean s = menu.quem.sabe(q); g.renderComponentTooltip(font, java.util.List.of(q.nome().withColor(q.cor), tr(!menu.meu() ? (s ? "tela.sinopartido.comp.sabe" : "tela.sinopartido.comp.nao_sabe") : s ? "tela.sinopartido.comp.esquecer" : Estado.dados.sabe(q.ordinal()) ? "tela.sinopartido.comp.ensinar" : "tela.sinopartido.comp.voce_nao")), mx, my); } i++; }
    }

    private boolean botao(int b) { if (minecraft != null && minecraft.gameMode != null) minecraft.gameMode.handleInventoryButtonClick(menu.containerId, b); return true; }
    @Override public boolean mouseClicked(double mx, double my, int b) {
        if (menu.meu() && menu.quem != null) {
            for (int i = 0; i < 4; i++) if (Ui.dentro(mx, my, leftPos + 312, topPos + 6 + i * 16, 14, 13)) return botao(MenuCompanheiro.PONTO + i);
            for (int i = 0; i < 3; i++) if (Ui.dentro(mx, my, leftPos + 8 + i * 54, topPos + 110, 52, 15)) return botao(MenuCompanheiro.ORDEM + i);
            int i = 0; for (Feitico q : Companheiro.ENSINAVEIS) { if (Ui.dentro(mx, my, fx(i), fy(i), 28, 28)) { if (menu.quem.sabe(q)) return !hasShiftDown() || botao(MenuCompanheiro.ESQUECER + q.ordinal()); return botao(MenuCompanheiro.ENSINAR + q.ordinal()); } i++; }
        }
        return super.mouseClicked(mx, my, b);
    }
}
