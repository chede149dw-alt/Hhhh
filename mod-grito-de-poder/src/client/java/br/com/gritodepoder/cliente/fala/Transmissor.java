package br.com.gritodepoder.cliente.fala;

import br.com.gritodepoder.cliente.voz.Reamostrador;
import br.com.gritodepoder.rede.FalaC2S;
import io.github.jaredmdobson.concentus.OpusApplication;
import io.github.jaredmdobson.concentus.OpusEncoder;
import io.github.jaredmdobson.concentus.OpusException;
import io.github.jaredmdobson.concentus.OpusSignal;

import java.util.ArrayDeque;
import java.util.Arrays;
import java.util.function.Consumer;

/** Comprime a voz em pedaços de 40 ms e só deixa passar quando tem alguém falando. */
public final class Transmissor {
    public static final int QUADRO = Reamostrador.TAXA / 25;
    /** Quanto continua no ar depois que a voz para, para não comer o fim das palavras. */
    private static final int SOBRA = 12;
    /** Pedaços guardados de antes de a voz abrir, para não comer o começo. */
    private static final int ANTES = 2;
    private static final float ABRE = 0.03F;

    private final OpusEncoder opus;
    private final short[] quadro = new short[QUADRO];
    private final byte[] saida = new byte[FalaC2S.TAMANHO_MAX];
    private final ArrayDeque<short[]> guardados = new ArrayDeque<>();
    private int cheio, aberto;

    public Transmissor() {
        try {
            opus = new OpusEncoder(Reamostrador.TAXA, 1, OpusApplication.OPUS_APPLICATION_VOIP);
            opus.setBitrate(32000);
            opus.setSignalType(OpusSignal.OPUS_SIGNAL_VOICE);
            opus.setComplexity(6);
        } catch (OpusException e) {
            throw new IllegalStateException(e);
        }
    }

    public boolean noAr() {
        return aberto > 0;
    }

    /** @param volume volume da voz já descontado o ruído do ambiente, de 0 a 1 */
    public void ouvir(short[] pcm, int n, float volume, Consumer<byte[]> enviar) {
        for (int i = 0; i < n; i++) {
            quadro[cheio++] = pcm[i];
            if (cheio < QUADRO) continue;
            cheio = 0;
            if (volume > ABRE) aberto = SOBRA;
            if (aberto > 0) {
                aberto--;
                while (!guardados.isEmpty()) comprimir(guardados.poll(), enviar);
                comprimir(quadro, enviar);
            } else {
                guardados.add(quadro.clone());
                if (guardados.size() > ANTES) guardados.poll();
            }
        }
    }

    public void calar() {
        cheio = aberto = 0;
        guardados.clear();
    }

    private void comprimir(short[] pcm, Consumer<byte[]> enviar) {
        try {
            int n = opus.encode(pcm, 0, QUADRO, saida, 0, saida.length);
            if (n > 0) enviar.accept(Arrays.copyOf(saida, n));
        } catch (OpusException e) {
            throw new IllegalStateException(e);
        }
    }
}
