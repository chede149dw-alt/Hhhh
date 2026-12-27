package br.com.gritodepoder.cliente.voz;

import br.com.gritodepoder.GritoDePoder;
import org.lwjgl.openal.ALC10;
import org.lwjgl.openal.ALC11;
import org.lwjgl.openal.EXTDisconnect;
import org.lwjgl.system.MemoryUtil;

import java.nio.ByteBuffer;
import java.nio.ByteOrder;

/**
 * Microfone pela mesma biblioteca de som do jogo. Só entra quando o Java não acha nenhum microfone,
 * o que acontece nos aplicativos que rodam o Minecraft Java no celular.
 */
final class MicrofoneOpenAL implements AutoCloseable {
    static final int TAXA = 16000;

    private final long aparelho;
    private final ByteBuffer amostras = MemoryUtil.memAlloc(TAXA / 50 * 2).order(ByteOrder.nativeOrder());

    private MicrofoneOpenAL(long aparelho) {
        this.aparelho = aparelho;
    }

    /** @return null se não há microfone, permissão ou suporte */
    static MicrofoneOpenAL abrir() {
        try {
            long a = ALC11.alcCaptureOpenDevice((CharSequence) null, TAXA, org.lwjgl.openal.AL10.AL_FORMAT_MONO16, TAXA / 2);
            if (a == 0) return null;
            ALC11.alcCaptureStart(a);
            return new MicrofoneOpenAL(a);
        } catch (LinkageError | RuntimeException e) {
            GritoDePoder.LOG.debug("OpenAL sem microfone", e);
            return null;
        }
    }

    /** Espera 20 ms de áudio (16 bits, mono, o byte menor primeiro). Devolve -1 se o microfone sumiu ou parou de mandar som. */
    int ler(byte[] b) throws InterruptedException {
        int querido = Math.min(b.length, amostras.capacity()) / 2;
        for (int espera = 0; ALC10.alcGetInteger(aparelho, ALC11.ALC_CAPTURE_SAMPLES) < querido; espera++) {
            if (espera > 400 || espera % 50 == 49 && ALC10.alcGetInteger(aparelho, EXTDisconnect.ALC_CONNECTED) == 0) return -1;
            Thread.sleep(5);
        }
        amostras.clear();
        ALC11.alcCaptureSamples(aparelho, amostras, querido);
        for (int i = 0; i < querido; i++) {
            short v = amostras.getShort(i * 2);
            b[i * 2] = (byte) v;
            b[i * 2 + 1] = (byte) (v >> 8);
        }
        return querido * 2;
    }

    @Override
    public void close() {
        ALC11.alcCaptureStop(aparelho);
        ALC11.alcCaptureCloseDevice(aparelho);
        MemoryUtil.memFree(amostras);
    }
}
