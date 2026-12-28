package br.com.gritodepoder.cliente;

import br.com.gritodepoder.cliente.fala.VozesPorPerto;
import br.com.gritodepoder.cliente.render.Brilho;
import br.com.gritodepoder.cliente.render.Efeitos;
import br.com.gritodepoder.cliente.voz.MotorVoz;
import br.com.gritodepoder.poder.Fase;
import br.com.gritodepoder.poder.Poder;
import net.minecraft.client.DeltaTracker;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.network.chat.Component;
import net.minecraft.util.Mth;
import net.minecraft.world.entity.Entity;

/** Barra de ki, medidor do microfone e o golpe que está carregando. */
final class Hud {
    private static final int LARG = 92;

    private Hud() {
    }

    static void desenhar(GuiGraphics g, DeltaTracker delta) {
        Minecraft mc = Minecraft.getInstance();
        if (mc.options.hideGui || mc.player == null || mc.player.isSpectator()) return;
        int veu = Efeitos.veu(mc.gameRenderer.getMainCamera().getPosition());
        if (veu != 0) g.fill(0, 0, g.guiWidth(), g.guiHeight(), veu);
        float pt = delta.getGameTimeDeltaPartialTick(false);
        VisaoLutador v = Visoes.de(mc.player.getId());
        float ki = v == null ? 100 : v.ki;
        boolean ssj = v != null && v.com(Poder.SUPER_SAIYAJIN);

        int x = 8, y = g.guiHeight() - 30;
        MotorVoz motor = GritoDePoderCliente.voz().motor();

        // Ki
        g.drawString(mc.font, Component.translatable("gritodepoder.ki"), x, y - 10, ssj ? 0xFFD84A : 0x7FD4FF);
        String num = Integer.toString((int) ki);
        g.drawString(mc.font, num, x + LARG - mc.font.width(num), y - 10, 0xFFFFFF);
        barra(g, x, y, LARG, 7, ki / 100F, ssj ? 0xFFFFE27A : 0xFF8FE3FF, ssj ? 0xFFE08A00 : 0xFF1668D8);

        // Microfone
        int my = y + 12;
        boolean ouvindo = motor.estado == MotorVoz.Estado.OUVINDO;
        // Azul: além de ouvir os golpes, a sua voz está chegando em quem está perto.
        microfone(g, x, my - 1, motor.noAr ? 0xFF6FD6FF : ouvindo ? 0xFF6BE675 : 0xFFE05555);
        if (ouvindo) {
            barra(g, x + 11, my + 1, LARG - 11, 4, motor.volume, 0xFFB8FF9A, 0xFF35B34A);
        } else {
            g.drawString(mc.font, textoEstado(motor.estado), x + 11, my - 1, 0xFF9A9A);
        }
        String ouvido = GritoDePoderCliente.voz().ouvido();
        if (!ouvido.isEmpty()) g.drawString(mc.font, "\u201C" + ouvido + "\u201D", x, y - 22, 0xD8D8D8);

        if (v != null && v.poder != null) golpe(g, mc, v, pt);
        esperas(g, mc, pt);
        falando(g, mc);
    }

    /** Golpes descansando, no canto de baixo à direita: o nome enche de cor conforme volta. */
    private static void esperas(GuiGraphics g, Minecraft mc, float pt) {
        var lista = Esperas.lista();
        int larg = 118;
        for (Poder p : lista.subList(0, Math.min(6, lista.size()))) larg = Math.max(larg, mc.font.width(p.curto()) + 30);
        int x = g.guiWidth() - larg - 8;
        // Em janela estreita sobe, para não cobrir a barra de itens.
        int y = g.guiHeight() - (x < g.guiWidth() / 2 + 98 ? 60 : 20);
        for (Poder p : lista.subList(0, Math.min(6, lista.size()))) {
            g.fill(x - 1, y - 1, x + larg + 1, y + 12, 0xC0101018);
            int w = Math.round(larg * (1 - Esperas.resta(p, pt)));
            g.fillGradient(x, y, x + w, y + 11, 0xFF000000 | Brilho.escurecer(p.cor, 0.62), 0xFF000000 | Brilho.escurecer(p.cor, 0.38));
            g.fill(x, y + 10, x + w, y + 11, 0xFF000000 | p.cor);
            g.drawString(mc.font, p.curto(), x + 3, y + 2, 0xE8E8E8);
            String s = Integer.toString(Esperas.segundos(p));
            g.drawString(mc.font, s, x + larg - 3 - mc.font.width(s), y + 2, 0xFFFFFF);
            y -= 14;
        }
    }

    /** Nome de quem está falando por perto. */
    private static void falando(GuiGraphics g, Minecraft mc) {
        int y = 8;
        for (Entity e : VozesPorPerto.falando(mc)) {
            int larg = mc.font.width(e.getDisplayName());
            g.fill(6, y - 2, 6 + larg + 19, y + 11, 0xA0101018);
            altoFalante(g, 9, y, 0xFF6FD6FF);
            g.drawString(mc.font, e.getDisplayName(), 21, y + 1, 0xFFFFFF);
            y += 15;
            if (y > 90) break;
        }
    }

    private static void altoFalante(GuiGraphics g, int x, int y, int cor) {
        g.fill(x, y + 3, x + 2, y + 6, cor);
        g.fill(x + 2, y + 2, x + 3, y + 7, cor);
        g.fill(x + 3, y + 1, x + 4, y + 8, cor);
        g.fill(x + 5, y + 3, x + 6, y + 6, cor);
        g.fill(x + 7, y + 1, x + 8, y + 8, cor);
    }

    static Component textoEstado(MotorVoz.Estado e) {
        return Component.translatable("gritodepoder.estado." + e.name().toLowerCase(java.util.Locale.ROOT));
    }

    private static void golpe(GuiGraphics g, Minecraft mc, VisaoLutador v, float pt) {
        float carga = v.carga(pt);
        int cx = g.guiWidth() / 2, cy = g.guiHeight() / 2 + 34;
        Component texto = Component.literal((v.poder == Poder.EXPANSAO_DE_DOMINIO && v.fase == Fase.CARREGANDO ? "Expansão de Domínio" : v.poder.nome).toUpperCase(java.util.Locale.ROOT));
        Component dica = null;
        boolean segura = v.poder == Poder.KAMEHAMEHA || v.poder == Poder.GENKI_DAMA || v.poder == Poder.EXPANSAO_DE_DOMINIO;
        if (segura && v.fase == Fase.CARREGANDO) dica = Component.translatable("gritodepoder.dica." + v.poder.id);
        else if (v.poder.feitico() && v.fase == Fase.CARREGANDO) {
            // A carga anda com os versos: mostra o próximo que falta dizer.
            segura = true;
            int proximo = Math.min(Poder.VERSOS, Math.round(v.carga(1F) * Poder.VERSOS + 0.2F) + 1);
            dica = Component.literal("“").append(Component.translatable("gritodepoder.verso." + v.poder.id + "." + proximo)).append("”");
        } else if (v.poder == Poder.RASENGAN) dica = Component.translatable("gritodepoder.dica.rasengan");

        float escala = 1.35F + 0.25F * v.volume;
        g.pose().pushPose();
        g.pose().translate(cx, cy, 0);
        g.pose().scale(escala, escala, 1);
        // Contorno na cor do golpe: branco puro continua legível em cima do brilho.
        int tx = -mc.font.width(texto) / 2, contorno = 0xFF000000 | Brilho.escurecer(v.poder.cor, 0.45);
        for (int dx = -1; dx <= 1; dx++) for (int dy = -1; dy <= 1; dy++) if (dx != 0 || dy != 0) g.drawString(mc.font, texto, tx + dx, -4 + dy, contorno, false);
        g.drawString(mc.font, texto, tx, -4, 0xFFFFFFFF, false);
        g.pose().popPose();
        if (segura && v.fase == Fase.CARREGANDO) {
            barra(g, cx - 50, cy + 11, 100, 6, carga, 0xFFFFFFFF, 0xFF000000 | v.poder.cor);
        }
        if (dica != null) g.drawCenteredString(mc.font, dica, cx, cy + 22, 0xFFFFFF);
    }

    static void barra(GuiGraphics g, int x, int y, int larg, int alt, float f, int cima, int baixo) {
        g.fill(x - 1, y - 1, x + larg + 1, y + alt + 1, 0xC0101018);
        int w = Math.round(larg * Mth.clamp(f, 0, 1));
        if (w > 0) g.fillGradient(x, y, x + w, y + alt, cima, baixo);
    }

    static void microfone(GuiGraphics g, int x, int y, int cor) {
        g.fill(x + 2, y, x + 5, y + 5, cor);
        g.fill(x, y + 3, x + 1, y + 6, cor);
        g.fill(x + 6, y + 3, x + 7, y + 6, cor);
        g.fill(x + 1, y + 6, x + 6, y + 7, cor);
        g.fill(x + 3, y + 7, x + 4, y + 9, cor);
    }
}
