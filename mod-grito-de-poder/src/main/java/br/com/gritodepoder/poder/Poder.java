package br.com.gritodepoder.poder;

/** Todos os poderes do mod. A ordem é usada na rede: só acrescente no fim. */
public enum Poder {
    KAMEHAMEHA("kamehameha", "Kamehameha", 20, 0x2FA8FF),
    GENKI_DAMA("genki_dama", "Genki Dama", 45, 0x7FE0FF),
    RASENGAN("rasengan", "Rasengan", 20, 0x3F9BFF),
    CHIDORI("chidori", "Chidori", 20, 0x9FC4FF),
    SHINRA_TENSEI("shinra_tensei", "Shinra Tensei", 35, 0xA77BFF),
    SUPER_SAIYAJIN("super_saiyajin", "Super Saiyajin", 15, 0xFFC928),

    MURALHA_DE_TERRA("muralha_de_terra", "Muralha de Terra", 15, 0xC98B4B),
    ESTACAS_DE_PEDRA("estacas_de_pedra", "Estacas de Pedra", 20, 0xC7A37C),
    TERREMOTO("terremoto", "Terremoto", 30, 0xD9994E),
    PRISAO_DE_TERRA("prisao_de_terra", "Prisão de Terra", 20, 0xB87A45),
    METEORO("meteoro", "Meteoro", 50, 0xFF7A2A),

    BOLA_DE_FOGO("bola_de_fogo", "Bola de Fogo", 20, 0xFF7A1E),
    AMATERASU("amaterasu", "Amaterasu", 30, 0x9A5CFF),
    DRAGAO_DE_AGUA("dragao_de_agua", "Dragão de Água", 35, 0x2E9BFF),
    ERA_DO_GELO("era_do_gelo", "Era do Gelo", 35, 0x9FEBFF),
    TORNADO("tornado", "Tornado", 35, 0xCFE8E4),
    KIRIN("kirin", "Kirin", 50, 0x86C8FF),

    FINAL_FLASH("final_flash", "Final Flash", 40, 0xFFD53A),
    MAKANKOSAPPO("makankosappo", "Makankosappo", 30, 0xC77BFF),
    KAIOKEN("kaioken", "Kaioken", 15, 0xFF3A2A),
    TELETRANSPORTE("teletransporte", "Teletransporte", 8, 0x8FE9FF),
    GETSUGA_TENSHOU("getsuga_tenshou", "Getsuga Tenshou", 18, 0x6FD0FF),
    BANKAI("bankai", "Bankai", 20, 0xFF2A3C),
    GOMU_GOMU("gomu_gomu", "Gomu Gomu no Pistol", 8, 0xFFB38A),
    HAKI_DO_REI("haki_do_rei", "Haki do Rei", 25, 0xE0264A),
    VAZIO_ROXO("vazio_roxo", "Vazio Roxo", 60, 0xA63BFF),
    ZA_WARUDO("za_warudo", "Za Warudo", 50, 0xFFE24A),
    EXPANSAO_DE_DOMINIO("expansao_de_dominio", "Santuário", 70, 0xFF2B2B);

    public static final Poder[] TODOS = values();

    public final String id;
    public final String nome;
    /** Ki mínimo para começar o golpe. */
    public final int custo;
    public final int cor;

    Poder(String id, String nome, int custo, int cor) {
        this.id = id;
        this.nome = nome;
        this.custo = custo;
        this.cor = cor;
    }

    public static Poder porIndice(int i) {
        return i >= 0 && i < TODOS.length ? TODOS[i] : null;
    }

    public static Poder porId(String id) {
        for (Poder p : TODOS) if (p.id.equals(id)) return p;
        return null;
    }
}
