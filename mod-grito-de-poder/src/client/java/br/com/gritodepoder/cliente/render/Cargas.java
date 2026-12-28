package br.com.gritodepoder.cliente.render;

import br.com.gritodepoder.cliente.VisaoLutador;
import br.com.gritodepoder.cliente.render.Brilho.Camada;
import br.com.gritodepoder.poder.Fase;
import br.com.gritodepoder.poder.Poder;
import net.minecraft.util.Mth;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.phys.Vec3;

/** O que aparece no corpo do jogador enquanto ele prepara ou solta cada golpe de "fala e sai". */
final class Cargas {
    private static final Vec3 X = new Vec3(1, 0, 0), Y = new Vec3(0, 1, 0), Z = new Vec3(0, 0, 1);

    private Cargas() {
    }

    static void desenhar(Brilho b, VisaoLutador v, Player p, Vec3 pes, Vec3 olho, Vec3 olhar, float pt, float carga, boolean primeira) {
        boolean preparo = v.fase == Fase.CARREGANDO;
        double tempo = v.ticksFase + pt, some = preparo ? 1 : Math.max(0, 1 - tempo / 8);
        int cor = v.poder.cor;
        switch (v.poder) {
            case MURALHA_DE_TERRA, ESTACAS_DE_PEDRA, TERREMOTO, PRISAO_DE_TERRA -> {
                // O chão racha e acende embaixo dos pés.
                double f = preparo ? carga : 1, r = v.poder == Poder.TERREMOTO && !preparo ? v.alcance(pt) * Math.min(1, tempo / 12) : 1.8 * f;
                double a = v.poder == Poder.TERREMOTO ? Mth.clamp((50 - tempo) / 12, 0, 1) : some;
                int quantas = v.poder == Poder.TERREMOTO ? 15 : 7;
                for (int i = 0; i < quantas; i++) {
                    b.rachadura(pes.add(0, 0.025, 0), i * Mth.TWO_PI / quantas, 0.3, r, 0.05 + r * 0.016, 0x1C1008, 0.9 * a, i + v.entidade * 31L);
                }
                b.anel(Camada.LUZ, pes.add(0, 0.05, 0), X, Z, r * 0.9, 0.5, cor, 0.55 * a);
                if (!primeira) b.aura(pes, 1.7, 0.6, cor, 0.55 * some, v.entidade);
            }
            case METEORO -> {
                Vec3 m = maos(p, pes, olho, olhar, pt, primeira, 0, 2.35, 0.1);
                DesenhoSoltos.bolaDeFogo(b, m, (primeira ? 0.1 : 0.24) * carga * some);
                if (!primeira) b.aura(pes, 2.0, 0.6, cor, 0.7 * carga * some, v.entidade);
                b.sucao(m, 3, 18, 0xFF9A40, 0.8 * some, 1.4, 0.03);
            }
            case BOLA_DE_FOGO -> {
                Vec3 m = primeira ? olho.add(olhar.scale(1.1)).add(0, -0.32, 0) : olho.add(olhar.scale(0.55)).add(0, -0.12, 0);
                DesenhoSoltos.bolaDeFogo(b, m, (primeira ? 0.12 : 0.20) * carga * some);
                b.sucao(m, primeira ? 1 : 1.8, 16, 0xFF9A40, 0.8 * some, 1.8, primeira ? 0.01 : 0.03);
            }
            case AMATERASU -> {
                if (primeira) return;
                // O olho que lança as chamas acende e chora sangue.
                Vec3 lado = olhar.cross(Y).normalize(), o = olho.add(olhar.scale(0.27)).add(lado.scale(-0.125)).add(0, -0.03, 0);
                b.orbe(Camada.COR, o, 0.07, 0xE01020, carga * some, 0.6);
                b.orbe(Camada.LUZ, o, 0.5, 0xFF2030, 0.8 * carga * some, 0);
                b.fita(Camada.COR, new Vec3[]{o, o.add(0, -0.16 * carga, 0)}, new double[]{0.022, 0.014}, 0x9A0012, new double[]{some, some}, 0.6);
            }
            case DRAGAO_DE_AGUA -> {
                for (int i = 0; i < 3; i++) espiralDoCorpo(b, pes, i * 2.094, 0.95, 2.3 * carga, cor, 0x9FE8FF, some, primeira);
            }
            case ERA_DO_GELO -> {
                double f = (b.t * 1.8) % 1;
                b.anel(Camada.LUZ, pes.add(0, 0.06, 0), X, Z, 0.4 + 1.8 * f, 0.5, 0xCFF6FF, 0.8 * some * (1 - f));
                for (int i = 0; i < 14; i++) {
                    double g = i * 2.399 + b.t * 1.5, h = (b.t * 0.7 + i * 0.17) % 1;
                    floco(b, pes.add(Math.cos(g) * (0.6 + 0.6 * h), h * 2.2, Math.sin(g) * (0.6 + 0.6 * h)), 0.09, some * Math.sin(Math.PI * h));
                }
            }
            case TORNADO -> {
                for (int i = 0; i < 4; i++) espiralDoCorpo(b, pes, i * 1.571, 0.9 + 0.12 * i, 2.4 * carga, 0xDCEEEA, 0xFFFFFF, 0.7 * some, primeira);
            }
            case KIRIN -> {
                Vec3 m = maos(p, pes, olho, olhar, pt, primeira, 0.36, 2.35, 0.05);
                b.orbe(Camada.LUZ, m, (primeira ? 0.7 : 1.6) * carga, 0x5C9CFF, 0.6 * some, 0);
                b.orbe(Camada.COR, m, (primeira ? 0.05 : 0.14) * carga, 0xF4FAFF, some, 0.5);
                for (int i = 0; i < 6; i++) {
                    double g = i * 1.047 + Math.floor(b.t * 12);
                    b.descarga(m, m.add(new Vec3(Math.cos(g), 0.5 * Math.sin(g * 3), Math.sin(g)).scale(primeira ? 0.4 : 0.95 * carga)), 0.4, primeira ? 0.005 : 0.016, cor, some, i);
                }
                if (!primeira) b.descarga(m, m.add(Math.sin(b.t * 3), 14, Math.cos(b.t * 2)), 2.2, 0.03, cor, 0.8 * carga * some, 77);
            }
            case FINAL_FLASH -> {
                if (preparo) finalFlash(b, p, pes, olho, olhar, pt, carga, primeira);
                else DesenhoPoderes.feixe(b, DesenhoPoderes.maosNaFrente(pes, olho, olhar, primeira), olho.add(olhar.scale(v.alcance(pt))), carga, Math.min(1, tempo / 4.0), 1.1, primeira, DesenhoPoderes.AMARELO);
            }
            case MAKANKOSAPPO -> {
                if (preparo) {
                    Vec3 dedo = primeira ? olho.add(olhar.scale(0.9)).add(0, 0.16, 0) : olho.add(olhar.scale(0.36)).add(0, 0.1, 0);
                    double e = primeira ? 0.4 : 1;
                    b.orbe(Camada.LUZ, dedo, 1.4 * e * carga, 0xB050FF, 0.6, 0);
                    b.orbe(Camada.COR, dedo, 0.12 * e * carga, 0xFFF6C0, 1, 0.5);
                    b.sucao(dedo, 1.8 * e, 24, 0xD9A8FF, 0.9, 1.9, 0.022 * e);
                    for (int i = 0; i < 4; i++) {
                        double g = i * 1.57 + b.t * 11;
                        b.descarga(dedo, dedo.add(b.direita.scale(Math.cos(g) * 0.6 * e)).add(b.cima.scale(Math.sin(g) * 0.6 * e)), 0.3 * e, 0.012 * e, 0xFFE070, carga, i);
                    }
                } else perfurante(b, primeira ? olho.add(olhar.scale(0.9)).add(0, -0.25, 0) : olho.add(olhar.scale(1.0)).add(0, -0.12, 0), olho.add(olhar.scale(v.alcance(pt))), Mth.clamp((16 - tempo) / 6, 0, 1), primeira);
            }
            case KAIOKEN, BANKAI, SUPER_SAIYAJIN -> {
                double f = (b.t * 2.2) % 1;
                b.anel(Camada.LUZ, pes.add(0, 0.08, 0), X, Z, 1 + 2.2 * f, 0.7, cor, 0.8 * (1 - f));
                for (int i = 0; i < 4; i++) {
                    double g = i * 1.57 + b.t * 3;
                    b.descarga(pes.add(Math.cos(g) * 0.5, 0.2, Math.sin(g) * 0.5), pes.add(Math.cos(g + 0.9), 1.4 + i * 0.3, Math.sin(g + 0.9)), 0.9, 0.022, Brilho.clarear(cor, 0.3), carga, i + v.entidade);
                }
                if (v.poder == Poder.BANKAI) for (int i = 0; i < 4; i++) espiralDoCorpo(b, pes, i * 1.571, 1.4 - 0.6 * carga, 2.8, 0x12000A, cor, carga, primeira);
            }
            case TELETRANSPORTE -> {
                if (!primeira) b.orbe(Camada.LUZ, olho.add(olhar.scale(0.3)).add(0, 0.05, 0), 0.7 * carga, cor, 0.8 * some, 0);
            }
            case GETSUGA_TENSHOU -> {
                boolean preto = v.com(Poder.BANKAI);
                Vec3 m = DesenhoPoderes.maoDireita(p, pes, olho, olhar, pt, primeira);
                if (preparo) {
                    b.orbe(Camada.LUZ, m, (primeira ? 0.6 : 1.4) * carga, preto ? 0xFF1828 : cor, 0.7, 0);
                    b.orbe(Camada.COR, m, (primeira ? 0.07 : 0.17) * carga, preto ? 0x0A0008 : 0xFFFFFF, 1, 0.5);
                } else DesenhoSoltos.meiaLua(b, olho.add(olhar.scale(1.4)).add(0, -0.3, 0), olhar, 1.3, some, preto ? 0xFF1828 : 0x1E7BFF, preto ? 0x7A0010 : 0x7FD8FF, preto ? 0x08000A : 0xFFFFFF);
            }
            case GOMU_GOMU -> {
                if (preparo || primeira) return;
                // Riscos de velocidade correndo ao lado do braço.
                double comp = v.alcance(pt);
                for (int i = 0; i < 8; i++) {
                    double g = i * 0.785 + 0.3, d = ((b.t * 5 + i * 0.37) % 1) * comp;
                    Vec3 o = olho.add(b.direita.scale(Math.cos(g) * 0.45)).add(b.cima.scale(Math.sin(g) * 0.45 - 0.2));
                    b.fita(Camada.LUZ, new Vec3[]{o.add(olhar.scale(d)), o.add(olhar.scale(d + 1.6))}, new double[]{0.01, 0.025}, 0xFFFFFF, new double[]{0, 0.6}, 0.2);
                }
            }
            case HAKI_DO_REI -> {
                if (primeira) return;
                Vec3 lado = olhar.cross(Y).normalize();
                for (int s = -1; s <= 1; s += 2) b.orbe(Camada.LUZ, olho.add(olhar.scale(0.28)).add(lado.scale(0.125 * s)).add(0, -0.03, 0), 0.32, 0xFF2030, carga * some, 0.1);
                b.chamasEscuras(pes, 2.4, 0.75, 0x14000A, cor, 0.8 * carga * some, v.entidade);
            }
            case VAZIO_ROXO -> {
                if (preparo) vazioRoxo(b, p, pes, olho, olhar, pt, carga, primeira);
            }
            case ZA_WARUDO -> {
                double f = Math.min(1, tempo / 14);
                if (preparo && !primeira) relogio(b, pes.add(0, 1.4, 0).subtract(olhar.x * 0.9, 0, olhar.z * 0.9), 1.6 * carga, f, carga);
            }
            case EXPANSAO_DE_DOMINIO -> {
                double f = (b.t * 0.9) % 1;
                b.disco(Camada.COR, pes.add(0, 0.03, 0), 1.2 + 3 * carga, 0x3A0004, 0.75 * some, 0);
                b.anel(Camada.LUZ, pes.add(0, 0.06, 0), X, Z, 4.2 * carga * (1 - f), 0.8, cor, 0.8 * f * some);
                for (int i = 0; i < 9; i++) {
                    b.rachadura(pes.add(0, 0.04, 0), i * 0.698 + 0.3, 0.4, 3.6 * carga, 0.06, 0xC00010, 0.85 * some, i * 5L);
                }
                if (!primeira) b.chamasEscuras(pes, 2.3, 0.7, 0x180004, cor, 0.85 * carga * some, v.entidade);
            }
            default -> CenasNovas.carga(b, v, p, pes, olho, olhar, pt, carga, primeira);
        }
    }

    private static Vec3 maos(Player p, Vec3 pes, Vec3 olho, Vec3 olhar, float pt, boolean primeira, double dir, double alto, double frente) {
        if (primeira) return olho.add(olhar.scale(1.1)).add(olhar.cross(Y).normalize().scale(dir)).add(0, 0.42, 0);
        return DesenhoPoderes.noCorpo(p, pes, pt, dir, alto, frente);
    }

    /** Água ou vento subindo enrolado no corpo. */
    private static void espiralDoCorpo(Brilho b, Vec3 pes, double fase, double raio, double alto, int cor, int claro, double alfa, boolean primeira) {
        final int n = 26;
        Vec3[] p = new Vec3[n];
        double[] larg = new double[n], a = new double[n];
        for (int i = 0; i < n; i++) {
            double f = (double) i / (n - 1), g = fase + f * 7 - b.t * 7;
            p[i] = pes.add(Math.cos(g) * raio * (0.8 + 0.4 * f), 0.05 + f * alto * (primeira ? 0.5 : 1), Math.sin(g) * raio * (0.8 + 0.4 * f));
            larg[i] = 0.13 * Math.sin(Math.PI * Math.min(1, f + 0.1)) + 0.01;
            a[i] = alfa * Math.sin(Math.PI * Math.min(1, f * 0.95 + 0.05));
        }
        b.fita(Camada.COR, p, larg, cor, Brilho.vezes(a, 0.9), 0.5);
        b.fita(Camada.COR, p, Brilho.vezes(larg, 0.4), claro, a, 0.4);
        b.fita(Camada.LUZ, p, Brilho.vezes(larg, 2.4), cor, Brilho.vezes(a, 0.4), 0);
    }

    static void floco(Brilho b, Vec3 c, double r, double alfa) {
        for (int i = 0; i < 3; i++) {
            double g = i * 1.047;
            Vec3 d = b.direita.scale(Math.cos(g) * r).add(b.cima.scale(Math.sin(g) * r));
            b.fita(Camada.LUZ, new Vec3[]{c.subtract(d), c.add(d)}, new double[]{r * 0.18, r * 0.18}, 0xE8FBFF, new double[]{alfa, alfa}, 0.4);
        }
    }

    private static void finalFlash(Brilho b, Player p, Vec3 pes, Vec3 olho, Vec3 olhar, float pt, float carga, boolean primeira) {
        // Braços abertos; no fim as duas bolas se juntam na frente.
        double junta = Mth.clamp((carga - 0.72) / 0.28, 0, 1), e = primeira ? 0.5 : 1;
        Vec3 frente = DesenhoPoderes.maosNaFrente(pes, olho, olhar, primeira);
        for (int s = -1; s <= 1; s += 2) {
            Vec3 aberta = primeira ? olho.add(olhar.scale(1.1)).add(olhar.cross(Y).normalize().scale(0.75 * s)).add(0, -0.3, 0) : DesenhoPoderes.noCorpo(p, pes, pt, 0.98 * s, 1.36, 0.05);
            Vec3 c = aberta.lerp(frente, junta * junta);
            double r = (0.08 + 0.24 * carga) * e;
            b.orbe(Camada.LUZ, c, r * 5, 0xFFC020, 0.55, 0);
            b.orbe(Camada.COR, c, r * 1.4, 0xFFC61A, 0.95, 0.55);
            b.orbe(Camada.COR, c, r * 0.9, 0xFFFFF0, 1, 0.6);
            b.pontas(c, r * 4.6, 12, 0xFFE680, 0.5, b.t, 40 + s);
            b.sucao(c, 1.9 * e, 16, 0xFFE27A, 0.85, 1.9, 0.026 * e);
            for (int i = 0; i < 3; i++) {
                double g = i * 2.1 + b.t * 8;
                b.descarga(c, c.add(b.direita.scale(Math.cos(g) * r * 4)).add(b.cima.scale(Math.sin(g) * r * 4)), r * 2, 0.014 * e, 0xFFE27A, carga, i + s * 7L);
            }
        }
        if (!primeira) b.aura(pes, 2.3, 0.7, 0xFFD53A, 0.8 * carga, 91);
    }

    /** Feixe fino com duas espirais em volta, como uma broca. */
    private static void perfurante(Brilho b, Vec3 a, Vec3 fim, double alfa, boolean primeira) {
        double comp = a.distanceTo(fim);
        if (comp < 0.2 || alfa <= 0) return;
        Vec3 dir = fim.subtract(a).scale(1 / comp);
        Vec3 ex = (Math.abs(dir.y) > 0.95 ? X : dir.cross(Y)).normalize(), ey = dir.cross(ex);
        Vec3[] reta = {a, a.add(dir.scale(Math.min(comp * 0.4, primeira ? 5 : 1))), a.lerp(fim, 0.5), fim};
        double[] um = {alfa, alfa, alfa, alfa};
        double[] l = {0.02, 0.14, 0.18, 0.18};
        b.fita(Camada.LUZ, reta, Brilho.vezes(l, 4), 0xFFB040, Brilho.vezes(um, 0.5), 0);
        b.fita(Camada.COR, reta, l, 0xFFD24A, um, 0.6);
        b.fita(Camada.COR, reta, Brilho.vezes(l, 0.55), 0xFFFFFF, um, 0.6);
        final int n = (int) Mth.clamp(comp * 5, 30, 240);
        for (int s = 0; s < 2; s++) {
            Vec3[] p = new Vec3[n];
            double[] larg = new double[n], al = new double[n];
            for (int i = 0; i < n; i++) {
                double d = comp * i / (n - 1), g = d * 2.6 - b.t * 38 + s * Math.PI, r = 0.52 * (primeira ? Mth.clamp((d - 0.5) / 5, 0.05, 1) : Mth.clamp(0.3 + d / 2, 0, 1));
                p[i] = a.add(dir.scale(d)).add(ex.scale(Math.cos(g) * r)).add(ey.scale(Math.sin(g) * r));
                larg[i] = 0.10 * (primeira ? Mth.clamp(d / 5, 0.1, 1) : 1);
                al[i] = alfa * Mth.clamp(d / 1.2, 0, 1);
            }
            b.fita(Camada.LUZ, p, Brilho.vezes(larg, 3), 0x9A2BFF, Brilho.vezes(al, 0.55), 0);
            b.fita(Camada.COR, p, larg, 0xC46BFF, al, 0.5);
            b.fita(Camada.COR, p, Brilho.vezes(larg, 0.4), 0xF6E4FF, al, 0.5);
        }
        b.orbe(Camada.LUZ, fim, 2.4, 0xFFC860, 0.8 * alfa, 0);
        b.orbe(Camada.COR, fim, 0.4, 0xFFFFFF, alfa, 0.4);
        b.pontas(fim, 3.2, 16, 0xD9A8FF, 0.7 * alfa, b.t * 2, 8);
        if (!primeira) b.orbe(Camada.LUZ, a, 1.4, 0xC060FF, 0.7 * alfa, 0);
    }

    private static void vazioRoxo(Brilho b, Player p, Vec3 pes, Vec3 olho, Vec3 olhar, float pt, float carga, boolean primeira) {
        // Azul numa mão, vermelho na outra; quando se encostam viram roxo.
        double junta = Mth.clamp((carga - 0.55) / 0.3, 0, 1), nasce = Math.min(1, carga * 2.6), e = primeira ? 0.5 : 1;
        Vec3 lado = olhar.cross(Y).normalize(), meio = primeira ? olho.add(olhar.scale(1.3)).add(0, -0.12, 0) : olho.add(olhar.scale(1.15)).add(0, -0.15, 0);
        double roxo = Mth.clamp((carga - 0.8) / 0.2, 0, 1);
        for (int s = -1; s <= 1; s += 2) {
            int cor = s < 0 ? 0x2A6BFF : 0xFF2438;
            double g = junta * junta * Math.PI * 1.5;
            Vec3 c = meio.add(lado.scale(s * 0.85 * e * (1 - junta) * Math.cos(g))).add(b.cima.scale(s * 0.5 * e * (1 - junta) * Math.sin(g)));
            double r = 0.24 * e * nasce, a = 1 - roxo;
            b.orbe(Camada.LUZ, c, r * 4.5, cor, 0.65 * a, 0);
            b.orbe(Camada.COR, c, r * 1.15, cor, 0.95 * a, 0.7);
            b.orbe(Camada.COR, c, r * 0.55, 0xFFFFFF, 0.95 * a, 0.3);
            for (int i = 0; i < 4; i++) DesenhoPoderes.orbita(b, c, r * (1 + 0.12 * i), i * 0.8, i * 1.9, b.t * (2.5 + i) * s, r * 0.1, Brilho.clarear(cor, 0.5), 0.9 * a);
        }
        if (junta > 0.5) for (int i = 0; i < 5; i++) {
            double g = i * 1.257 + Math.floor(b.t * 15);
            b.descarga(meio, meio.add(lado.scale(Math.cos(g) * 1.3 * e)).add(b.cima.scale(Math.sin(g) * 1.3 * e)), 0.5 * e, 0.018 * e, 0xC070FF, junta, i);
        }
        DesenhoSoltos.vazio(b, meio, 0.62 * e * roxo, 1);
    }

    /** Mostrador de relógio dourado atrás de quem para o tempo. */
    static void relogio(Brilho b, Vec3 c, double r, double giro, double alfa) {
        Vec3 ex = b.direita, ey = b.cima;
        b.anel(Camada.COR, c, ex, ey, r, r * 0.10, 0xE8B820, 0.95 * alfa);
        b.anel(Camada.LUZ, c, ex, ey, r, r * 0.35, 0xFFE24A, 0.6 * alfa);
        b.anel(Camada.LUZ, c, ex, ey, r * 0.78, r * 0.06, 0xFFF0A0, 0.7 * alfa);
        for (int i = 0; i < 12; i++) {
            double g = i * Mth.TWO_PI / 12;
            Vec3 d = ex.scale(Math.cos(g)).add(ey.scale(Math.sin(g)));
            b.fita(Camada.COR, new Vec3[]{c.add(d.scale(r * 0.8)), c.add(d.scale(r * 0.94))}, new double[]{r * 0.03, r * 0.03}, 0xFFF6C0, new double[]{alfa, alfa}, 0.6);
        }
        double[][] ponteiros = {{giro * Mth.TWO_PI, 0.72, 0.035}, {giro * 0.5236 + 1.2, 0.48, 0.05}};
        for (double[] q : ponteiros) {
            double g = Math.PI / 2 - q[0];
            Vec3 d = ex.scale(Math.cos(g)).add(ey.scale(Math.sin(g)));
            b.fita(Camada.COR, new Vec3[]{c, c.add(d.scale(r * q[1]))}, new double[]{r * q[2], r * q[2] * 0.4}, 0xFFFFFF, new double[]{alfa, alfa}, 0.7);
        }
    }
}
