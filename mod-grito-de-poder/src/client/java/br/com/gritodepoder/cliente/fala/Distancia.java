package br.com.gritodepoder.cliente.fala;

import br.com.gritodepoder.cliente.voz.Reamostrador;
import br.com.gritodepoder.fala.ChatDeVoz;

/**
 * Faz a voz soar longe. Só abaixar o volume parece a mesma pessoa falando baixinho; no mundo real o ar também
 * come os agudos, e o que se ouve é cada vez mais o eco do lugar e menos a voz direta.
 */
public final class Distancia {
    /** Até aqui a voz chega inteira. */
    public static final float PERTO = 4;

    private static final int ECO_1 = Reamostrador.TAXA * 43 / 1000, ECO_2 = Reamostrador.TAXA * 71 / 1000;

    private final float[] linha1 = new float[ECO_1], linha2 = new float[ECO_2];
    private int p1, p2;
    private float grave1, grave2;
    private float ganho = -1, corte, eco;

    /** 0 = do lado, 1 = no limite do que dá para ouvir. */
    private static float longe(float blocos) {
        return Math.max(0, Math.min(1, (blocos - PERTO) / ((float) ChatDeVoz.ALCANCE - PERTO)));
    }

    public static float ganho(float blocos) {
        return (float) Math.pow(1 - longe(blocos), 1.7);
    }

    /** Muda o áudio no lugar. Os ajustes deslizam durante o pedaço, para não estalar quando a pessoa anda. */
    public void aplicar(short[] pcm, float blocos) {
        float t = longe(blocos);
        float ganhoAlvo = ganho(blocos), ecoAlvo = 0.55F * t;
        double hz = 7600 * Math.pow(0.13, t);
        float corteAlvo = (float) (1 - Math.exp(-2 * Math.PI * hz / Reamostrador.TAXA));
        if (ganho < 0) {
            ganho = ganhoAlvo;
            corte = corteAlvo;
            eco = ecoAlvo;
        }
        float dg = (ganhoAlvo - ganho) / pcm.length, dc = (corteAlvo - corte) / pcm.length, de = (ecoAlvo - eco) / pcm.length;
        for (int i = 0; i < pcm.length; i++) {
            ganho += dg;
            corte += dc;
            eco += de;
            grave1 += (pcm[i] - grave1) * corte;
            grave2 += (grave1 - grave2) * corte;
            float r1 = linha1[p1], r2 = linha2[p2];
            linha1[p1] = grave2 + r1 * 0.45F;
            linha2[p2] = grave2 + r2 * 0.35F;
            p1 = (p1 + 1) % ECO_1;
            p2 = (p2 + 1) % ECO_2;
            float v = (grave2 * (1 - 0.45F * eco) + (r1 + r2) * eco) * ganho;
            pcm[i] = (short) Math.max(-32768, Math.min(32767, Math.round(v)));
        }
        ganho = ganhoAlvo;
        corte = corteAlvo;
        eco = ecoAlvo;
    }
}
