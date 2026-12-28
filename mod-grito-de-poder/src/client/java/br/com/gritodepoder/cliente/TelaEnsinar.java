package br.com.gritodepoder.cliente;

import br.com.gritodepoder.cliente.render.Brilho;
import br.com.gritodepoder.cliente.voz.Ensinado;
import br.com.gritodepoder.cliente.voz.MotorVoz;
import br.com.gritodepoder.poder.Poder;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.client.gui.components.Button;
import net.minecraft.client.gui.screens.Screen;
import net.minecraft.network.chat.CommonComponents;
import net.minecraft.network.chat.Component;

import java.util.List;

/** O jogador fala cada golpe três vezes, do jeito dele, e o mod passa a reconhecer esse jeito. */
public final class TelaEnsinar extends Screen {
    private static final List<Poder> LISTA = Ensinado.ENSINAVEIS;
    private final MotorVoz motor = GritoDePoderCliente.voz().motor();
    private Poder atual, embaixo;
    /** Já ensinou este: espera um instante para o jogador ver, e passa ao próximo. */
    private int pausa;
    private int recusadas, aviso;

    public TelaEnsinar() {
        super(Component.translatable("gritodepoder.ensinar.botao"));
    }

    @Override
    protected void init() {
        int x = width / 2 - 155;
        addRenderableWidget(Button.builder(Component.translatable("gritodepoder.ensinar.pular"), b -> proximo()).bounds(x, height - 26, 100, 20).build());
        addRenderableWidget(Button.builder(Component.translatable("gritodepoder.ensinar.apagar"), b -> {
            motor.ensinado.esquecerTudo();
            motor.salvarEnsinado();
            comecar(LISTA.get(0));
        }).bounds(x + 105, height - 26, 100, 20).build());
        addRenderableWidget(Button.builder(CommonComponents.GUI_DONE, b -> onClose()).bounds(x + 210, height - 26, 100, 20).build());
        recusadas = motor.recusadas;
        if (atual == null) {
            atual = LISTA.get(LISTA.size() - 1);
            proximo();
        } else motor.ensinar(pausa > 0 ? null : atual);
    }

    /** Começa do zero: as três repetições têm que ser da mesma leva. */
    private void comecar(Poder p) {
        largar();
        atual = p;
        pausa = 0;
        aviso = 0;
        if (p == null) return;
        motor.ensinado.esquecer(p);
        motor.ensinar(p);
    }

    /** Para de gravar; um golpe pela metade é esquecido. */
    private void largar() {
        motor.ensinar(null);
        if (atual != null && !motor.ensinado.ensinado(atual)) motor.ensinado.esquecer(atual);
    }

    /** O próximo golpe que ainda não foi ensinado, ou nenhum se acabou. */
    private void proximo() {
        int i = atual == null ? LISTA.size() - 1 : LISTA.indexOf(atual);
        for (int k = 1; k <= LISTA.size(); k++) {
            Poder p = LISTA.get((i + k) % LISTA.size());
            if (p != atual && !motor.ensinado.ensinado(p)) {
                comecar(p);
                return;
            }
        }
        comecar(null);
    }

    @Override
    public void tick() {
        if (aviso > 0) aviso--;
        if (recusadas != motor.recusadas) {
            recusadas = motor.recusadas;
            aviso = 60;
        }
        if (pausa > 0) {
            if (--pausa == 0) proximo();
        } else if (atual != null && motor.ensinado.ensinado(atual)) {
            motor.ensinar(null);
            motor.salvarEnsinado();
            pausa = 14;
        }
    }

    @Override
    public void removed() {
        largar();
    }

    @Override
    public void render(GuiGraphics g, int mx, int my, float pt) {
        super.render(g, mx, my, pt);
        int x = width / 2 - 155;
        g.drawCenteredString(font, title, width / 2, 8, 0xFFFFFF);
        boolean ouvindo = motor.estado == MotorVoz.Estado.OUVINDO;
        Hud.microfone(g, x, 21, ouvindo ? 0xFF6BE675 : 0xFFE05555);
        Hud.barra(g, x + 12, 22, 298, 7, ouvindo ? motor.volume : 0, 0xFFB8FF9A, 0xFF35B34A);

        if (!ouvindo) g.drawCenteredString(font, Hud.textoEstado(motor.estado), width / 2, 48, 0xFF9A9A);
        else if (atual == null) g.drawCenteredString(font, Component.translatable("gritodepoder.ensinar.fim"), width / 2, 48, 0x9CFF9C);
        else {
            g.pose().pushPose();
            g.pose().translate(width / 2F, 36, 0);
            g.pose().scale(2, 2, 1);
            g.drawCenteredString(font, nome(atual), 0, 0, Brilho.clarear(atual.cor, 0.35));
            g.pose().popPose();
            int feitas = motor.ensinado.gravadas(atual);
            for (int i = 0; i < Ensinado.REPETICOES; i++) {
                int cx = width / 2 - 24 + i * 18;
                g.fill(cx, 57, cx + 12, 69, 0xFF000000);
                g.fill(cx + 1, 58, cx + 11, 68, i < feitas ? 0xFF4CD964 : 0xFF3A3A44);
            }
            Component dica = Component.translatable(aviso > 0 ? "gritodepoder.ensinar.diferente" : "gritodepoder.ensinar.fale", Ensinado.REPETICOES);
            g.drawCenteredString(font, dica, width / 2, 75, aviso > 0 ? 0xFFB070 : 0xFFF3A0);
        }

        int n = LISTA.size(), linhas = (n + 2) / 3, y = 94, alt = Math.min(14, Math.max(9, (height - 34 - y) / linhas));
        g.fill(x - 5, y - 4, x + 319, y + linhas * alt + 1, 0xA0101018);
        embaixo = null;
        for (int i = 0; i < n; i++) {
            Poder p = LISTA.get(i);
            int cx = x + (i / linhas) * 106, cy = y + (i % linhas) * alt;
            boolean emCima = mx >= cx && mx < cx + 104 && my >= cy - 1 && my < cy + alt - 1, pronto = motor.ensinado.ensinado(p);
            if (emCima) embaixo = p;
            if (p == atual) g.fill(cx - 2, cy - 1, cx + 103, cy + 9, 0xFF000000 | Brilho.escurecer(p.cor, 0.45));
            else if (emCima) g.fill(cx - 2, cy - 1, cx + 103, cy + 9, 0x50FFFFFF);
            g.drawString(font, font.plainSubstrByWidth(nome(p), 104), cx, cy, pronto ? 0x7CF08C : p == atual ? 0xFFFFFF : 0x9A9AA4);
        }
    }

    private static String nome(Poder p) {
        return p == Poder.EXPANSAO_DE_DOMINIO ? "Expansão de Domínio" : p.nome;
    }

    /** Tocar num nome ensina só ele, ou ensina de novo. */
    @Override
    public boolean mouseClicked(double mx, double my, int botao) {
        if (super.mouseClicked(mx, my, botao)) return true;
        if (botao != 0 || embaixo == null) return false;
        comecar(embaixo);
        return true;
    }

    @Override
    public void onClose() {
        minecraft.setScreen(new TelaVoz());
    }

    @Override
    public boolean isPauseScreen() {
        return false;
    }
}
