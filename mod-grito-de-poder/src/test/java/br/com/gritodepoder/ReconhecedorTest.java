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
        float[] ha = new float[Decisor.CLASSES];
        ha[1] = 1;
        for (int i = 0; i < 20; i++) d.quadro(ha, null, ev::add);
        assertTrue(ev.isEmpty());
        Decisor e = new Decisor();
        for (int i = 0; i < 20; i++) e.quadro(ha, Poder.KAMEHAMEHA, ev::add);
        assertEquals(List.of(new Decisor.Evento(Tipo.DISPARO, Poder.KAMEHAMEHA)), ev);
    }

    /** Alimenta o Decisor com versos já reconhecidos, um a cada dois segundos. */
    private static List<Decisor.Evento> recitar(int primeira, int... versos) {
        Decisor d = new Decisor();
        List<Decisor.Evento> ev = new ArrayList<>();
        for (int v : versos) {
            float[] c = new float[Decisor.CLASSES];
            if (v > 0) c[primeira + v - 1] = 0.9F;
            for (int i = 0; i < 20; i++) d.quadro(c, null, ev::add);
            for (int i = 0; i < 80; i++) d.quadro(new float[Decisor.CLASSES], null, ev::add);
        }
        return ev;
    }

    private static boolean soltou(List<Decisor.Evento> ev, Poder p) {
        return ev.stream().anyMatch(e -> e.tipo() == Tipo.DISPARO && e.poder() == p);
    }

    @Test
    void feiticoPrecisaDosVersosNaOrdem() {
        int trovao = Decisor.VERSOS, abismo = Decisor.VERSOS + Poder.VERSOS;
        assertTrue(soltou(recitar(trovao, 1, 2, 3, 4, 5), Poder.TROVAO));
        assertTrue(soltou(recitar(abismo, 1, 2, 3, 4, 5), Poder.ABISMO));
        // Um verso que escapou é perdoado; dois não, e fora de ordem também não.
        assertTrue(soltou(recitar(trovao, 1, 2, 4, 5), Poder.TROVAO));
        assertTrue(!soltou(recitar(trovao, 1, 4, 5), Poder.TROVAO));
        assertTrue(!soltou(recitar(trovao, 5), Poder.TROVAO));
        assertTrue(!soltou(recitar(trovao, 2, 1, 5), Poder.TROVAO));
        // Dez segundos calado e o feitiço se perde.
        assertTrue(!soltou(recitar(trovao, 1, 2, 3, 0, 0, 0, 0, 0, 4, 5), Poder.TROVAO));
    }

    /** Os nomes parecidos acendem juntos: sai a armadura mais provável, e nenhum golpe se mete no meio. */
    @Test
    void depoisDoChamadoSoVemAArmaduraMaisProvavel() {
        int leao = Decisor.NOVOS + Poder.ARMADURA_LEAO.ordinal() - Poder.HADOUKEN.ordinal(), touro = Decisor.NOVOS + Poder.ARMADURA_TOURO.ordinal() - Poder.HADOUKEN.ordinal();
        Decisor d = new Decisor();
        List<Decisor.Evento> ev = new ArrayList<>();
        float[] chama = new float[Decisor.CLASSES], nome = new float[Decisor.CLASSES];
        chama[Decisor.CONSTELACAO] = 0.9F;
        nome[touro] = 0.5F;
        nome[leao] = 0.8F;
        nome[Decisor.NOVOS] = 0.9F;
        for (int i = 0; i < 20; i++) d.quadro(chama, null, ev::add);
        for (int i = 0; i < 30; i++) d.quadro(nome, null, ev::add);
        assertEquals(List.of(Tipo.CHAMADO, Tipo.DISPARO), ev.stream().map(Decisor.Evento::tipo).toList());
        assertEquals(Poder.ARMADURA_LEAO, ev.get(1).poder());
    }

    @Test
    void umGritoSoltaUmGolpeSo() {
        float[] c = new float[Decisor.CLASSES];
        c[Decisor.NOVOS] = 0.9F;
        c[Decisor.NOVOS + 2] = 0.8F;
        Decisor d = new Decisor();
        List<Decisor.Evento> ev = new ArrayList<>();
        for (int i = 0; i < 25; i++) d.quadro(c, null, ev::add);
        assertEquals(1, ev.size());
    }

    @Test
    void cadaClasseNovaSoltaOPoderCerto() {
        for (int k = Decisor.NOVOS; k < Decisor.CONSTELACAO; k++) {
            Poder p = Poder.TODOS[Poder.HADOUKEN.ordinal() + k - Decisor.NOVOS];
            float[] c = new float[Decisor.CLASSES];
            c[k] = 0.9F;
            Decisor d = new Decisor();
            List<Decisor.Evento> ev = new ArrayList<>();
            for (int i = 0; i < 20; i++) d.quadro(c, null, ev::add);
            if (p.armadura()) {
                assertEquals(List.of(), ev, "armadura sem chamado não vem: " + p);
                for (int i = 0; i < 60; i++) d.quadro(new float[Decisor.CLASSES], null, ev::add);
                float[] chama = new float[Decisor.CLASSES];
                chama[Decisor.CONSTELACAO] = 0.9F;
                for (int i = 0; i < 20; i++) d.quadro(chama, null, ev::add);
                for (int i = 0; i < 20; i++) d.quadro(c, null, ev::add);
                assertEquals(Tipo.CHAMADO, ev.remove(0).tipo());
            }
            assertEquals(List.of(new Decisor.Evento(Tipo.DISPARO, p)), ev);
        }
        assertEquals(Poder.ARMADURA_PEIXES.ordinal(), Poder.HADOUKEN.ordinal() + Decisor.CONSTELACAO - 1 - Decisor.NOVOS);
    }
}
