package br.chede.sinopartido.entidade;

import br.chede.sinopartido.entidade.Chefe.Golpe;

/** Os quatro arautos do sino. Cada um tem o próprio repertório de golpes. */
public enum TipoChefe {
    VORGRUN("vorgrun", 2.0f, 4.6f, 300, 11, 0.24, false, 0x4A3B2A, 0xFFB24A, new Golpe[]{Golpe.ESMAGAR, Golpe.ONDA, Golpe.INVOCAR}, new Golpe[]{Golpe.INVESTIDA, Golpe.CHUVA}),
    BOIUNA("boiuna", 2.4f, 3.0f, 380, 12, 0.30, false, 0x10261F, 0x46E08A, new Golpe[]{Golpe.MORDIDA, Golpe.INVESTIDA, Golpe.PROJETEIS}, new Golpe[]{Golpe.SOPRO, Golpe.ONDA}),
    ZUARANA("zuarana", 2.2f, 3.4f, 420, 11, 0.32, true, 0x2B1B12, 0xFFC02E, new Golpe[]{Golpe.PROJETEIS, Golpe.MERGULHO, Golpe.INVOCAR}, new Golpe[]{Golpe.CHUVA, Golpe.MORDIDA}),
    IGNAROC("ignaroc", 4.2f, 4.2f, 680, 15, 0.30, true, 0x1F2A38, 0x39E6D0, new Golpe[]{Golpe.SOPRO, Golpe.MERGULHO, Golpe.MORDIDA}, new Golpe[]{Golpe.CHUVA, Golpe.INVOCAR, Golpe.PROJETEIS}),
    MAPINGUARI("mapinguari", 3.4f, 6.2f, 900, 17, 0.25, false, 0x4A2E1E, 0xFF5A3A, new Golpe[]{Golpe.ESMAGAR, Golpe.ONDA, Golpe.SOPRO}, new Golpe[]{Golpe.INVESTIDA, Golpe.CHUVA, Golpe.INVOCAR}),
    BADALADOR("badalador", 3.6f, 6.0f, 1200, 19, 0.24, true, 0x2A2436, 0xFFE27A, new Golpe[]{Golpe.CHUVA, Golpe.PROJETEIS, Golpe.ONDA}, new Golpe[]{Golpe.MERGULHO, Golpe.INVOCAR, Golpe.SOPRO}),
    OSSAMENTA("ossamenta", 1.8f, 4.0f, 420, 12, 0.27, false, 0xCDBF9F, 0x5FE0A0, new Golpe[]{Golpe.ESMAGAR, Golpe.INVOCAR, Golpe.SALTO}, new Golpe[]{Golpe.ONDA, Golpe.INVESTIDA, Golpe.CHUVA}),
    ORACULO("oraculo", 2.0f, 3.2f, 380, 12, 0.26, true, 0x8FA8D8, 0xD8F4FF, new Golpe[]{Golpe.PROJETEIS, Golpe.RAIOS, Golpe.CHUVA}, new Golpe[]{Golpe.SOPRO, Golpe.INVOCAR}),
    FORNALHA("fornalha", 2.8f, 4.2f, 560, 14, 0.22, false, 0x4A4040, 0xFF8A2E, new Golpe[]{Golpe.ESMAGAR, Golpe.POCAS, Golpe.SOPRO}, new Golpe[]{Golpe.ONDA, Golpe.RAIOS, Golpe.INVOCAR}),
    CUPINZEIRA("cupinzeira", 3.0f, 2.8f, 480, 12, 0.24, false, 0xB88A4A, 0xE8D070, new Golpe[]{Golpe.INVOCAR, Golpe.PROJETEIS, Golpe.MORDIDA}, new Golpe[]{Golpe.POCAS, Golpe.INVESTIDA, Golpe.ONDA}),
    REVERSO("reverso", 2.2f, 4.6f, 1000, 17, 0.32, true, 0x2A1F4A, 0xC88AFF, new Golpe[]{Golpe.RAIOS, Golpe.PROJETEIS, Golpe.SALTO}, new Golpe[]{Golpe.CHUVA, Golpe.SOPRO, Golpe.INVOCAR}),
    NAUFRAGA("naufraga", 3.4f, 3.6f, 720, 15, 0.27, false, 0x7A3A2E, 0x5AC8F5, new Golpe[]{Golpe.ESMAGAR, Golpe.POCAS, Golpe.ONDA}, new Golpe[]{Golpe.INVESTIDA, Golpe.CHUVA, Golpe.INVOCAR});

    /** Os quatro primeiros são os arautos do sino; o Mapinguari é um titã à parte. */
    public static final int ARAUTOS = 4;
    public br.chede.sinopartido.core.Elemento fraco() { return switch (this) { case FORNALHA -> br.chede.sinopartido.core.Elemento.MARE; case CUPINZEIRA -> br.chede.sinopartido.core.Elemento.BRASA; case ORACULO -> br.chede.sinopartido.core.Elemento.LAMINA; case REVERSO -> br.chede.sinopartido.core.Elemento.VEIO; case NAUFRAGA -> br.chede.sinopartido.core.Elemento.VENTO; case OSSAMENTA, VORGRUN, BADALADOR -> br.chede.sinopartido.core.Elemento.ECO; case BOIUNA, MAPINGUARI -> br.chede.sinopartido.core.Elemento.BRASA; case ZUARANA -> br.chede.sinopartido.core.Elemento.VENTO; case IGNAROC -> br.chede.sinopartido.core.Elemento.PENUMBRA; }; }

    /** Quem atende ao chamado de cada chefe. */
    public TipoMonstro lacaio(net.minecraft.util.RandomSource r) {
        return switch (this) { case VORGRUN -> TipoMonstro.RASTEJO; case ZUARANA -> TipoMonstro.VITRALHO; case MAPINGUARI -> TipoMonstro.TOUPEIRA; case BADALADOR -> r.nextBoolean() ? TipoMonstro.CEIFADOR : TipoMonstro.ESCUDEIRO; case OSSAMENTA -> TipoMonstro.OSSADO; case ORACULO, REVERSO -> TipoMonstro.ESPELHADO; case FORNALHA -> TipoMonstro.LAMPARINO; case NAUFRAGA -> TipoMonstro.SANGUESSU; case CUPINZEIRA -> r.nextBoolean() ? TipoMonstro.RASTEJO : TipoMonstro.SANGUESSU; default -> TipoMonstro.ESTILHACO; };
    }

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
