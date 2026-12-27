package br.com.povminecraft;

import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.client.gui.screens.inventory.InventoryScreen;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.item.ItemStack;

import org.joml.Quaternionf;
import org.joml.Vector3f;

import java.util.HashMap;
import java.util.List;
import java.util.Map;

/** O inventário e a barra de itens do jogo, desenhados por cima da cena; o roteiro diz o que há em cada casa. */
final class Janela {
    /** Item numa posição da janela, em pixels da textura original. */
    static class Coisa {
        float x, y;
        String item;
        int n = 1;
    }

    static class Inventario {
        /** Deslocamento para baixo (entrada e saída) e escurecimento do fundo. */
        float y, fundo;
        List<Coisa> coisas;
        /** Item preso ao cursor e a ponta do cursor. */
        Coisa preso;
        float[] cursor;
        /** Casa acesa. */
        float[] marca;
        String dica;
        /** Quem aparece na janelinha. */
        String quem;
    }

    static class Barra {
        float y;
        int escolhido;
        List<Coisa> coisas;
        String nome;
    }

    private static final ResourceLocation FUNDO = ResourceLocation.withDefaultNamespace("textures/gui/container/inventory.png"),
            BARRA = ResourceLocation.withDefaultNamespace("hud/hotbar"), ESCOLHA = ResourceLocation.withDefaultNamespace("hud/hotbar_selection");
    private static final Map<String, ItemStack> PRONTOS = new HashMap<>();
    private static final int[] SETA = {1, 2, 3, 4, 5, 6, 7, 5, 3, 1};

    private Janela() {
    }

    private static void item(GuiGraphics g, Coisa c) {
        var pilha = PRONTOS.computeIfAbsent(c.item + "#" + c.n, k -> new ItemStack(BuiltInRegistries.ITEM.get(ResourceLocation.parse(c.item)), c.n));
        g.pose().pushPose();
        g.pose().translate(c.x, c.y, 0);
        g.renderItem(pilha, 0, 0);
        g.renderItemDecorations(Minecraft.getInstance().font, pilha, 0, 0);
        g.pose().popPose();
    }

    static void desenhar(GuiGraphics g, Inventario v, Barra b, Map<String, LivingEntity> elenco) {
        var ps = g.pose();
        var fonte = Minecraft.getInstance().font;
        if (b != null) {
            ps.pushPose();
            ps.translate(g.guiWidth() / 2F - 164, g.guiHeight() * 0.80F + b.y, 0);
            ps.scale(1.8F, 1.8F, 1);
            g.blitSprite(BARRA, 0, 0, 182, 22);
            g.blitSprite(ESCOLHA, -1 + b.escolhido * 20, -1, 24, 23);
            for (Coisa c : b.coisas) item(g, c);
            if (b.nome != null) g.drawString(fonte, b.nome, 91 - fonte.width(b.nome) / 2, -13, 0xFFFFFFFF, true);
            ps.popPose();
        }
        if (v == null) return;
        g.fill(0, 0, g.guiWidth(), g.guiHeight(), (int) (v.fundo * 255) << 24);
        ps.pushPose();
        ps.translate(g.guiWidth() / 2F - 176, g.guiHeight() * 0.225F + v.y, 0);
        ps.scale(2, 2, 1);
        g.blit(FUNDO, 0, 0, 0, 0, 176, 166);
        g.drawString(fonte, "Criação", 97, 8, 0xFF404040, false);
        LivingEntity quem = v.quem == null ? null : elenco.get(v.quem);
        if (quem != null) {
            quem.yBodyRot = quem.yBodyRotO = quem.yHeadRot = quem.yHeadRotO = 180;
            InventoryScreen.renderEntityInInventory(g, 51, 43, 30, new Vector3f(0, 1.0F, 0), new Quaternionf().rotateZ((float) Math.PI), null, quem);
        }
        if (v.marca != null) g.fill((int) v.marca[0], (int) v.marca[1], (int) v.marca[0] + 16, (int) v.marca[1] + 16, 0x80FFFFFF);
        for (Coisa c : v.coisas) item(g, c);
        ps.translate(0, 0, 300);
        if (v.preso != null) item(g, v.preso);
        ps.translate(0, 0, 200);
        if (v.cursor != null) {
            ps.pushPose();
            ps.translate(v.cursor[0], v.cursor[1], 0);
            for (int i = 0; i < SETA.length; i++) g.fill(0, i, SETA[i] + 1, i + 1, 0xFF000000);
            for (int i = 1; i < SETA.length - 1; i++) g.fill(1, i, Math.max(1, SETA[i]), i + 1, 0xFFFFFFFF);
            if (v.dica != null) {
                int l = fonte.width(v.dica), x = Math.min(10, (int) (172 - v.cursor[0] - l));
                g.fill(x - 4, -16, x + l + 4, -2, 0xF0100010);
                g.renderOutline(x - 3, -15, l + 6, 12, 0xFF5000B0);
                g.drawString(fonte, v.dica, x, -13, 0xFFFFFFFF, true);
            }
            ps.popPose();
        }
        ps.popPose();
    }
}
