package br.com.gritodepoder.cliente.render;

import br.com.gritodepoder.cliente.render.Brilho.Camada;
import br.com.gritodepoder.entidade.GolpeSolto;
import net.minecraft.util.Mth;
import net.minecraft.world.phys.Vec3;

/** Golpes que já saíram da mão e voam sozinhos. */
final class DesenhoSoltos {
    private static final Vec3 X = new Vec3(1, 0, 0), Y = new Vec3(0, 1, 0), Z = new Vec3(0, 0, 1);

    private DesenhoSoltos() {
    }

    static void desenhar(Brilho b, GolpeSolto g, float pt) {
        Vec3 c = g.getPosition(pt).subtract(b.camera), v = g.getDeltaMovement();
        double r = g.raio(), nasce = Math.min(1, (g.tickCount + pt) / 4.0), morre = Mth.clamp((g.tipo().vida - g.tickCount - pt) / 12.0, 0, 1);
        switch (g.tipo()) {
            case GENKI_DAMA -> DesenhoPoderes.genkiDama(b, c, r, 1);
            case METEORO -> meteoro(b, c, espinha(b, g, pt), r * 1.6);
            case FOGO -> {
                cauda(b, espinha(b, g, pt), r * 0.95, 0xFF5A10, 0xFFB030);
                bolaDeFogo(b, c, r * nasce);
            }
            case LEIGAN, FENIX, EXCALIBUR, CRISTAL, CARDUME -> CenasEstrelas.solto(b, g, c, espinha(b, g, pt), r, nasce, morre);
            case DRAGAO, DRAGAO_NEGRO -> {
                boolean negro = g.tipo() == GolpeSolto.Tipo.DRAGAO_NEGRO;
                Dragao.Cores cores = negro ? CenasEstrelas.NEGRO : Dragao.AGUA;
                if (negro) cauda(b, espinha(b, g, pt), r * 1.7, 0x6A20C0, 0x12041E);
                Vec3[] p = espinha(b, g, pt);
                if (p.length > 1) ondular(b, p, r);
                Vec3 dir = p.length > 1 && p[0].distanceTo(p[1]) > 0.05 ? p[0].subtract(p[1]).normalize() : v.normalize();
                Dragao.corpo(b, p, r, cores, 1);
                Dragao.cabeca(b, p[0].add(dir.scale(r * 0.4)), dir, r, cores, 0.5 + 0.4 * Math.sin(b.t * 5));
            }
            case TORNADO -> tornado(b, c, r, Math.min(nasce, morre), g.getId());
            case GETSUGA -> meiaLua(b, c, v.normalize(), r, nasce * Math.min(1, morre * 2), 0x1E7BFF, 0x7FD8FF, 0xFFFFFF);
            case GETSUGA_PRETO -> meiaLua(b, c, v.normalize(), r, nasce * Math.min(1, morre * 2), 0xFF1828, 0x7A0010, 0x08000A);
            case HADOUKEN, KIENZAN, BIG_BANG, PETALAS, PUNHO, BIJUU, ESCUDO, REDOMA, NUVEM, ABISMO -> CenasNovas.solto(b, g, c, espinha(b, g, pt), r, nasce, morre, g.tickCount + pt);
            case VAZIO -> vazio(b, c, r * nasce * (0.3 + 0.7 * morre), 1);
        }
    }

    /** Posições por onde passou, da atual para a mais antiga, suavizadas entre os ticks. */
    private static Vec3[] espinha(Brilho b, GolpeSolto g, float pt) {
        Vec3[] q = g.rastro.toArray(Vec3[]::new);
        int n = q.length;
        if (n < 2) return new Vec3[]{g.getPosition(pt).subtract(b.camera)};
        Vec3[] p = new Vec3[n];
        p[0] = g.getPosition(pt).subtract(b.camera);
        for (int i = 1; i < n; i++) p[i] = q[n - 1 - i].lerp(q[n - i], pt).subtract(b.camera);
        return p;
    }

    private static void ondular(Brilho b, Vec3[] p, double r) {
        Vec3[] q = p.clone();
        for (int i = 1; i < p.length; i++) {
            Vec3 d = q[i - 1].subtract(q[Math.min(i + 1, q.length - 1)]), lado = d.cross(Y);
            if (lado.lengthSqr() < 1e-4) lado = b.direita;
            double f = Math.min(1, i / 5.0);
            p[i] = q[i].add(lado.normalize().scale(Math.sin(i * 0.62 - b.t * 7) * r * 0.75 * f)).add(0, Math.cos(i * 0.5 - b.t * 6) * r * 0.45 * f, 0);
        }
    }

    // ---------------------------------------------------------------- fogo

    static void cauda(Brilho b, Vec3[] p, double r, int fora, int dentro) {
        if (p.length < 2) return;
        double[] larg = new double[p.length], a = new double[p.length];
        for (int i = 0; i < p.length; i++) {
            double f = (double) i / (p.length - 1);
            larg[i] = r * (1 - 0.75 * f) * (1 + 0.12 * Math.sin(b.t * 30 - i));
            a[i] = Math.pow(1 - f, 1.3);
        }
        b.fita(Camada.LUZ, p, Brilho.vezes(larg, 2.0), fora, Brilho.vezes(a, 0.55), 0);
        b.fita(Camada.COR, p, larg, fora, Brilho.vezes(a, 0.85), 0.25);
        b.fita(Camada.COR, p, Brilho.vezes(larg, 0.6), dentro, Brilho.vezes(a, 0.9), 0.2);
    }

    static void bolaDeFogo(Brilho b, Vec3 c, double r) {
        if (r < 0.02) return;
        double pulso = 1 + 0.05 * Math.sin(b.t * 31);
        b.orbe(Camada.LUZ, c, r * 3.2 * pulso, 0xFF5A10, 0.55, 0);
        b.orbe(Camada.COR, c, r * 1.12 * pulso, 0xD8280A, 0.95, 0.72);
        linguas(b, c, r, 0xF2470C, 0xFFB43A, 15);
        b.orbe(Camada.COR, c, r * 0.86, 0xFF8A1E, 0.95, 0.35);
        b.orbe(Camada.COR, c, r * 0.6, 0xFFD75A, 0.95, 0.25);
        b.orbe(Camada.COR, c, r * 0.36, 0xFFFBE0, 0.95, 0.2);
        for (int i = 0; i < 6; i++) DesenhoPoderes.orbita(b, c, r * (0.9 + 0.04 * i), i * 1.1, i * 2.2, b.t * (1.3 + 0.3 * i), r * 0.10, 0xFFC45A, 0.8);
        b.casca(Camada.LUZ, c, r, 0xFF7A20, 0.8, 1.6);
    }

    /** Línguas de fogo saindo da beirada, no plano da tela. */
    private static void linguas(Brilho b, Vec3 c, double r, int fora, int dentro, int quantas) {
        for (int i = 0; i < quantas; i++) {
            double g = i * Mth.TWO_PI / quantas + 0.25 * Math.sin(b.t * 3 + i * 1.9), f = (b.t * 1.9 + i * 0.377) % 1;
            double longe = r * (1.05 + 0.65 * f);
            Vec3 d = b.direita.scale(Math.cos(g)).add(b.cima.scale(Math.sin(g))), l = b.direita.scale(-Math.sin(g)).add(b.cima.scale(Math.cos(g)));
            Vec3[] p = {c.add(d.scale(r * 0.7)), c.add(d.scale(longe * 0.85)).add(l.scale(r * 0.12)), c.add(d.scale(longe)).add(l.scale(r * 0.34)).add(0, r * 0.2 * f, 0)};
            double a = Math.sin(Math.PI * f);
            b.fita(Camada.COR, p, new double[]{r * 0.34, r * 0.22, 0.01}, fora, new double[]{a, a * 0.8, 0}, 0.35);
            b.fita(Camada.LUZ, p, new double[]{r * 0.2, r * 0.12, 0.01}, dentro, new double[]{a, a * 0.6, 0}, 0.1);
        }
    }

    private static void meteoro(Brilho b, Vec3 c, Vec3[] rastro, double r) {
        cauda(b, rastro, r * 1.25, 0xE03A08, 0xFFA52A);
        b.orbe(Camada.LUZ, c, r * 3.4, 0xFF5210, 0.6, 0);
        b.rocha(c, r, 0x93705A, 0xFF8A1E, b.t * 1.7, 5);
        linguas(b, c, r * 1.02, 0xF2470C, 0xFFB43A, 16);
        // Frente em brasa, onde o ar pega fogo.
        Vec3 d = rastro.length > 1 ? c.subtract(rastro[1]).normalize() : Y.scale(-1);
        b.orbe(Camada.LUZ, c.add(d.scale(r * 0.8)), r * 1.7, 0xFFC060, 0.75, 0);
    }

    // ---------------------------------------------------------------- vento

    private static void tornado(Brilho b, Vec3 c, double r, double forca, int semente) {
        final int aneis = 26;
        final double alto = 15 * forca;
        double[][] perfil = new double[aneis][];
        for (int i = 0; i < aneis; i++) {
            double h = (double) i / (aneis - 1);
            double raio = r * (0.22 + 0.25 * h + 0.95 * h * h);
            perfil[i] = new double[]{h * alto, raio, Math.sin(b.t * 1.6 + h * 4.2) * r * 0.55 * h, Math.cos(b.t * 1.3 + h * 3.6) * r * 0.5 * h};
        }
        // Parede de vento em faixas, girando mais depressa embaixo.
        final int lados = 36;
        for (int camada = 0; camada < 2; camada++) {
            double esc = camada == 0 ? 1 : 0.72;
            for (int i = 0; i + 1 < aneis; i++) for (int k = 0; k < lados; k++) {
                Vec3 p1 = parede(c, perfil[i], k, lados, esc), p2 = parede(c, perfil[i], k + 1, lados, esc), p3 = parede(c, perfil[i + 1], k + 1, lados, esc), p4 = parede(c, perfil[i + 1], k, lados, esc);
                double a1 = faixa(b.t, i, k, camada), a2 = faixa(b.t, i, k + 1, camada), a3 = faixa(b.t, i + 1, k + 1, camada), a4 = faixa(b.t, i + 1, k, camada);
                double some = forca * (1 - Math.pow((double) i / aneis, 5));
                b.quad(Camada.COR, p1, a1 * some, p2, a2 * some, p3, a3 * some, p4, a4 * some, Brilho.misturar(0xA08C72, camada == 0 ? 0xE2ECEB : 0x7E9296, Math.min(1, 0.25 + 3.0 * i / aneis)));
            }
        }
        // Fios de vento claros subindo em espiral.
        for (int s = 0; s < 7; s++) {
            final int n = 34;
            Vec3[] p = new Vec3[n];
            double[] larg = new double[n], a = new double[n];
            for (int i = 0; i < n; i++) {
                double h = (double) i / (n - 1), x = h * (aneis - 1);
                int j = Math.min(aneis - 2, (int) x);
                double f = x - j, raio = Mth.lerp(f, perfil[j][1], perfil[j + 1][1]) * 1.06;
                double g = h * 9 - b.t * 9 + s * 0.9;
                p[i] = c.add(Mth.lerp(f, perfil[j][2], perfil[j + 1][2]) + Math.cos(g) * raio, h * alto, Mth.lerp(f, perfil[j][3], perfil[j + 1][3]) + Math.sin(g) * raio);
                larg[i] = 0.05 + 0.16 * h;
                a[i] = 0.85 * forca * Math.sin(Math.PI * Math.min(1, h * 0.95 + 0.05));
            }
            b.fita(Camada.COR, p, larg, 0xFFFFFF, a, 0.4);
        }
        // Poeira arrastada no pé.
        for (int i = 0; i < 34; i++) {
            double g = i * 2.399 - b.t * 6, f = (b.t * 0.9 + i * 0.137) % 1, d = r * (0.3 + 1.5 * f);
            b.orbe(Camada.COR, c.add(Math.cos(g) * d, 0.35 + f * 1.6, Math.sin(g) * d), 0.8 + 1.3 * f, 0xBFAE94, 0.5 * forca * Math.sin(Math.PI * f), 0);
        }
    }

    private static Vec3 parede(Vec3 c, double[] q, int k, int lados, double esc) {
        double g = Mth.TWO_PI * k / lados;
        return c.add(q[2] + Math.cos(g) * q[1] * esc, q[0], q[3] + Math.sin(g) * q[1] * esc);
    }

    private static double faixa(double t, int i, int k, int camada) {
        double g = k * Mth.TWO_PI / 36;
        double v = 0.5 + 0.5 * Math.sin(g * 3 + t * (11 - i * 0.15) + i * 0.55 + camada * 1.7) * Math.sin(g * 2 - i * 0.8 + t * 7);
        return (camada == 0 ? 0.16 : 0.34) + 0.55 * v;
    }

    // ---------------------------------------------------------------- cortes e vazio

    /** Corte em pé, com a barriga para a frente. */
    static void meiaLua(Brilho b, Vec3 c, Vec3 dir, double r, double alfa, int fora, int meio, int dentro) {
        if (alfa <= 0.01) return;
        final int n = 25;
        Vec3 lado = dir.cross(Math.abs(dir.y) > 0.97 ? X : Y).normalize(), alto = lado.cross(dir);
        // Um pouco deitado, como um golpe de espada de verdade.
        alto = alto.scale(0.96).add(lado.scale(0.28));
        Vec3[] p = new Vec3[n];
        double[] larg = new double[n], a = Dragao.cheio(n, alfa);
        for (int i = 0; i < n; i++) {
            double g = Mth.lerp((double) i / (n - 1), -1.45, 1.45);
            p[i] = c.add(alto.scale(Math.sin(g) * r)).add(dir.scale((Math.cos(g) - 0.75) * r * 0.95));
            larg[i] = r * 0.34 * Math.pow(Math.cos(g * 1.06), 0.8) + 0.01;
        }
        // A luz é somada por cima de tudo; num miolo preto ela precisa ser fraca, senão ele fica vermelho.
        boolean escuro = (dentro >> 16 & 255) < 64;
        b.fita(Camada.LUZ, p, Brilho.vezes(larg, 3.2), fora, Brilho.vezes(a, escuro ? 0.16 : 0.55), 0);
        b.fita(Camada.COR, p, Brilho.vezes(larg, escuro ? 1.9 : 1.35), fora, Brilho.vezes(a, 0.95), 0.4);
        b.fita(Camada.COR, p, Brilho.vezes(larg, escuro ? 1.25 : 1), meio, a, 0.45);
        b.fita(Camada.COR, p, Brilho.vezes(larg, escuro ? 1.05 : 0.62), dentro, a, escuro ? 0.75 : 0.5);
        // Farrapos de energia soltando para trás.
        for (int i = 0; i < 12; i++) {
            int k = 2 + (i * 7) % (n - 4);
            double f = (b.t * 3 + i * 0.29) % 1;
            Vec3 q = p[k].subtract(dir.scale(r * 1.5 * f));
            b.fita(Camada.LUZ, new Vec3[]{p[k].subtract(dir.scale(r * 0.4 * f)), q}, new double[]{r * 0.13 * (1 - f), 0.01}, fora, new double[]{alfa * (1 - f), 0}, 0.2);
        }
    }

    static void vazio(Brilho b, Vec3 c, double r, double alfa) {
        if (r < 0.02) return;
        double pulso = 1 + 0.04 * Math.sin(b.t * 37);
        b.orbe(Camada.LUZ, c, r * 3.6 * pulso, 0x8A20FF, 0.6 * alfa, 0);
        b.orbe(Camada.COR, c, r * 1.1 * pulso, 0x5A0FC0, 0.95 * alfa, 0.8);
        b.orbe(Camada.COR, c, r * 0.86, 0xA544FF, 0.9 * alfa, 0.4);
        b.orbe(Camada.COR, c, r * 0.52, 0xF6E4FF, 0.95 * alfa, 0.3);
        b.casca(Camada.LUZ, c, r * 1.04, 0xD9A0FF, alfa, 1.8);
        for (int i = 0; i < 9; i++) DesenhoPoderes.orbita(b, c, r * (0.85 + 0.05 * i), i * 0.8, i * 1.9, b.t * (1.8 + 0.4 * i), r * 0.07, i % 3 == 0 ? 0x7FA8FF : i % 3 == 1 ? 0xFF7FA0 : 0xF0D0FF, 0.9 * alfa);
        for (int i = 0; i < 9; i++) {
            Vec3 d = Brilho.esf(Math.sin(i * 1.7 + Math.floor(b.t * 9)), i * 2.399 + Math.floor(b.t * 13));
            b.descarga(c.add(d.scale(r * 0.8)), c.add(d.scale(r * (1.6 + (i % 3) * 0.35))), r * 0.5, r * 0.028, 0xC98BFF, 0.9 * alfa, i * 13L);
        }
        b.pontas(c, r * 2.7, 18, 0xB860FF, 0.35 * alfa, b.t * 0.5, 31);
    }
}
