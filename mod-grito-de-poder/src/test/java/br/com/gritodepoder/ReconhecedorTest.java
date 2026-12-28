package br.com.gritodepoder;

import br.com.gritodepoder.cliente.voz.Decisor;
import br.com.gritodepoder.cliente.voz.Decisor.Tipo;
import br.com.gritodepoder.cliente.voz.Reconhecedor;
import br.com.gritodepoder.poder.Poder;
import org.junit.jupiter.api.Test;

import java.io.BufferedInputStream;
import java.io.DataInputStream;
import java.io.IOException;
import java.util.ArrayList;
import java.util.List;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

class ReconhecedorTest {
    private static Reconhecedor novo() throws IOException {
        return new Reconhecedor(ReconhecedorTest.class.getResourceAsStream("/assets/gritodepoder/voz.bin"));
    }

    /** O Java tem que dar o mesmo resultado que a rede deu no treino, mesmo recebendo o som em pedaços quebrados. */
    @Test
    void mesmoResultadoDoTreino() throws IOException {
        short[] pcm;
        float[][] esperado;
        try (DataInputStream in = new DataInputStream(new BufferedInputStream(ReconhecedorTest.class.getResourceAsStream("/referencia.bin")))) {
            pcm = new short[in.readInt()];
            esperado = new float[in.readInt()][in.readInt()];
            for (int i = 0; i < pcm.length; i++) pcm[i] = in.readShort();
            for (float[] l : esperado) for (int k = 0; k < l.length; k++) l[k] = in.readFloat();
        }
        Reconhecedor r = novo();
        List<float[]> obtido = new ArrayList<>();
        List<Decisor.Evento> eventos = new ArrayList<>();
        Decisor d = new Decisor();
        for (int i = 0; i < pcm.length; i += 777) {
            int n = Math.min(777, pcm.length - i);
            r.ouvir(java.util.Arrays.copyOfRange(pcm, i, i + n), n, c -> {
                obtido.add(c);
                d.quadro(c, null, eventos::add);
            });
        }
        assertEquals(esperado.length, obtido.size());
        for (int q = 0; q < esperado.length; q++)
            for (int k = 0; k < esperado[q].length; k++) assertEquals(esperado[q][k], obtido.get(q)[k], 0.01, "quadro " + q + " classe " + k);

        // O "kame" pode ser ouvido duas vezes no mesmo grito; com o golpe já carregando, o servidor ignora o segundo.
        for (int i = eventos.size() - 1; i > 0; i--)
            if (eventos.get(i).tipo() == Tipo.INICIO && eventos.get(i).equals(eventos.get(i - 1))) eventos.remove(i);
        // A gravação tem "Kamehameha!" rápido e depois bem esticado, numa voz que ficou fora do treino.
        assertEquals(List.of(new Decisor.Evento(Tipo.INICIO, Poder.KAMEHAMEHA), new Decisor.Evento(Tipo.DISPARO, Poder.KAMEHAMEHA),
                new Decisor.Evento(Tipo.INICIO, Poder.KAMEHAMEHA), new Decisor.Evento(Tipo.DISPARO, Poder.KAMEHAMEHA)), eventos);
    }

    @Test
    void rapidoOBastanteParaRodarJuntoComOJogo() throws IOException {
        Reconhecedor r = novo();
        short[] segundos10 = new short[160000];
        r.ouvir(segundos10, segundos10.length, c -> { });
        long t = System.nanoTime();
        r.ouvir(segundos10, segundos10.length, c -> { });
        double ms = (System.nanoTime() - t) / 1e6;
        System.out.printf("10 s de som em %.0f ms%n", ms);
        assertTrue(ms < 2000);
    }

    @Test
    void haSozinhoNaoSoltaNada() {
        Decisor d = new Decisor();
        List<Decisor.Evento> ev = new ArrayList<>();
        float[] ha = new float[31];
        ha[1] = 1;
        for (int i = 0; i < 20; i++) d.quadro(ha, null, ev::add);
        assertTrue(ev.isEmpty());
        Decisor e = new Decisor();
        for (int i = 0; i < 20; i++) e.quadro(ha, Poder.KAMEHAMEHA, ev::add);
        assertEquals(List.of(new Decisor.Evento(Tipo.DISPARO, Poder.KAMEHAMEHA)), ev);
    }
}
