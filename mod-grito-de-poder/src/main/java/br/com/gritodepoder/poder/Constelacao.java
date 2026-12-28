package br.com.gritodepoder.poder;

import net.minecraft.core.Holder;
import net.minecraft.world.effect.MobEffect;
import net.minecraft.world.effect.MobEffects;

/** O desenho de estrelas de cada signo (x para a direita, y para cima, de -1 a 1), as linhas entre elas e o que a armadura dá a quem veste. */
public enum Constelacao {
    ARIES(Poder.ARMADURA_ARIES, new double[][]{{-0.95, 0.35}, {-0.1, 0.5}, {0.55, 0.12}, {0.8, -0.2}}, new int[][]{{0, 1}, {1, 2}, {2, 3}}, forca(3), fogo()),
    TOURO(Poder.ARMADURA_TOURO, new double[][]{{-0.95, 0.85}, {-0.3, 0.15}, {0, -0.15}, {0.25, 0.1}, {0.95, 0.7}, {0.1, -0.5}, {0.45, -0.9}}, new int[][]{{0, 1}, {1, 2}, {2, 3}, {3, 4}, {2, 5}, {5, 6}}, pele(2), forca(0)),
    GEMEOS(Poder.ARMADURA_GEMEOS, new double[][]{{-0.45, 0.95}, {-0.5, 0.2}, {-0.65, -0.85}, {0.45, 0.9}, {0.4, 0.15}, {0.6, -0.9}, {-0.15, 0.25}, {-0.95, 0.35}}, new int[][]{{0, 1}, {1, 2}, {3, 4}, {4, 5}, {1, 6}, {6, 4}, {1, 7}}, veloz(3), forca(0)),
    CANCER(Poder.ARMADURA_CANCER, new double[][]{{0, 0.95}, {0, 0.25}, {-0.1, -0.1}, {-0.85, -0.75}, {0.75, -0.6}}, new int[][]{{0, 1}, {1, 2}, {2, 3}, {2, 4}}, cura(1), pele(0), folego()),
    LEAO(Poder.ARMADURA_LEAO, new double[][]{{0.95, 0.75}, {0.6, 0.95}, {0.35, 0.65}, {0.45, 0.25}, {0.5, -0.25}, {-0.55, -0.1}, {-0.95, -0.5}, {-0.5, -0.5}}, new int[][]{{0, 1}, {1, 2}, {2, 3}, {3, 4}, {3, 5}, {5, 6}, {6, 7}, {7, 4}}, forca(2), veloz(1), fogo()),
    VIRGEM(Poder.ARMADURA_VIRGEM, new double[][]{{-0.9, 0.7}, {-0.35, 0.35}, {0.1, 0.45}, {0.35, 0.95}, {-0.1, -0.2}, {0.3, -0.75}, {0.85, 0.1}}, new int[][]{{0, 1}, {1, 2}, {2, 3}, {1, 4}, {4, 5}, {2, 6}}, cura(0), pele(1), escudo()),
    LIBRA(Poder.ARMADURA_LIBRA, new double[][]{{0, 0.9}, {-0.7, 0.25}, {0.65, 0.3}, {-0.8, -0.6}, {0.8, -0.55}}, new int[][]{{0, 1}, {0, 2}, {1, 2}, {1, 3}, {2, 4}}, forca(1), veloz(1), pele(0), cura(0)),
    ESCORPIAO(Poder.ARMADURA_ESCORPIAO, new double[][]{{0.95, 0.9}, {0.75, 0.55}, {0.95, 0.2}, {0.35, 0.35}, {0.05, -0.15}, {-0.1, -0.65}, {-0.5, -0.9}, {-0.85, -0.6}, {-0.65, -0.3}}, new int[][]{{0, 1}, {1, 2}, {1, 3}, {3, 4}, {4, 5}, {5, 6}, {6, 7}, {7, 8}}, forca(2), new Dom(MobEffects.NIGHT_VISION, 0), folego()),
    SAGITARIO(Poder.ARMADURA_SAGITARIO, new double[][]{{-0.95, 0}, {-0.35, 0.1}, {0.05, 0.75}, {0.1, 0.05}, {0.05, -0.7}, {0.85, 0.15}, {0.55, 0.5}, {0.5, -0.35}}, new int[][]{{0, 1}, {1, 2}, {1, 4}, {1, 3}, {3, 5}, {5, 6}, {5, 7}, {2, 3}, {3, 4}}, new Dom(MobEffects.JUMP, 3), veloz(1), forca(0), fogo()),
    CAPRICORNIO(Poder.ARMADURA_CAPRICORNIO, new double[][]{{-0.95, 0.75}, {-0.8, 0.45}, {-0.35, -0.5}, {0.05, -0.75}, {0.9, 0.35}, {0.2, 0.2}}, new int[][]{{0, 1}, {1, 2}, {2, 3}, {3, 4}, {4, 5}, {5, 1}}, pele(1), new Dom(MobEffects.DIG_SPEED, 2), forca(0)),
    AQUARIO(Poder.ARMADURA_AQUARIO, new double[][]{{0.9, 0.55}, {0.4, 0.6}, {0.05, 0.8}, {-0.25, 0.5}, {-0.1, 0.05}, {-0.5, -0.35}, {-0.1, -0.6}, {-0.75, -0.9}}, new int[][]{{0, 1}, {1, 2}, {2, 3}, {3, 4}, {4, 5}, {5, 6}, {6, 7}}, folego(), new Dom(MobEffects.DOLPHINS_GRACE, 0), veloz(2)),
    PEIXES(Poder.ARMADURA_PEIXES, new double[][]{{-0.95, 0.85}, {-0.6, 0.95}, {-0.65, 0.55}, {-0.4, -0.1}, {-0.1, -0.85}, {0.4, -0.35}, {0.75, 0.05}, {0.95, -0.15}, {0.9, -0.45}, {0.6, -0.3}}, new int[][]{{0, 1}, {1, 2}, {2, 0}, {2, 3}, {3, 4}, {4, 5}, {5, 6}, {6, 7}, {7, 8}, {8, 9}, {9, 6}}, cura(1), folego(), new Dom(MobEffects.CONDUIT_POWER, 0));

    /** Efeito que fica ligado enquanto a armadura está no corpo. */
    public record Dom(Holder<MobEffect> efeito, int nivel) {
    }

    /** Depois do chamado, em ticks: a estrela bate no chão, as peças formam a constelação, começam a vir para o corpo e tudo encaixa. */
    public static final int CAI = 14, FORMA = 28, VEM = 34, VESTIR = 74;

    public final Poder poder;
    public final double[][] estrelas;
    public final int[][] linhas;
    final Dom[] dons;

    Constelacao(Poder poder, double[][] estrelas, int[][] linhas, Dom... dons) {
        this.poder = poder;
        this.estrelas = estrelas;
        this.linhas = linhas;
        this.dons = dons;
    }

    private static Dom forca(int n) {
        return new Dom(MobEffects.DAMAGE_BOOST, n);
    }

    private static Dom veloz(int n) {
        return new Dom(MobEffects.MOVEMENT_SPEED, n);
    }

    private static Dom pele(int n) {
        return new Dom(MobEffects.DAMAGE_RESISTANCE, n);
    }

    private static Dom cura(int n) {
        return new Dom(MobEffects.REGENERATION, n);
    }

    private static Dom fogo() {
        return new Dom(MobEffects.FIRE_RESISTANCE, 0);
    }

    private static Dom folego() {
        return new Dom(MobEffects.WATER_BREATHING, 0);
    }

    private static Dom escudo() {
        return new Dom(MobEffects.SLOW_FALLING, 0);
    }

    public static Constelacao de(Poder p) {
        int i = p == null ? -1 : p.ordinal() - Poder.ARMADURA_ARIES.ordinal();
        return i >= 0 && i < values().length ? values()[i] : null;
    }
}
