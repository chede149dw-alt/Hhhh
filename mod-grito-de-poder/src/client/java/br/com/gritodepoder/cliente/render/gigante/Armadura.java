package br.com.gritodepoder.cliente.render.gigante;

import org.joml.Vector3f;

import static br.com.gritodepoder.cliente.render.gigante.Argila.*;
import static br.com.gritodepoder.cliente.render.gigante.Osso.*;

/**
 * Armadura das constelações: ouro com esmalte azul da noite, e as estrelas do signo acesas no peito.
 * Cada peça é solta, em pixels a partir da junta do boneco (cabeça, corpo, ombros, quadris), y para cima e a frente em +z.
 */
public final class Armadura {
    public static final int ELMO = 0, PEITO = 1, CINTO = 2, OMBRO_D = 3, OMBRO_E = 4, BRACO_D = 5, BRACO_E = 6, PERNA_D = 7, PERNA_E = 8, PECAS = 9;
    private static final int OURO = 0xF2B632, CLARO = 0xFFEBA0, FUNDO = 0xA8690F, NOITE = 0x24357E, NOITE2 = 0x101840;
    public final Osso[] peca = new Osso[PECAS];
    private final Argila a;
    private final int signo, cor;

    /** @param signo de 0 (Áries) a 11 (Peixes) */
    public Armadura(int signo, int cor, double[][] estrelas, int[][] linhas) {
        this.signo = signo;
        this.cor = cor;
        a = new Argila(40 + signo);
        a.grao = 0.035F;
        for (int i = 0; i < PECAS; i++) peca[i] = new Osso(0, 0, 0);
        elmo();
        crista();
        peito(estrelas, linhas);
        cinto();
        for (int i = 0; i < 2; i++) {
            float s = i == 0 ? -1 : 1;
            ombro(peca[OMBRO_D + i], s);
            braco(peca[BRACO_D + i], s);
            perna(peca[PERNA_D + i], s);
        }
        // Sombra nas frestas entre as placas.
        for (Osso o : peca) o.assar(2.6F, 1.1F);
    }

    /** Ouro polido: um degradê com um risco de brilho e a beirada clara. */
    private static int ouro(float brilho, boolean beira) {
        return beira ? CLARO : misturar(misturar(FUNDO, OURO, entre(0, 0.55F, brilho)), CLARO, entre(0.7F, 1, brilho));
    }

    private Tinta placa(float escuroEmbaixo) {
        return (u, v, p) -> ouro(0.5F + 0.45F * (float) Math.sin(u * 9 + v * 4) * (1 - escuroEmbaixo * v), v < 0.09F || v > 0.91F || u < 0.05F || u > 0.95F);
    }

    /** Chapa vista de fora com u da esquerda para a direita de quem veste. */
    private void chapa(Osso o, int nu, int nv, Forma f, float grosso, Tinta frente, Tinta tras) {
        a.folha(o, METAL, nu, nv, (u, v) -> f.em(1 - u, v), grosso, (u, v, p) -> frente.cor(1 - u, v, p), (u, v, p) -> tras.cor(1 - u, v, p));
    }

    private void joia(Osso o, float x, float y, float z, float r) {
        a.bola(o, METAL, x, y, z - r * 0.35F, r * 1.45F, r * 1.45F, r * 0.8F, 12, 8, 2, null, lisa(CLARO));
        a.bola(o, LUZ, x, y, z, r, r, r, 10, 8, 1.6F, null, (u, v, p) -> misturar(cor, 0xFFFFFF, entre(0.45F, 0.95F, v)));
    }

    private static Vector3f giro(float g, float r, float y, float achata) {
        return v((float) Math.sin(g) * r, y, (float) Math.cos(g) * r * achata);
    }

    // ---------------------------------------------------------------- cabeça

    private void elmo() {
        Osso o = peca[ELMO];
        // Casco aberto no rosto: sobe da nuca até a testa.
        chapa(o, 30, 16, (u, v) -> {
            float g = (float) Math.toRadians(128 - 256 * u) + (float) Math.PI, e = v * 1.56F;
            double sn = Math.sin(g), cs = Math.cos(g), quadra = 1 / Math.pow(Math.pow(Math.abs(sn), 4) + Math.pow(Math.abs(cs), 4), 0.25);
            float r = 4.95F * (float) (quadra * Math.pow(Math.max(0, Math.cos(e)), 0.42));
            return v((float) sn * r, 3.2F + 6.3F * (float) Math.pow(Math.sin(e), 0.75), (float) cs * r);
        }, 0.35F, (u, v, p) -> v > 0.12F && Math.abs(Math.abs(u - 0.5F) - 0.2F) < 0.06F ? (v > 0.9F ? OURO : NOITE) : ouro(0.35F + 0.6F * v + 0.2F * (float) Math.sin(u * 14), v < 0.08F || Math.abs(u - 0.5F) < 0.02F), lisa(FUNDO));
        // Topo fechado, com um friso no meio.
        a.bola(o, METAL, 0, 7.6F, 0, 5, 1.95F, 5, 28, 12, 4, null, (u, v, p) -> Math.abs(p.x) < 0.7F ? CLARO : Math.abs(p.x) < 2.4F ? ouro(0.7F, false) : NOITE);
        // Aba da nuca, em três lâminas.
        for (int k = 0; k < 3; k++) {
            float y = 3.6F - 1.25F * k, r = 5 + 0.38F * k;
            chapa(o, 18, 4, (u, v) -> giro((float) Math.PI + (float) Math.toRadians(88 - 176 * u), r + 0.35F * (1 - v), y - 1.5F * (1 - v), 1), 0.3F, (u, v, p) -> v < 0.3F ? CLARO : v > 0.75F ? NOITE : ouro(0.4F + 0.4F * v, false), lisa(FUNDO));
        }
        // Tiara que desce em bico na testa e protege as bochechas.
        chapa(o, 32, 6, (u, v) -> {
            float x = 1 - 2 * u, g = x * 1.62F, bico = 1.5F * (float) Math.exp(-x * x * 40), face = 3.1F * entre(0.72F, 0.95F, Math.abs(x));
            double sn = Math.sin(g), cs = Math.cos(g), r = 5.1 / Math.pow(Math.pow(Math.abs(sn), 5) + Math.pow(Math.abs(cs), 5), 0.2);
            return v((float) (sn * r), 7.6F + 0.7F * (1 - x * x) - (1 - v) * (1.7F + bico + face), (float) (cs * r) + 0.1F);
        }, 0.35F, (u, v, p) -> v < 0.2F || v > 0.84F ? CLARO : Math.abs(u - 0.5F) > 0.36F ? NOITE : ouro(0.6F, false), lisa(FUNDO));
        joia(o, 0, 7, 5.6F, 0.6F);
    }

    private void chifre(Osso o, float[][] k, float gomos) {
        a.tubo(o, METAL, 10, 30, k, Math.abs(k[1][1] - k[0][1]) > 2.5F ? FRENTE : CIMA, 2, (u, v) -> 1 + 0.09F * (float) Math.sin(v * gomos), (u, v, p) -> misturar(ouro(0.45F + 0.4F * (float) Math.sin(v * gomos), false), CLARO, entre(0.7F, 1, v)));
    }

    /** O que faz cada signo ser reconhecido de longe. */
    private void crista() {
        Osso o = peca[ELMO];
        for (int s = -1; s <= 1; s += 2) {
            switch (signo) {
                case 0 -> {
                    // Chifre de carneiro, dando a volta na orelha.
                    float[][] k = new float[9][];
                    for (int i = 0; i < 9; i++) {
                        float g = -0.7F + i * 0.72F, r = 3.4F - 0.3F * i;
                        k[i] = new float[]{s * (4.7F + 0.32F * i), 5.4F + (float) Math.cos(g) * r, -0.6F - (float) Math.sin(g) * r, 1.35F - 0.15F * i, 1.35F - 0.15F * i};
                    }
                    a.tubo(o, METAL, 10, 44, k, v(1, 0, 0), 2, (u, v) -> 1 + 0.1F * (float) Math.sin(v * 80), (u, v, p) -> misturar(ouro(0.45F + 0.4F * (float) Math.sin(v * 80), false), CLARO, v * 0.7F));
                }
                case 1 -> chifre(o, new float[][]{{s * 3.6F, 7, 0.5F, 1.3F, 1.3F}, {s * 7, 7.6F, 0.8F, 1.15F, 1.15F}, {s * 9.4F, 10.4F, 1.6F, 0.8F, 0.8F}, {s * 8.6F, 14, 2.4F, 0.05F, 0.05F}}, 46);
                case 2 -> {
                    // Duas metades espelhadas: um lado sol, o outro lua.
                    for (int i = 0; i < 5; i++) a.lamina(o, METAL, v(s * 1.4F, 8.6F - 0.5F * i, 1.5F - 1.7F * i), v(s * (2.6F + 0.4F * i), 14.4F - 1.3F * i, -0.5F - 2.3F * i), v(s, 0, 0), 0.3F, 1.1F, 6, (u, v, p) -> v > 0.75F ? 0xFFFFFF : p.x > 0 ? ouro(0.5F + 0.4F * v, false) : misturar(NOITE, 0x8FA8FF, v));
                }
                case 3 -> {
                    // Pinças curvas fechando por cima da testa.
                    chifre(o, new float[][]{{s * 4.6F, 6, 1, 1.2F, 0.9F}, {s * 6.6F, 9.4F, 1.6F, 1.35F, 0.9F}, {s * 4.4F, 12.8F, 2.2F, 0.9F, 0.7F}, {s * 1, 13.6F, 2.6F, 0.05F, 0.05F}}, 20);
                    a.tufo(o, METAL, v(s * 5.6F, 9.4F, 1.7F), v(s * 2.6F, 10.8F, 2.4F), v(0, 0.5F, 0), 0.55F, 0.5F, 5, lisa(CLARO));
                }
                case 4 -> {
                    // Juba de lâminas em volta do elmo inteiro.
                    for (int c = 0; c < 2; c++) for (int i = 0; i < 9; i++) {
                        float g = 0.12F + i * 0.24F + c * 0.12F, r = 4.6F, l = 4.6F - 0.12F * i - 0.8F * c;
                        Vector3f b = v(s * (float) Math.sin(g) * r, 4.6F + (float) Math.cos(g) * r, 1.4F - 2.6F * c), d = v(s * (float) Math.sin(g), (float) Math.cos(g), -0.55F).normalize();
                        a.lamina(o, METAL, b, new Vector3f(b).fma(l, d), v(0, 0, 1), 0.5F, 0.95F, 5, (u, v, p) -> misturar(ouro(0.35F + 0.5F * v, false), CLARO, v * v));
                    }
                }
                case 5 -> asa(o, s * 4.9F, 5.6F, -0.4F, s, 6, 5.4F);
                case 6 -> {
                    // Pratos da balança, um de cada lado.
                    a.tubo(o, METAL, 8, 10, new float[][]{{0, 10.2F, 0.6F, 0.5F, 0.5F}, {s * 3.6F, 10.8F, 0.6F, 0.42F, 0.42F}, {s * 6.6F, 9.8F, 0.6F, 0.36F, 0.36F}}, CIMA, 2, null, lisa(CLARO));
                    a.bola(o, METAL, s * 6.8F, 7.8F, 0.6F, 2, 0.75F, 2, 18, 10, 2, null, (u, v, p) -> v > 0.55F ? cor : ouro(0.6F, v > 0.45F));
                    for (int i = 0; i < 3; i++) a.tufo(o, METAL, v(s * 6.7F, 9.8F, 0.6F), v(s * 6.8F + 1.8F * (float) Math.cos(i * 2.1F), 8, 0.6F + 1.8F * (float) Math.sin(i * 2.1F)), v(0, 0, 0), 0.13F, 0.13F, 2, lisa(CLARO));
                }
                case 7 -> chifre(o, new float[][]{{s * 4.2F, 4.4F, 2.4F, 0.9F, 0.7F}, {s * 6.6F, 3.4F, 4.6F, 0.95F, 0.7F}, {s * 5.4F, 2.6F, 7.2F, 0.6F, 0.5F}, {s * 3, 3, 8.2F, 0.05F, 0.05F}}, 24);
                case 8 -> {
                    // Penas de flecha para trás e o arco sobre a testa.
                    for (int i = 0; i < 4; i++) a.lamina(o, METAL, v(s * 4.6F, 7 - 1.4F * i, -0.6F), v(s * (6.6F + 0.3F * i), 9.4F - 1.9F * i, -7.6F + 0.7F * i), v(s, 0.3F, 0).normalize(), 0.5F, 1, 6, (u, v, p) -> v > 0.7F ? cor : ouro(0.4F + 0.5F * v, false));
                    a.tubo(o, METAL, 8, 16, new float[][]{{0, 9, 5.4F, 0.6F, 0.6F}, {s * 3, 10.6F, 5, 0.6F, 0.6F}, {s * 6.2F, 10.2F, 3.2F, 0.45F, 0.45F}, {s * 8.4F, 12.6F, 1.6F, 0.04F, 0.04F}}, v(0, 0.3F, 1).normalize(), 2, null, lisa(CLARO));
                }
                case 9 -> chifre(o, new float[][]{{s * 2, 8, 2, 1.1F, 1.1F}, {s * 3, 12, -0.6F, 1, 1}, {s * 4.2F, 13.4F, -5, 0.75F, 0.75F}, {s * 5.2F, 11.6F, -9.4F, 0.05F, 0.05F}}, 60);
                case 10 -> {
                    // Ondas que se levantam e quebram para os lados.
                    for (int i = 0; i < 4; i++) {
                        float x = 0.7F + 1.35F * i, h = 5.4F - 0.9F * i;
                        a.tubo(o, METAL, 8, 16, new float[][]{{s * x, 7.6F - 0.35F * i, 2 - i, 0.85F, 0.55F}, {s * (x + 0.2F), 7.6F + h * 0.7F, 1.4F - i, 0.75F, 0.5F}, {s * (x + 1.4F), 7.4F + h, 1.8F - i, 0.5F, 0.4F}, {s * (x + 2.3F), 6.6F + h, 2.6F - i, 0.05F, 0.05F}}, FRENTE, 2, null, (u, v, p) -> misturar(ouro(0.5F, false), cor, entre(0.35F, 0.9F, v)));
                    }
                }
                default -> barbatana(o, s);
            }
        }
        if (signo == 7) {
            // Cauda do escorpião em gomos, arqueada por cima da cabeça.
            a.tubo(o, METAL, 10, 50, new float[][]{{0, 5, -4.6F, 1.5F, 1.3F}, {0, 9.4F, -6.6F, 1.35F, 1.2F}, {0, 13.4F, -4.6F, 1.15F, 1}, {0, 14.4F, -0.4F, 0.95F, 0.85F}, {0, 12.6F, 3, 0.85F, 0.8F}, {0, 10.2F, 4.6F, 0.04F, 0.04F}}, v(1, 0, 0), 2, (u, v) -> 0.82F + 0.2F * Math.abs((float) Math.sin(v * 22)), (u, v, p) -> v > 0.84F ? cor : ouro(0.3F + 0.6F * Math.abs((float) Math.sin(v * 22)), false));
        }
        if (signo == 11 || signo == 6) a.lamina(o, METAL, v(0, 8.8F, 3.4F), v(0, 13.6F, -1.6F), v(1, 0, 0), 0.01F, 1.2F, 6, lisa(cor));
    }

    private void asa(Osso o, float x, float y, float z, int s, int penas, float longe) {
        for (int i = 0; i < penas; i++) {
            float g = 0.25F + i * 0.3F, l = longe * (1 - 0.1F * i);
            a.lamina(o, METAL, v(x, y - 0.35F * i, z), v(x + s * l * 0.55F * (float) Math.sin(g), y + l * (float) Math.cos(g), z - l * 0.75F * (float) Math.sin(g + 0.3F)), v(s, 0, 0.2F).normalize(), 0.45F, 0.95F, 6, (u, v, p) -> v > 0.72F ? misturar(cor, 0xFFFFFF, 0.4F) : ouro(0.4F + 0.5F * v, false));
        }
        a.bola(o, METAL, x, y - 0.6F, z, 0.7F, 1.4F, 1.4F, 12, 8, 2, null, lisa(CLARO));
    }

    private void barbatana(Osso o, float s) {
        Vector3f base = v(s * 4.9F, 5, -0.4F);
        chapa(o, 16, 8, (u, v) -> {
            float g = -0.35F + 2 * (s > 0 ? 1 - u : u), l = v * (5.2F - 1.1F * Math.abs((float) Math.sin(u * 4 * Math.PI)));
            return new Vector3f(base).add(s * l * 0.45F, (float) Math.cos(g) * l, -(float) Math.sin(g) * l);
        }, 0.2F, (u, v, p) -> Math.abs((float) Math.sin(u * 4 * Math.PI)) < 0.25F ? CLARO : misturar(NOITE, cor, v), (u, v, p) -> Math.abs((float) Math.sin(u * 4 * Math.PI)) < 0.25F ? CLARO : misturar(NOITE, cor, v));
        a.bola(o, METAL, base.x, base.y, base.z, 0.6F, 1.2F, 1.2F, 12, 8, 2, null, lisa(CLARO));
    }

    // ---------------------------------------------------------------- tronco

    private void peito(double[][] estrelas, int[][] linhas) {
        Osso o = peca[PEITO];
        float[][] k = {{0, -8.6F, 0, 4.25F, 2.5F}, {0, -7, 0, 4.4F, 2.65F}, {0, -4, 0.1F, 4.75F, 3.05F}, {0, -1.6F, 0.1F, 4.8F, 3}, {0, 0.25F, 0, 4.3F, 2.6F}};
        Relevo r = (u, v) -> 1 + 0.09F * morro(v, 0.68F, 0.26F) * (morro(u, 0.17F, 0.09F) + morro(u, 0.33F, 0.09F)) - 0.05F * morro(u, 0.25F, 0.025F) * entre(0.3F, 0.5F, v) + 0.03F * (float) Math.sin(v * 44) * entre(0.42F, 0.3F, v);
        a.tubo(o, METAL, 48, 26, k, FRENTE, 4.4F, r, (u, v, p) -> {
            float x = Math.abs(p.x);
            // Placa azul em gota no centro do peito, com friso de ouro claro; costas com espinha dourada.
            float gota = p.z > 0 ? x / 3.2F + Math.abs(p.y + 3.4F) / 4.4F : x / 2.6F + Math.abs(p.y + 3.4F) / 4.6F;
            if (gota < 0.82F) return misturar(NOITE2, NOITE, mancha(p, 1.6F, 3));
            if (gota < 0.98F) return CLARO;
            if (v > 0.94F || v < 0.05F) return CLARO;
            return ouro(0.35F + 0.35F * v + 0.25F * (float) Math.sin(u * 25), v < 0.36F && v * 26 % 4 < 1);
        });
        // A constelação do signo, acesa em relevo sobre a placa.
        for (int[] l : linhas) {
            Vector3f p = estrela(estrelas[l[0]]), q = estrela(estrelas[l[1]]);
            a.tubo(o, LUZ, 4, 2, new float[][]{{p.x, p.y, p.z, 0.07F, 0.07F}, {q.x, q.y, q.z, 0.07F, 0.07F}}, FRENTE, 2, null, lisa(misturar(cor, 0xFFFFFF, 0.35F)));
        }
        for (double[] e : estrelas) {
            Vector3f p = estrela(e);
            a.bola(o, LUZ, p.x, p.y, p.z, 0.24F, 0.24F, 0.2F, 6, 5, 1.2F, null, lisa(0xFFFFFF));
        }
        // Gola alta em duas lâminas.
        for (int c = 0; c < 2; c++) {
            float r0 = 3.3F + 0.7F * c, alto = 1.7F - 0.5F * c;
            chapa(o, 24, 4, (u, v) -> giro((float) Math.toRadians(150 - 300 * u) + (float) Math.PI, r0 + 0.5F * v, -0.1F + alto * v, 0.85F), 0.3F, (u, v, p) -> v > 0.7F ? CLARO : ouro(0.5F, false), lisa(NOITE));
        }
    }

    private static Vector3f estrela(double[] e) {
        return v((float) -e[0] * 1.75F, -3.4F + (float) e[1] * 2.2F, 3.62F);
    }

    private void cinto() {
        Osso o = peca[CINTO];
        a.tubo(o, METAL, 32, 6, new float[][]{{0, -12, 0, 4.4F, 2.55F}, {0, -10.8F, 0, 4.65F, 2.85F}, {0, -9.4F, 0, 4.4F, 2.6F}}, FRENTE, 5, null, (u, v, p) -> v > 0.8F || v < 0.2F ? CLARO : (int) (u * 32) % 4 == 0 ? OURO : NOITE);
        joia(o, 0, -10.7F, 3.05F, 0.75F);
        // Saiote: placas sobrepostas, a da frente em ponta.
        for (int i = 0; i < 6; i++) {
            float meio = i * (float) Math.PI / 3, larg = i == 0 || i == 3 ? 0.42F : 0.5F, comp = i == 0 ? 4.8F : i == 3 ? 4.4F : 3.7F;
            chapa(o, 8, 8, (u, v) -> {
                float x = 1 - 2 * u, y = 1 - v, g = meio + x * larg * (1 - 0.35F * y), r = 1.06F + 0.2F * y;
                return v((float) Math.sin(g) * 4.75F * r, -11.2F - comp * y * (1 - 0.32F * x * x), (float) Math.cos(g) * 3.1F * r);
            }, 0.3F, (u, v, p) -> u < 0.14F || u > 0.86F || v < 0.14F ? CLARO : v > 0.3F && v < 0.5F ? NOITE : ouro(0.35F + 0.5F * v, false), lisa(FUNDO));
        }
    }

    // ---------------------------------------------------------------- braços e pernas

    /** Três conchas sobrepostas; a de cima muda com o elemento do signo: fogo, terra, ar ou água. */
    private void ombro(Osso o, float s) {
        for (int c = 0; c < 3; c++) {
            float r = 3.55F - 0.28F * c, y = 1.1F - 1.5F * c, sai = 0.25F * c;
            chapa(o, 22, 9, (u, v) -> {
                float g = s * (float) Math.toRadians(-20 + 220 * (s > 0 ? 1 - u : u)), e = v * 1.4F;
                float q = r * (float) Math.cos(e);
                return v(s * (1 + sai) + (float) Math.sin(g) * q * 1.02F, y + 2.5F * (float) Math.sin(e), (float) Math.cos(g) * q * 0.98F);
            }, 0.32F, (u, v, p) -> v < 0.16F ? CLARO : v < 0.4F ? NOITE : ouro(0.35F + 0.6F * v, false), lisa(FUNDO));
        }
        switch (signo % 4) {
            case 0 -> {
                for (int i = 0; i < 3; i++) a.lamina(o, METAL, v(s * (2.4F + 0.5F * i), 3.2F - 1.1F * i, 0), v(s * (6.4F + 0.9F * i), 7 - 2.6F * i, -0.8F), v(0, 0, 1), 0.3F, 1.15F, 6, (u, v, p) -> misturar(ouro(0.6F, false), cor, entre(0.5F, 1, v)));
            }
            case 1 -> a.tubo(o, METAL, 8, 10, new float[][]{{s * 2.4F, 2.8F, 0, 1.4F, 1.4F}, {s * 4, 4.4F, 0, 1, 1}, {s * 5.4F, 6.6F, 0, 0.05F, 0.05F}}, FRENTE, 3, null, (u, v, p) -> misturar(OURO, CLARO, v));
            case 2 -> {
                for (int i = 0; i < 4; i++) a.lamina(o, METAL, v(s * 2.6F, 3 - 0.4F * i, -0.6F), v(s * (5.6F + 0.7F * i), 6.2F - 1.6F * i, -4.4F + 0.5F * i), v(s * 0.5F, 0.6F, 0.5F).normalize(), 0.5F, 0.95F, 6, (u, v, p) -> v > 0.7F ? misturar(cor, 0xFFFFFF, 0.3F) : ouro(0.4F + 0.5F * v, false));
            }
            default -> a.tubo(o, METAL, 10, 20, new float[][]{{s * 1.6F, 3.2F, 0, 1.2F, 0.9F}, {s * 4, 4.8F, 0, 1.1F, 0.8F}, {s * 6.2F, 3.8F, 0, 0.8F, 0.6F}, {s * 6, 1.8F, 0, 0.05F, 0.05F}}, FRENTE, 2, null, (u, v, p) -> misturar(OURO, cor, entre(0.3F, 0.9F, v)));
        }
        joia(o, s * 1.2F, 1.4F, 3.4F, 0.42F);
    }

    private void braco(Osso o, float s) {
        a.tubo(o, METAL, 24, 16, new float[][]{{s, -10.3F, 0, 2.35F, 2.35F}, {s, -9.2F, 0, 2.55F, 2.55F}, {s, -7, 0, 2.75F, 2.75F}, {s, -4.6F, 0, 3.05F, 3.05F}, {s, -4, 0, 2.7F, 2.7F}}, FRENTE, 4.5F, (u, v) -> 1 + 0.025F * (float) Math.sin(v * 38), (u, v, p) -> v > 0.88F || v < 0.08F ? CLARO : v > 0.3F && v < 0.66F && Math.abs(p.x - s) < 1.4F ? NOITE : ouro(0.3F + 0.5F * v + 0.2F * (float) Math.sin(u * 19), v * 16 % 5 < 1));
        // Aba do cotovelo.
        a.lamina(o, METAL, v(s * 2.8F, -5.2F, -0.6F), v(s * 5.2F, -1.6F, -2.6F), v(s, 0, 0), 0.2F, 1.2F, 6, (u, v, p) -> v > 0.75F ? cor : ouro(0.4F + 0.5F * v, false));
        joia(o, s, -7.4F, 2.95F, 0.4F);
    }

    private void perna(Osso o, float s) {
        a.tubo(o, METAL, 24, 18, new float[][]{{0, -11.9F, 0.5F, 2.4F, 3}, {0, -10.9F, 0.4F, 2.45F, 2.95F}, {0, -9.8F, 0.1F, 2.4F, 2.45F}, {0, -7.6F, 0, 2.62F, 2.65F}, {0, -5.6F, 0, 2.65F, 2.65F}, {0, -5, 0, 2.4F, 2.4F}}, FRENTE, 4.5F, null, (u, v, p) -> v > 0.9F || v < 0.06F ? CLARO : p.y > -9 && p.z > 1.5F && Math.abs(p.x) < 1.15F ? NOITE : ouro(0.3F + 0.45F * v + 0.2F * (float) Math.sin(u * 19), v * 18 % 6 < 1));
        // Joelheira em losango com ponta para cima.
        chapa(o, 10, 10, (u, v) -> {
            float x = 1 - 2 * u, l = 1.9F * (1 - Math.abs(2 * v - 0.8F) * 0.62F);
            return v(x * l, -6.9F + 4.6F * v, 3.2F - 0.9F * x * x * l * 0.6F - 0.3F * v);
        }, 0.35F, (u, v, p) -> Math.abs(u - 0.5F) > 0.36F || v < 0.12F || v > 0.88F ? CLARO : ouro(0.7F, false), lisa(FUNDO));
        joia(o, 0, -5, 3.25F, 0.4F);
        // Asinha no calcanhar.
        for (int i = 0; i < 2; i++) a.lamina(o, METAL, v(s * 2.3F, -9.6F + i, -1), v(s * 3.8F, -7.4F + 1.9F * i, -4), v(s, 0, 0), 0.2F, 0.75F, 5, (u, v, p) -> v > 0.7F ? cor : ouro(0.5F, false));
    }
}
