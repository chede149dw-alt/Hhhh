package br.com.gritodepoder.cliente.render.gigante;

import org.joml.Vector3f;

import static br.com.gritodepoder.cliente.render.gigante.Argila.*;
import static br.com.gritodepoder.cliente.render.gigante.Osso.*;

/**
 * Raposa Boreal: corpo de gelo azul que acende por dentro, coberto por fileiras de lâminas de cristal como se fosse pelo.
 * Peito e rosto quase brancos, patas de noite, uma gema em cada ombro e na testa, e três caudas cheias de penas de cristal.
 */
public final class Boreal {
    private static final int NOITE = 0x17246E, AZUL = 0x3E92EC, GELO = 0xA4E4FF, NEVE = 0xF2FCFF, VERDE = 0x2CEBB2, VIOLETA = 0x8C5CFF;
    private static final int GOMOS = 5;
    private static final float GOMO = 2.3F;
    public final Osso raiz = new Osso(0, 0, 0), corpo, pescoco, cabeca, queixo;
    public final Osso[] coxa = new Osso[4], canela = new Osso[4], pata = new Osso[4], orelha = new Osso[2];
    public final Osso[][] cauda = new Osso[3][GOMOS];
    private final Argila a = new Argila(61);

    private static final float[][] TRONCO = {{0, 7.6F, -6, 0.8F, 0.9F}, {0, 7.8F, -5, 1.9F, 2}, {0, 7.9F, -2.8F, 2, 2.1F}, {0, 8, -0.4F, 1.9F, 2.15F}, {0, 8.2F, 2, 2.3F, 2.6F}, {0, 8.9F, 3.8F, 2, 2.4F}, {0, 9.8F, 4.9F, 1.4F, 1.7F}};
    private static final float[][] GOLA = {{0, 8.6F, 3.6F, 1.9F, 2}, {0, 10.2F, 4.9F, 1.6F, 1.75F}, {0, 11.8F, 5.8F, 1.35F, 1.45F}, {0, 13, 6.5F, 1.2F, 1.3F}};
    private static final float[][] CARA = {{0, 13.5F, 5, 0.9F, 0.9F}, {0, 13.9F, 5.9F, 1.95F, 1.65F}, {0, 13.8F, 7.2F, 2, 1.6F}, {0, 13.3F, 8.5F, 1.35F, 1.1F}, {0, 12.95F, 9.8F, 0.75F, 0.66F}, {0, 12.85F, 10.7F, 0.46F, 0.42F}, {0, 12.85F, 11, 0.2F, 0.2F}};
    private static final Relevo FEICAO = (u, v) -> {
        float lado = Math.min(Math.abs(u - 0.12F), Math.abs(u - 0.38F));
        return 1 + 0.07F * suave(1 - lado / 0.07F) * morro(v, 0.4F, 0.1F) - 0.09F * suave(1 - lado / 0.08F) * morro(v, 0.5F, 0.08F) - 0.05F * morro(u, 0.25F, 0.05F) * morro(v, 0.45F, 0.2F)
                + 0.08F * morro(v, 0.3F, 0.13F) * (morro(u, 0.03F, 0.12F) + morro(u, 0.47F, 0.12F));
    };

    /** Um degradê só no corpo inteiro: patas de noite, dorso azul, frente de neve; manchas largas de verde e violeta por dentro. */
    private static int gelo(Vector3f p) {
        float alto = entre(0.5F, 8.5F, p.y), frente = entre(1.5F, 6.5F, p.z + 0.35F * (p.y - 8)), m = mancha(p, 0.32F, 71), n = mancha(p, 0.4F, 72);
        int c = misturar(NOITE, AZUL, alto);
        c = misturar(c, VIOLETA, entre(0.55F, 0.8F, m) * 0.55F * alto);
        c = misturar(c, VERDE, entre(0.6F, 0.85F, n) * 0.5F * alto);
        c = misturar(c, GELO, entre(8.2F, 10.4F, p.y) * 0.45F);
        return misturar(c, NEVE, frente * entre(5, 9, p.y) * 0.8F);
    }

    private static Tinta pele() {
        return (u, v, p) -> gelo(p);
    }

    /** Lâmina de pelo de cristal: raiz funda e ponta que acende. */
    private void mecha(Osso o, Vector3f base, Vector3f ponta, Vector3f fora, float arco, float larg, int brilho) {
        int c = gelo(base);
        a.lamina(o, CRISTAL, base, ponta, fora, arco, larg, 4, (u, v, p) -> v < 0.75F ? misturar(vezes(c, 0.8F), misturar(c, GELO, 0.5F), v * 1.3F) : misturar(c, brilho, 0.85F));
    }

    private void gema(Osso o, Vector3f p, Vector3f fora, float r) {
        a.facetado = true;
        a.bola(o, CRISTAL, p.x, p.y, p.z, r * 1.25F, r * 1.25F, r * 1.25F, 7, 5, 2, null, lisa(NEVE));
        Vector3f q = new Vector3f(p).fma(r * 0.45F, fora);
        a.bola(o, LUZ, q.x, q.y, q.z, r, r, r, 6, 5, 2, null, (u, v, x) -> misturar(VERDE, 0xFFFFFF, v));
        a.facetado = false;
    }

    /** Fileiras desencontradas de lâminas, todas penteadas para trás, deixando a barriga à mostra. */
    private void pelagem(Osso o, float[][] k, Vector3f cima, Relevo r, float de, float ate, int fileiras, int porVolta, float comp, float larg, Vector3f pente, float barriga) {
        for (int l = 0; l < fileiras; l++) {
            float v = de + (ate - de) * l / Math.max(1, fileiras - 1);
            for (int i = 0; i < porVolta; i++) {
                float u = (i + (l % 2) * 0.5F) / porVolta;
                if (barriga > 0 && morro(u, 0.75F, barriga) > 0) continue;
                Vector3f b = naPele(k, cima, 2, r, u, v);
                float[] c = chave(k, v);
                Vector3f fora = new Vector3f(b).sub(c[0], c[1], c[2]).normalize();
                float t = comp * a.entreAcaso(0.8F, 1.2F);
                mecha(o, b.fma(-0.12F, fora), new Vector3f(b).fma(0.3F * t, fora).fma(t, pente), fora, 0.1F * t, larg * a.entreAcaso(0.85F, 1.15F), i % 3 == 0 ? VERDE : i % 3 == 1 ? NEVE : 0xC8B4FF);
            }
        }
    }

    public Boreal() {
        a.grao = 0.025F;
        corpo = raiz.filho(0, 7.9F, 0);
        a.tubo(corpo, CRISTAL, 26, 26, TRONCO, CIMA, 2, null, pele());
        pelagem(corpo, TRONCO, CIMA, null, 0.9F, 0.14F, 11, 15, 1.5F, 0.42F, v(0, 0.06F, -1).normalize(), 0.13F);
        pescoco = corpo.filho(0, 9, 3.8F);
        a.tubo(pescoco, CRISTAL, 22, 14, GOLA, FRENTE, 2, null, pele());
        // Gola farta, mais comprida no peito.
        for (int l = 0; l < 7; l++) {
            float v = 0.92F - 0.13F * l;
            for (int i = 0; i < 17; i++) {
                float u = (i + (l % 2) * 0.5F) / 17, peito = morro(u, 0.25F, 0.3F), t = a.entreAcaso(1.7F, 2.3F) * (1 + 0.35F * peito);
                Vector3f b = naPele(GOLA, FRENTE, 2, null, u, v);
                float[] c = chave(GOLA, v);
                Vector3f fora = new Vector3f(b).sub(c[0], c[1], c[2]).normalize();
                mecha(pescoco, b.fma(-0.15F, fora), new Vector3f(b).fma(0.42F * t, fora).add(0, -0.72F * t, -0.45F * t * (1 - 1.1F * peito)), fora, 0.16F * t, 0.44F, i % 2 == 0 ? NEVE : VERDE);
            }
        }
        cabeca = pescoco.filho(0, 13, 6.4F);
        queixo = cabeca.filho(0, 13.1F, 7.6F);
        rosto();
        for (int i = 0; i < 4; i++) perna(i);
        for (int i = 0; i < 3; i++) rabo(i);
        raiz.assar(2.4F, 1.5F);
    }

    private void rosto() {
        a.tubo(cabeca, CRISTAL, 40, 34, CARA, CIMA, 2.1F, FEICAO, (u, v, p) -> {
            // Máscara azul da testa ao focinho; bochechas e queixo de neve.
            float mascara = morro(u, 0.25F, 0.2F) * entre(0.95F, 0.6F, v);
            int c = misturar(NEVE, AZUL, mascara * 0.95F);
            if (v > 0.55F && u > 0.62F && u < 0.88F) return 0x2A3A86;
            return misturar(c, GELO, 0.25F + 0.2F * mancha(p, 1.2F, 4));
        });
        a.bola(cabeca, METAL, 0, 13.02F, 10.88F, 0.36F, 0.27F, 0.26F, 10, 7, 2.4F, null, lisa(0x101A4C));
        a.tubo(queixo, CRISTAL, 16, 10, new float[][]{{0, 12.65F, 7.4F, 1.1F, 0.45F}, {0, 12.45F, 8.8F, 0.8F, 0.34F}, {0, 12.4F, 9.9F, 0.42F, 0.24F}, {0, 12.45F, 10.4F, 0.12F, 0.12F}}, CIMA, 2, null, lisa(NEVE));
        for (int s = -1; s <= 1; s += 2) {
            Vector3f o = naPele(CARA, CIMA, 2.1F, FEICAO, s > 0 ? 0.115F : 0.385F, 0.51F), fora = v(s * 0.72F, 0.36F, 0.6F).normalize(), l = v(0.62F, 0.34F * s, -s * 0.72F);
            l.fma(-l.dot(fora), fora).normalize();
            Vector3f alto = fora.cross(l, new Vector3f()).normalize(), c = new Vector3f(o).fma(-0.1F, fora);
            // Contorno escuro, íris verde acesa e pupila em fenda.
            for (int k = 0; k < 2; k++) {
                int camada = k;
                float larg = k == 0 ? 0.74F : 0.56F, h = k == 0 ? 0.44F : 0.31F;
                a.folha(cabeca, k == 0 ? METAL : LUZ, 16, 10, (u, v) -> {
                    float x = 1 - 2 * u, y = 1 - 2 * v, q = (float) Math.sqrt(Math.max(0, 1 - x * x));
                    return new Vector3f(c).fma(x * larg, l).fma(y * q * h, alto).fma(0.13F + 0.05F * camada + 0.14F * (float) Math.sqrt(Math.max(0, 1 - x * x * 0.8F - y * y * 0.6F)), fora);
                }, 0.04F, (u, v, p) -> {
                    if (camada == 0) return 0x0E1748;
                    float x = (1 - 2 * u) * larg, y = (1 - 2 * v) * h;
                    if (Math.abs(x) < 0.055F) return 0x06122E;
                    if (Math.hypot(x + 0.16F, y - 0.12F) < 0.07F) return 0xFFFFFF;
                    return misturar(0xD8FFF0, VERDE, entre(0.05F, 0.5F, (float) Math.hypot(x, y * 1.5F)));
                }, lisa(0x0E1748));
            }
            // Bochecha em leque.
            for (int f = 0; f < 3; f++) for (int i = 0; i < 6; i++) {
                float u = (s > 0 ? 0.1F - i * 0.045F : 0.4F + i * 0.045F) + 1, t = a.entreAcaso(1.3F, 1.8F) * (1 - 0.06F * i);
                Vector3f b = naPele(CARA, CIMA, 2.1F, FEICAO, u % 1, 0.34F - 0.08F * f);
                mecha(cabeca, v(b.x - s * 0.15F, b.y, b.z), v(b.x + s * 0.62F * t, b.y - 0.34F * t + 0.06F * i, b.z - 0.72F * t), v(s, 0.1F, 0.3F).normalize(), 0.14F * t, 0.36F, i % 2 == 0 ? NEVE : VERDE);
            }
            int i = s < 0 ? 0 : 1;
            orelha[i] = cabeca.filho(s * 1.05F, 15.1F, 6.1F);
            Vector3f base = v(s * 1.15F, 14.9F, 6.2F), ponta = v(s * 2.15F, 18.6F, 5.1F), eixo = new Vector3f(ponta).sub(base), abre = v(1, 0.25F * -s, s * 0.45F).normalize(), fundo = eixo.cross(abre, new Vector3f()).normalize();
            if (fundo.z > 0) fundo.negate();
            Forma f = (u, v) -> {
                float x = 1 - 2 * u, q = 1.15F * (1 - (float) Math.pow(v, 1.5)) + 0.01F;
                return new Vector3f(base).fma(v, eixo).fma(x * q, abre).fma((1 - x * x) * q * 0.6F, fundo);
            };
            // Por dentro a luz atravessa: rosa-violeta perto da raiz, verde na ponta.
            a.folha(orelha[i], CRISTAL, 12, 16, f, 0.14F, (u, v, p) -> u < 0.14F || u > 0.86F ? NEVE : misturar(0xB47CFF, VERDE, v), (u, v, p) -> misturar(AZUL, v > 0.7F ? NOITE : GELO, 0.4F + 0.4F * v));
            for (int k = 0; k < 6; k++) {
                float x = k % 2 == 0 ? 0.45F : -0.45F, h = 0.04F + 0.07F * k;
                Vector3f b = f.em(0.5F - x * 0.6F, h);
                mecha(orelha[i], b, new Vector3f(b).fma(0.3F, eixo).fma(-0.4F, fundo).fma(-x * 0.5F, abre), new Vector3f(fundo).negate(), 0.1F, 0.22F, NEVE);
            }
        }
        for (int i = 0; i < 9; i++) {
            float x = (i - 4) * 0.24F;
            mecha(cabeca, v(x, 15.35F - 0.03F * (i - 4) * (i - 4), 6.4F), v(x * 1.9F, 16.1F, 5 - 0.5F * a.entreAcaso(0, 1)), v(0, 1, 0.3F).normalize(), 0.25F, 0.27F, i % 2 == 0 ? NEVE : VERDE);
        }
        // Nuca coberta, para quem vai montado.
        for (int l = 0; l < 4; l++) for (int i = 0; i < 12; i++) {
            float u = (i + (l % 2) * 0.5F) / 12, v = 0.3F - 0.075F * l, t = a.entreAcaso(1.2F, 1.6F);
            if (morro(u, 0.75F, 0.16F) > 0) continue;
            Vector3f b = naPele(CARA, CIMA, 2.1F, FEICAO, u, v);
            float[] c = chave(CARA, v);
            Vector3f fora = new Vector3f(b).sub(c[0], c[1], c[2]).normalize();
            mecha(cabeca, b.fma(-0.1F, fora), new Vector3f(b).fma(0.35F * t, fora).add(0, -0.25F * t, -0.85F * t), fora, 0.13F * t, 0.42F, i % 2 == 0 ? NEVE : VERDE);
        }
        gema(cabeca, v(0, 15.28F, 7.25F), v(0, 0.75F, 0.66F), 0.3F);
    }

    private void perna(int i) {
        float s = i % 2 == 0 ? -1 : 1;
        boolean tras = i >= 2;
        float z = tras ? -4.2F : 3;
        coxa[i] = corpo.filho(s * 1.5F, 7.8F, z);
        canela[i] = coxa[i].filho(s * 1.85F, tras ? 4.6F : 4.4F, tras ? z + 0.9F : z - 0.15F);
        pata[i] = canela[i].filho(s * 1.85F, tras ? 2.3F : 1.1F, tras ? z - 1 : z + 0.1F);
        Vector3f x = v(1, 0, 0);
        float[][] k = tras ? new float[][]{{s * 1.2F, 8.6F, z - 0.2F, 1.7F, 1.1F}, {s * 1.75F, 7, z + 0.3F, 1.75F, 1.15F}, {s * 1.9F, 5.6F, z + 0.9F, 1.15F, 0.9F}, {s * 1.85F, 4.5F, z + 0.6F, 0.82F, 0.72F}, {s * 1.85F, 3.2F, z - 0.6F, 0.55F, 0.52F}, {s * 1.85F, 2.2F, z - 0.95F, 0.48F, 0.48F}, {s * 1.85F, 1, z - 0.5F, 0.5F, 0.55F}, {s * 1.85F, 0.5F, z + 0.1F, 0.42F, 0.72F}}
                : new float[][]{{s * 1.3F, 8.9F, z, 1.5F, 1}, {s * 1.75F, 7.4F, z + 0.1F, 1.35F, 0.98F}, {s * 1.9F, 5.8F, z - 0.1F, 0.9F, 0.78F}, {s * 1.85F, 4.4F, z - 0.15F, 0.66F, 0.62F}, {s * 1.85F, 2.8F, z, 0.54F, 0.52F}, {s * 1.85F, 1.6F, z + 0.1F, 0.5F, 0.52F}, {s * 1.85F, 0.9F, z + 0.35F, 0.52F, 0.6F}, {s * 1.85F, 0.48F, z + 0.9F, 0.42F, 0.74F}};
        a.membro(new Osso[]{coxa[i], canela[i], pata[i]}, new float[]{3 / 7F, 5 / 7F}, 0.12F, CRISTAL, 18, 35, k, x, 2, null, pele());
        // Pelo na coxa e na parte de trás da perna.
        for (int l = 0; l < 4; l++) for (int j = 0; j < 5; j++) {
            Vector3f b = naPele(k, x, 2, null, s > 0 ? 0.1F + 0.075F * j + 0.03F * (l % 2) : 0.9F - 0.075F * j - 0.03F * (l % 2), 0.07F + 0.085F * l), fora = v(s, 0.05F, 0);
            float t = a.entreAcaso(1.1F, 1.5F);
            mecha(coxa[i], v(b.x - s * 0.1F, b.y, b.z), v(b.x + s * 0.22F * t, b.y - 0.85F * t, b.z - 0.6F * t), fora, 0.13F * t, 0.4F, j % 2 == 0 ? NEVE : VERDE);
        }
        for (int l = 0; l < 4; l++) {
            float y = (tras ? 4.4F : 4.8F) - 0.55F * l, zz = (tras ? z - 0.15F - 0.4F * l : z - 0.65F);
            mecha(canela[i], v(s * 1.85F, y, zz), v(s * (1.95F + 0.1F * (l % 2)), y - 0.5F, zz - 1.35F + 0.12F * l), v(s * 0.3F, 0.8F, -0.4F).normalize(), 0.1F, 0.3F, VERDE);
        }
        float pz = tras ? z + 0.35F : z + 1.05F;
        for (int d = -1; d <= 1; d++) {
            float dx = s * 1.85F + d * 0.42F;
            a.tubo(pata[i], CRISTAL, 9, 6, new float[][]{{dx, 0.52F, pz - 0.3F, 0.3F, 0.3F}, {dx + d * 0.08F, 0.5F, pz + 0.35F, 0.32F, 0.34F}, {dx + d * 0.1F, 0.26F, pz + 0.85F, 0.2F, 0.2F}}, CIMA, 2, null, lisa(NOITE));
            a.tufo(pata[i], LUZ, v(dx + d * 0.1F, 0.32F, pz + 0.75F), v(dx + d * 0.14F, 0.05F, pz + 1.35F), v(0, 0.12F, 0), 0.11F, 0.12F, 3, (u, v, p) -> misturar(VERDE, 0xFFFFFF, v));
        }
        if (!tras) gema(coxa[i], v(s * 2.5F, 8.1F, z + 0.1F), v(s, 0.1F, 0), 0.42F);
    }

    private void rabo(int n) {
        // Cheia como a de uma raposa: fina na raiz, gorda no meio, com três camadas de penas de cristal.
        float x = (n - 1) * 0.5F, y = 8.2F, z = -5.4F;
        float[] grossa = {0.55F, 0.95F, 1.25F, 1.2F, 0.8F, 0.05F}, juntas = new float[GOMOS - 1];
        float[][] k = new float[GOMOS + 1][];
        for (int g = 0; g <= GOMOS; g++) {
            if (g < GOMOS) cauda[n][g] = (g == 0 ? corpo : cauda[n][g - 1]).filho(x, y, z - g * GOMO);
            if (g > 0 && g < GOMOS) juntas[g - 1] = (float) g / GOMOS;
            k[g] = new float[]{x, y, z - g * GOMO, grossa[g], grossa[g]};
        }
        int fim = n == 1 ? VERDE : VIOLETA;
        a.membro(cauda[n], juntas, 0.5F / GOMOS, CRISTAL, 14, GOMOS * 5, k, CIMA, 2, null, (u, v, p) -> misturar(misturar(AZUL, GELO, v), fim, entre(0.45F, 1, v) * 0.8F));
        for (int g = 0; g < GOMOS; g++) for (int l = 0; l < 2; l++) {
            int volta = g < 1 ? 7 : 10;
            for (int i = 0; i < volta; i++) {
                float q = (i + (l + g) % 2 * 0.5F) * 6.283F / volta, c = (float) Math.cos(q), s = (float) Math.sin(q), v = (g + l * 0.5F) / GOMOS, w = chave(k, v)[3], t = a.entreAcaso(2, 2.7F) * (0.8F + 0.06F * g), onde = z - (g + l * 0.5F) * GOMO;
                int cor = misturar(misturar(AZUL, GELO, 0.3F + 0.5F * v), fim, entre(0.3F, 0.9F, v) * 0.75F), brilho = i % 2 == 0 ? NEVE : fim;
                a.lamina(cauda[n][g], CRISTAL, v(x + c * w * 0.9F, y + s * w * 0.9F, onde), v(x + c * (w + 0.26F * t), y + s * (w + 0.26F * t), onde - t), v(c, s, 0), 0.1F * t, 0.44F, 4, (u, e, p) -> e < 0.75F ? misturar(vezes(cor, 0.8F), cor, e) : misturar(cor, brilho, 0.8F));
            }
        }
    }

    /** @param sopro 0 a 1 enquanto junta o sopro; @param golpe 0 a 1 durante a patada */
    public void posar(float t, float passo, float anda, float voo, float golpe, float sopro, float olhaLado, float olhaAlto) {
        raiz.parado();
        float p = passo * 0.42F, respira = (float) Math.sin(t * 0.07F);
        corpo.y = 0.08F * respira + 0.25F * anda * (float) Math.sin(p * 2) + 0.3F * voo;
        corpo.rx = -0.26F * voo + 0.04F * anda * (float) Math.sin(p * 2 + 0.8F);
        corpo.rz = 0.025F * anda * (float) Math.sin(p);
        pescoco.rx = 0.03F * respira + 0.14F * anda + 0.2F * voo - 0.3F * sopro;
        pescoco.ry = olhaLado * 0.45F;
        cabeca.ry = olhaLado * 0.55F;
        cabeca.rx = olhaAlto + 0.06F - 0.08F * anda + 0.36F * sopro;
        cabeca.rz = 0.05F * (float) Math.sin(t * 0.023F) * (1 - anda);
        queixo.rx = 0.03F + 0.6F * sopro;
        for (int i = 0; i < 2; i++) {
            orelha[i].rx = -0.15F * anda - 0.45F * voo - 0.35F * sopro;
            orelha[i].rz = (i == 0 ? 1 : -1) * 0.3F * Math.max(0, 1 - Math.abs((t + i * 53) % 120 - 5) / 4);
        }
        for (int i = 0; i < 4; i++) {
            double f = p + (i == 0 || i == 3 ? 0 : Math.PI);
            boolean tras = i >= 2;
            coxa[i].rx = -0.62F * anda * (float) Math.sin(f) + (tras ? 0.85F : -0.95F) * voo;
            canela[i].rx = (tras ? 0.35F : 0.8F) * anda * (float) Math.max(0, Math.cos(f)) + (tras ? 0.35F : 0.9F) * voo;
            pata[i].rx = -0.45F * (coxa[i].rx + canela[i].rx);
        }
        if (golpe > 0) {
            // Empina e bate com as duas patas da frente.
            float g = entre(0, 0.35F, golpe) - entre(0.38F, 0.55F, golpe);
            corpo.rx -= 0.55F * g;
            corpo.y += 0.7F * g;
            for (int i = 0; i < 2; i++) {
                coxa[i].rx -= 1.2F * g;
                canela[i].rx += 1.1F * g;
                coxa[i + 2].rx += 0.5F * g;
            }
            queixo.rx = Math.max(queixo.rx, 0.4F * g);
        }
        for (int n = 0; n < 3; n++) for (int g = 0; g < GOMOS; g++) {
            float onda = (float) Math.sin(t * 0.055F + n * 1.9F - g * 0.7F), sobe = (float) Math.cos(t * 0.045F + n * 1.3F - g * 0.6F);
            Osso o = cauda[n][g];
            if (g == 0) {
                o.ry = -(n - 1) * 0.55F + 0.08F * onda;
                o.rx = 0.42F + (n == 1 ? 0.28F : 0) + 0.06F * sobe - 0.3F * anda - 0.2F * voo;
            } else {
                o.rx = (g < 3 ? 0.2F : -0.24F) + 0.07F * sobe;
                o.ry = 0.1F * onda;
            }
        }
    }
}
