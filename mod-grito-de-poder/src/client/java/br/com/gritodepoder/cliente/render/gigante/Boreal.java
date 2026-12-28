package br.com.gritodepoder.cliente.render.gigante;

import org.joml.Vector3f;

import static br.com.gritodepoder.cliente.render.gigante.Argila.*;
import static br.com.gritodepoder.cliente.render.gigante.Osso.*;

/**
 * Raposa Boreal: esguia como um cervo, lapidada em cristal, com crina de lascas, uma estrela na testa e três caudas.
 * O corpo é facetado; as caudas são só a raiz de cristal, e o véu de aurora que sai delas é desenhado à parte.
 */
public final class Boreal {
    private static final int GELO = 0x86D6FF, FUNDO = 0x2450B4, CLARO = 0xE4FAFF, VIOLETA = 0x8A5CFF, VERDE = 0x34F0B0;
    public final Osso raiz = new Osso(0, 0, 0), corpo, pescoco, cabeca, queixo;
    public final Osso[] coxa = new Osso[4], canela = new Osso[4], cauda = new Osso[3], orelha = new Osso[2];
    private final Argila a = new Argila(61);

    private static final float[][] TRONCO = {{0, 8.2F, -5.2F, 0.7F, 0.8F}, {0, 8.3F, -4.2F, 1.5F, 1.7F}, {0, 8.4F, -2, 1.45F, 1.6F}, {0, 8.3F, 0.4F, 1.55F, 1.9F}, {0, 8.6F, 2.6F, 1.7F, 2.3F}, {0, 9.4F, 4, 1.2F, 1.6F}};
    private static final float[][] GOLA = {{0, 9, 3.4F, 1.25F, 1.5F}, {0, 11, 4.6F, 0.95F, 1.15F}, {0, 13, 5.3F, 0.8F, 0.95F}, {0, 14.3F, 5.9F, 0.85F, 0.9F}};
    private static final float[][] CARA = {{0, 14.7F, 5, 0.6F, 0.6F}, {0, 14.9F, 5.8F, 1.2F, 1.1F}, {0, 14.8F, 7, 1.15F, 1}, {0, 14.35F, 8.2F, 0.74F, 0.68F}, {0, 14.05F, 9.3F, 0.5F, 0.46F}, {0, 13.95F, 9.8F, 0.26F, 0.26F}};

    /** Cor que muda com a altura e com a face, como luz entrando num prisma. */
    private Tinta cristal() {
        return (u, v, p) -> {
            float m = mancha(p, 0.8F, 5), h = entre(1, 14, p.y);
            int c = misturar(misturar(FUNDO, GELO, h), VIOLETA, entre(0.55F, 0.9F, m) * 0.6F);
            return misturar(misturar(c, VERDE, entre(0.7F, 1, mancha(p, 0.6F, 9)) * 0.5F), CLARO, entre(0.75F, 1, a.entreAcaso(0, 1)) * 0.7F);
        };
    }

    private void lasca(Osso o, Vector3f base, Vector3f ponta, float larg) {
        Vector3f m = new Vector3f(base).lerp(ponta, 0.35F), d = new Vector3f(ponta).sub(base).normalize();
        a.tubo(o, METAL, 5, 3, new float[][]{{base.x, base.y, base.z, larg * 0.7F, larg * 0.6F}, {m.x, m.y, m.z, larg, larg * 0.8F}, {ponta.x, ponta.y, ponta.z, 0.01F, 0.01F}}, Math.abs(d.y) > 0.8F ? FRENTE : CIMA, 2, null,
                (u, v, p) -> misturar(misturar(FUNDO, GELO, v * 1.4F), v > 0.6F ? CLARO : VERDE, 0.35F * v));
    }

    private void veio(Osso o, float larg, float[]... k) {
        float[][] q = new float[k.length][];
        for (int i = 0; i < k.length; i++) q[i] = new float[]{k[i][0], k[i][1], k[i][2], larg, larg};
        a.tubo(o, LUZ, 4, k.length * 4, q, v(0.3F, 1, 0.2F).normalize(), 2, null, (u, v, p) -> misturar(VERDE, 0xC8B0FF, v));
    }

    public Boreal() {
        a.facetado = true;
        a.grao = 0.04F;
        corpo = raiz.filho(0, 8.4F, 0);
        Relevo r = (u, v) -> 1 + 0.09F * (float) Math.sin(u * 31 + v * 23);
        a.tubo(corpo, METAL, 9, 11, TRONCO, CIMA, 2, r, cristal());
        pescoco = corpo.filho(0, 9.4F, 3.6F);
        a.tubo(pescoco, METAL, 8, 7, GOLA, FRENTE, 2, r, cristal());
        cabeca = pescoco.filho(0, 14.3F, 5.9F);
        a.tubo(cabeca, METAL, 9, 12, CARA, CIMA, 2, null, cristal());
        queixo = cabeca.filho(0, 14, 7);
        a.tubo(queixo, METAL, 6, 5, new float[][]{{0, 13.85F, 6.9F, 0.6F, 0.25F}, {0, 13.65F, 8.2F, 0.46F, 0.2F}, {0, 13.6F, 9.3F, 0.18F, 0.1F}}, CIMA, 2, null, (u, v, p) -> misturar(FUNDO, GELO, v));
        a.bola(cabeca, METAL, 0, 14.16F, 9.85F, 0.24F, 0.2F, 0.2F, 7, 5, 2, null, lisa(0x16285C));
        for (int i = 0; i < 2; i++) {
            float s = i == 0 ? -1 : 1;
            // Olho sem pupila, comprido, com o rabo subindo para a têmpora.
            a.tubo(cabeca, LUZ, 6, 8, new float[][]{{s * 0.62F, 14.75F, 8.05F, 0.02F, 0.02F}, {s * 0.98F, 14.98F, 7.35F, 0.13F, 0.2F}, {s * 1.24F, 15.4F, 6.3F, 0.02F, 0.02F}}, CIMA, 2, null, lisa(0xE8FFF6));
            orelha[i] = cabeca.filho(s * 0.7F, 15.6F, 5.6F);
            lasca(orelha[i], v(s * 0.65F, 15.4F, 5.6F), v(s * 2.1F, 19.2F, 3.2F), 0.62F);
            lasca(orelha[i], v(s * 0.95F, 15.3F, 5.1F), v(s * 2.6F, 17.2F, 2.6F), 0.42F);
            veio(orelha[i], 0.05F, new float[]{s * 0.8F, 15.9F, 5.85F}, new float[]{s * 1.4F, 17.4F, 5}, new float[]{s * 1.95F, 18.8F, 3.7F});
            veio(corpo, 0.07F, new float[]{s * 1.05F, 9.7F, 3.2F}, new float[]{s * 1.6F, 9.1F, 1}, new float[]{s * 1.42F, 8.9F, -1.6F}, new float[]{s * 1.5F, 8.7F, -4});
        }
        // Estrela na testa.
        for (int i = 0; i < 4; i++) {
            float g = i * (float) Math.PI / 2, l = i % 2 == 0 ? 0.75F : 0.42F;
            a.tufo(cabeca, LUZ, v(0, 15.75F, 6.6F), v((i % 2 == 0 ? 0 : 1) * (i == 1 ? l : -l), 15.75F + (i == 0 ? l * 0.5F : i == 2 ? -l * 0.25F : 0), 6.6F + (i == 0 ? -l : i == 2 ? l : 0)), v(0, 0.05F, 0), 0.13F, 0.13F, 2, lisa(CLARO));
        }
        // Crina de lascas, das orelhas ao meio das costas.
        for (int i = 0; i < 15; i++) {
            float t = i / 14F, l = 2.6F - 1.5F * t;
            Vector3f b = t < 0.6F ? naPele(GOLA, FRENTE, 2, null, 0.75F, 0.95F - t * 1.5F) : v(0, 10.4F - (t - 0.6F) * 1.5F, 2.4F - (t - 0.6F) * 11);
            Osso o = t < 0.6F ? pescoco : corpo;
            for (int s = -1; s <= 1; s++) lasca(o, v(b.x + s * 0.4F, b.y - 0.2F * Math.abs(s), b.z), v(b.x + s * (0.9F + 0.3F * a.entreAcaso(0, 1)), b.y + l * (s == 0 ? 0.75F : 0.45F), b.z - l * (0.7F + 0.4F * a.entreAcaso(0, 1))), 0.36F);
        }
        for (int i = 0; i < 9; i++) {
            float x = (i % 3 - 1) * 0.6F, y = 10 - 0.75F * (i / 3);
            lasca(corpo, v(x, y, 4 - 0.25F * (i / 3)), v(x * 1.7F, y - 1.9F, 4.9F - 0.3F * (i / 3)), 0.34F);
        }
        pernas();
        for (int i = 0; i < 3; i++) {
            float x = (i - 1) * 0.55F;
            cauda[i] = corpo.filho(x, 8.7F, -5);
            a.tubo(cauda[i], METAL, 7, 6, new float[][]{{x, 8.7F, -4.7F, 0.4F, 0.4F}, {x * 1.3F, 8.9F, -6.4F, 0.62F, 0.62F}, {x * 1.6F, 9.2F, -8.4F, 0.42F, 0.42F}, {x * 1.8F, 9.6F, -10.4F, 0.02F, 0.02F}}, CIMA, 2, null, (u, v, p) -> misturar(GELO, v > 0.5F ? VERDE : VIOLETA, 0.5F));
            for (int k = 0; k < 5; k++) lasca(cauda[i], v(x * 1.3F, 8.9F, -5.8F - k * 0.55F), v(x * 1.3F + (float) Math.cos(k * 2.3F) * 0.9F, 8.9F + (float) Math.sin(k * 2.3F) * 0.9F, -7.9F - k * 0.6F), 0.24F);
        }
    }

    private void pernas() {
        for (int i = 0; i < 4; i++) {
            float s = i % 2 == 0 ? -1 : 1, z = i < 2 ? 2.9F : -3.6F;
            boolean tras = i >= 2;
            coxa[i] = corpo.filho(s * 1.2F, 8.4F, z);
            float jz = tras ? z - 0.9F : z + 0.2F;
            canela[i] = coxa[i].filho(s * 1.5F, 4.4F, jz);
            a.tubo(coxa[i], METAL, 7, 5, tras ? new float[][]{{s * 1.1F, 8.9F, z, 0.8F, 1.3F}, {s * 1.45F, 7, z + 0.5F, 0.72F, 1.1F}, {s * 1.5F, 5.6F, z + 0.2F, 0.5F, 0.62F}, {s * 1.5F, 4.3F, jz, 0.36F, 0.42F}}
                    : new float[][]{{s * 1.1F, 9, z, 0.7F, 1.05F}, {s * 1.4F, 7.2F, z - 0.1F, 0.6F, 0.8F}, {s * 1.5F, 4.3F, jz, 0.34F, 0.4F}}, FRENTE, 2, null, cristal());
            a.tubo(canela[i], METAL, 6, 6, new float[][]{{s * 1.5F, 4.6F, jz, 0.36F, 0.42F}, {s * 1.5F, 2.6F, jz + (tras ? 0.35F : 0), 0.28F, 0.32F}, {s * 1.5F, 0.9F, jz + (tras ? 0.6F : 0.1F), 0.3F, 0.36F}, {s * 1.5F, 0.35F, jz + (tras ? 1 : 0.5F), 0.46F, 0.34F}}, FRENTE, 2, null, cristal());
            for (int k = -1; k <= 1; k++) lasca(canela[i], v(s * 1.5F + k * 0.25F, 0.4F, jz + (tras ? 1.1F : 0.6F)), v(s * 1.5F + k * 0.42F, 0.05F, jz + (tras ? 2.1F : 1.6F)), 0.17F);
            lasca(canela[i], v(s * 1.6F, 3.9F, jz - 0.2F), v(s * 2, 5.4F, jz - 1.7F), 0.24F);
            veio(canela[i], 0.045F, new float[]{s * 1.72F, 4.4F, jz + 0.1F}, new float[]{s * 1.74F, 2.6F, jz + (tras ? 0.35F : 0)}, new float[]{s * 1.74F, 1, jz + (tras ? 0.6F : 0.1F)});
        }
    }

    /** @param sopro 0 a 1 enquanto junta o sopro; @param golpe 0 a 1 durante a patada */
    public void posar(float t, float passo, float anda, float voo, float golpe, float sopro, float olhaLado, float olhaAlto) {
        raiz.parado();
        float p = passo * 0.42F, respira = (float) Math.sin(t * 0.07F);
        corpo.y = 0.08F * respira + 0.3F * anda * Math.abs((float) Math.sin(p)) + 0.3F * voo;
        corpo.rx = -0.3F * voo + 0.03F * anda * (float) Math.sin(p * 2);
        pescoco.rx = 0.05F * respira + 0.12F * anda + 0.2F * voo - 0.35F * sopro;
        pescoco.ry = olhaLado * 0.5F;
        cabeca.ry = olhaLado * 0.5F;
        cabeca.rx = olhaAlto + 0.15F - 0.05F * anda + 0.45F * sopro;
        queixo.rx = 0.05F + 0.65F * sopro;
        for (int i = 0; i < 2; i++) orelha[i].rx = -0.1F * anda - 0.35F * voo - 0.3F * sopro + 0.05F * (float) Math.sin(t * 0.11F + i * 2);
        for (int i = 0; i < 4; i++) {
            // Trote: patas cruzadas juntas.
            double f = p + (i == 0 || i == 3 ? 0 : Math.PI);
            coxa[i].rx = -0.6F * anda * (float) Math.sin(f) + (i < 2 ? -0.9F : 0.95F) * voo;
            canela[i].rx = 0.75F * anda * (float) Math.max(0, Math.cos(f)) + (i < 2 ? 1.1F : 0.5F) * voo;
        }
        if (golpe > 0) {
            // Empina e bate com as duas patas da frente.
            float sobe = entre(0, 0.35F, golpe), desce = entre(0.38F, 0.55F, golpe), g = sobe - desce;
            corpo.rx -= 0.55F * g;
            corpo.y += 0.9F * g;
            for (int i = 0; i < 2; i++) {
                coxa[i].rx -= 1.3F * g;
                canela[i].rx += 1.2F * g;
                coxa[i + 2].rx += 0.5F * g;
            }
        }
        for (int i = 0; i < 3; i++) {
            cauda[i].ry = -(i - 1) * 0.42F + 0.14F * (float) Math.sin(t * 0.06F + i * 1.7F);
            cauda[i].rx = 0.5F + (i == 1 ? 0.22F : 0) + 0.1F * (float) Math.cos(t * 0.05F + i) - 0.25F * anda;
        }
    }
}
