package br.com.gritodepoder.cliente;

import br.com.gritodepoder.cliente.fala.VozesPorPerto;
import br.com.gritodepoder.cliente.voz.Decisor;
import br.com.gritodepoder.cliente.voz.MotorVoz;
import br.com.gritodepoder.poder.Fase;
import br.com.gritodepoder.poder.Poder;
import br.com.gritodepoder.rede.FalaC2S;
import br.com.gritodepoder.rede.VozC2S;
import net.fabricmc.fabric.api.client.networking.v1.ClientPlayNetworking;
import net.minecraft.client.Minecraft;
import net.minecraft.network.chat.Component;

/** Liga a voz ao jogo: lê o que o motor ouviu e manda os golpes para o servidor. */
public final class ControleVoz {
    private final MotorVoz motor = new MotorVoz(opus -> Minecraft.getInstance().execute(() -> {
        if (ClientPlayNetworking.canSend(FalaC2S.TYPE)) ClientPlayNetworking.send(new FalaC2S(opus));
    }));
    private String ouvido = "";
    private Poder ultimo;
    private int ouvidoHa = 1000;
    private Decisor.Quase quase;
    private int quaseHa = 1000;
    private int tick;

    public MotorVoz motor() {
        return motor;
    }

    /** Último golpe reconhecido, para mostrar na tela; vazio depois de alguns segundos. */
    public String ouvido() {
        return ouvidoHa < 60 ? ouvido : "";
    }

    /** O golpe que quase foi reconhecido há pouco, ou null. */
    public Decisor.Quase quase() {
        return quaseHa < 60 && quaseHa < ouvidoHa ? quase : null;
    }

    /** O golpe que acabou de ser reconhecido, ou null. */
    public Poder ultimo() {
        return ouvidoHa < 60 ? ultimo : null;
    }

    void tick(Minecraft mc, boolean teclaFalar) {
        Config cfg = Config.get();
        tick++;
        ouvidoHa++;
        quaseHa++;
        Decisor.Quase q = motor.quase.getAndSet(null);
        if (q != null) {
            quase = q;
            quaseHa = 0;
        }
        boolean jogando = mc.player != null && mc.level != null;
        motor.ativar(cfg.microfoneLigado && jogando && (!cfg.segurarParaFalar || teclaFalar || testando(mc)));

        // Sozinho no mundo não há para quem falar: nem comprime, nem manda nada.
        motor.transmitir(cfg.chatDeVoz && jogando && mc.level.players().size() > 1 && ClientPlayNetworking.canSend(FalaC2S.TYPE));
        VozesPorPerto.tick(mc);
        motor.carregando(jogando ? carregando(mc) : null);

        // Na tela de teste do microfone o golpe aparece escrito, mas não sai.
        boolean valendo = jogando && !testando(mc) && ClientPlayNetworking.canSend(VozC2S.TYPE);
        Decisor.Evento e;
        while ((e = motor.eventos.poll()) != null) {
            if (e.tipo() == Decisor.Tipo.CHAMADO) {
                ouvido = Component.translatable("gritodepoder.chamado").getString();
                ultimo = e.poder();
                ouvidoHa = 0;
                continue;
            }
            if (e.poder().feitico() && e.tipo() != Decisor.Tipo.DISPARO) {
                ouvido = Component.translatable("gritodepoder.verso." + e.poder().id + "." + e.verso()).getString() + "...";
                ultimo = e.poder();
                ouvidoHa = 0;
                if (valendo) enviar(e.poder(), e.tipo() == Decisor.Tipo.INICIO ? VozC2S.INICIAR : (byte) (VozC2S.VERSO + e.verso()));
                continue;
            }
            boolean solta = e.tipo() == Decisor.Tipo.DISPARO;
            ouvido = solta ? e.poder().nome + "!" : e.poder() == Poder.KAMEHAMEHA ? "Kame..." : e.poder() == Poder.EXPANSAO_DE_DOMINIO ? "Expansão de Domínio..." : e.poder().nome + "!";
            ultimo = e.poder();
            ouvidoHa = 0;
            if (valendo) enviar(e.poder(), solta ? VozC2S.SOLTAR : VozC2S.INICIAR);
        }

        // Enquanto o golpe está ativo, o servidor acompanha o volume do grito.
        if (jogando && tick % 2 == 0) {
            VisaoLutador v = Visoes.de(mc.player.getId());
            if (v != null && v.poder != null && ClientPlayNetworking.canSend(VozC2S.TYPE)) enviar(v.poder, VozC2S.VOLUME);
        }
    }

    private static boolean testando(Minecraft mc) {
        return mc.screen instanceof TelaVoz || mc.screen instanceof TelaEnsinar;
    }

    private static Poder carregando(Minecraft mc) {
        VisaoLutador v = Visoes.de(mc.player.getId());
        return v != null && v.fase == Fase.CARREGANDO ? v.poder : null;
    }

    private void enviar(Poder p, byte acao) {
        ClientPlayNetworking.send(new VozC2S((byte) p.ordinal(), acao, motor.volume));
    }
}
