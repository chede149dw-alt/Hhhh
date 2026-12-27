package br.com.gritodepoder;

import br.com.gritodepoder.cliente.fala.Distancia;
import br.com.gritodepoder.cliente.fala.Transmissor;
import br.com.gritodepoder.rede.FalaC2S;
import io.github.jaredmdobson.concentus.OpusDecoder;
import org.junit.jupiter.api.Test;

import java.util.ArrayList;
import java.util.List;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

class ChatDeVozTest {
    private static final int TAXA = 16000;

    /** Um "aaa" de mentira: tom grave com vários agudos por cima. */
    private static short[] voz(double segundos) {
        short[] s = new short[(int) (segundos * TAXA)];
        for (int i = 0; i < s.length; i++) {
            double v = 0;
            for (int h = 1; h <= 20; h++) v += Math.sin(2 * Math.PI * 180 * h * i / TAXA) / Math.sqrt(h);
            s[i] = (short) (v * 2200);
        }
        return s;
    }

    private static double rms(short[] s) {
        double e = 0;
        for (short v : s) e += (double) v * v;
        return Math.sqrt(e / s.length);
    }

    /** Quanto do som é agudo: energia da diferença entre amostras vizinhas sobre a energia total. */
    private static double agudos(short[] s) {
        double d = 0, e = 1;
        for (int i = 1; i < s.length; i++) {
            d += Math.pow(s[i] - s[i - 1], 2);
            e += (double) s[i] * s[i];
        }
        return d / e;
    }

    private static short[] ouvirDe(float blocos) {
        Distancia d = new Distancia();
        short[] tudo = voz(1), saida = new short[tudo.length];
        for (int i = 0; i + Transmissor.QUADRO <= tudo.length; i += Transmissor.QUADRO) {
            short[] q = java.util.Arrays.copyOfRange(tudo, i, i + Transmissor.QUADRO);
            d.aplicar(q, blocos);
            System.arraycopy(q, 0, saida, i, q.length);
        }
        return saida;
    }

    @Test
    void quantoMaisLongeMaisBaixoEAbafado() {
        double volume = Double.MAX_VALUE, brilho = Double.MAX_VALUE;
        for (float b : new float[]{2, 10, 20, 30, 40, 46}) {
            short[] s = ouvirDe(b);
            assertTrue(rms(s) < volume, "a " + b + " blocos devia ser mais baixo");
            assertTrue(agudos(s) < brilho, "a " + b + " blocos devia ser mais abafado");
            volume = rms(s);
            brilho = agudos(s);
        }
        assertTrue(rms(ouvirDe(2)) > 0.7 * rms(voz(1)), "do lado a voz chega inteira");
        assertEquals(0, rms(ouvirDe(48)), 1, "no limite não se ouve nada");
    }

    @Test
    void silencioNaoVaiEVozVoltaParecida() throws Exception {
        Transmissor t = new Transmissor();
        List<byte[]> pacotes = new ArrayList<>();
        t.ouvir(new short[TAXA], TAXA, 0, pacotes::add);
        assertTrue(pacotes.isEmpty(), "silêncio não pode ser enviado");

        short[] voz = voz(1);
        t.ouvir(voz, voz.length, 0.6F, pacotes::add);
        assertEquals(25 + 2, pacotes.size(), "25 pedaços por segundo, mais os 2 guardados de antes");
        int bytes = 0;
        for (byte[] p : pacotes) {
            assertTrue(p.length <= FalaC2S.TAMANHO_MAX);
            bytes += p.length;
        }
        assertTrue(bytes < 7000, "gastou internet demais: " + bytes + " bytes por segundo");

        OpusDecoder d = new OpusDecoder(TAXA, 1);
        short[] volta = new short[Transmissor.QUADRO * pacotes.size()];
        for (int i = 0; i < pacotes.size(); i++) {
            byte[] p = pacotes.get(i);
            assertEquals(Transmissor.QUADRO, d.decode(p, 0, p.length, volta, i * Transmissor.QUADRO, Transmissor.QUADRO, false));
        }
        short[] meio = java.util.Arrays.copyOfRange(volta, volta.length / 2, volta.length);
        assertEquals(1, rms(meio) / rms(voz), 0.25, "a voz devia voltar com o mesmo volume");

        pacotes.clear();
        t.ouvir(new short[TAXA], TAXA, 0, pacotes::add);
        assertTrue(!pacotes.isEmpty() && pacotes.size() < 14, "a sobra no fim da fala é curta");
    }
}
