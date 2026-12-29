package br.chede.sinopartido.entidade;

import br.chede.sinopartido.entidade.Chefe.Golpe;

/** Os quatro arautos do sino. Cada um tem o próprio repertório de golpes. */
public enum TipoChefe {
    VORGRUN("vorgrun", 2.0f, 4.6f, 300, 11, 0.24, false, 0x4A3B2A, 0xFFB24A, new Golpe[]{Golpe.ESMAGAR, Golpe.ONDA, Golpe.INVOCAR}, new Golpe[]{Golpe.INVESTIDA, Golpe.CHUVA}),
    BOIUNA("boiuna", 2.4f, 3.0f, 380, 12, 0.30, false, 0x10261F, 0x46E08A, new Golpe[]{Golpe.MORDIDA, Golpe.INVESTIDA, Golpe.PROJETEIS}, new Golpe[]{Golpe.SOPRO, Golpe.ONDA}),
    ZUARANA("zuarana", 2.2f, 3.4f, 420, 11, 0.32, true, 0x2B1B12, 0xFFC02E, new Golpe[]{Golpe.PROJETEIS, Golpe.MERGULHO, Golpe.INVOCAR}, new Golpe[]{Golpe.CHUVA, Golpe.MORDIDA}),
    IGNAROC("ignaroc", 4.2f, 4.2f, 680, 15, 0.30, true, 0x1F2A38, 0x39E6D0, new Golpe[]{Golpe.SOPRO, Golpe.MERGULHO, Golpe.MORDIDA}, new Golpe[]{Golpe.CHUVA, Golpe.INVOCAR, Golpe.PROJETEIS}),
    MAPINGUARI("mapinguari", 3.4f, 6.2f, 900, 17, 0.25, false, 0x4A2E1E, 0xFF5A3A, new Golpe[]{Golpe.ESMAGAR, Golpe.ONDA, Golpe.SOPRO}, new Golpe[]{Golpe.INVESTIDA, Golpe.CHUVA, Golpe.INVOCAR}),
    BADALADOR("badalador", 3.6f, 6.0f, 1200, 19, 0.24, true, 0x2A2436, 0xFFE27A, new Golpe[]{Golpe.CHUVA, Golpe.PROJETEIS, Golpe.ONDA}, new Golpe[]{Golpe.MERGULHO, Golpe.INVOCAR, Golpe.SOPRO});

    /** Os quatro primeiros são os arautos do sino; o Mapinguari é um titã à parte. */
    public static final int ARAUTOS = 4;
    public br.chede.sinopartido.core.Elemento fraco() { return switch (this) { case VORGRUN, BADALADOR -> br.chede.sinopartido.core.Elemento.ECO; case BOIUNA, MAPINGUARI -> br.chede.sinopartido.core.Elemento.BRASA; case ZUARANA -> br.chede.sinopartido.core.Elemento.VENTO; case IGNAROC -> br.chede.sinopartido.core.Elemento.PENUMBRA; }; }

    public final String id;
    public final float largura, altura;
    public final double vida, dano, vel;
    public final boolean voa;
    public final int cor1, cor2;
    public final Golpe[] fase1, fase2;

    TipoChefe(String id, float l, float a, double vida, double dano, double vel, boolean voa, int c1, int c2, Golpe[] f1, Golpe[] f2) {
        this.id = id; largura = l; altura = a; this.vida = vida; this.dano = dano; this.vel = vel; this.voa = voa; cor1 = c1; cor2 = c2; fase1 = f1; fase2 = f2;
    }
}
