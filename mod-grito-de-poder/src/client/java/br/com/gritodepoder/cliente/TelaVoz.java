package br.com.gritodepoder.cliente;

import br.com.gritodepoder.cliente.render.Brilho;
import br.com.gritodepoder.cliente.voz.MotorVoz;
import br.com.gritodepoder.poder.Poder;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.client.gui.components.AbstractSliderButton;
import net.minecraft.client.gui.components.Button;
import net.minecraft.client.gui.components.Tooltip;
import net.minecraft.client.gui.screens.Screen;
import net.minecraft.network.chat.CommonComponents;
import net.minecraft.network.chat.Component;

import java.util.ArrayList;
import java.util.List;

/** Tela para escolher e testar o microfone, com a lista de golpes. Nenhum golpe sai enquanto ela está aberta. */
public final class TelaVoz extends Screen {
    private final List<String> microfones = new ArrayList<>();
    /** O nome que está embaixo do cursor. */
    private Poder tocavel;

    public TelaVoz() {
        super(Component.translatable("gritodepoder.tela.titulo"));
    }

    @Override
    protected void init() {
        Config c = Config.get();
        if (microfones.isEmpty()) {
            microfones.add("");
            microfones.addAll(MotorVoz.microfones());
        }
        int x = width / 2 - 155, y = 58;
        addRenderableWidget(Button.builder(nomeMicrofone(), b -> {
            int i = microfones.indexOf(c.microfone);
            c.microfone = microfones.get((i + 1) % microfones.size());
            c.salvar();
            GritoDePoderCliente.voz().motor().trocarMicrofone();
            b.setMessage(nomeMicrofone());
        }).bounds(x, y, 203, 20).build());
        addRenderableWidget(Button.builder(chat(), b -> {
            c.chatDeVoz = !c.chatDeVoz;
            c.salvar();
            b.setMessage(chat());
        }).bounds(x + 207, y, 103, 20).tooltip(Tooltip.create(Component.translatable("gritodepoder.tela.chat.explica"))).build());
        addRenderableWidget(new Sensibilidade(x, y + 24, 153, 20));
        addRenderableWidget(Button.builder(modo(), b -> {
            c.segurarParaFalar = !c.segurarParaFalar;
            c.salvar();
            b.setMessage(modo());
        }).bounds(x + 157, y + 24, 153, 20).build());
        addRenderableWidget(Button.builder(CommonComponents.GUI_DONE, b -> onClose()).bounds(x + 157, height - 26, 153, 20).build());
        addRenderableWidget(Button.builder(Component.translatable("gritodepoder.ensinar.botao"), b -> minecraft.setScreen(new TelaEnsinar()))
                .bounds(x, height - 26, 153, 20).tooltip(Tooltip.create(Component.translatable("gritodepoder.ensinar.explica"))).build());
    }

    private Component nomeMicrofone() {
        String m = Config.get().microfone;
        String curto = font.plainSubstrByWidth(m, 130);
        return Component.translatable("gritodepoder.tela.microfone", m.isEmpty() ? Component.translatable("gritodepoder.tela.padrao") : Component.literal(curto));
    }

    private static Component chat() {
        return Component.translatable("gritodepoder.tela.chat", Component.translatable(Config.get().chatDeVoz ? "options.on" : "options.off"));
    }

    private static Component modo() {
        return Component.translatable(Config.get().segurarParaFalar ? "gritodepoder.tela.segurar" : "gritodepoder.tela.sempre");
    }

    @Override
    public void render(GuiGraphics g, int mx, int my, float pt) {
        super.render(g, mx, my, pt);
        MotorVoz motor = GritoDePoderCliente.voz().motor();
        int x = width / 2 - 155;
        g.drawCenteredString(font, title, width / 2, 10, 0xFFFFFF);

        boolean ouvindo = motor.estado == MotorVoz.Estado.OUVINDO;
        Hud.microfone(g, x, 27, ouvindo ? 0xFF6BE675 : 0xFFE05555);
        Hud.barra(g, x + 12, 28, 298, 7, ouvindo ? motor.volume : 0, 0xFFB8FF9A, 0xFF35B34A);
        String ouvido = GritoDePoderCliente.voz().ouvido();
        br.com.gritodepoder.cliente.voz.Decisor.Quase quase = GritoDePoderCliente.voz().quase();
        Component linha = !ouvindo ? Hud.textoEstado(motor.estado)
                : quase != null ? Component.translatable("gritodepoder.tela.quase", quase.poder().nome)
                : ouvido.isEmpty() ? Component.translatable("gritodepoder.tela.fale")
                : Component.translatable("gritodepoder.tela.ouvi", ouvido);
        g.drawCenteredString(font, linha, width / 2, 42, ouvindo ? 0xFFF3A0 : 0xFF9A9A);

        // Três colunas com os nomes: é exatamente isso que se grita. O que foi ouvido acende.
        int n = Poder.TODOS.length, linhas = (n + 2) / 3, y = 108, alt = Math.min(14, Math.max(9, (height - 50 - y) / linhas));
        g.fill(x - 5, y - 4, x + 319, y + linhas * alt + 1, 0xA0101018);
        Poder agora = GritoDePoderCliente.voz().ultimo(), apontado = null;
        tocavel = null;
        for (int i = 0; i < n; i++) {
            Poder p = Poder.TODOS[i];
            int cx = x + (i / linhas) * 106, cy = y + (i % linhas) * alt;
            boolean emCima = mx >= cx && mx < cx + 104 && my >= cy - 1 && my < cy + alt - 1;
            if (emCima) apontado = tocavel = p;
            if (p == agora) g.fill(cx - 2, cy - 1, cx + 103, cy + 9, 0xFF000000 | Brilho.escurecer(p.cor, 0.45));
            else if (emCima) g.fill(cx - 2, cy - 1, cx + 103, cy + 9, 0x50FFFFFF);
            g.drawString(font, font.plainSubstrByWidth(p == Poder.EXPANSAO_DE_DOMINIO ? "Expansão de Domínio" : p.nome, 108), cx, cy, Esperas.segundos(p) > 0 ? Brilho.escurecer(p.cor, 0.5) : Brilho.clarear(p.cor, p == agora ? 0.7 : 0.25));
        }
        Poder ajuda = apontado != null ? apontado : agora;
        Component dica = ajuda == null ? Component.translatable("gritodepoder.tela.aponte") : Component.translatable("gritodepoder.ajuda." + ajuda.id).append(Component.translatable("gritodepoder.tela.custo", ajuda.custo, ajuda.espera).withStyle(net.minecraft.ChatFormatting.GRAY));
        g.drawCenteredString(font, dica, width / 2, height - 40, ajuda == null ? 0x909090 : 0xFFFFFF);
    }

    /** Com cheats ligados, tocar no nome solta o golpe: serve para testar sem microfone, no celular por exemplo. */
    @Override
    public boolean mouseClicked(double mx, double my, int botao) {
        if (super.mouseClicked(mx, my, botao)) return true;
        if (botao != 0 || tocavel == null || minecraft.player == null || !minecraft.player.hasPermissions(2)) return false;
        String id = tocavel.id;
        onClose();
        minecraft.player.connection.sendCommand("grito soltar " + id);
        return true;
    }

    @Override
    public boolean isPauseScreen() {
        return false;
    }

    private static final class Sensibilidade extends AbstractSliderButton {
        Sensibilidade(int x, int y, int w, int h) {
            super(x, y, w, h, Component.empty(), (Config.get().sensibilidade - 0.5) / 1.5);
            updateMessage();
        }

        @Override
        protected void updateMessage() {
            setMessage(Component.translatable("gritodepoder.tela.sensibilidade", Math.round(Config.get().sensibilidade * 100)));
        }

        @Override
        protected void applyValue() {
            Config.get().sensibilidade = (float) (0.5 + value * 1.5);
        }

        @Override
        public void onRelease(double mx, double my) {
            super.onRelease(mx, my);
            Config.get().salvar();
        }
    }
}
