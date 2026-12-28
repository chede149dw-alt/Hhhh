package br.com.gritodepoder.cliente.render.gigante;

import org.joml.Vector3f;

import java.util.Random;

/** Ferramentas para esculpir: tubos ao longo de uma linha, bolas, folhas e tufos. Cada face tem uma cor só, como um pixel. */
public final class Argila {
    public interface Tinta {
        /** u dá a volta (0 a 1), v vai de uma ponta à outra; p é o meio da face. */
        int cor(float u, float v, Vector3f p);
    }

    public interface Relevo {
        /** Multiplica o raio naquele ponto. */
        float em(float u, float v);
    }

    public interface Forma {
        Vector3f em(float u, float v);
    }

    public static final Vector3f CIMA = new Vector3f(0, 1, 0), FRENTE = new Vector3f(0, 0, 1);
    private final Random acaso;
    /** Quanto cada face varia de tom. */
    public float grao = 0.05F;
    /** Pedra lapidada: cada face com a sua própria luz, sem arredondar. */
    public boolean facetado;

    public Argila(long semente) {
        acaso = new Random(semente);
    }

    public static Vector3f v(float x, float y, float z) {
        return new Vector3f(x, y, z);
    }

    public static Tinta lisa(int cor) {
        return (u, v, p) -> cor;
    }

    public static int rgb(int r, int g, int b) {
        return Math.clamp(r, 0, 255) << 16 | Math.clamp(g, 0, 255) << 8 | Math.clamp(b, 0, 255);
    }

    public static int misturar(int a, int b, float t) {
        t = Math.clamp(t, 0, 1);
        return rgb((int) ((a >> 16 & 255) * (1 - t) + (b >> 16 & 255) * t), (int) ((a >> 8 & 255) * (1 - t) + (b >> 8 & 255) * t), (int) ((a & 255) * (1 - t) + (b & 255) * t));
    }

    public static int vezes(int c, float f) {
        return rgb((int) ((c >> 16 & 255) * f), (int) ((c >> 8 & 255) * f), (int) ((c & 255) * f));
    }

    /** Ruído suave no espaço, de 0 a 1, para manchas. */
    public static float mancha(Vector3f p, float escala, int semente) {
        float x = p.x * escala, y = p.y * escala, z = p.z * escala;
        int i = (int) Math.floor(x), j = (int) Math.floor(y), k = (int) Math.floor(z);
        float a = suave(x - i), b = suave(y - j), c = suave(z - k), s = 0;
        for (int q = 0; q < 8; q++) {
            int di = q & 1, dj = q >> 1 & 1, dk = q >> 2;
            s += (di == 1 ? a : 1 - a) * (dj == 1 ? b : 1 - b) * (dk == 1 ? c : 1 - c) * sorte(i + di, j + dj, k + dk, semente);
        }
        return s;
    }

    private static float sorte(int i, int j, int k, int s) {
        int h = i * 374761393 + j * 668265263 + k * 1274126177 + s * 83492791;
        h = (h ^ h >>> 13) * 1274126177;
        return ((h ^ h >>> 16) & 0xFFFF) / 65535F;
    }

    public static float suave(float t) {
        t = Math.clamp(t, 0, 1);
        return t * t * (3 - 2 * t);
    }

    /** De 0 a 1 conforme x passa de a para b. */
    public static float entre(float a, float b, float x) {
        return suave((x - a) / (b - a));
    }

    /** Morro centrado em c: 1 no meio e 0 a partir da largura l. */
    public static float morro(float x, float c, float l) {
        return suave(1 - Math.abs(x - c) / l);
    }

    // ---------------------------------------------------------------- formas

    /** Grade de pontos em linhas (v) e colunas (u). Com {@code volta} a última coluna emenda na primeira. A face olha para du × dv. */
    private void grade(Osso o, byte mat, Vector3f[][] g, boolean volta, Tinta t) {
        grade(new Osso[]{o}, null, 0, mat, g, volta, t);
    }

    private void grade(Osso[] ossos, int[] cortes, float mole, byte mat, Vector3f[][] g, boolean volta, Tinta t) {
        int l = g.length, c = g[0].length, faces = volta ? c : c - 1;
        Vector3f[][] n = new Vector3f[l][c];
        for (Vector3f[] r : n) for (int j = 0; j < c; j++) r[j] = new Vector3f();
        Vector3f a = new Vector3f(), b = new Vector3f();
        for (int i = 0; i + 1 < l; i++)
            for (int j = 0; j < faces; j++) {
                int k = (j + 1) % c;
                // Pelas diagonais: funciona também onde a face vira triângulo.
                g[i + 1][k].sub(g[i][j], a);
                g[i + 1][j].sub(g[i][k], b);
                Vector3f x = a.cross(b, new Vector3f());
                n[i][j].add(x);
                n[i][k].add(x);
                n[i + 1][j].add(x);
                n[i + 1][k].add(x);
            }
        for (Vector3f[] r : n) for (Vector3f x : r) if (x.lengthSquared() > 1e-12F) x.normalize(); else x.set(0, 1, 0);
        float[] uv = new float[8];
        Vector3f p = new Vector3f();
        // A textura anda pelo tamanho de verdade: 64 pixels a cada 4 blocos.
        float[] larg = new float[c + 1];
        int meio = l / 2;
        for (int j = 0; j < faces; j++) larg[j + 1] = larg[j] + g[meio][j].distance(g[meio][(j + 1) % c]);
        float anda = 0;
        int qual = 0;
        for (int i = 0; i + 1 < l; i++) {
            while (cortes != null && qual < cortes.length && i >= cortes[qual]) qual++;
            Osso o = ossos[qual];
            float passo = g[i][0].distance(g[i + 1][0]);
            for (int j = 0; j < faces; j++) {
                int k = (j + 1) % c;
                g[i][j].add(g[i][k], p).add(g[i + 1][j]).add(g[i + 1][k]).mul(0.25F);
                int cor = t.cor((j + 0.5F) / faces, (i + 0.5F) / (l - 1), p);
                if (cor < 0) continue;
                cor = vezes(cor, 1 + (acaso.nextFloat() * 2 - 1) * grao);
                float u0 = larg[j] / 4, u1 = larg[j + 1] / 4, v0 = anda / 4, v1 = (anda + passo) / 4, fu = (float) Math.floor(u0), fv = (float) Math.floor(v0);
                uv[0] = uv[6] = u0 - fu;
                uv[2] = uv[4] = u1 - fu;
                uv[1] = uv[3] = v0 - fv;
                uv[5] = uv[7] = v1 - fv;
                Vector3f[] nn = {n[i][j], n[i][k], n[i + 1][k], n[i + 1][j]};
                if (facetado) {
                    Vector3f x = g[i + 1][k].sub(g[i][j], new Vector3f()).cross(g[i + 1][j].sub(g[i][k], new Vector3f()));
                    if (x.lengthSquared() > 1e-12F) x.normalize();
                    nn = new Vector3f[]{x, x, x, x};
                }
                o.face(new Vector3f[]{g[i][j], g[i][k], g[i + 1][k], g[i + 1][j]}, nn, uv, cor, mat);
                if (cortes != null) for (int q = 0; q < 4; q++) o.pesar(q, peso(cortes, qual, i + (q >> 1), mole));
            }
            anda += passo;
        }
    }

    /** Na linha do corte os dois ossos puxam igual (0,5); dali o peso vai sumindo. */
    private static float peso(int[] cortes, int qual, int linha, float mole) {
        float antes = qual == 0 ? 0 : 0.5F * suave(1 - (linha - cortes[qual - 1]) / mole), depois = qual == cortes.length ? 0 : 0.5F * suave(1 - (cortes[qual] - linha) / mole);
        return antes > depois ? -antes : depois;
    }

    private static float curva(float a, float b, float c, float d, float t) {
        return 0.5F * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t * t * t);
    }

    /** Valor da linha de chaves no ponto s (0 a 1), passando macio por todas elas. */
    public static float[] chave(float[][] k, float s) {
        float x = Math.clamp(s, 0, 1) * (k.length - 1);
        int i = Math.min((int) x, k.length - 2);
        float t = x - i;
        float[] a = k[Math.max(0, i - 1)], b = k[i], c = k[i + 1], d = k[Math.min(k.length - 1, i + 2)], r = new float[b.length];
        for (int q = 0; q < r.length; q++) r[q] = curva(a[q], b[q], c[q], d[q], t);
        for (int q = 3; q < r.length; q++) r[q] = Math.max(r[q], 0);
        return r;
    }

    /**
     * Tubo por uma linha de chaves {x, y, z, meia largura, meia altura}. {@code cima} diz para onde aponta a altura (u = 0,25).
     * De pé e com cima = FRENTE: u 0,25 é a frente e 0,75 as costas.
     *
     * @param quina 2 = redondo; mais que isso vai ficando quadrado; 1 = losango
     */
    public void tubo(Osso o, byte mat, int lados, int partes, float[][] k, Vector3f cima, float quina, Relevo r, Tinta t) {
        membro(new Osso[]{o}, null, 0, mat, lados, partes, k, cima, quina, r, t);
    }

    /**
     * Um tubo só atravessando vários ossos, com a pele dobrando macia nas juntas.
     *
     * @param juntas onde fica cada junta, de 0 a 1 ao longo do tubo
     * @param mole   até que distância da junta (de 0 a 1) a pele estica
     */
    public void membro(Osso[] ossos, float[] juntas, float mole, byte mat, int lados, int partes, float[][] k, Vector3f cima, float quina, Relevo r, Tinta t) {
        Vector3f[][] g = new Vector3f[partes + 3][];
        Vector3f dir = new Vector3f(), lado = new Vector3f(), alto = new Vector3f();
        for (int i = 0; i <= partes; i++) {
            float s = (float) i / partes;
            float[] c = chave(k, s), a = chave(k, s - 0.01F), b = chave(k, s + 0.01F);
            dir.set(b[0] - a[0], b[1] - a[1], b[2] - a[2]).normalize();
            cima.cross(dir, lado).normalize();
            dir.cross(lado, alto);
            Vector3f[] anel = new Vector3f[lados];
            for (int j = 0; j < lados; j++) {
                float u = (float) j / lados, f = r == null ? 1 : r.em(u, s);
                double q = u * Math.PI * 2, co = Math.cos(q), se = Math.sin(q);
                float x = (float) (Math.signum(co) * Math.pow(Math.abs(co), 2 / quina)) * c[3] * f, y = (float) (Math.signum(se) * Math.pow(Math.abs(se), 2 / quina)) * c[4] * f;
                anel[j] = new Vector3f(c[0], c[1], c[2]).fma(x, lado).fma(y, alto);
            }
            g[i + 1] = anel;
        }
        // Tampas.
        g[0] = tampa(k[0], lados);
        g[partes + 2] = tampa(k[k.length - 1], lados);
        int[] cortes = null;
        if (juntas != null) {
            cortes = new int[juntas.length];
            for (int i = 0; i < cortes.length; i++) {
                cortes[i] = 1 + Math.round(juntas[i] * partes);
                ossos[i].depois = ossos[i + 1];
                ossos[i + 1].antes = ossos[i];
            }
        }
        grade(ossos, cortes, mole * partes, mat, g, true, (u, v, p) -> t.cor(u, Math.clamp((v * (partes + 2) - 1) / partes, 0, 1), p));
    }

    /** Ponto na pele de um tubo, para prender pelo, olho e dente no lugar certo. */
    public static Vector3f naPele(float[][] k, Vector3f cima, float quina, Relevo r, float u, float s) {
        float[] c = chave(k, s), a = chave(k, s - 0.01F), b = chave(k, s + 0.01F);
        Vector3f dir = v(b[0] - a[0], b[1] - a[1], b[2] - a[2]).normalize(), lado = cima.cross(dir, new Vector3f()).normalize(), alto = dir.cross(lado, new Vector3f());
        float f = r == null ? 1 : r.em(u, s);
        double q = u * Math.PI * 2;
        return v(c[0], c[1], c[2]).fma(pot(Math.cos(q), quina) * c[3] * f, lado).fma(pot(Math.sin(q), quina) * c[4] * f, alto);
    }

    private static Vector3f[] tampa(float[] c, int lados) {
        Vector3f[] a = new Vector3f[lados];
        for (int j = 0; j < lados; j++) a[j] = new Vector3f(c[0], c[1], c[2]);
        return a;
    }

    public void bola(Osso o, byte mat, float x, float y, float z, float rx, float ry, float rz, int lados, int partes, float quina, Relevo r, Tinta t) {
        Vector3f[][] g = new Vector3f[partes + 1][lados];
        for (int i = 0; i <= partes; i++) {
            double w = Math.PI * i / partes, a = Math.sin(w), b = -Math.cos(w);
            for (int j = 0; j < lados; j++) {
                float u = (float) j / lados, f = r == null ? 1 : r.em(u, (float) i / partes);
                double q = u * Math.PI * 2;
                // Mesma volta do tubo de pé: u 0 = direita da criatura (-x), 0,25 = frente.
                g[i][j] = new Vector3f(x - pot(Math.cos(q), quina) * pot(a, quina) * rx * f, y + pot(b, quina) * ry * f, z + pot(Math.sin(q), quina) * pot(a, quina) * rz * f);
            }
        }
        grade(o, mat, g, true, t);
    }

    private static float pot(double c, float quina) {
        return (float) (Math.signum(c) * Math.pow(Math.abs(c), 2 / quina));
    }

    /** Superfície solta com grossura: roupa, orelha, placa de armadura. */
    public void folha(Osso o, byte mat, int nu, int nv, Forma f, float grosso, Tinta frente, Tinta tras) {
        Vector3f[][] a = new Vector3f[nv + 1][nu + 1], b = new Vector3f[nv + 1][nu + 1];
        Vector3f d1 = new Vector3f(), d2 = new Vector3f();
        for (int i = 0; i <= nv; i++) for (int j = 0; j <= nu; j++) a[i][j] = f.em((float) j / nu, (float) i / nv);
        for (int i = 0; i <= nv; i++)
            for (int j = 0; j <= nu; j++) {
                a[i][Math.min(nu, j + 1)].sub(a[i][Math.max(0, j - 1)], d1);
                a[Math.min(nv, i + 1)][j].sub(a[Math.max(0, i - 1)][j], d2);
                Vector3f n = d1.cross(d2, new Vector3f());
                if (n.lengthSquared() > 1e-12F) n.normalize();
                b[i][j] = new Vector3f(a[i][j]).fma(-grosso, n);
            }
        grade(o, mat, a, false, frente);
        Vector3f[][] inv = new Vector3f[nv + 1][nu + 1];
        for (int i = 0; i <= nv; i++) for (int j = 0; j <= nu; j++) inv[i][j] = b[i][nu - j];
        grade(o, mat, inv, false, (u, v, p) -> tras.cor(1 - u, v, p));
        // Bordas.
        borda(o, mat, linha(a, 0, true), linha(b, 0, true), frente, 0, true);
        borda(o, mat, linha(b, nv, true), linha(a, nv, true), frente, 1, true);
        borda(o, mat, linha(b, 0, false), linha(a, 0, false), frente, 0, false);
        borda(o, mat, linha(a, nu, false), linha(b, nu, false), frente, 1, false);
    }

    private static Vector3f[] linha(Vector3f[][] g, int i, boolean deitada) {
        if (deitada) return g[i];
        Vector3f[] r = new Vector3f[g.length];
        for (int k = 0; k < r.length; k++) r[k] = g[k][i];
        return r;
    }

    private void borda(Osso o, byte mat, Vector3f[] a, Vector3f[] b, Tinta t, float onde, boolean deitada) {
        // a embaixo e b em cima, vendo de fora.
        grade(o, mat, new Vector3f[][]{b, a}, false, (u, v, p) -> deitada ? t.cor(u, onde, p) : t.cor(onde, u, p));
    }

    /** Mecha de pelo, garra, dente, chifre: sai da base e afina até a ponta, com uma barriga para o lado de {@code curva}. */
    public void tufo(Osso o, byte mat, Vector3f base, Vector3f ponta, Vector3f curva, float larg, float alt, int partes, Tinta t) {
        Vector3f m = new Vector3f(base).lerp(ponta, 0.5F).add(curva);
        float[][] k = {{base.x, base.y, base.z, larg, alt}, {m.x, m.y, m.z, larg * 0.72F, alt * 0.72F}, {ponta.x, ponta.y, ponta.z, 0.01F, 0.01F}};
        Vector3f d = new Vector3f(ponta).sub(base).normalize();
        tubo(o, mat, 6, partes, k, Math.abs(d.y) > 0.8F ? FRENTE : CIMA, 2, null, t);
    }

    /** Lâmina de pelo ou pena: larga, fina, com uma quina no meio, deitada sobre a pele que olha para {@code fora}. */
    public void lamina(Osso o, byte mat, Vector3f base, Vector3f ponta, Vector3f fora, float arco, float larg, int partes, Tinta t) {
        Vector3f d = new Vector3f(ponta).sub(base), p1 = new Vector3f(base).fma(0.3F, d).fma(arco * 0.85F, fora), p2 = new Vector3f(base).fma(0.65F, d).fma(arco, fora);
        float alt = larg * 0.3F;
        float[][] k = {{base.x, base.y, base.z, larg * 0.7F, alt}, {p1.x, p1.y, p1.z, larg, alt}, {p2.x, p2.y, p2.z, larg * 0.62F, alt * 0.7F}, {ponta.x, ponta.y, ponta.z, 0.01F, 0.01F}};
        tubo(o, mat, 4, partes, k, fora, 2, null, t);
    }

    public float entreAcaso(float a, float b) {
        return a + (b - a) * acaso.nextFloat();
    }
}
