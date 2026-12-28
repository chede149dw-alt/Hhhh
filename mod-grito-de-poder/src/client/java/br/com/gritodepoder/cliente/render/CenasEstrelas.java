package br.com.gritodepoder.cliente.render;

import br.com.gritodepoder.cliente.VisaoLutador;
import br.com.gritodepoder.cliente.render.Brilho.Camada;
import br.com.gritodepoder.cliente.render.gigante.Armadura;
import br.com.gritodepoder.entidade.GolpeSolto;
import br.com.gritodepoder.poder.Constelacao;
import br.com.gritodepoder.poder.Poder;
import br.com.gritodepoder.rede.EfeitoS2C;
import net.minecraft.util.Mth;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.phys.Vec3;

/** Desenho dos golpes da versão 0.3 e do chamado das armaduras. */
final class CenasEstrelas {
    private static final Vec3 X = new Vec3(1, 0, 0), Y = new Vec3(0, 1, 0), Z = new Vec3(0, 0, 1);
    private static final int OURO = 0xFFCB45, PALIDO = 0xFFF3C4;
    private static final Dragao.Cores VERDE = new Dragao.Cores(0x1E9C5A, 0xB8FFD0, 0x0C5A34, 0xF0FFF4, 0xFFE76A);
    static final Dragao.Cores NEGRO = new Dragao.Cores(0x160A24, 0x5A2A8C, 0x07030E, 0xB870FF, 0xFF3A5A);
    private static final double CEU = 20;

    private CenasEstrelas() {
    }

    static int duracao(byte tipo) {
        return switch (tipo) {
            case EfeitoS2C.FEIXE -> 12;
            case EfeitoS2C.RAJADA -> 9;
            default -> 30;
        };
    }

    private static double[] n(double... v) {
        return v;
    }

    static void desenhar(Brilho b, EfeitoS2C e, Vec3 c, double tick, int duracao, long semente) {
        double f = Math.min(1, tick / duracao), some = 1 - f, r = e.tamanho(), a = Math.min(1, tick / 6) * Mth.clamp((duracao - tick) / 8, 0, 1);
        int cor = e.cor();
        switch (e.tipo()) {
            case EfeitoS2C.FEIXE -> {
                Vec3 z = c.add(e.dir()), m = c.lerp(z, 0.5);
                double g = r * (0.4 + 0.6 * some);
                b.fita(Camada.LUZ, new Vec3[]{c, m, z}, n(g * 3, g * 3, g * 3), cor, n(0.5 * some, 0.5 * some, 0.5 * some), 0);
                b.fita(Camada.COR, new Vec3[]{c, m, z}, n(g, g, g), cor, n(some, some, some), 0.4);
                b.fita(Camada.COR, new Vec3[]{c, m, z}, n(g * 0.45, g * 0.45, g * 0.45), 0xFFFFFF, n(some, some, some), 0.5);
                b.orbe(Camada.LUZ, z, g * 5, cor, some, 0.1);
            }
            case EfeitoS2C.RAJADA -> {
                Vec3 d = e.dir().normalize(), ex = d.cross(Math.abs(d.y) > 0.9 ? X : Y).normalize(), ey = d.cross(ex);
                for (int i = 0; i < 12; i++) {
                    double g = i * 2.399 + semente % 7, l = Math.sqrt((i + 0.5) / 12) * 0.42, ini = f * r * (0.7 + 0.3 * ((i * 0.618) % 1));
                    Vec3 v = d.add(ex.scale(Math.cos(g) * l)).add(ey.scale(Math.sin(g) * l)).normalize(), p = c.add(ex.scale(Math.cos(g) * 0.5)).add(ey.scale(Math.sin(g) * 0.4)).add(v.scale(ini));
                    b.fita(Camada.LUZ, new Vec3[]{p.subtract(v.scale(Math.min(ini, r * 0.22))), p}, n(0.02, 0.16), cor, n(0, some), 0.2);
                    // Punho de luz na ponta do risco.
                    b.orbe(Camada.COR, p, 0.2, Brilho.clarear(cor, 0.4), some, 0.6);
                    b.orbe(Camada.LUZ, p, 0.55, cor, 0.8 * some, 0);
                }
            }
            case EfeitoS2C.CORRENTES -> {
                double vai = Math.min(1, tick / 5), tudo = e.dir().length();
                Vec3 d = e.dir().normalize(), ex = d.cross(Math.abs(d.y) > 0.9 ? X : Y).normalize(), ey = d.cross(ex);
                int elos = (int) Math.min(70, tudo * vai / 0.34);
                double al = Mth.clamp((duracao - tick) / 8, 0, 1);
                for (int i = 0; i < elos; i++) {
                    double q = (double) i / Math.max(1, (int) (tudo / 0.34)), barriga = Math.sin(Math.PI * q) * (0.5 * Math.sin(b.t * 5) * Math.max(0, 1 - tick / 20) - 0.25);
                    b.anel(Camada.COR, c.add(d.scale(i * 0.34)).add(0, barriga, 0), d, i % 2 == 0 ? ex : ey, 0.2, 0.09, i % 2 == 0 ? 0xF4E0F0 : cor, al);
                }
                b.fita(Camada.LUZ, new Vec3[]{c, c.add(d.scale(tudo * vai * 0.5)).add(0, -0.25, 0), c.add(d.scale(tudo * vai))}, n(0.3, 0.3, 0.3), cor, n(0.35 * al, 0.35 * al, 0.35 * al), 0);
                Vec3 fim = c.add(e.dir());
                if (vai >= 1) for (int k = 0; k < 3; k++) for (int i = 0; i < 16; i++) {
                    double g = i * Mth.TWO_PI / 16 + b.t * (k % 2 == 0 ? 1.4 : -1.4);
                    Vec3 t = new Vec3(-Math.sin(g), 0, Math.cos(g));
                    b.anel(Camada.COR, fim.add(Math.cos(g) * 0.85, (k - 1) * 0.5, Math.sin(g) * 0.85), t, i % 2 == 0 ? Y : new Vec3(Math.cos(g), 0, Math.sin(g)), 0.19, 0.08, cor, al);
                }
            }
            case EfeitoS2C.DIMENSAO -> {
                double s = r * a;
                Vec3 n = c.normalize();
                b.orbe(Camada.LUZ, c, s * 2, cor, 0.6, 0);
                b.orbe(Camada.COR, c, s * 1.08, 0x05030F, 1, 0.9);
                // Lascas de vidro na beirada e um giro de estrelas lá dentro.
                for (int i = 0; i < 14; i++) {
                    double g = i * 0.4488 + 0.1 * Math.sin(b.t + i), l = s * (1.15 + 0.35 * ((i * 0.618) % 1));
                    Vec3 d = b.direita.scale(Math.cos(g)).add(b.cima.scale(Math.sin(g)));
                    b.fita(Camada.COR, new Vec3[]{c.add(d.scale(s * 0.9)), c.add(d.scale(l))}, n(s * 0.12, 0.01), i % 2 == 0 ? 0xD8CCFF : cor, n(a, a), 0.7);
                }
                for (int i = 0; i < 70; i++) {
                    double q = Math.sqrt((i + 0.5) / 70), g = i * 2.399 + b.t * 2.2 / (0.3 + q);
                    b.orbe(Camada.LUZ, c.add(b.direita.scale(Math.cos(g) * q * s)).add(b.cima.scale(Math.sin(g) * q * s)).subtract(n.scale(0.1)), 0.06 + 0.1 * ((i * 0.377) % 1), i % 4 == 0 ? 0xFFD0F0 : 0xD0DCFF, a, 0.3);
                }
                b.sucao(c, s * 2.6, 40, cor, 0.8 * a, 1.2, 0.08);
            }
            case EfeitoS2C.GALAXIA -> {
                double fecha = r * (1.25 - f), br = Math.min(1, tick / 8);
                Vec3 ex = new Vec3(1, 0.35, 0).normalize(), ey = new Vec3(0, -0.25, 1).normalize();
                for (int i = 0; i < 230; i++) {
                    double q = Math.sqrt((i + 0.5) / 230), g = (i % 3) * 2.094 + q * 5.5 + b.t * (1.5 + 4 * f) + 0.25 * Math.sin(i * 7.7);
                    Vec3 p = c.add(ex.scale(Math.cos(g) * q * fecha)).add(ey.scale(Math.sin(g) * q * fecha));
                    b.orbe(Camada.LUZ, p, 0.1 + 0.16 * (1 - q), q < 0.25 ? 0xFFF0C8 : i % 3 == 0 ? 0xFF9AD0 : i % 3 == 1 ? 0x9AB8FF : cor, 0.75 * br, 0.1);
                }
                for (int i = 0; i < 5; i++) {
                    double g = i * 1.256 + b.t * (1.2 + 2 * f), d = fecha * (0.55 + 0.12 * i);
                    Vec3 p = c.add(ex.scale(Math.cos(g) * d)).add(ey.scale(Math.sin(g) * d));
                    int t = new int[]{0xE07840, 0x5A9CE0, 0xD8C080, 0x8AE0B8, 0xB070D8}[i];
                    b.orbe(Camada.COR, p, 0.4 + 0.12 * i, t, br, 0.75);
                    b.casca(Camada.LUZ, p, 0.44 + 0.12 * i, Brilho.clarear(t, 0.5), br, 2);
                    if (i == 2) b.anel(Camada.COR, p, ex, new Vec3(0, 0.4, 1).normalize(), 1.1, 0.25, 0xF0E0B0, br);
                }
                b.orbe(Camada.LUZ, c, r * (0.22 + 0.3 * f * f), 0xFFE0B0, 0.75 * br, 0);
            }
            case EfeitoS2C.SUBIDA -> {
                double sobe = Math.min(1, f * 1.8);
                for (int k = 0; k < 3; k++) {
                    final int q = 26;
                    Vec3[] p = new Vec3[q];
                    double[] l = new double[q], al = new double[q];
                    for (int i = 0; i < q; i++) {
                        double h = (double) i / (q - 1), g = h * 11 - b.t * 14 + k * 2.094, d = 0.7 + 0.9 * h;
                        p[i] = c.add(Math.cos(g) * d, h * r * sobe, Math.sin(g) * d);
                        l[i] = 0.12 + 0.2 * Math.sin(Math.PI * h);
                        al[i] = some * Math.sin(Math.PI * Math.min(1, h + 0.1));
                    }
                    b.fita(Camada.LUZ, p, Brilho.vezes(l, 2.6), cor, Brilho.vezes(al, 0.5), 0);
                    b.fita(Camada.COR, p, l, k == 0 ? 0xFFFFFF : Brilho.clarear(cor, 0.3 * k), al, 0.4);
                }
                b.anel(Camada.LUZ, c.add(0, 0.1, 0), X, Z, 1 + 4 * f, 0.6, cor, some);
            }
            case EfeitoS2C.AREIA -> {
                double larg = e.dir().x * 0.5, alto = e.dir().y, fecha = Math.min(1, tick / 14), aperta = tick > duracao - 12 ? 0.75 : 1;
                Vec3 m = c.add(0, alto * 0.5, 0);
                for (int i = 0; i < 110; i++) {
                    double k = 1 - 2 * (i + 0.5) / 110, l = Math.sqrt(1 - k * k), g = i * 2.399 + b.t * 2 * (1 - fecha) + 0.02 * b.t * (i % 5);
                    double raio = (larg + 0.45 + 3 * (1 - fecha)) * aperta;
                    if ((i + 0.5) / 110 > fecha + 0.15) continue;
                    b.orbe(Camada.COR, m.add(Math.cos(g) * l * raio, -k * (alto * 0.5 + 0.45) * aperta, Math.sin(g) * l * raio), 0.34, Brilho.misturar(0xB88C4A, 0xE8C88A, (i * 0.618) % 1), Math.min(1, (duracao - tick) / 4), 0.65);
                }
                for (int i = 0; i < 24; i++) {
                    double g = i * 2.399 + b.t * 5, q = (b.t * 0.9 + i * 0.377) % 1;
                    b.fita(Camada.COR, new Vec3[]{c.add(Math.cos(g) * (1.6 - q), q * alto, Math.sin(g) * (1.6 - q)), c.add(Math.cos(g - 0.4) * (1.7 - q), q * alto - 0.1, Math.sin(g - 0.4) * (1.7 - q))}, n(0.07, 0.01), cor, n(0.9 * (1 - q), 0), 0.4);
                }
            }
            case EfeitoS2C.TRIGRAMA -> {
                Vec3 chao = c.add(0, 0.05, 0);
                b.disco(Camada.COR, chao, r * Math.min(1, tick / 8), 0x081828, 0.5 * a, 0.2);
                for (int k = 0; k < 3; k++) b.anel(Camada.LUZ, chao, X, Z, r * (0.35 + 0.32 * k) * Math.min(1, tick / 8), 0.14, cor, a);
                for (int i = 0; i < 8; i++) {
                    double g = i * Math.PI / 4 + 0.15 * b.t;
                    Vec3 d = new Vec3(Math.cos(g), 0, Math.sin(g)), l = new Vec3(-d.z, 0, d.x);
                    for (int k = 0; k < 3; k++) {
                        Vec3 m = chao.add(d.scale(r * (0.74 + 0.07 * k)));
                        // Traço inteiro ou partido, conforme o bit: são os oito desenhos possíveis com três linhas.
                        if ((i >> k & 1) == 0) b.fita(Camada.LUZ, new Vec3[]{m.subtract(l.scale(0.55)), m.add(l.scale(0.55))}, n(0.1, 0.1), 0xE8F6FF, n(a, a), 0.5);
                        else for (int s = -1; s <= 1; s += 2) b.fita(Camada.LUZ, new Vec3[]{m.add(l.scale(0.14 * s)), m.add(l.scale(0.55 * s))}, n(0.1, 0.1), 0xE8F6FF, n(a, a), 0.5);
                    }
                }
            }
            case EfeitoS2C.DRAGAO_SOBE -> {
                final int q = 30;
                double cabeca = Math.min(1.15, f * 1.5) * r;
                Vec3[] p = new Vec3[q];
                for (int i = 0; i < q; i++) {
                    double h = Math.max(-0.5, cabeca - i * 0.42), g = h * 0.75 - b.t * 1.5, d = 1.1 + 0.09 * h;
                    p[i] = c.add(Math.cos(g) * d, h, Math.sin(g) * d);
                }
                double al = Mth.clamp((duracao - tick) / 10, 0, 1);
                Dragao.corpo(b, p, 0.75, VERDE, al);
                Vec3 dir = p[0].subtract(p[1]);
                if (al > 0.5 && dir.lengthSqr() > 1e-4) Dragao.cabeca(b, p[0].add(dir.normalize().scale(0.4)), dir.normalize(), 0.85, VERDE, 0.7);
                b.orbe(Camada.LUZ, p[0], 4, cor, 0.5 * al, 0);
                for (int i = 0; i < 4; i++) b.anel(Camada.LUZ, c.add(0, 0.2 + i * 2.2, 0), X, Z, 2 + 2 * f + i * 0.4, 0.5, cor, 0.6 * some);
            }
            case EfeitoS2C.QUADRADO -> {
                double h = 26, br = tick < 4 ? tick / 4 : Math.pow(1 - (tick - 4) / (duracao - 4), 0.8);
                for (int k = 0; k < 2; k++) {
                    double q = r * (1 - 0.25 * k);
                    Vec3[] v = {c.add(-q, -4, -q), c.add(q, -4, -q), c.add(q, -4, q), c.add(-q, -4, q)};
                    for (int i = 0; i < 4; i++) {
                        Vec3 x = v[i], y = v[(i + 1) % 4];
                        b.quad(Camada.LUZ, x, 0.75 * br, y, 0.75 * br, y.add(0, h, 0), 0, x.add(0, h, 0), 0, k == 0 ? cor : 0xFFFFFF);
                    }
                }
                Vec3 g = c.add(0, 0.1, 0);
                b.quad(Camada.LUZ, g.add(-r, 0, -r), br, g.add(r, 0, -r), br, g.add(r, 0, r), br, g.add(-r, 0, r), br, 0xFFFFFF);
                for (int i = 0; i < 3; i++) {
                    double q = r * (1 + (0.25 + 0.2 * i) * f);
                    for (int k = 0; k < 4; k++) {
                        double s = k < 2 ? -1 : 1;
                        Vec3 x = k % 2 == 0 ? g.add(-q, i, s * q) : g.add(s * q, i, -q), y = k % 2 == 0 ? g.add(q, i, s * q) : g.add(s * q, i, q);
                        b.fita(Camada.LUZ, new Vec3[]{x, y}, n(0.25, 0.25), cor, n(br, br), 0.4);
                    }
                }
            }
            default -> {
            }
        }
    }

    // ---------------------------------------------------------------- golpes soltos

    static void solto(Brilho b, GolpeSolto g, Vec3 c, Vec3[] rastro, double r, double nasce, double morre) {
        Vec3 v = g.getDeltaMovement(), frente = v.lengthSqr() < 1e-4 ? X : v.normalize();
        switch (g.tipo()) {
            case LEIGAN -> {
                int cor = Poder.LEIGAN.cor;
                double p = r * nasce;
                DesenhoSoltos.cauda(b, rastro, p * 1.1, cor, 0xFFFFFF);
                b.orbe(Camada.LUZ, c, p * 5, cor, 0.7, 0);
                b.orbe(Camada.COR, c, p, 0xFFFFFF, 1, 0.6);
                Vec3 ex = frente.cross(Math.abs(frente.y) > 0.9 ? X : Y).normalize(), ey = frente.cross(ex);
                for (int i = 0; i < 3; i++) b.anel(Camada.LUZ, c.subtract(frente.scale(i * 0.9)), ex, ey, p * (1.5 + 0.5 * i), 0.18, cor, 0.8 - 0.2 * i);
            }
            case EXCALIBUR -> DesenhoSoltos.meiaLua(b, c, frente, r, nasce * Math.min(1, morre * 2), 0xFFB82E, 0xFFE07A, 0xFFFFFF);
            case FENIX -> fenix(b, c, frente, rastro, r * nasce);
            case CARDUME -> CenasSignos.cardume(b, g, c, r, Math.min(nasce, morre));
            case CRISTAL -> cristal(b, g, c, r, nasce, morre);
            default -> {
            }
        }
    }

    /** Ave de fogo: corpo comprido, asas de penas batendo e cauda de labaredas. */
    private static void fenix(Brilho b, Vec3 c, Vec3 frente, Vec3[] rastro, double r) {
        Vec3 lado = frente.cross(Math.abs(frente.y) > 0.95 ? X : Y).normalize(), cima = lado.cross(frente).normalize();
        double bate = Math.sin(b.t * 11);
        DesenhoSoltos.cauda(b, rastro, r * 0.8, 0xFF4A10, 0xFFC040);
        b.orbe(Camada.LUZ, c, r * 3.4, 0xFF6A1A, 0.5, 0);
        Vec3 cabeca = c.add(frente.scale(r * 1.25)).add(cima.scale(r * 0.3));
        b.fita(Camada.COR, new Vec3[]{c.subtract(frente.scale(r)), c, cabeca}, n(r * 0.18, r * 0.5, r * 0.24), 0xFF7A1E, n(0.9, 1, 1), 0.6);
        b.fita(Camada.COR, new Vec3[]{c.subtract(frente.scale(r * 0.6)), c, cabeca}, n(0.02, r * 0.24, r * 0.12), 0xFFF0B0, n(0.9, 1, 1), 0.4);
        b.orbe(Camada.COR, cabeca, r * 0.28, 0xFFD060, 1, 0.6);
        b.ponta(Camada.COR, cabeca.add(frente.scale(r * 0.15)), cabeca.add(frente.scale(r * 0.4)), cabeca.add(frente.scale(r * 0.62)).add(cima.scale(-r * 0.12)), r * 0.1, 0xFFE8A0, 0xFFFFFF);
        for (int s = -1; s <= 1; s += 2) {
            b.orbe(Camada.COR, cabeca.add(frente.scale(r * 0.12)).add(lado.scale(s * r * 0.17)).add(cima.scale(r * 0.08)), r * 0.05, 0xFFFFFF, 1, 0.8);
            for (int i = 0; i < 9; i++) {
                double q = i / 8.0, l = r * (1.1 + 1.7 * Math.sin(Math.PI * (0.25 + 0.6 * q)));
                Vec3 raiz = c.add(frente.scale(r * (0.45 - 0.9 * q))).add(lado.scale(s * r * 0.25));
                Vec3 d = lado.scale(s * (1 - 0.35 * q)).add(cima.scale(0.75 * bate * (1 - 0.3 * q) + 0.2)).subtract(frente.scale(0.25 + 0.9 * q)).normalize();
                Vec3 ponta = raiz.add(d.scale(l));
                b.fita(Camada.COR, new Vec3[]{raiz, raiz.lerp(ponta, 0.5).add(cima.scale(r * 0.18)), ponta}, n(r * 0.16, r * 0.2, 0.01), i % 2 == 0 ? 0xFF5A14 : 0xFF8A24, n(1, 0.95, 0.4), 0.5);
                b.fita(Camada.LUZ, new Vec3[]{raiz, ponta}, n(r * 0.09, 0.01), 0xFFE080, n(0.8, 0), 0.2);
            }
        }
        for (int i = -2; i <= 2; i++) {
            Vec3 raiz = c.subtract(frente.scale(r * 0.9)), d = raiz.subtract(frente.scale(r * 2.6)).add(lado.scale(i * r * 0.55)).add(cima.scale(r * 0.35 * Math.sin(b.t * 9 + i)));
            b.fita(Camada.COR, new Vec3[]{raiz, raiz.lerp(d, 0.5).add(cima.scale(r * 0.2)), d}, n(r * 0.14, r * 0.17, 0.02), i % 2 == 0 ? 0xFFB030 : 0xFF5A14, n(1, 0.9, 0), 0.4);
        }
    }

    /** Parede de prismas hexagonais: arestas acesas e reflexos que correm por dentro. */
    private static void cristal(Brilho b, GolpeSolto g, Vec3 c, double r, double nasce, double morre) {
        Vec3 n = Vec3.directionFromRotation(0, g.getYRot()), u = n.cross(Y).normalize();
        double al = Math.min(nasce, morre), lado = 0.78;
        int cor = Poder.MURALHA_DE_CRISTAL.cor;
        b.orbe(Camada.LUZ, c, r * 1.7, cor, 0.16 * al, 0);
        for (int i = -4; i <= 4; i++) for (int k = -4; k <= 4; k++) {
            double x = i * lado * 1.5, y = (k + (i & 1) * 0.5) * lado * 1.732;
            double q = Math.hypot(x, y);
            if (q > r + 0.3 || y < -2.6) continue;
            // Cresce do centro para as bordas; cada prisma com a sua espessura.
            double cresce = Mth.clamp((g.tickCount - q * 1.2) / 4, 0, 1), sai = 0.12 + 0.3 * (((i * 7 + k * 13) % 5 + 5) % 5) / 4.0;
            if (cresce <= 0) continue;
            Vec3 m = c.add(u.scale(x)).add(0, y, 0), topo = m.add(n.scale(sai));
            double luz = 0.5 + 0.5 * Math.sin(b.t * 2.4 + x * 1.1 + y * 0.8), pf = Math.pow(luz, 6);
            for (int h = 0; h < 6; h++) {
                double a1 = h * Math.PI / 3, a2 = a1 + Math.PI / 3, t = lado * 0.97 * cresce;
                Vec3 p1 = u.scale(Math.cos(a1) * t).add(0, Math.sin(a1) * t, 0), p2 = u.scale(Math.cos(a2) * t).add(0, Math.sin(a2) * t, 0);
                Vec3 q1 = p1.scale(0.72), q2 = p2.scale(0.72);
                int tom = Brilho.misturar(0x6AB8E8, 0xF4FCFF, 0.5 + 0.5 * Math.sin(a1 + 0.9));
                b.quad(Camada.COR, m.add(p1), 0.5 * al, m.add(p2), 0.5 * al, topo.add(q2), 0.5 * al, topo.add(q1), 0.5 * al, tom);
                b.quad(Camada.COR, topo, (0.24 + 0.4 * pf) * al, topo.add(q1), 0.2 * al, topo.add(q2), 0.2 * al, topo, (0.24 + 0.4 * pf) * al, 0xE4F6FF);
                b.fita(Camada.LUZ, new Vec3[]{m.add(p1), m.add(p2)}, n(0.05, 0.05), cor, n(0.75 * al, 0.75 * al), 0.4);
                b.fita(Camada.LUZ, new Vec3[]{topo.add(q1), topo.add(q2)}, n(0.025, 0.025), 0xFFFFFF, n(0.8 * al, 0.8 * al), 0.4);
            }
        }
    }

    // ---------------------------------------------------------------- armaduras

    private static Vec3[] eixos(Player p, float pt) {
        double g = Math.toRadians(Mth.rotLerp(pt, p.yBodyRotO, p.yBodyRot));
        Vec3 f = new Vec3(-Math.sin(g), 0, Math.cos(g));
        // Esquerda de quem veste: é para lá que cresce o x do desenho das estrelas.
        return new Vec3[]{f, new Vec3(f.z, 0, -f.x)};
    }

    static void estrela(Brilho b, Vec3 c, double r, int cor, double al) {
        b.orbe(Camada.LUZ, c, r * 2.2, cor, 0.75 * al, 0);
        b.orbe(Camada.COR, c, r * 0.42, 0xFFFFFF, al, 0.5);
        for (int i = 0; i < 4; i++) {
            double g = i * Math.PI / 2;
            Vec3 d = b.direita.scale(Math.cos(g)).add(b.cima.scale(Math.sin(g)));
            b.fita(Camada.LUZ, new Vec3[]{c, c.add(d.scale(r * 2.6))}, n(r * 0.24, 0.005), PALIDO, n(al, 0), 0.3);
        }
    }

    /** As estrelas acendem na ordem e a linha corre de uma para a outra. {@code quanto} vai de 0 a 1. */
    private static void constelacao(Brilho b, Constelacao k, Vec3 c, Vec3 ex, Vec3 ey, double larg, double alto, double quanto, double tam, double al) {
        int n = k.estrelas.length;
        Vec3[] p = new Vec3[n];
        for (int i = 0; i < n; i++) p[i] = c.add(ex.scale(k.estrelas[i][0] * larg)).add(ey.scale(k.estrelas[i][1] * alto));
        double passo = quanto * (n + 1);
        for (int[] l : k.linhas) {
            double f = Mth.clamp(passo - Math.max(l[0], l[1]), 0, 1);
            if (f <= 0) continue;
            Vec3 z = p[l[0]].lerp(p[l[1]], f);
            b.fita(Camada.LUZ, new Vec3[]{p[l[0]], z}, n(tam * 0.45, tam * 0.45), k.poder.cor, n(0.5 * al, 0.5 * al), 0);
            b.fita(Camada.LUZ, new Vec3[]{p[l[0]], z}, n(tam * 0.13, tam * 0.13), 0xFFFFFF, n(0.9 * al, 0.9 * al), 0.5);
        }
        for (int i = 0; i < n; i++) {
            double f = Mth.clamp(passo - i, 0, 1);
            if (f > 0) estrela(b, p[i], tam * (1 + 0.8 * Math.sin(Math.PI * f)) * (1 + 0.15 * Math.sin(b.t * 6 + i * 1.7)), k.poder.cor, al * f);
        }
    }

    /** O céu se rasga num círculo: beirada de nuvem dourada, noite estrelada lá dentro e a constelação acendendo. */
    static void ceu(Brilho b, Vec3 pes, double abre, double al) {
        if (al <= 0.01 || abre <= 0) return;
        Vec3 c = pes.add(0, CEU, 0);
        double r = 11 * abre;
        b.disco(Camada.COR, c, r, 0x060A26, 0.97 * al, 0.9);
        for (int i = 0; i < 130; i++) {
            double q = Math.sqrt((i + 0.5) / 130), g = i * 2.399 + 0.03 * b.t;
            b.orbe(Camada.LUZ, c.add(Math.cos(g) * q * r, -0.05, Math.sin(g) * q * r), 0.09 + 0.16 * ((i * 0.377) % 1), i % 5 == 0 ? PALIDO : 0xC8D8FF, al * (0.55 + 0.45 * Math.sin(b.t * 4 + i)), 0.25);
        }
        for (int i = 0; i < 72; i++) {
            double g = i * Mth.TWO_PI / 72 + 0.12 * b.t, o = 0.5 + 0.5 * Math.sin(i * 2.7);
            Vec3 p = c.add(Math.cos(g) * r * (1.03 + 0.16 * o), -0.5 * o, Math.sin(g) * r * (1.03 + 0.16 * o));
            b.orbe(Camada.COR, p, (1.5 + 1.3 * o) * (0.4 + 0.6 * abre), Brilho.misturar(0xFFF6E0, 0xE8A848, o), 0.9 * al, 0.35);
            b.orbe(Camada.LUZ, p, 2.4 * abre, OURO, 0.22 * al, 0);
        }
        b.anel(Camada.LUZ, c.add(0, -0.1, 0), X, Z, r, 0.5, PALIDO, al);
        // Feixes de luz descendo em volta de quem chamou.
        for (int i = 0; i < 12; i++) {
            double g = i * 0.5236 + 0.1 * b.t, q = r * (0.35 + 0.5 * ((i * 0.618) % 1)), br = al * (0.13 + 0.09 * Math.sin(b.t * 2 + i));
            Vec3 a = c.add(Math.cos(g) * q, 0, Math.sin(g) * q), z = pes.add(Math.cos(g) * q * 0.35, 0, Math.sin(g) * q * 0.35);
            b.fita(Camada.LUZ, new Vec3[]{a, z}, n(0.6, 1.3), PALIDO, n(br, 0.02), 0);
        }
    }

    static void chamado(Brilho b, VisaoLutador v, Player p, Vec3 pes, float pt, float carga, boolean primeira) {
        Constelacao k = Constelacao.de(v.poder);
        if (k == null) return;
        Vec3[] e = eixos(p, pt);
        double abre = 1 - Math.pow(1 - Math.min(1, carga * 1.6), 3);
        ceu(b, pes, abre, 1);
        constelacao(b, k, pes.add(0, CEU - 7.5, 0), e[1], Y, 6.5, 4.6, Mth.clamp((carga - 0.25) / 0.7, 0, 1), 0.42, 1);
        // No chão, um anel de pó de estrela.
        b.anel(Camada.LUZ, pes.add(0, 0.06, 0), X, Z, 2.4 - 0.8 * carga, 0.3, OURO, 0.8 * carga);
        for (int i = 0; i < 26; i++) {
            double g = i * 2.399 + b.t, f = (b.t * 0.5 + i * 0.618) % 1;
            b.orbe(Camada.LUZ, pes.add(Math.cos(g) * (1.8 - 0.7 * f), 3.4 * f, Math.sin(g) * (1.8 - 0.7 * f)), 0.09, i % 3 == 0 ? k.poder.cor : PALIDO, carga * Math.sin(Math.PI * f), 0.3);
        }
    }

    static void vestindo(Brilho b, VisaoLutador v, Player p, Vec3 pes, float pt, boolean primeira) {
        Constelacao k = Constelacao.de(v.transformacao);
        double t = v.vestindo + pt;
        if (k == null || t > Constelacao.VESTIR + 16) return;
        Vec3[] e = eixos(p, pt);
        double fecha = Mth.clamp((t - 22) / 26, 0, 1);
        ceu(b, pes, 1 - fecha * fecha, 1 - fecha * 0.6);
        if (t < Constelacao.CAI) {
            // A constelação se junta num ponto só e cai como estrela.
            double q = Math.min(1, t / 4), cai = Math.max(0, (t - 3) / (Constelacao.CAI - 3));
            if (q < 1) constelacao(b, k, pes.add(0, CEU - 7.5, 0), e[1], Y, 6.5 * (1 - q), 4.6 * (1 - q), 1, 0.42, 1);
            double h = (CEU - 7.5) * (1 - cai * cai);
            Vec3 c = pes.add(0, h + 0.3, 0);
            b.fita(Camada.LUZ, new Vec3[]{c.add(0, 9 * cai + 1, 0), c}, n(0.1, 1.5), OURO, n(0, 0.9), 0);
            b.fita(Camada.COR, new Vec3[]{c.add(0, 6 * cai + 0.5, 0), c}, n(0.02, 0.5), 0xFFFFFF, n(0, 1), 0.3);
            estrela(b, c, 1.3, OURO, 1);
            b.pontas(c, 4, 14, PALIDO, 0.8, b.t * 3, 5);
            return;
        }
        double bateu = (t - Constelacao.CAI) / 14;
        if (bateu < 1) {
            b.orbe(Camada.LUZ, pes.add(0, 0.8, 0), 7 * (1 - bateu), PALIDO, 1 - bateu, 0.15);
            b.pontas(pes.add(0, 0.5, 0), 9 * (0.4 + bateu), 24, OURO, 1 - bateu, 0, 9);
            for (int i = 0; i < 3; i++) b.anel(Camada.LUZ, pes.add(0, 0.1 + 0.05 * i, 0), X, Z, 10 * Math.max(0, bateu - 0.12 * i), 0.9, i == 0 ? 0xFFFFFF : OURO, 1 - bateu);
            for (int i = 0; i < 9; i++) b.rachadura(pes.add(0, 0.04, 0), i * 0.698, 0.3, 4 * Math.min(1, bateu * 3), 0.09, OURO, 1 - bateu, i * 3L);
        }
        // O desenho das estrelas segura as peças no ar até a última sair.
        double alfa = Mth.clamp((t - Constelacao.CAI) / 10, 0, 1) * Mth.clamp((Constelacao.VESTIR - 4 - t) / 14, 0, 1);
        Vec3 centro = pes.add(0, 0.9375 * (1.501 + CamadaArmadura.CENTRO), 0);
        if (alfa > 0) constelacao(b, k, centro, e[1], Y, 0.9375 * CamadaArmadura.LARGO, 0.9375 * CamadaArmadura.ALTO, 1, 0.12, alfa);
        for (int i = 0; i < Armadura.PECAS; i++) {
            double q = (t - CamadaArmadura.parte(i)) / 12;
            if (q < 0 || q > 1.5) continue;
            double[] o = CamadaArmadura.ponto(k, i);
            Vec3 de = centro.add(e[1].scale(o[0] * 0.9375 * CamadaArmadura.LARGO)).add(0, o[1] * 0.9375 * CamadaArmadura.ALTO, 0), ate = pes.add(0, i == 0 ? 1.7 : i < 3 ? 1.1 : i < 7 ? 1.2 : 0.4, 0);
            if (q < 1) b.fita(Camada.LUZ, new Vec3[]{de, de.lerp(ate, q)}, n(0.02, 0.2), k.poder.cor, n(0, 0.8), 0.2);
            else if (!primeira) b.anel(Camada.LUZ, ate, b.direita, b.cima, 0.4 + 2.2 * (q - 1), 0.2, PALIDO, 1.5 - q);
        }
        double fim = (t - Constelacao.VESTIR) / 16;
        if (fim >= 0) {
            b.orbe(Camada.LUZ, pes.add(0, 1.1, 0), 5 * (1 - fim), PALIDO, 1 - fim, 0.1);
            b.pontas(pes.add(0, 1.1, 0), 6 * (0.5 + fim), 18, k.poder.cor, 1 - fim, b.t * 0.5, 3);
        }
    }
}
