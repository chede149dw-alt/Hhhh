package br.chede.sinopartido.client.tela;

import br.chede.sinopartido.SinoPartido;
import com.mojang.blaze3d.systems.RenderSystem;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.client.gui.screens.inventory.InventoryScreen;
import net.minecraft.util.Mth;
import net.minecraft.world.entity.LivingEntity;
import org.joml.Quaternionf;
import org.joml.Vector3f;

/** Peças visuais comuns: tinta azul-noite, filete de latão e acento turquesa. */
public final class Ui {
    private Ui() {}
    public static final int LATAO = 0xFFC9A24A, LATAO2 = 0xFF6E5424, FUNDO = 0xEE141A2A, FUNDO2 = 0xEE0D111D, TEXTO = 0xFFE8E0C8, APAGADO = 0xFF8E96A8, TURQUESA = 0xFF5FF0D0, OURO = 0xFFF2D35B;

    public static void painel(GuiGraphics g, int x, int y, int w, int h) {
        g.fillGradient(x + 1, y + 1, x + w - 1, y + h - 1, FUNDO, FUNDO2);
        moldura(g, x, y, w, h, LATAO2);
        for (int[] c : new int[][]{{x, y, 1, 1}, {x + w - 1, y, -1, 1}, {x, y + h - 1, 1, -1}, {x + w - 1, y + h - 1, -1, -1}}) { // cantoneiras
            g.fill(Math.min(c[0], c[0] + c[2] * 4), c[1], Math.max(c[0], c[0] + c[2] * 4) + 1, c[1] + 1, LATAO); g.fill(c[0], Math.min(c[1], c[1] + c[3] * 4), c[0] + 1, Math.max(c[1], c[1] + c[3] * 4) + 1, LATAO);
        }
    }

    public static void moldura(GuiGraphics g, int x, int y, int w, int h, int c) { g.fill(x + 1, y, x + w - 1, y + 1, c); g.fill(x + 1, y + h - 1, x + w - 1, y + h, c); g.fill(x, y + 1, x + 1, y + h - 1, c); g.fill(x + w - 1, y + 1, x + w, y + h - 1, c); }

    public static void icone(GuiGraphics g, String n, int x, int y, int t) {
        RenderSystem.enableBlend(); g.blit(SinoPartido.id("textures/gui/" + n + ".png"), x, y, t, t, 0, 0, 32, 32, 32, 32);
    }

    public static boolean dentro(double mx, double my, int x, int y, int w, int h) { return mx >= x && mx < x + w && my >= y && my < y + h; }

    /** Entidade de corpo inteiro com os pés em (x, y). */
    public static void boneco(GuiGraphics g, LivingEntity e, int x, int y, int escala, float giro) {
        e.yBodyRot = e.yBodyRotO = 180 + giro; e.setYRot(180 + giro); e.yHeadRot = e.yHeadRotO = 180 + giro * .6f; e.setXRot(0); e.xRotO = 0;
        InventoryScreen.renderEntityInInventory(g, x, y, escala, new Vector3f(0, 0, 0), new Quaternionf().rotateZ(Mth.PI), null, e);
    }
}
