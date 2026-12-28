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
    EXPANSAO_DE_DOMINIO("expansao_de_dominio", "Santuário", 70, 60, 0xFF2B2B),

    HADOUKEN("hadouken", "Hadouken", 12, 4, 0x3FC8FF),
    KIENZAN("kienzan", "Kienzan", 22, 8, 0xFFE86A),
    CLARAO_SOLAR("clarao_solar", "Clarão Solar", 15, 15, 0xFFF6B0),
    BIG_BANG_ATTACK("big_bang_attack", "Big Bang Attack", 35, 15, 0x7FD8FF),
    MASENKO("masenko", "Masenko", 20, 8, 0xFFE04A),
    INSTINTO_SUPERIOR("instinto_superior", "Instinto Superior", 30, 60, 0xE6ECFF),
    TSUKUYOMI("tsukuyomi", "Tsukuyomi", 35, 25, 0xD0102A),
    SUSANOO("susanoo", "Susanoo", 30, 60, 0x8A4BFF),
    CLONES_DAS_SOMBRAS("clones_das_sombras", "Clones das Sombras", 30, 18, 0xFFA63A),
    SOCO_SERIO("soco_serio", "Soco Sério", 80, 60, 0xFFE9D0),
    GRAN_REY_CERO("gran_rey_cero", "Gran Rey Cero", 45, 22, 0xFF2B3C),
    SENBONZAKURA("senbonzakura", "Senbonzakura", 35, 20, 0xFF9CCB),
    QUINTA_MARCHA("quinta_marcha", "Quinta Marcha", 30, 60, 0xFFFFFF),
    SANTORYU("santoryu", "Santoryu", 22, 8, 0x6BE88A),
    DIABLE_JAMBE("diable_jambe", "Diable Jambe", 18, 6, 0xFF6A1E),
    PUNHO_DE_FOGO("punho_de_fogo", "Punho de Fogo", 30, 10, 0xFF8A1E),
    SHAMBLES("shambles", "Shambles", 10, 5, 0x5AB8FF),
    OITAVO_PORTAO("oitavo_portao", "Oitavo Portão", 40, 120, 0xFF1A1A),
    MESTRE_SAPO("mestre_sapo", "Jutsu de Invocação: Mestre Sapo", 60, 90, 0xE2602A),
    KURAMA("kurama", "Jutsu de Invocação: Kurama", 80, 120, 0xFF7A12),
    DETROIT_SMASH("detroit_smash", "Detroit Smash", 40, 18, 0x6AF0B0),
    PLUS_ULTRA("plus_ultra", "Plus Ultra", 5, 60, 0x7CFF6A),
    KOKUSEN("kokusen", "Kokusen", 25, 10, 0xFF1E3A),
    TECNICA_AZUL("tecnica_azul", "Técnica Azul", 35, 15, 0x2E6BFF),
    PO_DE_DIAMANTE("po_de_diamante", "Pó de Diamante", 28, 12, 0xC8F4FF),

    ESCUDO_AEREO("escudo_aereo", "Escudo de Ataque Aéreo", 12, 5, 0x54F08E),
    ESCUDO_EM_AREA("escudo_em_area", "Escudo em Área", 30, 25, 0x7CFFC4),
    MAHORAGA("mahoraga", "General Mahoraga", 80, 120, 0xF2EBD6),

    TROVAO("trovao", "Trovão", 100, 120, 0xB9A6FF),
    ABISMO("abismo", "Abismo", 100, 180, 0x7A2BFF);

    /** Os feitiços são ditos em versos, na ordem. O último é o nome do feitiço, e é ele que solta. */
    public static final int VERSOS = 5;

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

    /** O nome sem o "Jutsu de Invocação:" na frente, para caixas estreitas. */
    public String curto() {
        return nome.substring(nome.indexOf(": ") < 0 ? 0 : nome.indexOf(": ") + 2);
    }

    public boolean feitico() {
        return this == TROVAO || this == ABISMO;
    }

    /** Ficam ligadas por um tempo; ligar uma desliga a outra. */
    public boolean transformacao() {
        return switch (this) {
            case SUPER_SAIYAJIN, KAIOKEN, BANKAI, INSTINTO_SUPERIOR, SUSANOO, QUINTA_MARCHA, OITAVO_PORTAO -> true;
            default -> false;
        };
    }

    public static Poder porIndice(int i) {
        return i >= 0 && i < TODOS.length ? TODOS[i] : null;
    }

    public static Poder porId(String id) {
        for (Poder p : TODOS) if (p.id.equals(id)) return p;
        return null;
    }
}
