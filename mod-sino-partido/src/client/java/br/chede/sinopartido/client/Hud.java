package br.chede.sinopartido.client;

import br.chede.sinopartido.SinoPartido;
import br.chede.sinopartido.client.tela.Ui;
import br.chede.sinopartido.combate.Habilidades;
import br.chede.sinopartido.core.Dados;
import br.chede.sinopartido.core.Juramento;
import br.chede.sinopartido.magia.Feitico;
import net.minecraft.client.DeltaTracker;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.Font;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.network.chat.Component;
import net.minecraft.util.Mth;

/** HUD: emblema, vigor, mana, veio, habilidades, combo, missão, próxima badalada e microfone. */
public final class Hud {
    private Hud() {}
    private static float mana, vigor, veio, xp;

    static void desenhar(GuiGraphics g, DeltaTracker dt) {
        Minecraft mc = Minecraft.getInstance();
        if (mc.player == null || mc.options.hideGui || mc.player.isSpectator()) return;
        Dados d = Estado.dados;
        titulo(g, mc);
        if (!d.temJuramento() || mc.getDebugOverlay().showDebugScreen()) return;
        Font f = mc.font; int L = g.guiWidth(), A = g.guiHeight();
        float k = .18f;
        mana += (d.mana / d.manaMax() - mana) * k; vigor += (d.vigor / d.vigorMax() - vigor) * k; veio += (d.veio / 100 - veio) * k; xp += (d.xp / (float) d.xpProximo() - xp) * k;

        // ------------------------------------------------ painel do herói
        int dy = L / 2 - 91 < 154 ? 22 : 0; // tela estreita: abre espaço para a barra de chefe
        g.pose().pushPose(); g.pose().translate(0, dy, 0);
        Ui.painel(g, 6, 6, 142, 45);
        Ui.icone(g, "juramento_" + d.juramento.id, 10, 10, 32);
        g.fill(10, 40, 42, 48, 0xCC0C1220); String n = String.valueOf(d.nivel); g.drawString(f, n, 26 - f.width(n) / 2, 40, 0xFFF2D35B);
        barra(g, 46, 12, 96, 8, vigor, d.semVigor > 0 ? 0xFF8A3030 : 0xFF7BC64A, d.semVigor > 0 ? 0xFF5A1C1C : 0xFF3E7A2A, (int) d.vigor + "", f);
        barra(g, 46, 23, 96, 8, mana, 0xFF4FA8F0, 0xFF2456A0, (int) d.mana + "", f);
        barra(g, 46, 34, 96, 5, veio, 0xFF5FF0D0, 0xFF1F8F80, "", f);
        if (d.veioAqui > .35f && mc.level.getGameTime() / 8 % 2 == 0) Ui.moldura(g, 45, 33, 98, 7, 0xFFBFFFF0);
        barra(g, 46, 42, 96, 3, xp, 0xFFF2D35B, 0xFFA87A20, "", f);
        g.pose().popPose();

        // ------------------------------------------------ habilidades
        int x = L - 92, y = A - (L / 2 + 95 > L - 128 ? 58 : 34); // sobe se a hotbar estiver perto
        for (int i = 0; i < 3; i++) {
            int cx = x + i * 29; boolean livre = d.nivel >= Habilidades.NIVEL[i]; int rec = d.recargaHab[i], tot = Math.max(1, Habilidades.RECARGA[d.juramento.ordinal()][i]);
            Ui.painel(g, cx, y, 26, 26);
            Ui.icone(g, "hab_" + d.juramento.id + "_" + i, cx + 3, y + 3, 20);
            if (!livre) { g.fill(cx + 2, y + 2, cx + 24, y + 24, 0xC0101420); String q = "" + Habilidades.NIVEL[i]; g.drawString(f, q, cx + 13 - f.width(q) / 2, y + 9, 0xFF9AA0B0); }
            else if (rec > 0) { int h = Math.max(1, 22 * rec / tot); g.fill(cx + 2, y + 24 - h, cx + 24, y + 24, 0xB0101420); String q = String.valueOf(rec / 20 + 1); g.drawString(f, q, cx + 13 - f.width(q) / 2, y + 9, 0xFFFFFFFF); }
            else if (d.vigor < Habilidades.VIGOR[d.juramento.ordinal()][i]) g.fill(cx + 2, y + 2, cx + 24, y + 24, 0x80602020);
            String t = SinoPartidoClient.HABS[i].getTranslatedKeyMessage().getString(); if (t.length() > 3) t = t.substring(0, 3); g.drawString(f, t, cx + 24 - f.width(t), y - 4, 0xFFF2D35B);
        }
        // ------------------------------------------------ feitiço preparado
        Feitico s = Feitico.de(Estado.feiticoAtual); boolean sabe = d.sabe(s.ordinal());
        int sx = x - 34; Ui.painel(g, sx, y, 26, 26); Ui.icone(g, "feitico_" + s.id, sx + 3, y + 3, 20);
        int rf = d.recargaFeitico[s.ordinal()]; if (rf > 0) { int h = Math.max(1, 22 * rf / s.recarga); g.fill(sx + 2, y + 24 - h, sx + 24, y + 24, 0xB0101420); String q = "" + (rf / 20 + 1); g.drawString(f, q, sx + 13 - f.width(q) / 2, y + 9, 0xFFFFFFFF); }
        else if (!sabe || d.mana < s.mana || d.veio < s.veio) g.fill(sx + 2, y + 2, sx + 24, y + 24, 0x80303850);
        String tl = SinoPartidoClient.LANCAR.getTranslatedKeyMessage().getString(); g.drawString(f, tl, sx + 24 - f.width(tl), y - 4, 0xFF9FE8FF);

        // ------------------------------------------------ supremo, dupla e eco
        int px = sx - 5;
        if (br.chede.sinopartido.core.Tempera.de(mc.player.getMainHandItem()) == 3) { px -= 26; vaga(g, f, px, y, "sup_" + d.juramento.id, d.recargaSuprema, br.chede.sinopartido.combate.Supremas.RECARGA, SinoPartidoClient.SUPREMA.getTranslatedKeyMessage().getString()); px -= 3; }
        if (d.nivel >= br.chede.sinopartido.core.Ancestral.NIVEL) { px -= 26; vaga(g, f, px, y, "dom_" + d.especie.id, d.recargaDom, br.chede.sinopartido.core.Ancestral.RECARGA, SinoPartidoClient.DOM.getTranslatedKeyMessage().getString()); if (d.dom > 0) Ui.moldura(g, px, y, 26, 26, 0xFF000000 | d.especie.cor); px -= 3; }
        if (d.eco > 0) { int a = (int) (60 + 40 * Mth.sin(mc.level.getGameTime() * .3f)); g.fillGradient(0, 0, L, 26, a << 24 | 0xB02A4A, 0xB02A4A); g.fillGradient(0, A - 26, L, A, 0xB02A4A, a << 24 | 0xB02A4A); }
        if (d.rachadura > 0) { Ui.icone(g, "eco", 6, 53 + (L / 2 - 91 < 154 ? 22 : 0), 14); barra(g, 23, 58 + (L / 2 - 91 < 154 ? 22 : 0), 60, 4, d.rachadura / 100, 0xFFE05070, 0xFF7A1C34, "", f); }

        if (!Estado.grupo.isEmpty()) { // grupo
            int gy = d.tutorial < br.chede.sinopartido.core.Tutorial.FIM ? 122 : 60 + (L / 2 - 91 < 154 ? 22 : 0) + (d.rachadura > 0 ? 14 : 0);
            for (int i = 0; i < Estado.grupo.size(); i++, gy += 23) {
                var t = Estado.grupo.getCompound(i); Ui.painel(g, 6, gy, 104, 21); Ui.icone(g, "juramento_" + Juramento.de(t.getInt("juramento")).id, 8, gy + 2, 16); float vi = t.getFloat("vida"); int di = t.getInt("dist");
                g.pose().pushPose(); g.pose().translate(27, gy + 3, 0); g.pose().scale(.75f, .75f, 1); g.drawString(f, f.plainSubstrByWidth(t.getString("nome"), 74) + " §7" + t.getInt("nivel"), 0, 0, vi <= 0 ? 0xFF8A8A92 : 0xFFE8E0C8); if (di != 0) { String q = di < 0 ? "…" : di + "m"; g.drawString(f, q, 102 - f.width(q), 0, 0xFF9AA0B0); } g.pose().popPose();
                barra(g, 27, gy + 11, 78, 4, vi, vi > .35f ? 0xFF7FD04A : 0xFFF05A4A, vi > .35f ? 0xFF3A7A24 : 0xFF8A2420, "", f); barra(g, 27, gy + 16, 78, 2, t.getFloat("mana"), 0xFF4FA8F0, 0xFF2456A0, "", f);
            }
        }
        if (d.tutorial < br.chede.sinopartido.core.Tutorial.FIM) { // começo guiado
            int ty = 56 + (L / 2 - 91 < 154 ? 22 : 0) + (d.rachadura > 0 ? 14 : 0); Component t = Component.translatable("tutorial.sinopartido." + d.tutorial, SinoPartidoClient.FALAR.getTranslatedKeyMessage(), SinoPartidoClient.ESQUIVA.getTranslatedKeyMessage(), SinoPartidoClient.RODA.getTranslatedKeyMessage());
            var ls = f.split(t, 170); Ui.painel(g, 6, ty, 142, 16 + ls.size() * 8); g.pose().pushPose(); g.pose().translate(12, ty + 5, 0); g.pose().scale(.8f, .8f, 1); g.drawString(f, Component.translatable("tutorial.sinopartido.passo", d.tutorial + 1, 6), 0, 0, 0xFF5FF0D0); for (int i = 0; i < ls.size(); i++) g.drawString(f, ls.get(i), 0, 11 + i * 10, 0xFFE8E0C8); g.pose().popPose();
        }

        // ------------------------------------------------ combo
        if (d.combo > 0 && d.juramento != Juramento.ARQUEIRO) for (int i = 0; i < 3; i++) { int cx = L / 2 - 11 + i * 8, cy = A / 2 + 13; g.fill(cx, cy, cx + 6, cy + 3, 0xA0101420); if (i < d.combo) g.fill(cx + 1, cy + 1, cx + 5, cy + 2, 0xFF000000 | d.juramento.cor); }

        // ------------------------------------------------ badalada e missão (direita)
        int ry = 6; // desce quando há ícones de efeito no canto
        for (boolean bom : new boolean[]{true, false}) if (mc.player.getActiveEffects().stream().anyMatch(e -> e.showIcon() && e.getEffect().value().isBeneficial() == bom)) ry = bom ? 28 : 54;
        String tempo = Estado.hordaAtiva ? Component.translatable("hud.sinopartido.onda", Estado.onda, Estado.ondas, Estado.restam).getString() : String.format("%d:%02d", Estado.faltam / 1200, Estado.faltam / 20 % 60);
        boolean urgente = Estado.hordaAtiva || Estado.faltam < 1200; int w = f.width(tempo) + 27;
        Ui.painel(g, L - w - 6, ry, w, 20); Ui.icone(g, "sino", L - w - 3, ry + 2, 16); g.drawString(f, tempo, L - w + 16, ry + 6, urgente && mc.level.getGameTime() / 10 % 2 == 0 ? 0xFFFF7A5A : 0xFFE8E0C8);
        ry += 24;
        int vistas = 0; // no máximo três missões na tela: história, coroa, pessoal e guilda, nesta ordem
        for (int q = 0; q < 4 && vistas < 3; q++) {
            br.chede.sinopartido.core.Missao m = q == 0 ? d.missaoHistoria : q == 1 ? d.missaoReal : q == 2 ? d.missaoPessoal : d.missao; if (m == null) continue;
            vistas++; Component c = m.texto(); int wm = Math.max(f.width(c), 60) + 28; boolean barra = !m.entrega && m.total > 1;
            Ui.painel(g, L - wm - 6, ry, wm, barra ? 25 : 18); Ui.icone(g, q == 0 ? "historia" : q == 1 ? "rei" : q == 2 ? "exclama" : "sino", L - wm - 3, ry + 1, 16);
            g.drawString(f, c, L - wm + 16, ry + 5, q == 0 ? 0xFFFFD98A : q == 1 ? 0xFF000000 | br.chede.sinopartido.core.Reino.de(m.reino).cor : 0xFFE8E0C8);
            if (barra) barra(g, L - wm, ry + 18, wm - 12, 3, m.feito / (float) m.total, 0xFFF2D35B, 0xFF8A6420, "", f); ry += barra ? 28 : 21;
        }
        voz(g, f, L, A);
    }

    private static void vaga(GuiGraphics g, Font f, int x, int y, String ic, int rec, int tot, String tecla) {
        Ui.painel(g, x, y, 26, 26); Ui.icone(g, ic, x + 3, y + 3, 20);
        if (rec > 0) { int h = Math.max(1, 22 * rec / tot); g.fill(x + 2, y + 24 - h, x + 24, y + 24, 0xB0101420); String q = "" + (rec / 20 + 1); g.drawString(f, q, x + 13 - f.width(q) / 2, y + 9, 0xFFFFFFFF); }
        g.drawString(f, tecla, x + 24 - f.width(tecla), y - 4, 0xFFFFD98A);
    }

    private static void voz(GuiGraphics g, Font f, int L, int A) {
        long passou = System.currentTimeMillis() - Estado.vozEm;
        if (!Estado.microfone && passou > 2200) return;
        String t = Estado.microfone ? (Estado.ouvindo.isEmpty() ? Component.translatable("hud.sinopartido.fale").getString() : Estado.ouvindo) : Estado.ouvindo;
        if (t.isEmpty()) return;
        Feitico q = Feitico.ouvir(t); int w = f.width(t) + 34, x = L / 2 - w / 2, y = A - 104;
        Ui.painel(g, x, y, w, 18); Ui.icone(g, "microfone", x + 3, y + 1, 16);
        if (Estado.microfone) for (int i = 0; i < 3; i++) { int h = (int) (2 + Math.min(1, Estado.volume * 5) * (6 + 4 * Mth.sin(System.currentTimeMillis() / 90f + i * 2))); g.fill(x + 20 + i * 3, y + 14 - Math.max(1, h), x + 22 + i * 3, y + 14, 0xFF5FF0D0); }
        g.drawString(f, t, x + 31, y + 5, q != null ? 0xFF000000 | q.cor : 0xFFB0B8C8);
    }

    private static void titulo(GuiGraphics g, Minecraft mc) {
        long t = System.currentTimeMillis() - Estado.tituloEm;
        if (t > 4200 || Estado.tituloA.isEmpty()) return;
        float a = Mth.clamp(Math.min(t / 400f, (4200 - t) / 700f), 0, 1); int alfa = (int) (a * 255); if (alfa < 8) return;
        Component c = Component.translatable(Estado.tituloA, Estado.tituloN), s = Component.translatable(Estado.tituloB, Estado.tituloN);
        int L = g.guiWidth(), y = g.guiHeight() / 4; int w = (int) (Math.max(mc.font.width(c) * 2.4f, mc.font.width(s)) / 2 + 40);
        g.fillGradient(L / 2 - w, y - 14, L / 2 + w, y + 6, 0, (int) (a * 130) << 24); g.fillGradient(L / 2 - w, y + 6, L / 2 + w, y + 40, (int) (a * 130) << 24, 0);
        g.pose().pushPose(); g.pose().translate(L / 2f, y - 4, 0); float e = 2.4f + (1 - Math.min(1, t / 350f)) * .8f; g.pose().scale(e, e, 1); g.drawString(mc.font, c, -mc.font.width(c) / 2, 0, alfa << 24 | Estado.tituloCor); g.pose().popPose();
        int lw = (int) (w * .8f * Math.min(1, t / 700f)); g.fill(L / 2 - lw, y + 21, L / 2 + lw, y + 22, alfa << 24 | 0xC9A24A);
        g.drawString(mc.font, s, L / 2 - mc.font.width(s) / 2, y + 27, alfa << 24 | 0xE8E0C8);
    }

    static void barra(GuiGraphics g, int x, int y, int w, int h, float v, int c1, int c2, String t, Font f) {
        g.fill(x - 1, y - 1, x + w + 1, y + h + 1, 0xFF0A0E18); g.fill(x, y, x + w, y + h, 0xFF232B40);
        int q = Math.round(w * Mth.clamp(v, 0, 1)); if (q > 0) { g.fillGradient(x, y, x + q, y + h, c1, c2); g.fill(x, y, x + q, y + 1, 0x60FFFFFF); }
        if (!t.isEmpty()) { g.pose().pushPose(); g.pose().translate(x + w - 2, y + h / 2f - 2.6f, 0); g.pose().scale(.7f, .7f, 1); g.drawString(f, t, -f.width(t), 0, 0xFFFFFFFF); g.pose().popPose(); }
    }
}
