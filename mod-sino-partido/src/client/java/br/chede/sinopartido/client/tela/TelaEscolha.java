package br.chede.sinopartido.client.tela;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.client.SinoPartidoClient;
import br.chede.sinopartido.core.Especie;
import br.chede.sinopartido.core.Juramento;
import br.chede.sinopartido.entidade.Companheiro;
import br.chede.sinopartido.rede.Rede;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.client.gui.screens.Screen;
import net.minecraft.client.resources.sounds.SimpleSoundInstance;
import net.minecraft.network.chat.Component;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.util.FormattedCharSequence;
import net.minecraft.util.Mth;
import net.minecraft.world.entity.EquipmentSlot;
import net.minecraft.world.item.ItemStack;

import java.util.List;

/** Primeira entrada no mundo: escolha da espécie e do juramento. */
public class TelaEscolha extends Screen {
    public int etapa, especie = 0, juramento = 0; private int t;
    private final Companheiro[] bonecos = new Companheiro[Especie.values().length];

    public TelaEscolha() { super(Component.translatable("tela.sinopartido.escolha")); }
    @Override public boolean isPauseScreen() { return false; }
    @Override public boolean shouldCloseOnEsc() { return false; }
    @Override public void tick() { t++; }

    private int n() { return etapa == 0 ? Especie.values().length : 4; }
    private int larg() { return Math.min(84, (width - 20) / n() - 6); }
    private int x(int i) { int w = larg() + 6; return width / 2 - n() * w / 2 + i * w + 3; }
    private int topo() { return Math.max(34, height / 2 - 92); }
    private static final int ALT = 124;

    private Companheiro boneco(int e) {
        if (bonecos[e] == null && minecraft != null && minecraft.level != null) { bonecos[e] = new Companheiro(Registros.COMPANHEIRO, minecraft.level); bonecos[e].configurar(Especie.de(e), Companheiro.Papel.CURA, 1, false); bonecos[e].setCustomName(null); bonecos[e].setItemSlot(EquipmentSlot.MAINHAND, ItemStack.EMPTY); }
        if (bonecos[e] != null) bonecos[e].tickCount = t;
        return bonecos[e];
    }

    @Override public void renderBackground(GuiGraphics g, int mx, int my, float p) { g.fillGradient(0, 0, width, height, 0xF00A0E1A, 0xF0162233); for (int i = 0; i < 40; i++) { float a = (t + p) * .15f * (1 + i % 3) + i * 97; int x = (int) Math.floorMod((long) (i * 137.5), width), y = height - (int) (a % (height + 20)); g.fill(x, y, x + 1 + i % 2, y + 1 + i % 2, 0x605FF0D0); } }

    @Override public void render(GuiGraphics g, int mx, int my, float p) {
        super.render(g, mx, my, p);
        Component c = Component.translatable(etapa == 0 ? "tela.sinopartido.escolha.especie" : "tela.sinopartido.escolha.juramento");
        g.pose().pushPose(); g.pose().translate(width / 2f, topo() - 26, 0); g.pose().scale(1.6f, 1.6f, 1); g.drawString(font, c, -font.width(c) / 2, 0, Ui.OURO); g.pose().popPose();
        for (int i = 0; i < n(); i++) {
            int x = x(i), y = topo(), w = larg(); boolean sel = i == (etapa == 0 ? especie : juramento), em = Ui.dentro(mx, my, x, y, w, ALT);
            Ui.painel(g, x, y, w, ALT); if (sel || em) { Ui.moldura(g, x - 1, y - 1, w + 2, ALT + 2, sel ? Ui.TURQUESA : Ui.LATAO); g.fillGradient(x + 1, y + 1, x + w - 1, y + ALT - 1, 0x105FF0D0, 0x405FF0D0); }
            Component nome;
            if (etapa == 0) { nome = Especie.de(i).nome(); Companheiro b = boneco(i); if (b != null) Ui.boneco(g, b, x + w / 2, y + 100, w < 60 ? 34 : 42, sel ? Mth.sin((t + p) * .06f) * 40 : 20); }
            else {
                Juramento j = Juramento.de(i + 1); nome = j.nome(); Companheiro b = boneco(especie);
                if (b != null) { b.setItemSlot(EquipmentSlot.MAINHAND, new ItemStack(Registros.RELIQUIAS.get(j))); Ui.boneco(g, b, x + w / 2, y + 100, 38, sel ? Mth.sin((t + p) * .06f) * 40 : 20); b.setItemSlot(EquipmentSlot.MAINHAND, ItemStack.EMPTY); }
                Ui.icone(g, "juramento_" + j.id, x + 4, y + 4, 24);
            }
            g.pose().pushPose(); g.pose().translate(0, 0, 300); float z = Math.min(1, (w - 4f) / font.width(nome)); g.pose().translate(x + w / 2f, y + ALT - 14 + (1 - z) * 4, 0); g.pose().scale(z, z, 1); g.drawString(font, nome, -font.width(nome) / 2, 0, sel ? Ui.TURQUESA : Ui.TEXTO); g.pose().popPose();
        }
        int dy = topo() + ALT + 8, dw = Math.min(400, width - 24); Ui.painel(g, width / 2 - dw / 2, dy, dw, 44);
        List<FormattedCharSequence> l = font.split(etapa == 0 ? Especie.de(especie).descricao().append(" ").append(Component.translatable("tela.sinopartido.dom_linha", br.chede.sinopartido.core.Ancestral.nome(Especie.de(especie))).withColor(0xFFE7A8)).append(". ").append(br.chede.sinopartido.core.Ancestral.descricao(Especie.de(especie))) : Juramento.de(juramento + 1).descricao(), dw - 16);
        for (int i = 0; i < Math.min(4, l.size()); i++) g.drawString(font, l.get(i), width / 2 - dw / 2 + 8, dy + 6 + i * 10, Ui.TEXTO);
        botao(g, mx, my, width / 2 + (etapa == 1 ? 4 : -50), dy + 50, Component.translatable(etapa == 0 ? "tela.sinopartido.continuar" : "tela.sinopartido.jurar"));
        if (etapa == 1) botao(g, mx, my, width / 2 - 104, dy + 50, Component.translatable("tela.sinopartido.voltar"));
    }

    private void botao(GuiGraphics g, int mx, int my, int x, int y, Component c) { Ui.painel(g, x, y, 100, 18); if (Ui.dentro(mx, my, x, y, 100, 18)) Ui.moldura(g, x, y, 100, 18, Ui.TURQUESA); g.drawString(font, c, x + 50 - font.width(c) / 2, y + 5, Ui.OURO); }

    @Override public boolean mouseClicked(double mx, double my, int b) {
        for (int i = 0; i < n(); i++) if (Ui.dentro(mx, my, x(i), topo(), larg(), ALT)) { if (etapa == 0) especie = i; else juramento = i; som(1.2f); return true; }
        int dy = topo() + ALT + 58;
        if (Ui.dentro(mx, my, width / 2 + (etapa == 1 ? 4 : -50), dy, 100, 18)) { avancar(); return true; }
        if (etapa == 1 && Ui.dentro(mx, my, width / 2 - 104, dy, 100, 18)) { etapa = 0; som(.9f); return true; }
        return super.mouseClicked(mx, my, b);
    }

    public void avancar() { som(1); if (etapa == 0) { etapa = 1; return; } SinoPartidoClient.enviar(Rede.ESCOLHER, especie, juramento + 1, 0); if (minecraft != null) minecraft.setScreen(null); }
    private void som(float t) { if (minecraft != null) minecraft.getSoundManager().play(SimpleSoundInstance.forUI(SoundEvents.AMETHYST_BLOCK_CHIME, t)); }
}
