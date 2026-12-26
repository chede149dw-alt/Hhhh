package br.com.gritodepoder.cliente;

import br.com.gritodepoder.cliente.voz.MotorVoz;
import br.com.gritodepoder.poder.Poder;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.client.gui.components.AbstractSliderButton;
import net.minecraft.client.gui.components.Button;
import net.minecraft.client.gui.screens.Screen;
import net.minecraft.network.chat.CommonComponents;
import net.minecraft.network.chat.Component;

import java.util.ArrayList;
import java.util.List;

/** Tela para escolher e testar o microfone, com a lista de golpes. Nenhum golpe sai enquanto ela está aberta. */
public final class TelaVoz extends Screen {
    private final List<String> microfones = new ArrayList<>();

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
        }).bounds(x, y, 310, 20).build());
        addRenderableWidget(new Sensibilidade(x, y + 24, 153, 20));
        addRenderableWidget(Button.builder(modo(), b -> {
            c.segurarParaFalar = !c.segurarParaFalar;
            c.salvar();
            b.setMessage(modo());
        }).bounds(x + 157, y + 24, 153, 20).build());
        addRenderableWidget(Button.builder(CommonComponents.GUI_DONE, b -> onClose()).bounds(width / 2 - 75, height - 26, 150, 20).build());
    }

    private Component nomeMicrofone() {
        String m = Config.get().microfone;
        String curto = font.plainSubstrByWidth(m, 220);
        return Component.translatable("gritodepoder.tela.microfone", m.isEmpty() ? Component.translatable("gritodepoder.tela.padrao") : Component.literal(curto));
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
        Component linha = !ouvindo ? Hud.textoEstado(motor.estado)
                : ouvido.isEmpty() ? Component.translatable("gritodepoder.tela.fale")
                : Component.translatable("gritodepoder.tela.ouvi", ouvido);
        g.drawCenteredString(font, linha, width / 2, 42, ouvindo ? 0xFFF3A0 : 0xFF9A9A);

        int y = 112;
        for (Poder p : Poder.TODOS) {
            g.drawString(font, p.nome, x, y, p.cor);
            g.drawString(font, Component.translatable("gritodepoder.ajuda." + p.id), x + 88, y, 0xD0D0D0);
            y += 15;
        }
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
