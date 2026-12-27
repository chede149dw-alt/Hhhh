package br.com.gritodepoder.cliente.render;

import br.com.gritodepoder.cliente.render.Brilho.Camada;
import br.com.gritodepoder.rede.EfeitoS2C;
import net.minecraft.util.Mth;
import net.minecraft.util.RandomSource;
import net.minecraft.world.phys.Vec3;

/** Desenho dos efeitos que não são simples explosões: gelo, chamas negras, Kirin, domínio, tempo parado... */
final class CenasLongas {
    private static final Vec3 X = new Vec3(1, 0, 0), Y = new Vec3(0, 1, 0), Z = new Vec3(0, 0, 1);

    private CenasLongas() {
    }

    /** O que fica atrás de tudo: precisa ser desenhado antes dos golpes. */
    static void fundo(Brilho b, EfeitoS2C e, Vec3 c, double tick, int duracao) {
        double r = e.tamanho();
        if (e.tipo() == EfeitoS2C.DOMINIO) {
            double abre = abertura(tick, duracao);
            boolean dentro = c.length() < r * abre;
            b.cupula(dentro ? Camada.COR : Camada.SOLIDO, c, r * abre, 0x0B0002, 0x6E0508, dentro ? 0.985 : 1);
            if (!dentro) return;
            // Nuvens escuras e avermelhadas rodando no alto.
            for (int i = 0; i < 26; i++) {
                double g = i * 2.399 + b.t * 0.12, h = 0.35 + 0.6 * ((i * 0.618) % 1), plano = Math.sqrt(1 - h * h) * r * abre * 0.93;
                b.orbe(Camada.COR, c.add(Math.cos(g) * plano, h * r * abre * 0.93, Math.sin(g) * plano), r * 0.34, i % 3 == 0 ? 0x8E0A0A : 0x1C0004, 0.55, 0);
            }
            // Lago de sangue raso no chão.
            b.disco(Camada.COR, c.add(0, 0.05, 0), r * abre * 0.99, 0x4A0004, 0.86, 0.9);
            for (int i = 0; i < 5; i++) {
                double f = (b.t * 0.35 + i * 0.2) % 1;
                b.anel(Camada.LUZ, c.add(0, 0.07, 0), X, Z, r * f, 0.7, 0xFF2020, 0.30 * (1 - f));
            }
        } else if (e.tipo() == EfeitoS2C.TEMPO) {
            double abre = Math.min(r, tick * 3), some = Mth.clamp((duracao - tick) / 8, 0, 1);
            // A onda passa em negativo; depois tudo fica desbotado.
            if (tick < 15) b.negativo(c, r * (tick < 8 ? tick / 8 : 1 - (tick - 8) / 7));
            b.cupula(Camada.COR, c, abre, 0x3B3F63, 0x8C86A8, 0.30 * some);
            b.casca(Camada.LUZ, c, abre, 0xFFE24A, 0.7 * some * (tick < 14 ? 1 : 0.35), 2.2);
        }
    }

    static double abertura(double tick, int duracao) {
        double f = Mth.clamp(tick / 14, 0, 1), fim = Mth.clamp((duracao - tick) / 7, 0, 1);
        return (1 - Math.pow(1 - f, 3)) * fim;
    }

    static void desenhar(Brilho b, EfeitoS2C e, Vec3 c, double tick, int duracao, long semente) {
        double f = Math.min(1, tick / duracao), some = 1 - f, r = e.tamanho();
        int cor = e.cor();
        switch (e.tipo()) {
            case EfeitoS2C.CHAMAS_NEGRAS -> {
                double a = Math.min(1, tick / 6) * Mth.clamp((duracao - tick) / 14, 0, 1);
                if (e.entidade() >= 0) fogoNegro(b, c, r * 0.85, 2.4 + r * 0.5, a, semente);
                else {
                    b.disco(Camada.COR, c.add(0, 0.04, 0), r * 1.1, 0x08000C, 0.9 * a, 0);
                    for (int i = 0; i < 9; i++) {
                        double g = i * 2.399, d = r * Math.sqrt(i / 9.0) * 0.95;
                        fogoNegro(b, c.add(Math.cos(g) * d, 0, Math.sin(g) * d), 0.62, 1.5 + (i * 7 % 5) * 0.28, a, semente + i);
                    }
                }
            }
            case EfeitoS2C.GELO -> bloco(b, c, e.dir().x, e.dir().y, tick, duracao, semente);
            case EfeitoS2C.ONDA_GELO -> {
                double abre = Math.min(1, tick / 13) * r;
                b.anel(Camada.LUZ, c.add(0, 0.25, 0), X, Z, abre, 2.2, 0xCFF6FF, 0.9 * some);
                b.anel(Camada.COR, c.add(0, 0.15, 0), X, Z, abre * 0.96, 1.6, 0xFFFFFF, 0.7 * some);
                for (int i = 0; i < 26; i++) {
                    double g = i * 2.399, d = abre * (0.45 + 0.55 * ((i * 0.618) % 1));
                    Vec3 q = c.add(Math.cos(g) * d, 0.5 + 1.6 * f * ((i * 0.37) % 1 + 0.4), Math.sin(g) * d);
                    b.orbe(Camada.COR, q, 1.5 + 1.3 * f, 0xE9FBFF, 0.34 * some, 0);
                    Cargas.floco(b, q.add(0, 0.5, 0), 0.16, some);
                }
            }
            case EfeitoS2C.ESPLASH -> esplash(b, c, r, f, semente);
            case EfeitoS2C.KIRIN -> kirin(b, c, tick, duracao);
            case EfeitoS2C.TELEPORTE -> {
                // O corpo vira riscos que correm na direção do outro ponto.
                Vec3 d = e.dir().lengthSqr() < 0.01 ? Y : e.dir().normalize();
                for (int i = 0; i < 14; i++) {
                    RandomSource s = RandomSource.create(semente + i);
                    Vec3 o = c.add((s.nextDouble() - 0.5) * 0.8, 0.1 + s.nextDouble() * 1.7, (s.nextDouble() - 0.5) * 0.8);
                    double vai = f * (1.5 + 2.5 * s.nextDouble());
                    b.fita(Camada.LUZ, new Vec3[]{o.add(d.scale(vai)), o.add(d.scale(vai + 1.2 * some))}, new double[]{0.02, 0.06}, i % 3 == 0 ? 0xFFFFFF : cor, new double[]{0, some}, 0.4);
                    b.fita(Camada.COR, new Vec3[]{o.subtract(0, 0.5 * some, 0), o.add(0, 0.5 * some, 0)}, new double[]{0.035, 0.035}, 0xFFFFFF, new double[]{some, some}, 0.5);
                }
                b.orbe(Camada.LUZ, c.add(0, 1, 0), 2.2 * some, cor, 0.8 * some, 0);
                b.anel(Camada.LUZ, c.add(0, 0.1, 0), X, Z, 2.2 * f, 0.5, cor, 0.9 * some);
            }
            case EfeitoS2C.HAKI -> haki(b, c, r, f, semente);
            case EfeitoS2C.TONTO -> {
                double a = Math.min(1, tick / 5) * Mth.clamp((duracao - tick) / 12, 0, 1), larg = Math.max(0.35, e.dir().x * 0.6);
                Vec3 topo = c.add(0, e.dir().y + 0.25, 0);
                for (int i = 0; i < 5; i++) {
                    double g = i * 1.257 + b.t * 3.2;
                    estrela(b, topo.add(Math.cos(g) * larg, 0.06 * Math.sin(b.t * 5 + i), Math.sin(g) * larg), 0.13, 0xFFE04A, a);
                }
                if (((int) (b.t * 10) + e.entidade()) % 4 == 0) b.descarga(topo, c.add(0, e.dir().y * 0.3, 0).add(b.direita.scale(larg)), 0.5, 0.014, cor, 0.8 * a, semente);
            }
            case EfeitoS2C.TEMPO -> {
                if (tick < 26) Cargas.relogio(b, c.add(0, 0.4, 0), 2.2 + tick * 0.45, 1 + tick * 0.02, Math.max(0, 1 - tick / 26));
            }
            case EfeitoS2C.DOMINIO -> cortes(b, c, r * abertura(tick, duracao), tick < 16 ? 0 : 16);
            case EfeitoS2C.CORTE -> corte(b, c, r, f, cor, semente);
            default -> {
            }
        }
    }

    // ---------------------------------------------------------------- fogo negro

    private static void fogoNegro(Brilho b, Vec3 pes, double larg, double alto, double a, long semente) {
        if (a <= 0.01) return;
        b.orbe(Camada.LUZ, pes.add(0, alto * 0.35, 0), larg * 2.6, 0x7A20FF, 0.30 * a, 0);
        b.chamasEscuras(pes, alto, larg, 0x050008, 0x9A4CFF, a, semente);
    }

    // ---------------------------------------------------------------- gelo

    /** Bloco de gelo irregular em volta de quem foi congelado; racha no fim. */
    private static void bloco(Brilho b, Vec3 pes, double larg, double alto, double tick, int duracao, long semente) {
        double nasce = Math.min(1, tick / 5), a = Mth.clamp((duracao - tick) / 4, 0, 1);
        double m = larg * 0.5 + 0.28, h = (alto + 0.3) * nasce;
        RandomSource s = RandomSource.create(semente);
        final int lados = 7;
        Vec3[][] p = new Vec3[4][lados];
        double[] raio = {1.25, 1.05, 0.98, 0.55}, ys = {-0.02, 0.4, 0.8, 1.08};
        for (int i = 0; i < 4; i++) for (int k = 0; k < lados; k++) {
            double g = Mth.TWO_PI * (k + 0.35 * s.nextDouble()) / lados, d = m * raio[i] * (0.9 + 0.3 * s.nextDouble()) * 1.15;
            p[i][k] = pes.add(Math.cos(g) * d, h * ys[i] * (0.93 + 0.14 * s.nextDouble()), Math.sin(g) * d);
        }
        Vec3 topo = pes.add(0, h * 1.18, 0);
        for (int i = 0; i < 4; i++) for (int k = 0; k < lados; k++) {
            int j = (k + 1) % lados;
            Vec3 q1 = p[i][k], q2 = p[i][j], q3 = i == 3 ? topo : p[i + 1][j], q4 = i == 3 ? topo : p[i + 1][k];
            // Cada face reflete um tom de azul diferente, como gelo lapidado.
            double brilho = s.nextDouble();
            int cor = Brilho.misturar(0x6FCBF2, 0xEAFBFF, brilho);
            b.quad(Camada.COR, q1, (0.34 + 0.2 * brilho) * a, q2, (0.30 + 0.2 * brilho) * a, q3, (0.52 + 0.2 * brilho) * a, q4, (0.46 + 0.2 * brilho) * a, cor);
            b.fita(Camada.LUZ, new Vec3[]{q1, q4}, new double[]{0.025, 0.025}, 0xDFF8FF, new double[]{0.8 * a, 0.8 * a}, 0.3);
            b.fita(Camada.LUZ, new Vec3[]{q1, q2}, new double[]{0.018, 0.018}, 0xDFF8FF, new double[]{0.6 * a, 0.6 * a}, 0.3);
        }
        for (int i = 0; i < 7; i++) {
            double g = i * 0.9 + s.nextDouble();
            Vec3 raiz = pes.add(Math.cos(g) * m, 0, Math.sin(g) * m), fora = new Vec3(Math.cos(g), 0, Math.sin(g));
            double t = (0.5 + 0.6 * s.nextDouble()) * nasce;
            b.ponta(Camada.SOLIDO, raiz, raiz.add(0, t * 0.6, 0).add(fora.scale(0.25)), raiz.add(0, t, 0).add(fora.scale(0.55)), 0.16, 0x8FDCF8, 0xF4FDFF);
        }
        double pisca = Math.max(0, Math.sin(b.t * 1.7 + semente % 7));
        estrela(b, p[2][1], 0.35 * pisca, 0xFFFFFF, a * pisca);
        if (tick > duracao - 14) for (int i = 0; i < 5; i++) {
            Vec3 q = p[1][i];
            b.descarga(q, p[3][(i + 2) % lados], 0.3, 0.012, 0xFFFFFF, 0.9 * a, 5 + i);
        }
    }

    private static void estrela(Brilho b, Vec3 c, double r, int cor, double a) {
        if (r < 0.01) return;
        b.orbe(Camada.LUZ, c, r * 1.6, cor, 0.5 * a, 0);
        for (int i = 0; i < 2; i++) {
            Vec3 d = i == 0 ? b.direita : b.cima;
            b.fita(Camada.COR, new Vec3[]{c.subtract(d.scale(r)), c, c.add(d.scale(r))}, new double[]{0.003, r * 0.24, 0.003}, cor, new double[]{a, a, a}, 0.5);
        }
    }

    // ---------------------------------------------------------------- água

    private static void esplash(Brilho b, Vec3 c, double r, double f, long semente) {
        double abre = 1 - Math.pow(1 - f, 3), some = 1 - f;
        b.casca(Camada.COR, c, r * abre, 0x2E9BFF, 0.7 * some, 1.6);
        b.casca(Camada.LUZ, c, r * abre * 1.03, 0xBFEFFF, 0.9 * some, 2.2);
        b.anel(Camada.COR, c.add(0, 0.2, 0), X, Z, r * 1.5 * abre, 1.4, 0xE4F8FF, 0.85 * some);
        b.orbe(Camada.LUZ, c, r * 1.3 * some, 0x8FDCFF, 0.7 * some, 0);
        for (int i = 0; i < 34; i++) {
            RandomSource s = RandomSource.create(semente + i);
            Vec3 d = new Vec3(s.nextGaussian(), 0.7 + Math.abs(s.nextGaussian()), s.nextGaussian()).normalize().scale(r * (1.0 + 0.9 * s.nextDouble()));
            Vec3 q = c.add(d.scale(abre)).add(0, -r * 1.7 * f * f, 0), q2 = c.add(d.scale(abre * 0.86)).add(0, -r * 1.4 * f * f, 0);
            double g = 0.10 + 0.16 * s.nextDouble();
            b.fita(Camada.COR, new Vec3[]{q2, q}, new double[]{0.02, g}, i % 3 == 0 ? 0xFFFFFF : 0x6FC8FF, new double[]{0.2 * some, 0.95 * some}, 0.5);
            b.orbe(Camada.COR, q, g * 1.2, 0xDFF6FF, 0.9 * some, 0.4);
        }
    }

    // ---------------------------------------------------------------- Kirin

    private static void kirin(Brilho b, Vec3 alvo, double tick, int duracao) {
        double nuvem = Math.min(1, tick / 6) * Mth.clamp((duracao - tick) / 10, 0, 1), alto = 34;
        Vec3 ceu = alvo.add(0, alto, 0);
        for (int i = 0; i < 40; i++) {
            double g = i * 2.399 + b.t * 0.7, d = 19 * Math.sqrt(i / 40.0);
            b.orbe(Camada.COR, ceu.add(Math.cos(g) * d, 1.5 * Math.sin(i), Math.sin(g) * d), 6.5, i % 4 == 0 ? 0x3B4668 : 0x161A2C, 0.62 * nuvem, 0.1);
        }
        for (int i = 0; i < 7; i++) {
            double g = i * 0.9 + Math.floor(b.t * 8), d = 6 + i * 1.6;
            b.descarga(ceu.add(Math.cos(g) * d, -1, Math.sin(g) * d), ceu.add(Math.cos(g + 0.9) * d * 1.3, -2, Math.sin(g + 0.9) * d * 1.3), 4, 0.12, 0x9FCBFF, nuvem, i);
        }
        // A fera de raio mergulha do céu.
        double desce = Mth.clamp((tick - 5) / 7, 0, 1);
        if (tick >= 5 && tick < 17) {
            double fim = tick > 12 ? Mth.clamp((17 - tick) / 5, 0, 1) : 1;
            Vec3 cabeca = ceu.lerp(alvo.add(0, 2, 0), Math.pow(desce, 1.35));
            final int n = 20;
            Vec3[] p = new Vec3[n];
            for (int i = 0; i < n; i++) {
                double f = (double) i / (n - 1);
                p[i] = cabeca.lerp(ceu.add(3, 1, 2), f).add(Math.sin(f * 11 - b.t * 14) * 2.4 * f * (1 - f) * 3, 0, Math.cos(f * 9 - b.t * 12) * 2.4 * f * (1 - f) * 3);
            }
            Dragao.corpo(b, p, 1.9, Dragao.RAIO, fim);
            Dragao.cabeca(b, cabeca, p[0].subtract(p[1]).normalize(), 2.3, Dragao.RAIO, 0.95);
            for (int i = 0; i < 9; i++) b.descarga(p[2 * i], p[Math.min(n - 1, 2 * i + 2)].add(b.direita.scale(3 * Math.sin(i * 2.7 + Math.floor(b.t * 15)))), 3, 0.09, 0xAFD8FF, 0.9 * fim, i);
        }
        if (tick >= 11) {
            double a = Mth.clamp((duracao - tick) / (duracao - 12.0), 0, 1);
            for (int i = 0; i < 5; i++) {
                double g = i * 1.257;
                b.descarga(ceu.add(Math.cos(g) * 5, 0, Math.sin(g) * 5), alvo.add(Math.cos(g) * i * 0.35, 0, Math.sin(g) * i * 0.35), 7, (i == 0 ? 0.62 : 0.22) * a, 0x8FC4FF, a, 50 + i);
            }
            for (int i = 0; i < 10; i++) {
                double g = i * 0.628 + Math.floor(b.t * 7);
                b.descarga(alvo.add(0, 0.2, 0), alvo.add(Math.cos(g) * 8, 0.1, Math.sin(g) * 8), 1.8, 0.05, 0x8FC4FF, 0.9 * a, 70 + i);
            }
            b.orbe(Camada.LUZ, alvo.add(0, 1, 0), 12 * a, 0xCFE6FF, 0.9 * a, 0);
        }
    }

    // ---------------------------------------------------------------- Haki

    private static void haki(Brilho b, Vec3 c, double r, double f, long semente) {
        double abre = 1 - Math.pow(1 - f, 2.4), some = 1 - f, raio = r * abre;
        b.casca(Camada.COR, c, raio, 0x1A0006, 0.85 * some, 1.4);
        b.casca(Camada.LUZ, c, raio * 1.01, 0xFF1E3C, 0.9 * some, 2.0);
        for (int i = 0; i < 3; i++) b.anel(Camada.LUZ, c.add(0, -0.9, 0), X, Z, Math.max(0, raio - i * 1.8), 1.5, 0xFF2A44, 0.8 * some);
        // Raios negros com a borda vermelha, saindo de quem usou.
        for (int i = 0; i < 16; i++) {
            RandomSource s = RandomSource.create(semente + i);
            double g = i * 0.3927 + s.nextDouble() * 0.3, ini = raio * 0.25;
            Vec3 d = new Vec3(Math.cos(g), 0.5 * s.nextDouble() - 0.05, Math.sin(g));
            raioNegro(b, c.add(d.scale(ini)), c.add(d.scale(raio * (0.75 + 0.3 * s.nextDouble()))), raio * 0.16, 0.05 + 0.07 * some, some, semente + i);
        }
        b.orbe(Camada.LUZ, c, 4 * some, 0xFF4060, 0.8 * some, 0);
    }

    private static void raioNegro(Brilho b, Vec3 a, Vec3 z, double tremor, double grossura, double alfa, long semente) {
        RandomSource r = RandomSource.create(semente * 31 + (long) (b.t * 14));
        final int n = 9;
        Vec3[] p = new Vec3[n + 1];
        double[] larg = new double[n + 1];
        for (int i = 0; i <= n; i++) {
            double f = (double) i / n, s = tremor * Math.sin(Math.PI * f);
            p[i] = a.lerp(z, f).add((r.nextDouble() - 0.5) * s, (r.nextDouble() - 0.5) * s, (r.nextDouble() - 0.5) * s);
            larg[i] = grossura * (1 - 0.7 * f);
        }
        double[] um = Dragao.cheio(n + 1, alfa);
        b.fita(Camada.LUZ, p, Brilho.vezes(larg, 5), 0xFF1030, Brilho.vezes(um, 0.6), 0);
        b.fita(Camada.COR, p, Brilho.vezes(larg, 1.7), 0xE0122C, um, 0.6);
        b.fita(Camada.COR, p, larg, 0x080004, um, 0.8);
    }

    // ---------------------------------------------------------------- cortes

    /** Riscos brancos e pretos aparecendo por toda parte dentro do domínio. */
    private static void cortes(Brilho b, Vec3 c, double r, int quantos) {
        for (int i = 0; i < quantos; i++) {
            double vida = b.t * 6 + i * 0.37;
            RandomSource s = RandomSource.create(i * 7919L + (long) Math.floor(vida) * 104729L);
            double f = vida - Math.floor(vida), g = s.nextDouble() * Mth.TWO_PI, d = r * (0.15 + 0.7 * Math.sqrt(s.nextDouble()));
            Vec3 m = c.add(Math.cos(g) * d, 0.5 + s.nextDouble() * r * 0.45, Math.sin(g) * d);
            Vec3 dir = new Vec3(s.nextGaussian(), s.nextGaussian() * 0.8, s.nextGaussian()).normalize();
            risco(b, m, dir, 3 + s.nextDouble() * 5, f, 0xFFFFFF, 0.06);
        }
    }

    private static void corte(Brilho b, Vec3 c, double r, double f, int cor, long semente) {
        for (int i = 0; i < 2; i++) {
            RandomSource s = RandomSource.create(semente * 17 + i * 3L + 1);
            double g = s.nextDouble() * Math.PI;
            Vec3 dir = b.direita.scale(Math.cos(g)).add(b.cima.scale(Math.sin(g)));
            risco(b, c.add(b.direita.scale((s.nextDouble() - 0.5) * r * 0.3)), dir, r * 1.7, Mth.clamp(f * 1.3 - i * 0.2, 0, 1), cor, 0.05 + r * 0.012);
        }
    }

    /** Um talho: cresce de ponta a ponta e some afinando. */
    private static void risco(Brilho b, Vec3 m, Vec3 dir, double comp, double f, int cor, double grossura) {
        if (f <= 0 || f >= 1) return;
        double cresce = Math.min(1, f * 3.5), a = Mth.clamp((1 - f) * 1.8, 0, 1);
        Vec3 ini = m.subtract(dir.scale(comp / 2)), fim = ini.add(dir.scale(comp * cresce));
        Vec3[] p = {ini, ini.lerp(fim, 0.35), ini.lerp(fim, 0.7), fim};
        double[] l = {0.004, grossura, grossura * 0.9, 0.004}, um = {a, a, a, a};
        b.fita(Camada.LUZ, p, Brilho.vezes(l, 4), cor, Brilho.vezes(um, 0.45), 0);
        b.fita(Camada.COR, p, Brilho.vezes(l, 2.1), 0x050005, Brilho.vezes(um, 0.95), 0.6);
        b.fita(Camada.COR, p, l, cor, um, 0.7);
    }
}
