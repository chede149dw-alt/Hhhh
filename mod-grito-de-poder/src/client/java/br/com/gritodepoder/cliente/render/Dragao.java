package br.com.gritodepoder.cliente.render;

import br.com.gritodepoder.cliente.render.Brilho.Camada;
import net.minecraft.world.phys.Vec3;

/** Corpo e cabeça de dragão oriental, feitos de água ou de raio. */
final class Dragao {
    record Cores(int dorso, int barriga, int escuro, int claro, int olho) {
    }

    static final Cores AGUA = new Cores(0x0F6FD6, 0x8FE4FF, 0x0A3F9C, 0xE8FBFF, 0xFFE76A), RAIO = new Cores(0x8FCBFF, 0xFFFFFF, 0x4F8CFF, 0xFFFFFF, 0xFFFFFF);

    private Dragao() {
    }

    /** @param bruta espinha, da cabeça para a cauda */
    static void corpo(Brilho b, Vec3[] bruta, double r, Cores c, double alfa) {
        if (bruta.length < 3) return;
        Vec3[] p = alisar(bruta, r * 0.30);
        int n = p.length;
        if (n < 4) return;
        double[] raio = new double[n];
        for (int i = 0; i < n; i++) {
            double f = (double) i / (n - 1);
            raio[i] = r * (0.62 + 0.30 * Math.sin(Math.PI * Math.min(1, f * 2.2 + 0.12))) * Math.pow(1 - f, 0.55) + 0.02;
        }
        Vec3[] lados = new Vec3[n], altos = new Vec3[n], frentes = new Vec3[n];
        Vec3 cima = new Vec3(0, 1, 0), antes = null;
        for (int i = 0; i < n; i++) {
            Vec3 d = p[Math.max(0, i - 1)].subtract(p[Math.min(n - 1, i + 1)]).normalize(), l = d.cross(cima);
            // Onde o corpo fica em pé não existe "lado"; continua com o do anel anterior para não torcer.
            if (l.lengthSqr() < 0.04) l = antes == null ? b.direita : antes.subtract(d.scale(antes.dot(d)));
            else if (antes != null && l.dot(antes) < 0) l = l.scale(-1);
            antes = l.normalize();
            frentes[i] = d;
            lados[i] = antes;
            altos[i] = antes.cross(d);
            if (altos[i].y < 0) altos[i] = altos[i].scale(-1);
        }
        b.fita(Camada.LUZ, p, Brilho.vezes(raio, 2.4), c.dorso, cheio(n, 0.42 * alfa), 0);
        pele(b, p, raio, lados, altos, frentes, c);
        // Crista de barbatanas ao longo das costas.
        for (int i = 2; i < n - 5; i += 3) {
            Vec3 raiz = p[i].add(altos[i].scale(raio[i] * 0.85)), alto = altos[i], tras = frentes[i].scale(-1);
            double h = raio[i] * (i % 2 == 0 ? 1.15 : 0.85);
            b.ponta(Camada.SOLIDO, raiz, raiz.add(alto.scale(h * 0.8)), raiz.add(alto.scale(h)).add(tras.scale(h * 1.5)), raio[i] * 0.30, c.dorso, c.claro);
        }
        // Patas com garras, recolhidas no voo.
        for (int k = 1; k <= 2; k++) {
            int i = Math.min(n - 2, (int) (n * (k == 1 ? 0.24 : 0.58)));
            for (int l = -1; l <= 1; l += 2) {
                Vec3 lado = lados[i].scale(l), tras = frentes[i].scale(-1), baixo = altos[i].scale(-1);
                double q = raio[i];
                Vec3 ombro = p[i].add(lado.scale(q * 0.75)).add(baixo.scale(q * 0.35)), pe = ombro.add(lado.scale(q * 0.8)).add(baixo.scale(q * 1.0)).add(tras.scale(q * (0.5 + 0.25 * Math.sin(b.t * 6 + k + l))));
                b.tubo(Camada.SOLIDO, new Vec3[]{ombro, ombro.lerp(pe, 0.5).add(tras.scale(q * 0.45)), pe}, new double[]{q * 0.42, q * 0.30, q * 0.20}, new double[]{q * 0.42, q * 0.30, q * 0.20}, cima, c.dorso, c.barriga, 1);
                for (int g = -1; g <= 1; g++) {
                    Vec3 dedo = pe.add(frentes[i].scale(q * 0.35)).add(lados[i].scale(g * q * 0.32));
                    b.ponta(Camada.SOLIDO, pe, dedo, dedo.add(baixo.scale(q * 0.45)), q * 0.13, c.dorso, c.claro);
                }
            }
        }
        // Correntes de luz correndo pelo corpo.
        for (int s = 0; s < 3; s++) {
            Vec3[] q = new Vec3[n];
            double[] a = new double[n];
            for (int i = 0; i < n; i++) {
                double g = i * 0.26 - b.t * 9 + s * 2.094;
                q[i] = p[i].add(lados[i].scale(Math.cos(g) * raio[i] * 1.14)).add(altos[i].scale(Math.sin(g) * raio[i] * 1.14));
                a[i] = 0.6 * alfa * (1 - (double) i / n);
            }
            b.fita(Camada.LUZ, q, cheio(n, r * 0.08), c.claro, a, 0.3);
        }
    }

    /** Barriga em gomos e costas cobertas de escamas em fileiras desencontradas, cada uma apontando para a cauda. */
    private static void pele(Brilho b, Vec3[] p, double[] raio, Vec3[] lado, Vec3[] alto, Vec3[] frente, Cores c) {
        final int voltas = 16;
        int n = p.length;
        for (int i = 0; i + 1 < n; i++) for (int k = 0; k < voltas; k++) {
            double g1 = Math.PI * 2 * k / voltas, g2 = Math.PI * 2 * (k + 1) / voltas;
            // Cada gomo da barriga estufa: claro na beira de trás, fundo na dobra.
            int f1 = tom(c, lado[i], alto[i], g1, 0.9), f2 = tom(c, lado[i], alto[i], g2, 0.9), t1 = tom(c, lado[i + 1], alto[i + 1], g1, 0.62), t2 = tom(c, lado[i + 1], alto[i + 1], g2, 0.62);
            b.face(Camada.SOLIDO, volta(p, raio, lado, alto, i, g1, 1), f1, volta(p, raio, lado, alto, i, g2, 1), f2, volta(p, raio, lado, alto, i + 1, g2, 0.94), t2, volta(p, raio, lado, alto, i + 1, g1, 0.94), t1, 1);
        }
        final int fila = 9;
        for (int i = 0; i + 2 < n; i++) {
            double passo = Math.PI * 1.25 / fila;
            for (int k = 0; k < fila; k++) {
                double g = Math.PI / 2 + (k - (fila - 1) / 2.0 + (i % 2 == 0 ? 0.25 : -0.25)) * passo, m = passo * 0.62;
                Vec3 fora = lado[i].scale(Math.cos(g)).add(alto[i].scale(Math.sin(g)));
                double s = Brilho.sombra(fora);
                int raiz = Brilho.sombrear(c.escuro, s), meio = Brilho.sombrear(c.dorso, s), ponta = Brilho.sombrear(Brilho.misturar(c.dorso, c.claro, 0.75), Math.min(1, s + 0.1));
                Vec3 a = volta(p, raio, lado, alto, i, g, 1.01), e = volta(p, raio, lado, alto, i + 1, g - m, 1.03), d = volta(p, raio, lado, alto, i + 1, g + m, 1.03), z = volta(p, raio, lado, alto, i + 2, g, 1.12), quilha = volta(p, raio, lado, alto, i + 1, g, 1.13);
                b.face(Camada.SOLIDO, a, raiz, e, meio, z, ponta, quilha, meio, 1);
                b.face(Camada.SOLIDO, a, raiz, quilha, meio, z, ponta, d, raiz, 1);
            }
        }
    }

    private static Vec3 volta(Vec3[] p, double[] raio, Vec3[] lado, Vec3[] alto, int i, double g, double f) {
        return p[i].add(lado[i].scale(Math.cos(g) * raio[i] * f)).add(alto[i].scale(Math.sin(g) * raio[i] * f));
    }

    private static int tom(Cores c, Vec3 lado, Vec3 alto, double g, double luz) {
        Vec3 n = lado.scale(Math.cos(g)).add(alto.scale(Math.sin(g)));
        return Brilho.sombrear(Brilho.misturar(c.dorso, c.barriga, Math.clamp(0.4 - 1.3 * Math.sin(g), 0, 1)), Brilho.sombra(n) * luz + (1 - luz) * 0.25);
    }

    /** Passa uma curva macia pelos pontos e devolve pontos a distâncias iguais, para a escama não esticar. */
    private static Vec3[] alisar(Vec3[] p, double passo) {
        java.util.ArrayList<Vec3> q = new java.util.ArrayList<>();
        q.add(p[0]);
        Vec3 ultimo = p[0];
        for (int i = 0; i + 1 < p.length; i++) {
            Vec3 a = p[Math.max(0, i - 1)], b = p[i], c = p[i + 1], d = p[Math.min(p.length - 1, i + 2)];
            int partes = Math.max(2, (int) Math.ceil(b.distanceTo(c) / (passo * 0.25)));
            for (int k = 1; k <= partes && q.size() < 160; k++) {
                double t = (double) k / partes, t2 = t * t, t3 = t2 * t;
                Vec3 x = a.scale(-0.5 * t3 + t2 - 0.5 * t).add(b.scale(1.5 * t3 - 2.5 * t2 + 1)).add(c.scale(-1.5 * t3 + 2 * t2 + 0.5 * t)).add(d.scale(0.5 * t3 - 0.5 * t2));
                if (x.distanceTo(ultimo) < passo) continue;
                q.add(x);
                ultimo = x;
            }
        }
        return q.toArray(Vec3[]::new);
    }

    /** @param boca abertura da boca, de 0 a 1 */
    static void cabeca(Brilho b, Vec3 c, Vec3 dir, double r, Cores k, double boca) {
        Vec3 ref = Math.abs(dir.y) > 0.97 ? b.cima : new Vec3(0, 1, 0);
        Vec3 s = dir.cross(ref).normalize(), u = s.cross(dir);
        // crânio e focinho
        double[][] cranio = {{-0.55, 0.0, 0.66, 0.66}, {0.0, 0.10, 0.92, 0.86}, {0.55, 0.16, 0.90, 0.78}, {0.95, 0.12, 0.62, 0.52}, {1.45, 0.06, 0.46, 0.34},
                {1.95, 0.06, 0.48, 0.34}, {2.25, 0.02, 0.34, 0.22}, {2.36, 0.0, 0.02, 0.02}};
        loft(b, c, dir, u, s, r, cranio, k.dorso, k.barriga);
        // queixo, que abre girando para baixo
        double q = 0.25 + 0.65 * boca;
        double[][] queixo = {{0.15, -0.42, 0.60, 0.30}, {0.75, -0.52 - 0.35 * q, 0.48, 0.20}, {1.35, -0.55 - 0.75 * q, 0.36, 0.15}, {1.85, -0.50 - 1.02 * q, 0.24, 0.12}, {2.0, -0.48 - 1.05 * q, 0.02, 0.02}};
        loft(b, c, dir, u, s, r, queixo, k.escuro, k.barriga);
        b.orbe(Camada.LUZ, em(c, dir, u, s, r, 1.1, -0.45, 0), r * 1.3, k.claro, 0.5, 0);
        for (int l = -1; l <= 1; l += 2) {
            // sobrancelha, olho aceso, chifre galhado, orelha
            b.ponta(Camada.SOLIDO, em(c, dir, u, s, r, 1.05, 0.52, 0.42 * l), em(c, dir, u, s, r, 0.5, 1.0, 0.75 * l), em(c, dir, u, s, r, -0.2, 1.05, 1.05 * l), 0.17 * r, k.escuro, k.claro);
            Vec3 olho = em(c, dir, u, s, r, 0.86, 0.40, 0.66 * l);
            b.orbe(Camada.COR, olho, 0.17 * r, k.olho, 1, 0.6);
            b.orbe(Camada.LUZ, olho, 0.6 * r, k.olho, 0.8, 0);
            b.ponta(Camada.SOLIDO, em(c, dir, u, s, r, 0.1, 0.72, 0.42 * l), em(c, dir, u, s, r, -0.7, 1.9, 0.62 * l), em(c, dir, u, s, r, -2.1, 2.1, 1.0 * l), 0.19 * r, k.claro, k.claro);
            b.ponta(Camada.SOLIDO, em(c, dir, u, s, r, -0.62, 1.42, 0.62 * l), em(c, dir, u, s, r, -0.5, 2.1, 0.9 * l), em(c, dir, u, s, r, -0.9, 2.6, 1.1 * l), 0.12 * r, k.claro, k.claro);
            b.ponta(Camada.SOLIDO, em(c, dir, u, s, r, -0.2, 0.35, 0.8 * l), em(c, dir, u, s, r, -0.7, 0.6, 1.5 * l), em(c, dir, u, s, r, -1.5, 0.7, 1.7 * l), 0.26 * r, k.dorso, k.claro);
            // juba
            for (int i = 0; i < 6; i++) {
                double g = -0.9 + i * 0.42;
                Vec3 raiz = em(c, dir, u, s, r, -0.35, Math.sin(g) * 0.6, Math.cos(g) * 0.66 * l);
                double onda = 0.12 * Math.sin(b.t * 9 + i);
                b.ponta(Camada.SOLIDO, raiz, em(c, dir, u, s, r, -1.0, Math.sin(g) * 1.3 + onda, Math.cos(g) * 1.35 * l), em(c, dir, u, s, r, -2.2, Math.sin(g) * 1.25 + onda * 2, Math.cos(g) * 1.3 * l), 0.22 * r, k.escuro, k.barriga);
            }
            // dentes de cima e de baixo
            for (int i = 0; i < 4; i++) {
                double f = 1.05 + i * 0.32, larg = 0.40 - 0.03 * i;
                Vec3 raiz = em(c, dir, u, s, r, f, -0.16, larg * l);
                b.ponta(Camada.SOLIDO, raiz, raiz.subtract(u.scale(0.12 * r)), raiz.subtract(u.scale((i == 3 ? 0.42 : 0.26) * r)), 0.075 * r, 0xFFFFFF, 0xFFFFFF);
                double qy = -0.42 - (0.55 + 0.13 * i) * q;
                Vec3 baixo = em(c, dir, u, s, r, f - 0.1, qy, (larg - 0.1) * l);
                b.ponta(Camada.SOLIDO, baixo, baixo.add(u.scale(0.1 * r)), baixo.add(u.scale(0.22 * r)), 0.06 * r, 0xFFFFFF, 0xFFFFFF);
            }
            // bigode comprido ondulando para trás
            final int n = 12;
            Vec3[] p = new Vec3[n];
            double[] larg = new double[n];
            for (int i = 0; i < n; i++) {
                double f = (double) i / (n - 1), onda = Math.sin(f * 7 - b.t * 8 + l) * 0.32 * f;
                p[i] = em(c, dir, u, s, r, 1.95 + 0.5 * Math.sin(f * 3) - 4.4 * f * f, 0.05 + onda + 0.35 * f, (0.42 + 1.4 * Math.sin(f * 1.7)) * l);
                larg[i] = 0.075 * r * (1 - f * 0.8);
            }
            b.fita(Camada.COR, p, larg, k.claro, cheio(n, 0.95), 0.7);
            b.fita(Camada.LUZ, p, Brilho.vezes(larg, 3), k.dorso, cheio(n, 0.5), 0);
        }
        b.orbe(Camada.LUZ, c, r * 4.2, k.dorso, 0.35, 0);
    }

    private static Vec3 em(Vec3 c, Vec3 f, Vec3 u, Vec3 s, double r, double frente, double alto, double lado) {
        return c.add(f.scale(frente * r)).add(u.scale(alto * r)).add(s.scale(lado * r));
    }

    private static void loft(Brilho b, Vec3 c, Vec3 f, Vec3 u, Vec3 s, double r, double[][] q, int dorso, int barriga) {
        Vec3[] p = new Vec3[q.length];
        double[] rx = new double[q.length], ry = new double[q.length];
        for (int i = 0; i < q.length; i++) {
            p[i] = em(c, f, u, s, r, q[i][0], q[i][1], 0);
            rx[i] = q[i][2] * r;
            ry[i] = q[i][3] * r;
        }
        b.tubo(Camada.SOLIDO, p, rx, ry, u, dorso, barriga, 1);
    }

    static double[] cheio(int n, double v) {
        double[] a = new double[n];
        java.util.Arrays.fill(a, v);
        return a;
    }
}
