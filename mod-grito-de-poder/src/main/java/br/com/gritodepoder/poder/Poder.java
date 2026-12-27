package br.com.gritodepoder.poder;

/** Todos os poderes do mod. A ordem é usada na rede: só acrescente no fim. */
public enum Poder {
    KAMEHAMEHA("kamehameha", "Kamehameha", 20, 8, 0x2FA8FF),
    GENKI_DAMA("genki_dama", "Genki Dama", 45, 30, 0x7FE0FF),
    RASENGAN("rasengan", "Rasengan", 20, 10, 0x3F9BFF),
    CHIDORI("chidori", "Chidori", 20, 10, 0x9FC4FF),
    SHINRA_TENSEI("shinra_tensei", "Shinra Tensei", 35, 15, 0xA77BFF),
    SUPER_SAIYAJIN("super_saiyajin", "Super Saiyajin", 15, 30, 0xFFC928),

    MURALHA_DE_TERRA("muralha_de_terra", "Muralha de Terra", 15, 10, 0xC98B4B),
    ESTACAS_DE_PEDRA("estacas_de_pedra", "Estacas de Pedra", 20, 8, 0xC7A37C),
    TERREMOTO("terremoto", "Terremoto", 30, 15, 0xD9994E),
    PRISAO_DE_TERRA("prisao_de_terra", "Prisão de Terra", 20, 12, 0xB87A45),
    METEORO("meteoro", "Meteoro", 50, 30, 0xFF7A2A),

    BOLA_DE_FOGO("bola_de_fogo", "Bola de Fogo", 20, 6, 0xFF7A1E),
    AMATERASU("amaterasu", "Amaterasu", 30, 20, 0x9A5CFF),
    DRAGAO_DE_AGUA("dragao_de_agua", "Dragão de Água", 35, 15, 0x2E9BFF),
    ERA_DO_GELO("era_do_gelo", "Era do Gelo", 35, 20, 0x9FEBFF),
    TORNADO("tornado", "Tornado", 35, 20, 0xCFE8E4),
    KIRIN("kirin", "Kirin", 50, 25, 0x86C8FF),

    FINAL_FLASH("final_flash", "Final Flash", 40, 20, 0xFFD53A),
    MAKANKOSAPPO("makankosappo", "Makankosappo", 30, 10, 0xC77BFF),
    KAIOKEN("kaioken", "Kaioken", 15, 20, 0xFF3A2A),
    TELETRANSPORTE("teletransporte", "Teletransporte", 8, 4, 0x8FE9FF),
    GETSUGA_TENSHOU("getsuga_tenshou", "Getsuga Tenshou", 18, 5, 0x6FD0FF),
    BANKAI("bankai", "Bankai", 20, 30, 0xFF2A3C),
    GOMU_GOMU("gomu_gomu", "Gomu Gomu no Pistol", 8, 3, 0xFFB38A),
    HAKI_DO_REI("haki_do_rei", "Haki do Rei", 25, 20, 0xE0264A),
    VAZIO_ROXO("vazio_roxo", "Vazio Roxo", 60, 40, 0xA63BFF),
    ZA_WARUDO("za_warudo", "Za Warudo", 50, 40, 0xFFE24A),
    EXPANSAO_DE_DOMINIO("expansao_de_dominio", "Santuário", 70, 60, 0xFF2B2B);

    public static final Poder[] TODOS = values();

    public final String id;
    public final String nome;
    /** Ki mínimo para começar o golpe. */
    public final int custo;
    /** Segundos até poder usar o mesmo golpe de novo, contados de quando ele termina. */
    public final int espera;
    public final int cor;

    Poder(String id, String nome, int custo, int espera, int cor) {
        this.id = id;
        this.nome = nome;
        this.custo = custo;
        this.espera = espera;
        this.cor = cor;
    }

    /** Super Saiyajin, Kaioken e Bankai: ficam ligados por um tempo. */
    public boolean transformacao() {
        return this == SUPER_SAIYAJIN || this == KAIOKEN || this == BANKAI;
    }

    public static Poder porIndice(int i) {
        return i >= 0 && i < TODOS.length ? TODOS[i] : null;
    }

    public static Poder porId(String id) {
        for (Poder p : TODOS) if (p.id.equals(id)) return p;
        return null;
    }
}
