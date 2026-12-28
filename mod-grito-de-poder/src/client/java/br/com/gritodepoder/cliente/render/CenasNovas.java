package br.com.gritodepoder.cliente.render;

import br.com.gritodepoder.cliente.VisaoLutador;
import br.com.gritodepoder.cliente.render.Brilho.Camada;
import br.com.gritodepoder.entidade.GolpeSolto;
import br.com.gritodepoder.poder.Fase;
import br.com.gritodepoder.poder.Poder;
import br.com.gritodepoder.rede.EfeitoS2C;
import net.minecraft.util.Mth;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.phys.Vec3;

/** Desenho dos golpes da versão 0.2 e dos feitiços. */
final class CenasNovas {
    private static final Vec3 X = new Vec3(1, 0, 0), Y = new Vec3(0, 1, 0), Z = new Vec3(0, 0, 1);

    private CenasNovas() {
    }

    // ---------------------------------------------------------------- efeitos de uma vez

    static int duracao(byte tipo) {
        return switch (tipo) {
            case EfeitoS2C.ARCO -> 10;
            case EfeitoS2C.RAIO_NEGRO -> 20;
            case EfeitoS2C.SOCO -> 26;
            case EfeitoS2C.LINGUA -> 12;
            default -> 16;
        };
    }

    static void desenhar(Brilho b, EfeitoS2C e, Vec3 c, double tick, int duracao, long semente) {
        double f = Math.min(1, tick / duracao), some = 1 - f, r = e.tamanho();
        int cor = e.cor();
        switch (e.tipo()) {
            case EfeitoS2C.CLARAO -> {
                double brilho = f < 0.15 ? f / 0.15 : Math.pow(1 - (f - 0.15) / 0.85, 1.5);
                b.orbe(Camada.LUZ, c, r * 1.3, cor, brilho, 0);
                b.orbe(Camada.LUZ, c, r * 0.5, 0xFFFFFF, brilho, 0.4);
                b.pontas(c, r * 1.5, 26, 0xFFFFFF, 0.8 * brilho, b.t * 0.4, semente);
            }
            case EfeitoS2C.CLONE -> {
                // Fumaça de aparecer e de sumir; o corpo é desenhado junto com as criaturas.
                double a = Math.max(0, Math.max(1 - tick / 5, 1 - (duracao - tick) / 4));
                Vec3 m = c.add(e.dir().scale(f)).add(0, 0.9, 0);
                for (int i = 0; i < 9; i++) {
                    double g = i * 2.399, d = 0.3 + 0.5 * (1 - a);
                    b.orbe(Camada.COR, m.add(Math.cos(g) * d, (i % 3 - 1) * 0.55, Math.sin(g) * d), 0.55, r == 0 ? cor : 0xF2F2F2, 0.75 * a, 0.2);
                }
            }
            case EfeitoS2C.TSUKUYOMI -> {
                double a = Math.min(1, tick / 10) * Mth.clamp((duracao - tick) / 12, 0, 1), h = e.dir().y;
                // Lua vermelha de três vírgulas em cima da vítima, e um poço de sombra embaixo.
                Vec3 lua = c.add(0, h + 3.4, 0);
                b.orbe(Camada.LUZ, lua, 4.2, cor, 0.5 * a, 0);
                b.orbe(Camada.COR, lua, 1.55, 0xB80A1E, a, 0.92);
                for (int i = 0; i < 3; i++) {
                    double g = b.t * 1.6 + i * 2.094;
                    Vec3 p = lua.add(b.direita.scale(Math.cos(g) * 0.85)).add(b.cima.scale(Math.sin(g) * 0.85)).add(lua.normalize().scale(-0.1));
                    b.orbe(Camada.COR, p, 0.27, 0x080004, a, 0.8);
                }
                b.anel(Camada.LUZ, lua, b.direita, b.cima, 1.6, 0.35, 0xFF4050, a);
                b.disco(Camada.COR, c.add(0, 0.05, 0), 3.2, 0x120006, 0.9 * a, 0);
                b.casca(Camada.COR, c.add(0, h * 0.5, 0), h * 0.5 + 0.9, 0x500010, 0.55 * a, 1.2);
                for (int i = 0; i < 7; i++) {
                    double g = i * 0.898 + b.t * 0.7;
                    Vec3 q = c.add(Math.cos(g) * 1.5, 0, Math.sin(g) * 1.5);
                    b.fita(Camada.COR, new Vec3[]{q, q.add(0, 1.4 + 0.5 * Math.sin(b.t * 3 + i), 0)}, new double[]{0.22, 0.02}, 0x24000C, new double[]{0.9 * a, 0}, 0.3);
                }
            }
            case EfeitoS2C.ARCO -> arco(b, c, e.dir(), r, f, cor, semente);
            case EfeitoS2C.SOCO -> soco(b, c, e.dir().normalize(), r, tick, some, cor);
            case EfeitoS2C.LINGUA -> {
                // Estica depressa, volta puxando.
                double vai = f < 0.35 ? f / 0.35 : 1 - (f - 0.35) / 0.65;
                Vec3 ate = c.add(e.dir().scale(vai));
                b.fita(Camada.SOLIDO, new Vec3[]{c, c.lerp(ate, 0.5).add(0, -0.25, 0), ate}, new double[]{0.34 * r, 0.22 * r, 0.36 * r}, cor, new double[]{1, 1, 1}, 1);
                b.orbe(Camada.COR, ate, 0.5 * r, Brilho.escurecer(cor, 0.85), 1, 0.9);
            }
            case EfeitoS2C.BATE_ESCUDO -> {
                Vec3 n = e.dir().normalize(), ex = n.cross(Math.abs(n.y) > 0.9 ? X : Y).normalize(), ey = n.cross(ex);
                for (int i = 0; i < 3; i++) b.anel(Camada.LUZ, c.add(n.scale(0.08)), ex, ey, r * (0.2 + 1.3 * f) * (1 - 0.25 * i), 0.22, i == 0 ? 0xFFFFFF : cor, some);
                b.orbe(Camada.LUZ, c, r * 0.9 * some, 0xFFFFFF, some, 0.1);
                b.pontas(c, r * (0.6 + f), 9, cor, some, 0, semente);
            }
            case EfeitoS2C.SOMBRA -> {
                double a = Math.min(1, tick / 6) * Mth.clamp((duracao - tick) / 14, 0, 1);
                b.disco(Camada.COR, c.add(0, 0.05, 0), r * Math.min(1, tick / 8), 0x040208, a, 0.1);
                b.chamasEscuras(c, 3.4, r * 0.55, 0x050208, 0x3A2A50, a, semente);
                for (int i = 0; i < 16; i++) {
                    double g = i * 2.399 + b.t * 0.8, s = (b.t * 0.7 + i * 0.618) % 1, d = r * (0.95 - 0.3 * s);
                    Vec3 q = c.add(Math.cos(g) * d, 0, Math.sin(g) * d);
                    b.fita(Camada.COR, new Vec3[]{q, q.add(Math.cos(g + 1) * 0.5, 2.6 * s + 0.6, Math.sin(g + 1) * 0.5)}, new double[]{0.35, 0.03}, 0x08040E, new double[]{a * (1 - s), 0}, 0.5);
                }
                b.anel(Camada.LUZ, c.add(0, 0.08, 0), X, Z, r * Math.min(1, tick / 8), 0.3, cor, 0.6 * a);
            }
            case EfeitoS2C.FUMACA -> {
                for (int i = 0; i < 40; i++) {
                    double g = i * 2.399, q = (i * 0.618) % 1, abre = 1 - Math.pow(1 - f, 3), d = r * (0.25 + 0.95 * q) * (0.35 + 0.65 * abre);
                    int tom = i % 3 == 0 ? 0xD8D8DC : i % 3 == 1 ? 0xF6F6F8 : 0xE8E8EC;
                    b.orbe(Camada.COR, c.add(Math.cos(g) * d, 0.5 + 4 * ((i * 0.377) % 1) * (0.5 + 0.7 * abre), Math.sin(g) * d), r * (0.28 + 0.16 * q) * (0.6 + 0.6 * abre), tom, 0.95 * Math.pow(some, 0.7), 0.35);
                }
            }
            case EfeitoS2C.RAIO_NEGRO -> {
                b.orbe(Camada.LUZ, c, r * (0.6 + f), cor, 0.7 * some, 0);
                if (tick < 4) b.negativo(c, r * tick / 4);
                for (int i = 0; i < 11; i++) {
                    double g = i * 2.399, k = 1 - 2 * ((i + 0.5) / 11), l = Math.sqrt(1 - k * k);
                    Vec3 ponta = c.add(Math.cos(g) * l * r * (0.5 + f), k * r * 0.8, Math.sin(g) * l * r * (0.5 + f));
                    long s = semente + i * 7 + (long) tick / 2;
                    b.descarga(c, ponta, r * 0.35, 0.14 * some, cor, some, s);
                    risco(b, c, ponta, 0.09 * some, 0x050005, some);
                }
            }
            case EfeitoS2C.AZUL -> {
                double a = Math.min(1, tick / 8), pulsa = 1 + 0.08 * Math.sin(b.t * 25);
                b.orbe(Camada.LUZ, c, 5 * a * pulsa, cor, 0.8, 0);
                b.orbe(Camada.COR, c, 1.5 * a * pulsa, 0x0A2AFF, 1, 0.6);
                b.orbe(Camada.COR, c, 0.8 * a, 0xEAF4FF, 1, 0.5);
                b.sucao(c, r, 70, 0x5AA0FF, 0.9 * a, 1.1, 0.12);
                for (int i = 0; i < 3; i++) DesenhoPoderes.orbita(b, c, 2.4 + i * 0.6, i * 1.05, i * 2, b.t * (6 - i), 0.1, 0x9CC8FF, a);
            }
            default -> {
            }
        }
    }

    private static void risco(Brilho b, Vec3 a, Vec3 z, double larg, int cor, double alfa) {
        b.fita(Camada.COR, new Vec3[]{a, a.lerp(z, 0.5), z}, new double[]{larg, larg, 0.01}, cor, new double[]{alfa, alfa, 0}, 0.6);
    }

    /** Corte que varre meia-volta. Fogo ganha cristas; aço é só o fio. */
    private static void arco(Brilho b, Vec3 c, Vec3 dir, double r, double f, int cor, long semente) {
        final int n = 22;
        Vec3 frente = new Vec3(dir.x, 0, dir.z);
        frente = frente.lengthSqr() < 1e-4 ? X : frente.normalize();
        Vec3 lado = new Vec3(-frente.z, 0, frente.x);
        boolean fogo = cor == Poder.DIABLE_JAMBE.cor;
        double volta = 3.4, passou = Math.min(1, f * 2.2), some = 1 - Math.max(0, (f - 0.35) / 0.65);
        double sinal = (semente & 1) == 0 ? 1 : -1, incl = (semente >> 3 & 7) * 0.09 - 0.3;
        for (int camada = 0; camada < (fogo ? 4 : 2); camada++) {
            Vec3[] p = new Vec3[n];
            double[] larg = new double[n], a = new double[n];
            double raio = r * (1 - 0.09 * camada);
            for (int i = 0; i < n; i++) {
                double q = (double) i / (n - 1), g = sinal * ((q * passou - 0.5) * volta);
                double onda = fogo ? Math.sin(q * 16 - b.t * 22 + camada * 1.7) * 0.16 * r * 0.3 : 0;
                p[i] = c.add(frente.scale(Math.cos(g) * raio)).add(lado.scale(Math.sin(g) * raio)).add(0, incl * Math.sin(g) * raio + onda + camada * 0.1, 0);
                larg[i] = r * (fogo ? 0.17 : 0.07) * Math.pow(q, 0.6) * (1 - 0.15 * camada);
                a[i] = some * Math.pow(q, 1.4);
            }
            int tom = switch (camada) {
                case 0 -> cor;
                case 1 -> Brilho.clarear(cor, 0.7);
                case 2 -> 0xFFD24A;
                default -> 0xFFFFFF;
            };
            b.fita(Camada.LUZ, p, Brilho.vezes(larg, 2.4), cor, Brilho.vezes(a, 0.4), 0);
            b.fita(Camada.COR, p, larg, tom, a, 0.45);
        }
    }

    /** Parede de vento em anéis, abrindo em cone na direção do golpe. */
    private static void soco(Brilho b, Vec3 c, Vec3 dir, double longe, double tick, double some, int cor) {
        Vec3 ex = dir.cross(Math.abs(dir.y) > 0.9 ? X : Y).normalize(), ey = dir.cross(ex).normalize();
        double frente = Math.min(longe, tick * longe / 9);
        for (int i = 0; i < 11; i++) {
            double d = frente * (i + 1) / 11, r = 1 + d * 0.14 + tick * 0.05;
            Vec3 m = c.add(dir.scale(d));
            b.anel(Camada.LUZ, m, ex, ey, r, 0.5 + r * 0.22, cor, 0.75 * some * (0.4 + 0.6 * i / 11));
            b.anel(Camada.COR, m, ex, ey, r * 0.96, 0.25, 0xFFFFFF, 0.7 * some);
        }
        for (int i = 0; i < 26; i++) {
            double g = i * 2.399, ini = frente * ((i * 0.618) % 1) * 0.7, r = 0.5 + ini * 0.13;
            Vec3 o = c.add(dir.scale(ini)).add(ex.scale(Math.cos(g) * r)).add(ey.scale(Math.sin(g) * r));
            Vec3 z = o.add(dir.scale(longe * 0.22)).add(ex.scale(Math.cos(g) * longe * 0.03)).add(ey.scale(Math.sin(g) * longe * 0.03));
            b.fita(Camada.LUZ, new Vec3[]{o, z}, new double[]{0.03, 0.12}, 0xFFFFFF, new double[]{0, 0.8 * some}, 0.3);
        }
        if (tick < 6) b.orbe(Camada.LUZ, c.add(dir), 5 * (1 - tick / 6), 0xFFFFFF, 1, 0.1);
    }

    // ---------------------------------------------------------------- golpes soltos

    static void solto(Brilho b, GolpeSolto g, Vec3 c, Vec3[] rastro, double r, double nasce, double morre, double tick) {
        Vec3 v = g.getDeltaMovement();
        switch (g.tipo()) {
            case HADOUKEN, BIG_BANG -> {
                int cor = g.tipo() == GolpeSolto.Tipo.HADOUKEN ? Poder.HADOUKEN.cor : Poder.BIG_BANG_ATTACK.cor;
                double p = r * nasce * (1 + 0.08 * Math.sin(b.t * 40));
                DesenhoSoltos.cauda(b, rastro, p * 0.9, cor, 0xFFFFFF);
                b.orbe(Camada.LUZ, c, p * 4, cor, 0.7, 0);
                b.orbe(Camada.COR, c, p * 1.15, Brilho.escurecer(cor, 0.8), 0.95, 0.7);
                b.orbe(Camada.COR, c, p * 0.75, 0xFFFFFF, 1, 0.5);
                for (int i = 0; i < 5; i++) DesenhoPoderes.orbita(b, c, p * (1.05 + 0.1 * i), i * 1.2, i * 2.1, b.t * (9 + i), p * 0.07, 0xD8F6FF, 0.9);
                b.casca(Camada.LUZ, c, p * 1.2, Brilho.clarear(cor, 0.4), 0.9, 1.8);
            }
            case KIENZAN -> {
                Vec3 frente = v.lengthSqr() < 1e-4 ? X : v.normalize(), lado = frente.cross(Y).normalize();
                for (int i = 1; i < rastro.length; i++) b.anel(Camada.LUZ, rastro[i], frente, lado, r, r * 0.3, 0xFFD84A, 0.35 * (1 - i / (double) rastro.length));
                b.orbe(Camada.LUZ, c, r * 2.2, 0xFFD84A, 0.5, 0);
                b.disco(Camada.COR, c, r * nasce, 0xFFF3A0, 0.85, 1);
                b.anel(Camada.COR, c, frente, lado, r * nasce, 0.22, 0xFFFFFF, 1);
                // Dentes girando mostram a rotação.
                for (int i = 0; i < 12; i++) {
                    double a = i * 0.5236 + b.t * 34;
                    Vec3 d = frente.scale(Math.cos(a)).add(lado.scale(Math.sin(a))), t = frente.scale(-Math.sin(a)).add(lado.scale(Math.cos(a)));
                    b.fita(Camada.LUZ, new Vec3[]{c.add(d.scale(r * 0.9)), c.add(d.scale(r * 1.22)).add(t.scale(-r * 0.3))}, new double[]{0.12, 0.01}, 0xFFF0A0, new double[]{1, 0}, 0.3);
                }
            }
            case PETALAS -> {
                double some = Math.min(nasce, morre);
                b.orbe(Camada.LUZ, c, r * 1.8, Poder.SENBONZAKURA.cor, 0.22 * some, 0);
                for (int i = 0; i < 150; i++) {
                    double fase = i * 2.399, alto = ((i * 0.618) % 1) * 2 - 1, w = 3.2 + (i % 5) * 0.8, a = fase + b.t * w;
                    double plano = Math.sqrt(1 - alto * alto) * r * (0.55 + 0.45 * ((i * 0.377) % 1));
                    Vec3 p = c.add(Math.cos(a) * plano, alto * r * 0.8 + 0.3 * Math.sin(b.t * 4 + i), Math.sin(a) * plano);
                    double gira = b.t * 9 + i;
                    Vec3 d = new Vec3(-Math.sin(a), 0.4 * Math.sin(gira), Math.cos(a)).normalize().scale(0.17);
                    b.fita(Camada.COR, new Vec3[]{p.subtract(d), p, p.add(d)}, new double[]{0.01, 0.09 * Math.abs(Math.cos(gira)) + 0.02, 0.01}, i % 3 == 0 ? 0xFFE3F0 : i % 3 == 1 ? 0xFF8FC2 : 0xF76AAE, new double[]{some, some, some}, 0.8);
                }
                for (int i = 0; i < 4; i++) DesenhoPoderes.orbita(b, c, r * (0.8 + 0.1 * i), 0.3 + i * 0.5, i, b.t * 5, 0.07, 0xFFB8D8, 0.5 * some);
            }
            case PUNHO -> {
                double p = r * nasce;
                DesenhoSoltos.cauda(b, rastro, p * 1.1, 0xFF5A10, 0xFFC040);
                DesenhoSoltos.bolaDeFogo(b, c, p);
                // Quatro nós dos dedos e o polegar, para dar para ver que é um punho.
                Vec3 frente = v.lengthSqr() < 1e-4 ? X : v.normalize(), lado = frente.cross(Y).normalize(), cima = lado.cross(frente).normalize();
                for (int i = 0; i < 4; i++) {
                    Vec3 k = c.add(frente.scale(p * 0.85)).add(lado.scale((i - 1.5) * p * 0.46)).add(cima.scale(p * 0.3));
                    b.orbe(Camada.COR, k, p * 0.36, 0xFF7A1E, 1, 0.55);
                    b.orbe(Camada.COR, k.add(frente.scale(p * 0.1)), p * 0.2, 0xFFE08A, 1, 0.4);
                    b.orbe(Camada.COR, k.add(cima.scale(-p * 0.5)), p * 0.32, 0xE8480E, 1, 0.5);
                }
                b.orbe(Camada.COR, c.add(lado.scale(p)).add(cima.scale(-p * 0.25)).add(frente.scale(p * 0.4)), p * 0.38, 0xFF6A14, 1, 0.5);
            }
            case BIJUU -> {
                DesenhoSoltos.cauda(b, rastro, r, 0x7A20FF, 0xE0A0FF);
                DesenhoGigante.esfera(b, c, r * nasce);
            }
            case ESCUDO -> {
                float ab = (float) Math.min(1, tick / 4);
                Vec3 n = Vec3.directionFromRotation(g.getXRot(), g.getYRot()), u = n.cross(Y).normalize();
                escudo(b, c, n, u, u.cross(n), r * (0.4 + 0.6 * ab), Math.min(ab, morre), Poder.ESCUDO_AEREO.cor, true);
            }
            case REDOMA -> redoma(b, g.getOwner() instanceof Player p ? p.getPosition((float) (tick - g.tickCount)).add(0, 1, 0).subtract(b.camera) : c, r * (0.3 + 0.7 * Math.min(1, tick / 6)), Math.min(1, morre));
            case NUVEM -> nuvem(b, g, c, r, Math.min(Math.min(1, tick / 40), morre), tick);
            case ABISMO -> abismo(b, c, r, Math.min(1, tick / 60), tick, g.getId());
            default -> {
            }
        }
    }

    /** Contorno do escudo: topo reto com bico, lados descendo até a ponta. Em frações do tamanho. */
    private static final double[][] FORMA = {{0, 0.92}, {0.42, 0.8}, {0.86, 0.9}, {0.9, 0.35}, {0.78, -0.25}, {0.45, -0.75}, {0, -1.12}, {-0.45, -0.75}, {-0.78, -0.25}, {-0.9, 0.35}, {-0.86, 0.9}, {-0.42, 0.8}, {0, 0.92}};

    /** Escudo de energia. {@code n} é para onde ele olha, {@code u} a direita e {@code w} o alto. */
    private static void escudo(Brilho b, Vec3 c, Vec3 n, Vec3 u, Vec3 w, double r, double alfa, int cor, boolean inteiro) {
        int claro = Brilho.clarear(cor, 0.55);
        Vec3[] fora = new Vec3[FORMA.length], dentro = new Vec3[FORMA.length];
        double[] larg = new double[FORMA.length], a = new double[FORMA.length];
        for (int i = 0; i < FORMA.length; i++) {
            Vec3 d = u.scale(FORMA[i][0] * r).add(w.scale(FORMA[i][1] * r));
            // Leve curva: o meio fica mais à frente que as beiras.
            fora[i] = c.add(d).add(n.scale(-0.12 * r));
            dentro[i] = c.add(d.scale(0.72)).add(n.scale(0.02 * r));
            larg[i] = inteiro ? 0.07 * r : 0.09 * r;
            a[i] = alfa;
        }
        for (int i = 0; i + 1 < FORMA.length; i++) {
            b.quad(Camada.COR, c.add(n.scale(0.1 * r)), 0.42 * alfa, dentro[i], 0.42 * alfa, dentro[i + 1], 0.42 * alfa, c.add(n.scale(0.1 * r)), 0.42 * alfa, cor);
            b.quad(Camada.COR, dentro[i], 0.6 * alfa, fora[i], 0.7 * alfa, fora[i + 1], 0.7 * alfa, dentro[i + 1], 0.6 * alfa, Brilho.escurecer(cor, 0.7));
        }
        b.fita(Camada.LUZ, fora, Brilho.vezes(larg, 3), cor, Brilho.vezes(a, 0.5), 0);
        b.fita(Camada.COR, fora, larg, claro, a, 0.5);
        if (!inteiro) return;
        b.fita(Camada.LUZ, dentro, Brilho.vezes(larg, 0.6), claro, Brilho.vezes(a, 0.8), 0.4);
        // A joia no centro e a cruz que sai dela.
        for (int i = 0; i < 4; i++) {
            Vec3 d = i == 0 ? u : i == 1 ? u.scale(-1) : i == 2 ? w : w.scale(-1);
            b.fita(Camada.LUZ, new Vec3[]{c.add(n.scale(0.11 * r)), c.add(d.scale(r * (i == 3 ? 0.8 : 0.6))).add(n.scale(0.03 * r))}, new double[]{0.07 * r, 0.02}, claro, new double[]{alfa, 0.4 * alfa}, 0.4);
        }
        Vec3 joia = c.add(n.scale(0.14 * r));
        b.orbe(Camada.LUZ, joia, 0.6 * r, cor, 0.8 * alfa, 0);
        b.orbe(Camada.COR, joia, 0.17 * r, 0xEFFFF4, alfa, 0.6);
        double pulso = (b.t * 0.8) % 1;
        b.anel(Camada.LUZ, joia, u, w, r * pulso, 0.12 * r, cor, 0.5 * alfa * (1 - pulso));
    }

    private static void redoma(Brilho b, Vec3 c, double r, double alfa) {
        int cor = Poder.ESCUDO_EM_AREA.cor;
        boolean dentro = c.length() < r;
        double f = dentro ? 0.45 : 1;
        b.casca(Camada.COR, c, r, cor, 0.32 * alfa * f, 1.4);
        b.casca(Camada.LUZ, c, r * 1.01, cor, 0.8 * alfa * f, 2.2);
        for (int i = 0; i < 3; i++) {
            double g = b.t * (0.5 + 0.2 * i) + i * 2.1, inc = 0.5 + i * 0.35;
            Vec3 ex = new Vec3(Math.cos(g), 0, Math.sin(g)), ey = new Vec3(-Math.sin(g) * Math.cos(inc), Math.sin(inc), Math.cos(g) * Math.cos(inc));
            b.anel(Camada.LUZ, c, ex, ey, r, 0.12, 0xE8FFF4, 0.55 * alfa * f);
        }
        // Escudos pequenos girando na casca.
        for (int i = 0; i < 8; i++) {
            double g = i * Math.PI / 4 + b.t * 0.7, h = (i % 2 == 0 ? 0.32 : -0.12);
            Vec3 n = new Vec3(Math.cos(g) * Math.sqrt(1 - h * h), h, Math.sin(g) * Math.sqrt(1 - h * h)), u = n.cross(Y).normalize();
            escudo(b, c.add(n.scale(r * 1.01)), n, u, u.cross(n), 0.75, 0.9 * alfa * f, cor, false);
        }
        b.anel(Camada.LUZ, c.add(0, -0.95, 0), X, Z, Math.sqrt(Math.max(0, r * r - 0.9)), 0.35, cor, 0.8 * alfa);
    }

    private static void nuvem(Brilho b, GolpeSolto g, Vec3 c, double r, double cresce, double tick) {
        if (cresce <= 0.01) return;
        double raio = r * (0.35 + 0.65 * cresce);
        long pisca = (long) (tick / 3);
        double clarao = (pisca * 7919 + g.getId()) % 5 == 0 ? 1 : 0;
        // Barriga escura, lados cinzentos e topo mais claro, tudo rolando devagar.
        for (int camada = 0; camada < 3; camada++) {
            int n = camada == 0 ? 34 : camada == 1 ? 26 : 16;
            for (int i = 0; i < n; i++) {
                double q = (i * 0.618 + 0.13 * camada) % 1, a = i * 2.399 + b.t * (0.16 + 0.05 * camada) + camada;
                double d = raio * Math.sqrt((i + 0.5) / n) * (1 - 0.22 * camada), h = camada * raio * 0.17 + Math.sin(a * 2 + b.t) * 0.35;
                int tom = camada == 0 ? 0x17151F : camada == 1 ? 0x2B2938 : 0x4A4860;
                if (clarao > 0 && i % 4 == (int) (pisca % 4)) tom = Brilho.misturar(tom, 0xC9B8FF, 0.6);
                b.orbe(Camada.COR, c.add(Math.cos(a) * d, h, Math.sin(a) * d), raio * (0.24 + 0.1 * q), tom, 0.94 * cresce, 0.45);
            }
        }
        b.orbe(Camada.LUZ, c, raio * 1.1, Poder.TROVAO.cor, 0.10 + 0.25 * clarao, 0);
        // Olho de energia embaixo, de onde os raios descem.
        for (int i = 0; i < 3; i++) b.anel(Camada.LUZ, c.add(0, -raio * 0.18 - i * 0.12, 0), X, Z, raio * (0.2 + 0.13 * i) * (1 + 0.05 * Math.sin(b.t * 6 + i)), 0.35, Poder.TROVAO.cor, 0.75 * cresce);
        for (int i = 0; i < 6; i++) {
            double a = i * 1.047 + pisca * 1.3, d = raio * (0.35 + 0.5 * ((i * 0.618 + pisca * 0.37) % 1));
            Vec3 p = c.add(Math.cos(a) * d, -raio * 0.12, Math.sin(a) * d), q = c.add(Math.cos(a + 0.9) * d * 0.8, -raio * 0.22, Math.sin(a + 0.9) * d * 0.8);
            b.descarga(p, q, 1.6, 0.07, 0xD8CCFF, 0.9 * cresce, pisca + i * 31L);
        }
        // Chuva pesada.
        for (int i = 0; i < 90; i++) {
            double a = i * 2.399, d = raio * 0.95 * Math.sqrt((i + 0.5) / 90), cai = ((b.t * 1.7 + i * 0.377) % 1) * 16;
            Vec3 p = c.add(Math.cos(a) * d, -raio * 0.15 - cai, Math.sin(a) * d);
            b.fita(Camada.COR, new Vec3[]{p, p.add(0, -1.3, 0)}, new double[]{0.012, 0.022}, 0xA8B4E0, new double[]{0, 0.55 * cresce}, 0.5);
        }
    }

    private static void abismo(Brilho b, Vec3 c, double r, double cresce, double tick, int id) {
        double s = r * cresce * (1 + 0.02 * Math.sin(b.t * 9));
        if (s < 0.05) return;
        int cor = Poder.ABISMO.cor;
        b.casca(Camada.LUZ, c, s * 2.6, cor, 0.5, 2.5);
        b.sucao(c, 30 * cresce, 130, 0xB48CFF, 0.8, 0.7, 0.13);
        // Disco de luz inclinado, girando mais rápido por dentro.
        Vec3 ex = new Vec3(1, 0.22, 0).normalize(), ey = new Vec3(0, 0.12, 1).normalize();
        for (int i = 0; i < 9; i++) {
            double raio = s * (1.35 + 0.24 * i);
            b.anel(Camada.LUZ, c, ex, ey, raio, s * 0.2, i < 2 ? 0xFFC890 : i < 5 ? 0xFF6A1E : cor, 0.6 - 0.05 * i);
        }
        for (int i = 0; i < 22; i++) {
            double k = 1.4 + 2 * ((i * 0.618) % 1), a = i * 2.399 + b.t * 9 / k;
            Vec3 p = c.add(ex.scale(Math.cos(a) * s * k)).add(ey.scale(Math.sin(a) * s * k)), q = c.add(ex.scale(Math.cos(a - 0.35) * s * k)).add(ey.scale(Math.sin(a - 0.35) * s * k));
            b.fita(Camada.LUZ, new Vec3[]{q, p}, new double[]{0.02, s * 0.06}, 0xFFFFFF, new double[]{0, 0.9}, 0.3);
        }
        // O miolo não devolve luz nenhuma; em volta dele a luz dobra num anel fino.
        b.orbe(Camada.COR, c, s * 1.02, 0x000000, 1, 0.97);
        b.anel(Camada.LUZ, c, b.direita, b.cima, s * 1.06, s * 0.16, 0xFFE8D0, 1);
        for (int i = 0; i < 5; i++) {
            double a = i * 1.256 + b.t;
            b.descarga(c.add(Math.cos(a) * s, 0, Math.sin(a) * s), c.add(Math.cos(a + 0.5) * s * 3.4, -5 * cresce, Math.sin(a + 0.5) * s * 3.4), 2.5, 0.09, cor, 0.9, (long) (tick / 3) + i * 13L + id);
        }
    }

    // ---------------------------------------------------------------- em volta de quem conjura

    static void carga(Brilho b, VisaoLutador v, Player p, Vec3 pes, Vec3 olho, Vec3 olhar, float pt, float carga, boolean primeira) {
        boolean preparo = v.fase == Fase.CARREGANDO;
        double tempo = v.ticksFase + pt, some = preparo ? 1 : Math.max(0, 1 - tempo / 8);
        int cor = v.poder.cor;
        switch (v.poder) {
            case TROVAO, ABISMO -> circulo(b, pes, carga, preparo ? 1 : Math.max(0, 1 - tempo / 20), cor, v.poder == Poder.ABISMO, primeira);
            case MESTRE_SAPO, KURAMA -> {
                // Selo de tinta se espalhando pelo chão.
                double r = 0.6 + 3 * carga;
                for (int i = 0; i < 8; i++) {
                    double g = i * Math.PI / 4 + 0.2;
                    Vec3 q = pes.add(0, 0.05, 0), z = q.add(Math.cos(g) * r, 0, Math.sin(g) * r);
                    b.fita(Camada.COR, new Vec3[]{q, q.lerp(z, 0.6).add(Math.sin(g) * 0.2, 0, -Math.cos(g) * 0.2), z}, new double[]{0.16, 0.12, 0.02}, 0x100808, new double[]{some, some, 0}, 0.8);
                }
                b.anel(Camada.COR, pes.add(0, 0.05, 0), X, Z, r * 0.62, 0.2, 0x100808, some);
                b.anel(Camada.LUZ, pes.add(0, 0.06, 0), X, Z, r, 0.4, cor, 0.8 * some);
            }
            case MAHORAGA -> {
                b.disco(Camada.COR, pes.add(0, 0.05, 0), 0.8 + 3 * carga, 0x040208, 0.95 * some, 0.1);
                b.chamasEscuras(pes, 2.4, 0.7, 0x050208, 0x3A2A50, carga * some, v.entidade);
            }
            case ESCUDO_AEREO, ESCUDO_EM_AREA -> b.orbe(Camada.LUZ, pes.add(0, 1.2, 0), 1.6, cor, 0.6 * some, 0);
            case INSTINTO_SUPERIOR, SUSANOO, QUINTA_MARCHA, OITAVO_PORTAO -> {
                double f = (b.t * 1.4) % 1;
                b.anel(Camada.LUZ, pes.add(0, 0.08, 0), X, Z, 1 + 3 * f, 0.8, cor, 0.8 * (1 - f) * carga);
                b.sucao(pes.add(0, 1, 0), 5, 26, cor, 0.7 * carga, 1.2, 0.07);
            }
            case SUPER_SAIYAJIN -> {
            }
            default -> {
                if (v.poder.armadura()) {
                    if (preparo) CenasEstrelas.chamado(b, v, p, pes, pt, carga, primeira);
                    return;
                }
                if (some <= 0) return;
                // Energia juntando na mão, na cor do golpe.
                boolean duas = v.poder == Poder.HADOUKEN || v.poder == Poder.MASENKO || v.poder == Poder.CLARAO_SOLAR;
                Vec3 m = duas ? DesenhoPoderes.maosNaFrente(pes, olho, olhar, primeira) : DesenhoPoderes.maoDireita(p, pes, olho, olhar, pt, primeira);
                double t = (primeira ? 0.11 : 0.24) * (0.3 + 0.7 * carga) * some;
                b.orbe(Camada.LUZ, m, t * 5, cor, 0.75 * some, 0);
                b.orbe(Camada.COR, m, t, 0xFFFFFF, some, 0.45);
                if (preparo) b.sucao(m, t * 9, 12, cor, 0.7 * carga, 2, 0.02);
                if (v.poder == Poder.KOKUSEN)
                    for (int i = 0; i < 4; i++) b.descarga(pes.add(0, 0.2 + i * 0.3, 0), m, 0.6, 0.02, cor, carga * some, (long) (b.t * 12) + i * 5L);
            }
        }
    }

    /** Círculo mágico no chão: cada verso acende mais um anel. */
    private static void circulo(Brilho b, Vec3 pes, float carga, double alfa, int cor, boolean abismo, boolean primeira) {
        Vec3 chao = pes.add(0, 0.06, 0);
        int claro = Brilho.clarear(cor, 0.5);
        double r = 2 + 4 * carga;
        b.disco(Camada.COR, chao, r, Brilho.escurecer(cor, 0.15), 0.65 * alfa, 0.25);
        int aneis = 1 + Math.round(carga * 5);
        for (int i = 0; i < aneis; i++) {
            double raio = r * (i + 1) / aneis, giro = b.t * (i % 2 == 0 ? 0.7 : -0.9) + i;
            b.anel(Camada.LUZ, chao, X, Z, raio, 0.14, claro, alfa);
            int lados = 3 + i;
            for (int k = 0; k < lados; k++) {
                double a = giro + k * Mth.TWO_PI / lados, z = giro + (k + (lados > 4 ? 2 : 1)) * Mth.TWO_PI / lados;
                b.fita(Camada.LUZ, new Vec3[]{chao.add(Math.cos(a) * raio, 0, Math.sin(a) * raio), chao.add(Math.cos(z) * raio, 0, Math.sin(z) * raio)}, new double[]{0.05, 0.05}, claro, new double[]{0.8 * alfa, 0.8 * alfa}, 0.3);
            }
        }
        // Letras de luz subindo em volta.
        for (int i = 0; i < 18 * carga + 6; i++) {
            double f = (b.t * 0.45 + i * 0.618) % 1, a = i * 2.399 + b.t * 0.6, raio = r * (0.55 + 0.4 * ((i * 0.377) % 1));
            Vec3 q = pes.add(Math.cos(a) * raio, 3.4 * f, Math.sin(a) * raio);
            b.fita(Camada.LUZ, new Vec3[]{q, q.add(0, 0.28, 0)}, new double[]{0.05, 0.05}, claro, new double[]{Math.sin(Math.PI * f) * alfa, Math.sin(Math.PI * f) * alfa}, 0.4);
        }
        // No céu, o feitiço já vai tomando forma.
        Vec3 alto = pes.add(0, 9, 0);
        if (abismo) {
            b.orbe(Camada.LUZ, alto, 5 * carga, cor, 0.6 * alfa, 0);
            b.orbe(Camada.COR, alto, 1.2 * carga, 0x000000, alfa, 0.95);
            b.sucao(alto, 9 * carga + 1, 40, claro, 0.8 * alfa, 0.8, 0.08);
        } else for (int i = 0; i < 16; i++) {
            double a = i * 2.399 + b.t * 0.5, d = 5.5 * carga * Math.sqrt((i + 0.5) / 16);
            b.orbe(Camada.COR, alto.add(Math.cos(a) * d, 0.3 * Math.sin(a * 3), Math.sin(a) * d), 1.1 + 1.6 * carga, i % 3 == 0 ? 0x3A3850 : 0x1D1B28, 0.9 * alfa * Math.min(1, carga * 2), 0.4);
        }
        int raios = Math.round(carga * 6);
        for (int i = 0; i < raios; i++) {
            double a = i * 1.7 + (long) (b.t * 8);
            b.descarga(chao.add(Math.cos(a) * r, 0, Math.sin(a) * r), alto.add(Math.cos(a) * 2, -1, Math.sin(a) * 2), 1.4, 0.05, claro, 0.75 * alfa, (long) (b.t * 8) + i * 17L);
        }
        if (!primeira) b.aura(pes, 2.6, 0.6, cor, 0.7 * carga * alfa, 5);
    }

    /** O que cada transformação nova tem além da aura. */
    static void aura(Brilho b, VisaoLutador v, Player p, Vec3 pes, float aura, boolean primeira) {
        if (v.corAura == Poder.QUINTA_MARCHA && !primeira) {
            // Nuvem branca enrolada nos ombros.
            for (int i = 0; i < 14; i++) {
                double a = i * 0.449 + b.t * 1.2;
                b.orbe(Camada.COR, pes.add(Math.cos(a) * 0.75, 1.55 + 0.18 * Math.sin(a * 2 + b.t * 3), Math.sin(a) * 0.75), 0.27, 0xFFFFFF, 0.9 * aura, 0.6);
            }
        }
        if (v.corAura == Poder.OITAVO_PORTAO) {
            // Vapor de sangue subindo sem parar.
            for (int i = 0; i < (primeira ? 10 : 34); i++) {
                double f = (b.t * 1.5 + i * 0.618) % 1, g = i * 2.399, d = 0.45 + 0.5 * ((i * 0.377) % 1) + 0.3 * f;
                Vec3 q = pes.add(Math.cos(g) * d, 0.1 + 3.4 * f, Math.sin(g) * d);
                b.orbe(i % 3 == 0 ? Camada.COR : Camada.LUZ, q, 0.22 + 0.4 * f, i % 3 == 0 ? 0xB00810 : 0xFF2418, 0.5 * aura * Math.sin(Math.PI * f), 0.1);
            }
            if (!primeira) {
                b.aura(pes, 3.6, 0.95, 0xFF1A10, 0.95 * aura, v.entidade);
                for (int i = 0; i < 3; i++) b.descarga(pes.add(0, 0.3 + 0.6 * i, 0), pes.add(Math.cos(b.t * 9 + i * 2) * 1.2, 0.5 + i * 0.7, Math.sin(b.t * 9 + i * 2) * 1.2), 0.5, 0.03, 0xFF6A50, 0.9 * aura, (long) (b.t * 14) + i * 7L);
            }
        }
        if (v.corAura == Poder.SUSANOO) gigante(b, p, pes, aura, primeira);
    }

    /** Esqueleto de energia de cinco blocos em volta do dono: costelas, braços e cabeça. */
    private static void gigante(Brilho b, Player p, Vec3 pes, double a, boolean primeira) {
        double g = Math.toRadians(p.yBodyRot);
        Vec3 frente = new Vec3(-Math.sin(g), 0, Math.cos(g)), lado = new Vec3(-frente.z, 0, frente.x);
        int cor = Poder.SUSANOO.cor, claro = 0xC9A6FF;
        double forte = primeira ? 0.35 : 1;
        for (int i = 0; i < 6; i++) {
            double h = 0.7 + i * 0.5, r = 1.5 - Math.abs(i - 2.5) * 0.13;
            Vec3[] q = new Vec3[15];
            double[] larg = new double[15], al = new double[15];
            for (int k = 0; k < 15; k++) {
                double t = -2.75 + 5.5 * k / 14;
                q[k] = pes.add(0, h - 0.35 * Math.cos(t), 0).add(frente.scale(-Math.cos(t) * r)).add(lado.scale(Math.sin(t) * r * 1.15));
                larg[k] = 0.11;
                al[k] = a * forte;
            }
            b.fita(Camada.LUZ, q, Brilho.vezes(larg, 3), cor, Brilho.vezes(al, 0.5), 0);
            b.fita(Camada.COR, q, larg, claro, Brilho.vezes(al, 0.85), 0.5);
        }
        if (primeira) return;
        // Corpo em chamas, espinha e ombreiras.
        b.aura(pes, 5.4, 2.3, cor, 0.9 * a, p.getId());
        b.aura(pes, 4.2, 1.7, 0x8A5CFF, 0.6 * a, p.getId() + 9L);
        b.fita(Camada.COR, new Vec3[]{pes.add(0, 0.4, 0).add(frente.scale(-1.35)), pes.add(0, 2.2, 0).add(frente.scale(-1.5)), pes.add(0, 3.9, 0).add(frente.scale(-0.4))}, new double[]{0.12, 0.2, 0.26}, claro, new double[]{0.7 * a, 0.9 * a, 0.9 * a}, 0.5);
        b.fita(Camada.COR, new Vec3[]{pes.add(0, 3.55, 0).add(lado.scale(-1.7)), pes.add(0, 3.85, 0), pes.add(0, 3.55, 0).add(lado.scale(1.7))}, new double[]{0.4, 0.28, 0.4}, cor, new double[]{0.85 * a, 0.85 * a, 0.85 * a}, 0.4);
        Vec3 cabeca = pes.add(0, 4.4, 0);
        b.orbe(Camada.LUZ, cabeca, 1.9, cor, 0.5 * a, 0);
        b.orbe(Camada.COR, cabeca, 0.72, 0x5A2AC0, 0.8 * a, 0.5);
        for (int s = -1; s <= 1; s += 2) {
            b.orbe(Camada.COR, cabeca.add(frente.scale(0.6)).add(lado.scale(0.27 * s)).add(0, 0.08, 0), 0.16, 0xFFF6C0, a, 0.5);
            b.ponta(Camada.COR, cabeca.add(lado.scale(0.4 * s)).add(0, 0.45, 0), cabeca.add(lado.scale(0.8 * s)).add(0, 0.9, 0), cabeca.add(lado.scale(0.7 * s)).add(0, 1.5, 0), 0.16, cor, claro);
            Vec3 ombro = pes.add(0, 3.5, 0).add(lado.scale(1.5 * s)), cotovelo = pes.add(0, 2.2, 0).add(lado.scale(2.4 * s)).add(frente.scale(0.3)), mao = pes.add(0, 2, 0).add(lado.scale(1.9 * s)).add(frente.scale(1.7));
            Vec3[] braco = {ombro, cotovelo, mao};
            b.fita(Camada.LUZ, braco, new double[]{0.7, 0.55, 0.6}, cor, new double[]{0.5 * a, 0.5 * a, 0.5 * a}, 0);
            b.fita(Camada.COR, braco, new double[]{0.24, 0.17, 0.26}, claro, new double[]{0.85 * a, 0.85 * a, 0.9 * a}, 0.5);
            if (s > 0) {
                // Espada de energia na mão direita.
                Vec3 fim = mao.add(0, 3.6, 0).add(frente.scale(1.2));
                b.fita(Camada.LUZ, new Vec3[]{mao, fim}, new double[]{0.6, 0.3}, cor, new double[]{0.7 * a, 0.5 * a}, 0);
                b.fita(Camada.COR, new Vec3[]{mao, mao.lerp(fim, 0.8), fim}, new double[]{0.13, 0.16, 0.01}, 0xF0E6FF, new double[]{a, a, a}, 0.6);
            }
        }
    }
}
