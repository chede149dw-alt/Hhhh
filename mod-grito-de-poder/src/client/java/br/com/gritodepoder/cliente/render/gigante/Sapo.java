package br.com.gritodepoder.cliente.render.gigante;

import org.joml.Vector3f;

import static br.com.gritodepoder.cliente.render.gigante.Argila.*;
import static br.com.gritodepoder.cliente.render.gigante.Osso.*;

/** Mestre Sapo: 13 blocos de altura agachado, casaco azul com o selo nas costas, cachimbo, cicatriz no olho e a lâmina na cintura. */
public final class Sapo {
    private static final int COURO = 0xA8452C, ESCURO = 0x7A2E20, VIVO = 0xD8452E, BARRIGA = 0xDDBE92, CASACO = 0x274C94, BARRA = 0xE9E6DC, FAIXA = 0xEFE8D8;
    public final Osso raiz = new Osso(0, 0, 0), corpo, cabeca, papo, pestanaD, pestanaE, cachimbo, bainha, espada;
    public final Osso[] braco = new Osso[2], ante = new Osso[2], mao = new Osso[2], coxa = new Osso[2], canela = new Osso[2], pe = new Osso[2];
    private final Argila a = new Argila(11);

    private static int couro(Vector3f p) {
        float m = mancha(p, 0.55F, 1), f = mancha(p, 1.7F, 2);
        int c = misturar(COURO, ESCURO, entre(0.52F, 0.7F, m));
        return misturar(c, 0xC4603A, entre(0.6F, 0.8F, f) * 0.55F);
    }

    public Sapo() {
        corpo = raiz.filho(0, 4.2F, -2);
        tronco();
        cabeca = corpo.filho(0, 8.6F, 1.6F);
        papo = cabeca.filho(0, 8, 4.5F);
        pestanaD = cabeca.filho(-2.95F, 11.55F, 4.4F);
        pestanaE = cabeca.filho(2.95F, 11.55F, 4.4F);
        cachimbo = cabeca.filho(-2.4F, 8.9F, 8);
        cabeca();
        bainha = corpo.filho(5, 5.4F, -1);
        for (int i = 0; i < 2; i++) {
            float s = i == 0 ? -1 : 1;
            braco[i] = corpo.filho(s * 4.3F, 7.4F, 1.8F);
            ante[i] = braco[i].filho(s * 6.7F, 4.4F, 1.6F);
            mao[i] = ante[i].filho(s * 5.7F, 1.1F, 4.6F);
            coxa[i] = raiz.filho(s * 4, 3.6F, -3.4F);
            canela[i] = coxa[i].filho(s * 8, 5.2F, 0.6F);
            pe[i] = canela[i].filho(s * 7.2F, 0.9F, -3.4F);
            membros(i, s);
        }
        espada = mao[0].filho(-5.7F, 1.1F, 5.4F);
        armas();
    }

    private void tronco() {
        // Da traseira até a base da cabeça.
        float[][] k = {{0, 2.7F, -6.6F, 1.6F, 1.2F}, {0, 3.5F, -5.4F, 3.9F, 2.7F}, {0, 4.7F, -2.8F, 5.1F, 4.1F}, {0, 6.2F, -0.2F, 5, 4.4F}, {0, 7.7F, 1.8F, 4.4F, 3.8F}, {0, 8.8F, 3, 3.4F, 2.8F}};
        // u: 0 = esquerda, 0,25 = costas, 0,75 = barriga.
        a.tubo(corpo, PELE, 44, 30, k, CIMA, 2.15F, (u, v) -> 1 + 0.025F * (float) Math.sin(v * 40) * morro(u, 0.75F, 0.2F), (u, v, p) -> {
            float barriga = morro(u, 0.75F, 0.24F);
            int c = misturar(couro(p), BARRIGA, entre(0.15F, 0.5F, barriga));
            // Marca vermelha viva no peito.
            if (v > 0.72F && barriga > 0.35F) c = misturar(c, VIVO, 0.55F * morro(v, 0.86F, 0.14F));
            return c;
        });
        // Faixa branca na barriga.
        float[][] f = {{0, 4.3F, -3.4F, 5.15F, 4.05F}, {0, 5.1F, -2, 5.3F, 4.4F}, {0, 5.8F, -0.7F, 5.28F, 4.55F}};
        a.tubo(corpo, PANO, 44, 9, f, CIMA, 2.15F, (u, v) -> 1 + 0.012F * (float) Math.sin(v * 38), (u, v, p) -> morro(u, 0.75F, 0.32F) < 0.05F ? -1 : vezes(FAIXA, v * 9 % 1 < 0.2F ? 0.86F : 1));
        // Casaco: envolve as costas e fica aberto na frente, com a barra solta.
        Forma casaco = (u, v) -> {
            float ang = (float) Math.toRadians(232 - 284 * u), s = 1.03F - 0.9F * v;
            float[] c = chave(k, Math.max(s, 0.16F));
            float solto = 1.07F + 0.1F * v + 0.16F * entre(0.7F, 1, v) + 0.04F * (float) Math.sin(u * 34) * v;
            float x = (float) Math.cos(ang) * (c[3] + 0.18F) * solto, y = (float) Math.sin(ang) * (c[4] + 0.18F) * solto;
            float cai = 1.7F * v * v * (1 - 0.35F * morro(u, 0.5F, 0.35F));
            return v(x, c[1] + y * 0.86F - cai, c[2] - y * 0.5F - 1.4F * entre(0.75F, 1, v) * morro(u, 0.5F, 0.4F));
        };
        a.folha(corpo, PANO, 60, 34, casaco, 0.2F, (u, v, p) -> {
            boolean beira = u < 0.035F || u > 0.965F || v > 0.955F;
            if (beira) return BARRA;
            int c = vezes(CASACO, 1 + 0.14F * (float) Math.sin(u * 34 + 0.8F) * v);
            // Selo redondo nas costas com um traço de pincel no meio.
            float x = (0.5F - u) * 17, y = (0.47F - v) * 12, r = (float) Math.hypot(x, y);
            if (r > 2 && r < 2.45F) return BARRA;
            if (r < 1.75F && selo(x, y)) return BARRA;
            return c;
        }, (u, v, p) -> 0x182C58);
        // Gola grossa.
        a.folha(corpo, PANO, 40, 4, (u, v) -> {
            Vector3f p = casaco.em(0.03F + 0.94F * u, 0.015F + 0.05F * v);
            return p.add(0, 0.3F * (1 - Math.abs(v - 0.5F) * 2), 0.1F);
        }, 0.3F, lisa(BARRA), lisa(0xC9C5B8));
    }

    /** Letra pintada: um tracinho em cima, dois cruzados e pernas. */
    private static boolean selo(float x, float y) {
        float t = 0.2F;
        return Math.abs(y + 1.1F) < t && Math.abs(x) < 1.1F || Math.abs(y + 0.35F) < t && Math.abs(x) < 1.35F || Math.abs(x) < t && y < 1.3F && y > -1.4F
                || Math.abs(y - 0.4F) < t && Math.abs(x) < 0.85F || Math.abs(x - 0.8F) < t && y > 0.3F && y < 1.3F || Math.abs(x + 0.8F) < t && y > 0.3F && y < 1.3F;
    }

    private void cabeca() {
        // Crânio largo e achatado. v 0 = embaixo, 1 = em cima; u 0,25 = frente.
        final float boca = 0.47F;
        Relevo r = (u, v) -> {
            float frente = morro(u, 0.25F, 0.36F), sulco = morro(v, boca + 0.05F * (1 - frente), 0.022F) * entre(0, 0.25F, frente);
            float beico = morro(v, boca + 0.035F, 0.04F) + morro(v, boca - 0.04F, 0.045F);
            return 1 - 0.09F * sulco + 0.028F * beico * entre(0, 0.3F, frente) - 0.05F * morro(u, 0.25F, 0.05F) * morro(v, 0.66F, 0.1F);
        };
        a.bola(cabeca, PELE, 0, 9.35F, 3.7F, 5.5F, 2.75F, 4.9F, 72, 44, 2.25F, r, (u, v, p) -> {
            float frente = morro(u, 0.25F, 0.36F);
            float d = v - (boca + 0.05F * (1 - frente));
            if (Math.abs(d) < 0.014F && frente > 0.12F) return 0x2A0A0C;
            if (Math.abs(d) < 0.055F && frente > 0.1F) return misturar(VIVO, 0xA83020, Math.abs(d) * 14);
            if (d < 0) return misturar(BARRIGA, couro(p), entre(0.35F, 0, frente) * 0.8F + 0.15F * mancha(p, 1.4F, 5));
            int c = couro(p);
            // Pintura vermelha em volta dos olhos, descendo para a bochecha.
            float olho = Math.min(p.distance(-2.95F, 11.2F, 5.2F), p.distance(2.95F, 11.2F, 5.2F));
            c = misturar(c, VIVO, entre(2.7F, 1.7F, olho) * 0.9F);
            if (Math.abs(Math.abs(p.x) - 0.75F) < 0.24F && p.z > 7.2F && p.y > 10.2F && p.y < 10.7F) return 0x2A1010;
            return c;
        });
        // Papo que enche quando ele respira.
        a.bola(papo, PELE, 0, 7.6F, 4.2F, 3.7F, 1.7F, 3.4F, 36, 18, 2, null, (u, v, p) -> misturar(BARRIGA, 0xC9A273, mancha(p, 1.1F, 7) * 0.6F));
        for (int i = 0; i < 2; i++) olho(i == 0 ? -1 : 1, i == 0 ? pestanaD : pestanaE);
        // Verrugas no alto da cabeça e nas bochechas.
        for (int i = 0; i < 46; i++) {
            float g = a.entreAcaso(0, 6.28F), d = a.entreAcaso(0.25F, 0.97F), x = (float) Math.cos(g) * d, z = (float) Math.sin(g) * d;
            float y = (float) Math.sqrt(Math.max(0, 1 - d * d)), t = a.entreAcaso(0.14F, 0.36F);
            if (z > 0.75F && y < 0.45F) continue;
            a.bola(cabeca, PELE, x * 5.35F, 9.5F + y * 2.6F, 3.6F + z * 4.7F, t, t * 0.8F, t, 8, 5, 2, null, (u, v, p) -> misturar(0xC4603A, ESCURO, 1 - v));
        }
        // Cachimbo comprido, com metal nas pontas.
        float[][] c = {{-2.3F, 8.95F, 7.4F, 0.16F, 0.16F}, {-2.7F, 8.9F, 9.6F, 0.15F, 0.15F}, {-3.2F, 8.7F, 12.2F, 0.17F, 0.17F}, {-3.3F, 8.75F, 13, 0.24F, 0.24F}};
        a.tubo(cachimbo, PANO, 8, 24, c, CIMA, 2, null, (u, v, p) -> v < 0.16F || v > 0.8F ? 0xD9B154 : 0x4A2A1C);
        float[][] b = {{-3.3F, 8.6F, 13.1F, 0.26F, 0.26F}, {-3.3F, 9, 13.15F, 0.5F, 0.5F}, {-3.3F, 9.6F, 13.15F, 0.56F, 0.56F}, {-3.3F, 9.65F, 13.15F, 0.36F, 0.36F}};
        a.tubo(cachimbo, PANO, 12, 8, b, FRENTE, 2, null, (u, v, p) -> v > 0.9F ? 0xFF7A1E : 0xD9B154);
    }

    private void olho(int s, Osso pestana) {
        float x = s * 2.95F, y = 11.55F, z = 4.4F;
        // Calombo do olho.
        a.bola(cabeca, PELE, x, y - 0.35F, z - 0.35F, 1.75F, 1.65F, 1.75F, 28, 16, 2, null, (u, v, p) -> misturar(couro(p), VIVO, 0.55F * entre(0.2F, 0.6F, morro(u, 0.25F, 0.4F))));
        // Globo amarelo com a pupila deitada, olhando para a frente e um pouco para fora.
        Vector3f olha = v(s * 0.32F, 0.02F, 1).normalize(), lado = v(1, 0, -s * 0.32F).normalize();
        a.bola(cabeca, PELE, x, y, z, 1.62F, 1.5F, 1.62F, 44, 28, 2, null, (u, v, p) -> {
            Vector3f d = new Vector3f(p).sub(x, y, z).normalize();
            float f = d.dot(olha), px = d.dot(lado), py = d.y;
            if (f < 0.35F) return 0xE9D9A0;
            float pupila = (float) Math.hypot(px / 0.44F, py / 0.2F), iris = (float) Math.hypot(px, py);
            if (f > 0 && Math.hypot(px + 0.2F, py - 0.2F) < 0.09F) return 0xFFFFFF;
            if (pupila < 1) return 0x140C08;
            if (iris < 0.62F) return misturar(0xF2B31E, 0xB86A10, entre(0.36F, 0.62F, iris));
            return 0xF3E6B4;
        });
        // Pálpebra pesada, caída para o lado de dentro: cara de bravo.
        a.folha(pestana, PELE, 26, 10, (u, v) -> {
            float g = (float) Math.toRadians(180 - 180 * u), e = (float) Math.toRadians(89 - 67 * v - 17 * Math.cos(g) * s * v);
            float r = 1.7F;
            return v(x - (float) Math.cos(g) * (float) Math.cos(e) * r, y + (float) Math.sin(e) * r * 0.95F, z + (float) Math.sin(g) * (float) Math.cos(e) * r);
        }, 0.12F, (u, v, p) -> v > 0.9F ? ESCURO : misturar(couro(p), VIVO, 0.3F), lisa(ESCURO));
        if (s > 0) {
            // Cicatriz atravessando o olho esquerdo.
            float[][] c = {{x + 0.5F, 12.95F, 5.1F, 0.02F, 0.05F}, {x + 0.45F, 12.55F, 5.72F, 0.17F, 0.12F}, {x + 0.4F, 11.3F, 6.12F, 0.15F, 0.1F}, {x + 0.55F, 10.2F, 6.75F, 0.17F, 0.12F}, {x + 0.7F, 9.5F, 7.15F, 0.02F, 0.05F}};
            a.tubo(cabeca, PELE, 6, 18, c, FRENTE, 2, null, lisa(0xF0C0A4));
        }
    }

    private void membros(int i, float s) {
        // Braço, com a manga larga do casaco.
        float[][] b = {{s * 3.6F, 7.8F, 1.5F, 1.5F, 1.6F}, {s * 5.4F, 6.6F, 1.5F, 1.55F, 1.6F}, {s * 6.7F, 4.4F, 1.6F, 1.2F, 1.25F}};
        a.tubo(braco[i], PELE, 20, 12, b, FRENTE, 2, null, (u, v, p) -> couro(p));
        float[][] m = {{s * 3.2F, 8.1F, 1.3F, 1.7F, 1.8F}, {s * 5, 7.1F, 1.4F, 2, 2.1F}, {s * 6.5F, 5.2F, 1.5F, 2.1F, 2.2F}, {s * 7, 4.1F, 1.6F, 2.35F, 2.45F}};
        a.tubo(braco[i], PANO, 32, 18, m, FRENTE, 2, (u, v) -> 1 + 0.05F * v * (float) Math.sin(u * 44), (u, v, p) -> v > 0.985F ? 0x182C58 : v > 0.86F ? BARRA : vezes(CASACO, 1 + 0.12F * v * (float) Math.sin(u * 44 + 0.7F)));
        float[][] f = {{s * 6.7F, 4.7F, 1.5F, 1.2F, 1.2F}, {s * 6.6F, 3.2F, 2.7F, 1.3F, 1.25F}, {s * 5.9F, 1.7F, 4.2F, 0.95F, 0.85F}, {s * 5.7F, 1, 4.8F, 0.95F, 0.6F}};
        a.tubo(ante[i], PELE, 20, 16, f, FRENTE, 2, null, (u, v, p) -> couro(p));
        a.bola(mao[i], PELE, s * 5.65F, 0.72F, 5.3F, 1.35F, 0.68F, 1.35F, 20, 10, 2, null, (u, v, p) -> couro(p));
        for (int d = 0; d < 4; d++) dedo(mao[i], s * 5.65F, 0.6F, 5.3F, (d - 1.5F) * 0.52F + s * 0.12F, 2.5F + (d == 1 || d == 2 ? 0.45F : 0), 0.4F);
        membrana(mao[i], s * 5.65F, 5.3F, -0.78F + s * 0.12F, 0.78F + s * 0.12F, 1.9F);

        // Coxa dobrada, grossa, com o joelho na altura do peito.
        float[][] c = {{s * 3.2F, 3.5F, -4, 1.9F, 2.1F}, {s * 5.2F, 4.2F, -2.8F, 2.35F, 2.6F}, {s * 7.2F, 5, -0.8F, 1.9F, 2.1F}, {s * 8.1F, 5.3F, 0.7F, 1.15F, 1.25F}};
        a.tubo(coxa[i], PELE, 26, 20, c, CIMA, 2, null, (u, v, p) -> misturar(couro(p), BARRIGA, 0.7F * morro(u, 0.75F, 0.2F)));
        float[][] n = {{s * 8.1F, 5.3F, 0.7F, 1.2F, 1.2F}, {s * 8.2F, 3.8F, -0.8F, 1.45F, 1.35F}, {s * 7.7F, 2, -2.6F, 0.95F, 0.9F}, {s * 7.2F, 0.9F, -3.5F, 0.9F, 0.8F}};
        a.tubo(canela[i], PELE, 20, 16, n, FRENTE, 2, null, (u, v, p) -> couro(p));
        float[][] q = {{s * 7.1F, 0.85F, -4.2F, 0.75F, 0.6F}, {s * 7.5F, 0.85F, -2.4F, 1.1F, 0.72F}, {s * 8.1F, 0.6F, 0.2F, 1.5F, 0.55F}, {s * 8.3F, 0.45F, 1.2F, 1.4F, 0.4F}};
        a.tubo(pe[i], PELE, 18, 14, q, CIMA, 2, null, (u, v, p) -> couro(p));
        for (int d = 0; d < 4; d++) dedo(pe[i], s * 8.2F, 0.45F, 0.7F, (d - 1.5F) * 0.42F + s * 0.2F, 3.6F + (d == 1 || d == 2 ? 0.7F : 0), 0.42F);
        membrana(pe[i], s * 8.2F, 0.7F, -0.63F + s * 0.2F, 0.63F + s * 0.2F, 3.1F);
        // Verrugas.
        for (int w = 0; w < 9; w++) {
            float t = a.entreAcaso(0.15F, 0.32F), l = a.entreAcaso(0.15F, 0.85F), g = a.entreAcaso(0.3F, 2.6F);
            float[] z = chave(c, l);
            a.bola(coxa[i], PELE, z[0] + (float) Math.cos(g) * z[3] * 0.97F, z[1] + (float) Math.sin(g) * z[4] * 0.97F, z[2], t, t, t, 8, 5, 2, null, lisa(0xBC5838));
        }
    }

    private void dedo(Osso o, float x, float y, float z, float ang, float comp, float r) {
        float sx = (float) Math.sin(ang), cz = (float) Math.cos(ang);
        float[][] k = {{x + sx * 0.6F, y, z + cz * 0.6F, r * 1.05F, r}, {x + sx * comp * 0.55F, y + 0.18F, z + cz * comp * 0.55F, r * 0.8F, r * 0.85F}, {x + sx * comp, r * 0.8F, z + cz * comp, r * 0.85F, r * 0.7F}};
        a.tubo(o, PELE, 10, 9, k, CIMA, 2, null, (u, v, p) -> couro(p));
        a.bola(o, PELE, x + sx * (comp + 0.15F), r * 0.85F, z + cz * (comp + 0.15F), r * 1.5F, r * 0.95F, r * 1.5F, 12, 8, 2, null, (u, v, p) -> misturar(0xC4603A, BARRIGA, 0.35F));
    }

    private void membrana(Osso o, float x, float z, float de, float ate, float comp) {
        a.folha(o, PELE, 18, 5, (u, v) -> {
            float g = de + (ate - de) * (1 - u), onda = 1 - 0.28F * (float) Math.abs(Math.sin(u * 3 * Math.PI)), d = 0.6F + (comp * onda - 0.6F) * v;
            return v(x + (float) Math.sin(g) * d, 0.42F - 0.12F * v, z + (float) Math.cos(g) * d);
        }, 0.1F, lisa(0xB8553A), lisa(0x8A3A28));
    }

    private void armas() {
        // Bainha atravessada na cintura, do lado esquerdo.
        float[][] b = {{5.1F, 6.1F, 3.2F, 0.32F, 0.5F}, {5.7F, 5.2F, -1.5F, 0.34F, 0.52F}, {6, 4.7F, -6.5F, 0.3F, 0.46F}, {5.9F, 4.7F, -8.6F, 0.24F, 0.36F}};
        a.tubo(bainha, PANO, 12, 26, b, CIMA, 3, null, (u, v, p) -> v > 0.94F || Math.abs(v - 0.05F) < 0.03F ? 0xD9B154 : v * 9 % 1 < 0.12F ? 0x5C1A20 : 0x34151A);
        punho(bainha, 5.05F, 6.2F, 3.4F, 4.85F, 6.75F, 6.4F);
        // A lâmina na mão direita: só aparece na hora do corte.
        float[][] l = {{-5.7F, 1.4F, 6.2F, 0.13F, 0.62F}, {-5.7F, 1.6F, 11, 0.13F, 0.66F}, {-5.7F, 2.1F, 15.5F, 0.11F, 0.6F}, {-5.7F, 2.9F, 18.6F, 0.02F, 0.06F}};
        a.tubo(espada, PELE, 4, 26, l, CIMA, 1.3F, null, (u, v, p) -> u > 0.5F ? 0xF6FAFF : 0xAEBBCB);
        punho(espada, -5.7F, 1.4F, 6.2F, -5.7F, 1.1F, 3.2F);
    }

    private void punho(Osso o, float x, float y, float z, float x2, float y2, float z2) {
        float[][] k = {{x, y, z, 0.32F, 0.46F}, {x2, y2, z2, 0.32F, 0.46F}};
        a.tubo(o, PANO, 10, 12, k, CIMA, 3, null, (u, v, p) -> ((int) (v * 12) + (int) (u * 6)) % 2 == 0 ? 0xE8E2D0 : 0x2A2530);
        a.bola(o, PANO, x, y, z, 0.62F, 0.72F, 0.16F, 12, 8, 3, null, lisa(0xD9B154));
    }

    /**
     * @param passo  quanto já andou, para o balanço das patas
     * @param anda   0 parado, 1 andando
     * @param voo    0 no chão, 1 no meio do salto
     * @param golpe  0 a 1 durante o corte com a espada
     */
    public void posar(float t, float passo, float anda, float voo, float golpe, float olhaLado, float olhaAlto) {
        raiz.parado();
        float respira = (float) Math.sin(t * 0.07F), p = passo * 0.35F;
        corpo.y = 0.1F * respira + 0.5F * anda * Math.abs((float) Math.sin(p)) + 0.6F * voo;
        corpo.rx = 0.05F * anda * (float) Math.sin(p) - 0.3F * voo;
        papo.tam = 1 + 0.07F * (float) Math.max(0, Math.sin(t * 0.14F));
        cabeca.ry = olhaLado;
        cabeca.rx = olhaAlto + 0.2F * voo;
        // Pisca de vez em quando.
        float pisca = Math.max(0, 1 - Math.abs(t % 90 - 4) / 3);
        pestanaD.rx = pestanaE.rx = 1.1F * pisca;
        cachimbo.rx = 0.05F * (float) Math.sin(t * 0.09F);
        for (int i = 0; i < 2; i++) {
            float s = i == 0 ? -1 : 1, c = (float) Math.sin(p + (i == 0 ? 0 : Math.PI));
            braco[i].rx = -0.45F * c * anda - 1.5F * voo;
            ante[i].rx = -0.3F * Math.max(0, c) * anda;
            mao[i].rx = -(braco[i].rx + ante[i].rx) * 0.8F;
            coxa[i].rx = 0.25F * c * anda + 0.9F * voo;
            canela[i].rx = -0.2F * c * anda + 1.3F * voo;
            pe[i].rx = 0.9F * voo;
            coxa[i].rz = s * -0.12F * voo;
        }
        espada.visivel = golpe > 0;
        bainha.visivel = true;
        if (golpe > 0) {
            // Puxa a lâmina por cima do ombro e desce cortando na diagonal.
            float sobe = entre(0, 0.3F, golpe), desce = entre(0.3F, 0.55F, golpe), volta = entre(0.72F, 1, golpe), f = 1 - volta;
            braco[0].rx = f * (-2.5F * sobe + 1.9F * desce);
            braco[0].ry = f * (-0.5F * sobe + 1.3F * desce);
            ante[0].rx = f * (-0.9F * sobe + 0.8F * desce);
            mao[0].rx = f * (-0.6F * sobe + 0.9F * desce);
            corpo.ry = f * (-0.35F * sobe + 0.75F * desce);
            corpo.rx += f * (-0.25F * sobe + 0.4F * desce);
        }
    }
}
