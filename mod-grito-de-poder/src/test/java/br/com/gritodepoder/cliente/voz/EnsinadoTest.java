package br.com.gritodepoder.cliente.voz;

import br.com.gritodepoder.poder.Poder;
import org.junit.jupiter.api.Test;

import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.util.ArrayList;
import java.util.List;
import java.util.Random;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertTrue;

class EnsinadoTest {
    /** Uma "palavra" inventada: três faixas de som que mudam de lugar, como na fala, com a duração esticada e chiado. */
    private static List<Ensinado.Fala> falar(int palavra, double pressa, long semente) {
        Random forma = new Random(palavra * 7919L), chiado = new Random(semente);
        double[][] centro = new double[3][6];
        for (double[] c : centro) for (int i = 0; i < 6; i++) c[i] = forma.nextDouble() * 34 + 3;
        List<Ensinado.Fala> falas = new ArrayList<>();
        Ensinado e = new Ensinado();
        int t = (int) (45 * pressa);
        for (int q = -30; q < t + 40; q++) {
            float[] mel = new float[40];
            for (int m = 0; m < 40; m++) {
                double v = -8 + chiado.nextGaussian() * 0.4;
                if (q >= 0 && q < t) {
                    double onde = 5.0 * q / t;
                    for (double[] f : centro) {
                        double c = f[(int) onde] * (1 - onde % 1) + f[Math.min(5, (int) onde + 1)] * (onde % 1);
                        v = Math.max(v, -1 - (m - c) * (m - c) * 0.12 + chiado.nextGaussian() * 0.4);
                    }
                }
                mel[m] = (float) (v / 4);
            }
            Ensinado.Fala f = e.quadro(mel);
            if (f != null) falas.add(f);
        }
        return falas;
    }

    private static Ensinado turma() {
        Ensinado e = new Ensinado();
        for (int p = 0; p < 8; p++)
            for (int k = 0; k < 3; k++) {
                List<Ensinado.Fala> f = falar(p, 0.85 + 0.15 * k, p * 10 + k);
                assertEquals(1, f.size(), "cada palavra é um recorte só");
                assertTrue(e.gravar(Ensinado.ENSINAVEIS.get(p), f.get(0)));
            }
        return e;
    }

    @Test
    void reconheceOQueFoiEnsinado() throws IOException {
        Ensinado e = turma();
        ByteArrayOutputStream o = new ByteArrayOutputStream();
        e.salvar(o);
        Ensinado lido = new Ensinado();
        lido.ler(new ByteArrayInputStream(o.toByteArray()));
        for (int p = 0; p < 8; p++) {
            Ensinado.Fala f = falar(p, 1.2, 900 + p).get(0);
            assertEquals(Ensinado.ENSINAVEIS.get(p), e.reconhecer(f));
            assertEquals(Ensinado.ENSINAVEIS.get(p), lido.reconhecer(f), "igual depois de fechar e abrir o jogo");
        }
    }

    @Test
    void outraPalavraNaoSoltaNada() {
        Ensinado e = turma();
        int soltou = 0;
        for (int p = 20; p < 40; p++) if (e.reconhecer(falar(p, 1, p).get(0)) != null) soltou++;
        assertTrue(soltou <= 2, "soltou " + soltou + " de 20");
        assertNull(new Ensinado().reconhecer(falar(1, 1, 1).get(0)), "sem nada ensinado");
    }

    @Test
    void pelaMetadeNaoVale() {
        Ensinado e = new Ensinado();
        e.gravar(Poder.RASENGAN, falar(3, 1, 1).get(0));
        e.gravar(Poder.RASENGAN, falar(3, 1, 2).get(0));
        assertFalse(e.ensinado(Poder.RASENGAN));
        assertNull(e.reconhecer(falar(3, 1, 3).get(0)));
    }

    @Test
    void conversaCompridaNaoViraFala() {
        assertTrue(falar(5, 6, 1).isEmpty());
    }
}
