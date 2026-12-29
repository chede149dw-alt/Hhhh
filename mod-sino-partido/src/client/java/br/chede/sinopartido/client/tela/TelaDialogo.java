package br.chede.sinopartido.client.tela;

import br.chede.sinopartido.client.SinoPartidoClient;
import br.chede.sinopartido.rede.Rede;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.client.gui.screens.Screen;
import net.minecraft.core.HolderLookup;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.nbt.ListTag;
import net.minecraft.nbt.Tag;
import net.minecraft.network.chat.Component;
import net.minecraft.util.FormattedCharSequence;
import net.minecraft.world.entity.LivingEntity;

import java.util.ArrayList;
import java.util.List;

/** Conversa com moradores e companheiros, com texto que se escreve aos poucos. */
public class TelaDialogo extends Screen {
    private final int quem; private final Component nome, texto; private final List<Component> ops = new ArrayList<>(); private final List<Integer> ids = new ArrayList<>(); private int t;

    public TelaDialogo(CompoundTag c) {
        super(Component.empty());
        HolderLookup.Provider r = Minecraft.getInstance().level.registryAccess();
        quem = c.getInt("quem"); nome = Component.Serializer.fromJson(c.getString("nome"), r); texto = Component.Serializer.fromJson(c.getString("texto"), r);
        ListTag l = c.getList("ops", Tag.TAG_COMPOUND);
        for (int i = 0; i < l.size(); i++) { ops.add(Component.Serializer.fromJson(l.getCompound(i).getString("t"), r)); ids.add(l.getCompound(i).getInt("id")); }
    }

    @Override public boolean isPauseScreen() { return false; }
    @Override public void tick() { t++; if (minecraft.level.getEntity(quem) == null) onClose(); }
    @Override public void renderBackground(GuiGraphics g, int mx, int my, float p) { g.fillGradient(0, height / 2, width, height, 0, 0xB0060A14); }

    private int w() { return Math.min(380, width - 20); }
    private int altura() { return Math.max(74, 34 + ops.size() * 14 + font.split(texto, w() - 92).size() * 10); }
    private int y() { return height - altura() - 12; }
    private int opY(int i) { return height - 18 - (ops.size() - i) * 14; }

    @Override public void render(GuiGraphics g, int mx, int my, float p) {
        super.render(g, mx, my, p);
        int x = width / 2 - w() / 2, y = y();
        Ui.painel(g, x, y, w(), altura());
        Ui.painel(g, x + 6, y + 6, 66, 62);
        if (minecraft.level.getEntity(quem) instanceof LivingEntity e) {
            float a = e.yBodyRot, a2 = e.yBodyRotO, b = e.getYRot(), c = e.yHeadRot, c2 = e.yHeadRotO, d = e.getXRot(), d2 = e.xRotO; Component n = e.getCustomName(); boolean v = e.isCustomNameVisible();
            g.enableScissor(x + 8, y + 8, x + 70, y + 66); Ui.boneco(g, e, x + 39, y + 116, 52, 22); g.disableScissor();
            e.yBodyRot = a; e.yBodyRotO = a2; e.setYRot(b); e.yHeadRot = c; e.yHeadRotO = c2; e.setXRot(d); e.xRotO = d2;
        }
        g.pose().pushPose(); g.pose().translate(0, 0, 300);
        g.drawString(font, nome, x + 80, y + 8, Ui.OURO); g.fill(x + 80, y + 18, x + w() - 8, y + 19, Ui.LATAO2);
        int resta = (int) ((t + p) * 2.6f), ly = y + 23;
        for (FormattedCharSequence s : font.split(texto, w() - 92)) {
            int[] k = {0}; int r = resta; g.drawString(font, v -> { int[] i = {0}; return s.accept((a, st, c) -> { k[0]++; return i[0]++ >= r || v.accept(a, st, c); }); }, x + 80, ly, Ui.TEXTO); resta -= k[0]; ly += 10; if (resta <= 0) break;
        }
        for (int i = 0; i < ops.size(); i++) { boolean em = Ui.dentro(mx, my, x + 80, opY(i), w() - 90, 13); if (em) g.fill(x + 78, opY(i) - 1, x + w() - 8, opY(i) + 11, 0x405FF0D0); g.drawString(font, "› ", x + 82, opY(i) + 1, em ? Ui.TURQUESA : Ui.LATAO); g.drawString(font, ops.get(i), x + 91, opY(i) + 1, em ? Ui.TURQUESA : Ui.TEXTO); }
        g.pose().popPose();
    }

    @Override public boolean mouseClicked(double mx, double my, int b) {
        for (int i = 0; i < ops.size(); i++) if (Ui.dentro(mx, my, width / 2 - w() / 2 + 80, opY(i), w() - 90, 13)) { escolher(i); return true; }
        t += 400; return true;
    }
    @Override public boolean keyPressed(int k, int s, int m) { int i = k - 49; if (i >= 0 && i < ops.size()) { escolher(i); return true; } return super.keyPressed(k, s, m); }
    private void escolher(int i) { int id = ids.get(i); if (id == 0) { onClose(); return; } SinoPartidoClient.enviar(Rede.RESPOSTA, quem, id, 0); }
}
