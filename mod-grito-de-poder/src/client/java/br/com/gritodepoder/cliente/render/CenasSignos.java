package br.com.gritodepoder.cliente.render;

import br.com.gritodepoder.cliente.render.Brilho.Camada;
import br.com.gritodepoder.entidade.GolpeSolto;
import br.com.gritodepoder.poder.Poder;
import br.com.gritodepoder.poder.Signos;
import br.com.gritodepoder.rede.EfeitoS2C;
import net.minecraft.util.Mth;
import net.minecraft.world.phys.Vec3;

/** Desenho dos golpes de signo e da Última Estrela. */
final class CenasSignos {
    private static final Vec3 X = new Vec3(1, 0, 0), Y = new Vec3(0, 1, 0), Z = new Vec3(0, 0, 1);
    private static final int PALIDO = 0xFFF3C4;

    private CenasSignos() {
    }

    private static double[] n(double... v) {
        return v;
    }

    private static Vec3 lado(Vec3 f) {
        return new Vec3(-f.z, 0, f.x);
    }

    private static double sorte(int i, double k) {
        double v = Math.sin(i * 12.9898 + k * 78.233) * 43758.5453;
        return v - Math.floor(v);
    }

    static void desenhar(Brilho b, EfeitoS2C e, Vec3 c, double tick, int duracao, long semente) {
        double f = Math.min(1, tick / duracao), some = 1 - f, r = e.tamanho(), a = Math.min(1, tick / 6) * Mth.clamp((duracao - tick) / 8, 0, 1);
        int cor = e.cor(), claro = Brilho.clarear(cor, 0.55);
        switch (e.tipo()) {
            case EfeitoS2C.INVESTIDA -> investida(b, c, e.dir(), r, cor, a);
            case EfeitoS2C.RUGIDO -> rugido(b, c, e.dir().normalize(), r, tick, some, cor);
            case EfeitoS2C.CHUVA -> {
                b.anel(Camada.LUZ, c.add(0, 0.1, 0), X, Z, r * Math.min(1, tick / 10), 0.4, cor, a);
                b.anel(Camada.LUZ, c.add(0, 0.1, 0), X, Z, r * 0.6 * Math.min(1, tick / 10), 0.2, claro, a);
                for (int i = 0; i < 60; i++) {
                    double q = (tick * 0.09 + sorte(i, 1)) % 1, g = i * 2.399, d = r * Math.sqrt(sorte(i, 2));
                    if (tick < 12 || a <= 0) continue;
                    Vec3 chao = c.add(Math.cos(g) * d, 0, Math.sin(g) * d), v = new Vec3(0.18, -1, 0.1).normalize(), p = chao.subtract(v.scale(20 * (1 - q)));
                    b.fita(Camada.LUZ, new Vec3[]{p.subtract(v.scale(3)), p}, n(0.02, 0.17), cor, n(0, a), 0.2);
                    b.fita(Camada.COR, new Vec3[]{p.subtract(v.scale(1.1)), p.add(v.scale(0.4))}, n(0.05, 0.01), 0xFFFFFF, n(a, a), 0.6);
                    if (q > 0.93) b.orbe(Camada.LUZ, chao.add(0, 0.2, 0), 1.3, claro, a, 0.1);
                }
            }
            case EfeitoS2C.MANADA -> manada(b, c, e.dir(), r, tick, duracao, cor, a);
            case EfeitoS2C.JARDIM -> jardim(b, c, r, tick, a, cor);
            case EfeitoS2C.PICOS -> {
                double sobe = Math.min(1, tick / 4) * Mth.clamp((duracao - tick) / 8, 0, 1);
                for (int k = 0; k < 3; k++) for (int i = 0; i < 9 + k * 4; i++) {
                    double g = i * Mth.TWO_PI / (9 + k * 4) + k * 0.4 + 0.2 * sorte(i, k), d = r * (0.36 + 0.29 * k), h = (3.6 - 0.8 * k) * (0.7 + 0.6 * sorte(i, k + 5)) * sobe;
                    Vec3 pe = c.add(Math.cos(g) * d, -0.3, Math.sin(g) * d), fora = new Vec3(Math.cos(g), 0, Math.sin(g)), topo = pe.add(fora.scale(h * 0.45)).add(0, h, 0);
                    b.ponta(Camada.SOLIDO, pe, pe.lerp(topo, 0.5), topo, 0.55, 0x6E5A46, 0xE8D8B8);
                    b.orbe(Camada.LUZ, topo, 0.5, cor, 0.6 * sobe, 0);
                }
                b.anel(Camada.LUZ, c.add(0, 0.1, 0), X, Z, r * Math.min(1, f * 3), 0.7, cor, some);
            }
            case EfeitoS2C.ESPELHO -> espelhos(b, c, tick, duracao, cor);
            case EfeitoS2C.BALANCA -> balanca(b, c, r, tick, duracao, cor);
            case EfeitoS2C.RIO -> rio(b, c, e.dir().normalize(), r, tick, a, cor);
            case EfeitoS2C.MARE -> mare(b, c, e.dir(), tick, duracao, cor);
            case EfeitoS2C.FERRAO -> ferrao(b, c, e.dir(), r, tick, duracao, cor);
            case EfeitoS2C.ULTIMA -> ultima(b, c, e.dir().x, tick, duracao, cor);
            default -> {
            }
        }
    }

    // ---------------------------------------------------------------- fogo

    /** Dois chifres de sol enrolados na frente de quem corre. */
    private static void investida(Brilho b, Vec3 c, Vec3 f, double r, int cor, double a) {
        Vec3 l = lado(f), testa = c.add(f.scale(1.3)).add(0, 1.4, 0);
        for (int s = -1; s <= 1; s += 2) {
            final int q = 18;
            Vec3[] p = new Vec3[q];
            double[] larg = new double[q], al = new double[q];
            for (int i = 0; i < q; i++) {
                double h = i / (q - 1.0), g = -0.6 + 4.9 * h, raio = r * 0.55 * (1 - 0.62 * h);
                p[i] = testa.add(l.scale(s * (0.45 + r * 0.42 * Math.min(1, h * 2.4)))).add(f.scale(-Math.sin(g) * raio + 0.3)).add(0, Math.cos(g) * raio - 0.1, 0);
                larg[i] = 0.34 * (1 - 0.85 * h);
                al[i] = a;
            }
            b.fita(Camada.LUZ, p, Brilho.vezes(larg, 2.6), cor, Brilho.vezes(al, 0.6), 0);
            b.fita(Camada.COR, p, larg, 0xFFB43C, al, 0.6);
            b.fita(Camada.COR, p, Brilho.vezes(larg, 0.4), 0xFFF6D0, al, 0.5);
        }
        b.orbe(Camada.LUZ, testa, r * 1.7, cor, 0.6 * a, 0);
        for (int i = 0; i < 26; i++) {
            double q = (b.t * 3 + sorte(i, 1)) % 1, g = i * 2.399;
            Vec3 o = testa.add(l.scale(Math.cos(g) * (0.7 + q))).add(0, Math.sin(g) * (0.8 + 0.6 * q) - 0.3, 0);
            b.fita(Camada.LUZ, new Vec3[]{o.subtract(f.scale(5 * q + 1.2)), o.subtract(f.scale(4 * q))}, n(0.01, 0.16), i % 2 == 0 ? cor : 0xFFD060, n(0, a * (1 - q)), 0.2);
        }
    }

    /** Juba de sol abrindo em volta de quem rugiu e ondas de calor correndo à frente. */
    private static void rugido(Brilho b, Vec3 c, Vec3 d, double r, double tick, double some, int cor) {
        Vec3 ex = d.cross(Math.abs(d.y) > 0.9 ? X : Y).normalize(), ey = ex.cross(d).normalize(), m = c.add(d.scale(0.6));
        double abre = 1 - Math.pow(1 - Math.min(1, tick / 7), 3);
        for (int k = 0; k < 2; k++) for (int i = 0; i < 22; i++) {
            double g = i * Mth.TWO_PI / 22 + k * 0.14, comp = (2.6 + 1.1 * sorte(i, k) - 0.7 * k) * abre;
            Vec3 v = ex.scale(Math.cos(g)).add(ey.scale(Math.sin(g))).subtract(d.scale(0.35)), o = m.add(v.scale(0.75));
            Vec3 onda = ex.scale(-Math.sin(g)).add(ey.scale(Math.cos(g))).scale(0.35 * Math.sin(b.t * 9 + i));
            b.fita(Camada.COR, new Vec3[]{o, o.add(v.scale(comp * 0.55)).add(onda), o.add(v.scale(comp))}, n(0.32, 0.26, 0.01), k == 0 ? 0xF08A14 : 0xFFD458, n(some, some, 0), 0.5);
            b.fita(Camada.LUZ, new Vec3[]{o, o.add(v.scale(comp * 1.15))}, n(0.3, 0.02), cor, n(0.55 * some, 0), 0);
        }
        for (int i = 0; i < 9; i++) {
            double d0 = r * Math.min(1, tick / 9) * (i + 1) / 9 + 0.4 * Math.sin(b.t * 20 + i);
            b.anel(Camada.LUZ, c.add(d.scale(d0)), ex, ey, 1 + d0 * 0.62, 0.6, i % 2 == 0 ? cor : PALIDO, 0.75 * some);
        }
        b.orbe(Camada.LUZ, m, 3.2, 0xFFE8A0, some, 0.05);
    }

    // ---------------------------------------------------------------- terra

    /** Touros de luz: corpo, corcova, cabeça baixa, chifres e quatro patas galopando. */
    private static void manada(Brilho b, Vec3 c, Vec3 f, double r, double tick, int dura, int cor, double a) {
        Vec3 l = lado(f);
        for (int i = 0; i < 9; i++) {
            double x = ((i * 5) % 9 - 4) * 1.25, atras = (i % 3) * 3.4 + 0.6 * sorte(i, 3), anda = r * tick / dura - atras, t = 1.45 + 0.5 * sorte(i, 4);
            if (anda < 0) continue;
            double gal = b.t * 17 + i * 1.3, pula = 0.22 * Math.abs(Math.sin(gal));
            Vec3 m = c.add(f.scale(anda)).add(l.scale(x)).add(0, 1.05 * t + pula, 0);
            Vec3 cab = m.add(f.scale(1.25 * t)).add(0, -0.05 + 0.12 * Math.sin(gal), 0);
            b.orbe(Camada.LUZ, m, 2.1 * t, cor, 0.35 * a, 0);
            b.fita(Camada.COR, new Vec3[]{m.subtract(f.scale(1.05 * t)), m.add(0, 0.12 * t, 0), m.add(f.scale(0.6 * t)).add(0, 0.28 * t, 0), cab}, n(0.4 * t, 0.52 * t, 0.62 * t, 0.3 * t), 0xC88A2A, n(a, a, a, a), 0.75);
            b.fita(Camada.COR, new Vec3[]{m.subtract(f.scale(0.95 * t)).add(0, 0.12 * t, 0), m.add(f.scale(0.4 * t)).add(0, 0.3 * t, 0), cab.add(0, 0.06 * t, 0)}, n(0.16 * t, 0.36 * t, 0.17 * t), 0xF6CC60, n(a, a, a), 0.4);
            b.fita(Camada.COR, new Vec3[]{m.subtract(f.scale(0.9 * t)).add(0, 0.3 * t, 0), m.add(f.scale(0.5 * t)).add(0, 0.62 * t, 0), cab.add(0, 0.2 * t, 0)}, n(0.06, 0.13 * t, 0.06), Brilho.clarear(cor, 0.6), n(0.2 * a, a, a), 0.5);
            for (int s = -1; s <= 1; s += 2) {
                Vec3 o = cab.add(l.scale(s * 0.2 * t)).add(0, 0.18 * t, 0);
                b.fita(Camada.COR, new Vec3[]{o, o.add(l.scale(s * 0.5 * t)).add(0, 0.1, 0), o.add(l.scale(s * 0.62 * t)).add(f.scale(0.35 * t)).add(0, 0.5 * t, 0)}, n(0.13 * t, 0.1 * t, 0.01), 0xFFF4D0, n(a, a, a), 0.7);
                b.orbe(Camada.COR, cab.add(f.scale(0.2 * t)).add(l.scale(s * 0.16 * t)).add(0, 0.06, 0), 0.07, 0xFFFFFF, a, 0.8);
                for (int k = 0; k < 2; k++) {
                    double g = gal + k * 2.2 + (s > 0 ? 0.6 : 0);
                    Vec3 q = m.add(f.scale((k == 0 ? 0.65 : -0.75) * t)).add(l.scale(s * 0.3 * t)).add(0, -0.3 * t, 0);
                    b.fita(Camada.COR, new Vec3[]{q, q.add(f.scale(0.4 * t * Math.sin(g))).add(0, -0.4 * t, 0), q.add(f.scale(0.62 * t * Math.sin(g - 0.5))).add(0, -0.78 * t + 0.2 * Math.max(0, Math.cos(g)), 0)}, n(0.17 * t, 0.12 * t, 0.09 * t), 0xA86E1E, n(a, a, a), 0.7);
                }
            }
            for (int k = 0; k < 4; k++) {
                double q = (b.t * 2.4 + k * 0.25 + i * 0.1) % 1;
                b.orbe(Camada.COR, m.subtract(f.scale(1.2 + 2.2 * q)).add(l.scale(0.5 * (sorte(k, i) - 0.5))).add(0, -0.8 * t + 0.6 * q, 0), 0.3 + 0.5 * q, 0xCDB894, 0.6 * a * (1 - q), 0.1);
            }
        }
    }

    private static void jardim(Brilho b, Vec3 c, double r, double tick, double a, int cor) {
        b.disco(Camada.COR, c.add(0, 0.05, 0), r, Brilho.escurecer(cor, 0.35), 0.3 * a, 0);
        b.anel(Camada.LUZ, c.add(0, 0.1, 0), X, Z, r, 0.3, cor, a);
        for (int i = 0; i < 46; i++) {
            double q = Math.sqrt((i + 0.5) / 46), g = i * 2.399, d = q * r * 0.95, nasce = Mth.clamp((tick - q * 18) / 10, 0, 1) * a;
            if (nasce <= 0) continue;
            double h = (0.7 + 0.8 * sorte(i, 1)) * nasce, vento = 0.12 * Math.sin(b.t * 1.6 + i);
            Vec3 pe = c.add(Math.cos(g) * d, 0, Math.sin(g) * d), flor = pe.add(vento, h, vento * 0.6);
            b.fita(Camada.COR, new Vec3[]{pe, pe.add(0, h * 0.5, 0), flor}, n(0.04, 0.035, 0.03), 0x7AE0A0, n(nasce, nasce, nasce), 0.6);
            int petala = i % 3 == 0 ? 0xFFFFFF : i % 3 == 1 ? cor : 0xFFC8E4;
            for (int k = 0; k < 6; k++) {
                double z = k * Math.PI / 3 + i;
                Vec3 v = new Vec3(Math.cos(z), 0.55, Math.sin(z)).scale(0.38 * nasce);
                b.fita(Camada.COR, new Vec3[]{flor, flor.add(v.scale(0.6)), flor.add(v)}, n(0.03, 0.12, 0.01), petala, n(nasce, nasce, nasce), 0.6);
            }
            b.orbe(Camada.LUZ, flor.add(0, 0.08, 0), 0.5, PALIDO, 0.8 * nasce, 0.15);
        }
        for (int i = 0; i < 50; i++) {
            double q = (b.t * 0.22 + sorte(i, 7)) % 1, g = i * 2.399 + b.t * 0.4, d = r * Math.sqrt(sorte(i, 8));
            b.orbe(Camada.LUZ, c.add(Math.cos(g) * d, 4.5 * q, Math.sin(g) * d), 0.13, i % 2 == 0 ? PALIDO : cor, a * Math.sin(Math.PI * q), 0.3);
        }
    }

    // ---------------------------------------------------------------- ar

    private static void espelhos(Brilho b, Vec3 c, double tick, int dura, int cor) {
        double abre = Mth.clamp(tick / 8, 0, 1), quebra = Mth.clamp((tick - 59) / 7, 0, 1);
        for (int i = 0; i < 8; i++) {
            Vec3 m = Signos.espelho(c, i), n = c.subtract(m).normalize(), u = n.cross(Y).normalize(), w = u.cross(n);
            // Cada espelho é partido em quatro cacos que se afastam no fim.
            for (int k = 0; k < 4; k++) {
                double gx = k % 2 == 0 ? -1 : 1, gy = k < 2 ? -1 : 1;
                Vec3 o = m.add(u.scale(gx * (0.08 + quebra * 1.6))).add(w.scale(gy * (0.08 + quebra * 2.2))).add(n.scale(-quebra * 1.5 * sorte(i, k)));
                Vec3 x = u.scale(gx * 0.72 * abre), y = w.scale(gy * 1.25 * abre);
                double al = 1 - quebra, brilho = 0.35 + 0.35 * Math.sin(b.t * 5 + i + k);
                b.quad(Camada.COR, o, 0.75 * al, o.add(x), 0.55 * al, o.add(x.scale(0.8)).add(y.scale(0.85)), (0.5 + brilho) * al, o.add(y), 0.55 * al, k % 3 == 0 ? 0xF4FAFF : 0xB8D4F4);
                b.fita(Camada.LUZ, new Vec3[]{o, o.add(x), o.add(x.scale(0.8)).add(y.scale(0.85)), o.add(y), o}, n(0.04, 0.04, 0.04, 0.04, 0.04), cor, n(al, al, al, al, al), 0.4);
            }
            b.orbe(Camada.LUZ, m, 1.8 * abre, cor, 0.35 * (1 - quebra), 0);
        }
        b.anel(Camada.LUZ, c.add(0, -0.8, 0), X, Z, 5 * abre, 0.2, cor, 0.7 * (1 - quebra));
    }

    /** O prato de uma balança do tamanho de uma casa desce do céu, preso por três correntes. */
    private static void balanca(Brilho b, Vec3 c, double r, double tick, int dura, int cor) {
        double cai = Math.min(1, tick / 22), h = 24 * (1 - cai * cai * cai) + 0.5, al = Math.min(1, tick / 5) * Mth.clamp((dura - tick) / 10, 0, 1);
        Vec3 p = c.add(0, h, 0);
        final int q = 28;
        for (int k = 0; k < 5; k++) {
            double r1 = r * Math.sin(k * 0.314), r2 = r * Math.sin((k + 1) * 0.314), y1 = -1.5 * Math.cos(k * 0.314) + 1.5, y2 = -1.5 * Math.cos((k + 1) * 0.314) + 1.5;
            for (int i = 0; i < q; i++) {
                double g1 = i * Mth.TWO_PI / q, g2 = (i + 1) * Mth.TWO_PI / q, luz = 0.6 + 0.4 * Math.sin(g1 * 2 + 0.8);
                b.quad(Camada.SOLIDO, p.add(Math.cos(g1) * r1, y1, Math.sin(g1) * r1), al, p.add(Math.cos(g2) * r1, y1, Math.sin(g2) * r1), al, p.add(Math.cos(g2) * r2, y2, Math.sin(g2) * r2), al, p.add(Math.cos(g1) * r2, y2, Math.sin(g1) * r2), al,
                        k == 4 ? 0xFFF0B0 : Brilho.escurecer(i % 7 == 0 ? 0x2A3A86 : 0xE8AE34, luz));
            }
        }
        b.anel(Camada.LUZ, p.add(0, 1.5, 0), X, Z, r, 0.5, cor, al);
        for (int i = 0; i < 3; i++) {
            double g = i * 2.094;
            Vec3 o = p.add(Math.cos(g) * r, 1.5, Math.sin(g) * r), topo = p.add(0, 13, 0);
            for (int k = 0; k < 24; k++) b.anel(Camada.COR, o.lerp(topo, k / 24.0), k % 2 == 0 ? X : Z, Y, 0.3, 0.12, 0xFFDC80, al);
        }
        b.orbe(Camada.LUZ, p.add(0, 1, 0), r * 1.6, cor, 0.35 * al, 0);
        // Sombra que cresce avisa onde vai cair.
        b.disco(Camada.COR, c.add(0, 0.06, 0), r * cai, 0x000000, 0.5 * al, 0.1);
        b.anel(Camada.LUZ, c.add(0, 0.1, 0), X, Z, r, 0.2, cor, al * (0.5 + 0.5 * Math.sin(b.t * 18)));
    }

    private static void rio(Brilho b, Vec3 c, Vec3 d, double r, double tick, double a, int cor) {
        Vec3 ex = d.cross(Math.abs(d.y) > 0.9 ? X : Y).normalize(), ey = ex.cross(d).normalize();
        double vai = Math.min(r, tick * 1.8);
        for (int k = 0; k < 7; k++) {
            final int q = 26;
            Vec3[] p = new Vec3[q];
            double[] larg = new double[q], al = new double[q];
            for (int i = 0; i < q; i++) {
                double h = i / (q - 1.0), s = h * vai, abre = Math.min(1, s / 6);
                p[i] = c.add(d.scale(s)).add(ex.scale(((k - 3) * 0.75 + 0.6 * Math.sin(s * 0.42 - b.t * 5 + k)) * abre)).add(ey.scale(0.55 * Math.sin(s * 0.55 - b.t * 4 + k * 1.7) * abre));
                larg[i] = 0.5 * abre + 0.05;
                al[i] = a * (1 - Math.pow(h, 4)) * 0.75;
            }
            b.fita(Camada.COR, p, larg, k % 3 == 0 ? 0x101C5A : k % 3 == 1 ? 0x2A4AC0 : cor, al, 0.2);
            b.fita(Camada.LUZ, p, Brilho.vezes(larg, 0.35), k % 2 == 0 ? 0xD0E4FF : cor, Brilho.vezes(al, 0.8), 0.2);
        }
        for (int i = 0; i < 130; i++) {
            double s = ((b.t * 0.8 + sorte(i, 1)) % 1) * vai, abre = Math.min(1, s / 6);
            Vec3 p = c.add(d.scale(s)).add(ex.scale((sorte(i, 2) - 0.5) * 5.6 * abre)).add(ey.scale(((sorte(i, 3) - 0.5) * 2.2 + 0.4 * Math.sin(s - b.t * 4)) * abre));
            double pisca = 0.5 + 0.5 * Math.sin(b.t * 9 + i);
            b.orbe(Camada.LUZ, p, 0.12 + 0.2 * sorte(i, 4), i % 4 == 0 ? PALIDO : 0xDCE8FF, a * pisca, 0.3);
        }
    }

    // ---------------------------------------------------------------- água

    /** Onda alta em meia-lua, com crista de espuma, e a lua refletida atrás. */
    private static void mare(Brilho b, Vec3 c, Vec3 f, double tick, int dura, int cor) {
        Vec3 l = lado(f), base = c.add(f.scale(1.5 + tick * 0.8));
        double al = Math.min(1, tick / 4) * Mth.clamp((dura - tick) / 8, 0, 1), alto = 3.8 * Math.min(1, tick / 7) * (0.4 + 0.6 * al);
        final int q = 24, h = 6;
        Vec3[][] p = new Vec3[h + 1][q + 1];
        for (int k = 0; k <= h; k++) for (int i = 0; i <= q; i++) {
            double x = i * 2.0 / q - 1, y = k / (double) h, topo = alto * (1 - 0.5 * x * x) * (1 + 0.08 * Math.sin(x * 9 + b.t * 7));
            p[k][i] = base.add(l.scale(x * 7.2)).add(f.scale(-1.8 * x * x - 1.6 + 1.9 * y * y * y + 1.1 * Math.pow(y, 6))).add(0, topo * Math.sin(y * 1.75), 0);
        }
        for (int k = 0; k < h; k++) for (int i = 0; i < q; i++) {
            int tom = Brilho.misturar(0x2A6C9C, 0xE4F6FF, Math.pow((k + 0.5) / h, 1.6) * 0.8 + 0.2 * Math.sin(i * 1.3 + b.t * 6 + k));
            b.quad(Camada.COR, p[k][i], 0.85 * al, p[k][i + 1], 0.85 * al, p[k + 1][i + 1], 0.85 * al, p[k + 1][i], 0.85 * al, tom);
        }
        b.fita(Camada.LUZ, p[h], Brilho.vezes(Dragao.cheio(q + 1, 1), 0.5), 0xFFFFFF, Dragao.cheio(q + 1, 0.8 * al), 0.2);
        for (int i = 0; i < 60; i++) {
            Vec3 o = p[h][(int) (sorte(i, 1) * q)];
            double g = (b.t * 2 + sorte(i, 2)) % 1;
            b.orbe(Camada.COR, o.add(f.scale(1.4 * g)).add(l.scale(sorte(i, 3) - 0.5)).add(0, 0.7 * Math.sin(Math.PI * g) - 1.2 * g * g, 0), 0.16 + 0.12 * sorte(i, 4), 0xF4FCFF, al * (1 - g), 0.5);
        }
        Vec3 lua = base.add(f.scale(-3.4)).add(0, 4.6, 0);
        b.orbe(Camada.LUZ, lua, 3.6, cor, 0.5 * al, 0);
        b.orbe(Camada.COR, lua, 1.35, 0xF4F8FF, 0.95 * al, 0.9);
    }

    /** Cauda em gomos que sai do chão atrás do alvo, arma o bote e crava. */
    private static void ferrao(Brilho b, Vec3 c, Vec3 f, double r, double tick, int dura, int cor) {
        double sobe = Mth.clamp(tick / 8, 0, 1), crava = Mth.clamp((tick - 10) / 3, 0, 1), al = Mth.clamp((dura - tick) / 8, 0, 1);
        crava = crava * crava;
        Vec3 pe = c.add(f.scale(3.2)).add(0, -0.4, 0), alvo = c.add(0, (r - 2) * 0.55, 0);
        Vec3 topo = pe.add(0, r * 1.5 * sobe, 0).add(f.scale(0.6)), arma = pe.add(f.scale(-0.6)).add(0, r * 1.75 * sobe, 0), ponta = arma.lerp(alvo, crava);
        final int q = 22;
        Vec3[] p = new Vec3[q];
        double[] larg = new double[q], cheio = Dragao.cheio(q, al);
        for (int i = 0; i < q; i++) {
            double t = i / (q - 1.0), u = 1 - t;
            p[i] = pe.scale(u * u * u).add(topo.scale(3 * u * u * t)).add(topo.add(f.scale(-1.6)).add(0, 0.6, 0).scale(3 * u * t * t)).add(ponta.scale(t * t * t));
            larg[i] = 0.7 - 0.44 * t;
        }
        b.fita(Camada.LUZ, p, Brilho.vezes(larg, 2.4), cor, Brilho.vezes(cheio, 0.45), 0);
        b.fita(Camada.COR, p, larg, 0x5A1238, cheio, 0.85);
        // Placas de casco: uma cinta clara em cada gomo e um fio aceso no dorso.
        for (int i = 1; i + 1 < q; i += 2) {
            Vec3 eixo = p[i + 1].subtract(p[i - 1]).normalize(), m = p[i];
            b.fita(Camada.COR, new Vec3[]{m.subtract(eixo.scale(0.2)), m.add(eixo.scale(0.06)), m.add(eixo.scale(0.12))}, n(larg[i] * 0.95, larg[i] * 1.16, larg[i] * 1.02), Brilho.misturar(cor, 0xFFC0D8, (double) i / q), n(al, al, al), 0.7);
        }
        b.fita(Camada.LUZ, p, Brilho.vezes(larg, 0.22), 0xFFD8E8, Brilho.vezes(cheio, 0.9), 0.3);
        Vec3 d = alvo.subtract(arma).normalize();
        b.ponta(Camada.COR, ponta.subtract(d.scale(0.5)), ponta.add(d.scale(0.2)), ponta.add(d.scale(1.1)), 0.32, cor, 0xFFF0F4);
        for (int i = 0; i < 8; i++) b.rachadura(pe.add(0, 0.45, 0), i * 0.785, 0.2, 2.2 * sobe, 0.08, cor, al, i * 5L);
        if (crava >= 1) b.pontas(alvo, 3 * Mth.clamp((dura - tick) / 14, 0, 1), 12, 0xFFD0DC, al, 0, 7);
    }

    static void cardume(Brilho b, GolpeSolto g, Vec3 c, double r, double alfa) {
        int cor = Poder.CARDUME_CELESTE.cor;
        b.orbe(Camada.LUZ, c, r * 1.8, cor, 0.25 * alfa, 0);
        for (int i = 0; i < 44; i++) {
            double alto = sorte(i, 1) * 2 - 1, a = i * 2.399 + b.t * (2.2 + 1.4 * sorte(i, 2)), d = r * (0.45 + 0.6 * sorte(i, 3)) * Math.sqrt(1 - alto * alto * 0.7), t = 0.3 + 0.25 * sorte(i, 4);
            Vec3 p = c.add(Math.cos(a) * d, alto * r * 0.7 + 0.25 * Math.sin(b.t * 3 + i), Math.sin(a) * d), f = new Vec3(-Math.sin(a), 0.25 * Math.cos(b.t * 3 + i), Math.cos(a)).normalize(), l = lado(f);
            double nada = Math.sin(b.t * 16 + i) * 0.35;
            Vec3 rabo = p.subtract(f.scale(t)).add(l.scale(nada * t));
            int tom = i % 3 == 0 ? 0xFFFFFF : i % 3 == 1 ? cor : 0x9CD8FF;
            b.fita(Camada.COR, new Vec3[]{p.add(f.scale(t)), p, rabo}, n(0.02, t * 0.38, 0.03), tom, n(alfa, alfa, alfa), 0.6);
            for (int s = -1; s <= 1; s += 2) b.fita(Camada.COR, new Vec3[]{rabo, rabo.subtract(f.scale(t * 0.5)).add(l.scale(nada * t)).add(0, s * t * 0.4, 0)}, n(0.03, t * 0.13), tom, n(alfa, alfa * 0.6), 0.5);
            b.fita(Camada.LUZ, new Vec3[]{rabo.subtract(f.scale(t * 2.2)), p}, n(0.01, t * 0.5), cor, n(0, 0.5 * alfa), 0);
            b.orbe(Camada.COR, p.add(f.scale(t * 0.6)).add(0, 0.03, 0), 0.03, 0x101830, alfa, 0.8);
        }
    }

    // ---------------------------------------------------------------- última estrela

    private static void ultima(Brilho b, Vec3 ini, double alto, double tick, int dura, int cor) {
        Vec3 fim = Signos.centro(ini, alto, Signos.SOBE);
        double t = tick - Signos.SOBE;
        if (t < 0) {
            // O céu se abre em volta do ponto onde tudo termina.
            CenasEstrelas.ceu(b, fim.add(0, -14, 0), 1.5 * (1 - Math.pow(1 - Math.min(1, tick / 40), 3)), 1);
            Vec3 c = Signos.centro(ini, alto, tick);
            double junta = Math.min(1, tick / 20), pulsa = 1 + 0.1 * Math.sin(b.t * 20);
            for (int k = 0; k < 2; k++) {
                final int q = 34;
                Vec3[] p = new Vec3[q];
                double[] larg = new double[q], al = new double[q];
                for (int i = 0; i < q; i++) {
                    double m = Math.max(0, tick - i * 0.7);
                    p[i] = Signos.cometa(Signos.centro(ini, alto, m), m, k).add(0, k == 0 ? 0.9 : 0, 0);
                    double h = i / (q - 1.0);
                    larg[i] = 0.75 * (1 - 0.8 * h);
                    al[i] = Math.pow(1 - h, 1.2) * junta;
                }
                int tom = k == 0 ? cor : 0xFF7A5A;
                b.fita(Camada.LUZ, p, Brilho.vezes(larg, 2.4), tom, Brilho.vezes(al, 0.6), 0);
                b.fita(Camada.COR, p, Brilho.vezes(larg, 0.6), Brilho.clarear(tom, 0.6), al, 0.3);
                b.orbe(Camada.LUZ, p[0], 2.6 * pulsa, tom, 0.55 * junta, 0);
                // Laço de luz entre cada um e a estrela do meio.
                b.descarga(c, p[0], 0.5, 0.07, PALIDO, junta, (long) (tick / 2) + k);
            }
            CenasEstrelas.estrela(b, c, (0.5 + 1.3 * tick / Signos.SOBE) * junta * pulsa, 0xFFE08A, 1);
            for (int i = 0; i < 40; i++) {
                double q = (b.t * 0.9 + sorte(i, 1)) % 1, g = i * 2.399, d = 1.2 + 2.6 * sorte(i, 2);
                b.fita(Camada.LUZ, new Vec3[]{c.add(Math.cos(g) * d, 6 - 14 * q, Math.sin(g) * d), c.add(Math.cos(g) * d, 4.6 - 14 * q, Math.sin(g) * d)}, n(0.01, 0.06), PALIDO, n(0, Math.min(1, tick / 60) * Math.sin(Math.PI * q)), 0.3);
            }
            for (int i = 0; i < 3; i++) b.anel(Camada.LUZ, ini.add(0, 0.1, 0), X, Z, 2 + i * 1.3 + 0.4 * Math.sin(b.t * 5 + i), 0.25, cor, Mth.clamp((50 - tick) / 20, 0, 1));
            return;
        }
        // Depois do clarão: ondas no céu e uma estrela nova, que pisca e vai embora.
        double onda = Math.min(1, t / 50), resta = Mth.clamp((dura - tick) / 60, 0, 1);
        CenasEstrelas.ceu(b, fim.add(0, -14, 0), 1.5 * (1 - onda * 0.55), Math.min(1, resta) * (1 - 0.3 * onda));
        for (int i = 0; i < 4; i++) b.anel(Camada.LUZ, fim, X, Z, 46 * Math.max(0, onda - i * 0.12), 1.6, i % 2 == 0 ? cor : PALIDO, 1 - onda);
        for (int i = 0; i < 90; i++) {
            double k = 1 - 2 * (i + 0.5) / 90, s = Math.sqrt(1 - k * k), g = i * 2.399, d = 26 * (1 - Math.pow(1 - Math.min(1, t / 80), 3));
            Vec3 p = fim.add(Math.cos(g) * s * d, k * d * 0.8 - 0.0009 * t * t, Math.sin(g) * s * d);
            b.orbe(Camada.LUZ, p, 0.5, i % 3 == 0 ? cor : PALIDO, Mth.clamp(1 - t / 130, 0, 1) * (0.5 + 0.5 * Math.sin(b.t * 8 + i)), 0.25);
        }
        CenasEstrelas.estrela(b, fim, (1.7 + 0.35 * Math.sin(b.t * 3)) * resta, 0xFFE08A, resta);
    }
}
