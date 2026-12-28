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

    SHORYUKEN("shoryuken", "Shoryuken", 18, 7, 0xFF7A24),
    LEIGAN("leigan", "Leigan", 20, 7, 0x5CC8FF),
    CHAMAS_NEGRAS("chamas_negras", "Chamas Negras Mortais", 55, 30, 0x5A1E8C),
    FORCA_PEGASO("forca_pegaso", "Me Dê Sua Força, Pégaso", 32, 12, 0x9CD4FF),
    COLERA_DO_DRAGAO("colera_do_dragao", "Cólera do Dragão", 34, 15, 0x3CE07A),
    EXCALIBUR("excalibur", "Excalibur", 30, 12, 0xFFE07A),
    EXECUCAO_AURORA("execucao_aurora", "Execução Aurora", 48, 25, 0xA8F4FF),
    OUTRA_DIMENSAO("outra_dimensao", "Outra Dimensão", 45, 25, 0x7A4CFF),
    EXPLOSAO_GALACTICA("explosao_galactica", "Explosão Galáctica", 60, 35, 0xFFC46A),
    CORRENTE_DE_ANDROMEDA("corrente_de_andromeda", "Corrente de Andrômeda", 28, 14, 0xF0B8E0),
    AVE_FENIX("ave_fenix", "Ave Fênix", 36, 14, 0xFF6A1A),
    AGULHA_ESCARLATE("agulha_escarlate", "Agulha Escarlate", 32, 14, 0xFF1E3C),
    RELAMPAGO_DE_PLASMA("relampago_de_plasma", "Relâmpago de Plasma", 36, 16, 0xFFE84A),
    PUNHOS_ESPECTRAIS("punhos_espectrais", "Punhos Espectrais", 34, 15, 0xA86CFF),
    ERGA_SE("erga_se", "Erga-se", 50, 70, 0x6A3CFF),
    ZOLTRAAK("zoltraak", "Zoltraak", 16, 4, 0xC8B4FF),
    SESSENTA_E_QUATRO_PALMAS("sessenta_e_quatro_palmas", "Sessenta e Quatro Palmas", 34, 16, 0x7CC8FF),
    LOTUS_PRIMARIA("lotus_primaria", "Lótus Primária", 28, 14, 0xB8F07A),
    CAIXAO_DE_AREIA("caixao_de_areia", "Caixão de Areia", 34, 16, 0xD8B06A),
    KIKOHO("kikoho", "Kikoho", 50, 20, 0xFFF0A0),

    MURALHA_DE_CRISTAL("muralha_de_cristal", "Muralha de Cristal", 30, 22, 0xC8F0FF),
    CHIFRADA_SOLAR("chifrada_solar", "Chifrada Solar", 28, 11, 0xFF8A2E),
    ESTOURO_DA_MANADA("estouro_da_manada", "Estouro da Manada", 42, 20, 0x9CCB5A),
    ESPELHO_PARTIDO("espelho_partido", "Espelho Partido", 36, 16, 0xBFE0FF),
    MARE_DE_PRATA("mare_de_prata", "Maré de Prata", 34, 16, 0xA8D8F0),
    RUGIDO_DO_MEIO_DIA("rugido_do_meio_dia", "Rugido do Meio-Dia", 36, 16, 0xFFB52E),
    JARDIM_DE_LUZ("jardim_de_luz", "Jardim de Luz", 40, 24, 0xE8B8FF),
    PESO_DO_MUNDO("peso_do_mundo", "Peso do Mundo", 44, 20, 0xFFD870),
    FERRAO_DO_CREPUSCULO("ferrao_do_crepusculo", "Ferrão do Crepúsculo", 34, 14, 0xE0407A),
    FLECHA_DO_INFINITO("flecha_do_infinito", "Flecha do Infinito", 40, 18, 0xC49CFF),
    SALTO_DA_MONTANHA("salto_da_montanha", "Salto da Montanha", 34, 15, 0xD8B080),
    RIO_DE_ESTRELAS("rio_de_estrelas", "Rio de Estrelas", 36, 16, 0x6CA8FF),
    CARDUME_CELESTE("cardume_celeste", "Cardume Celeste", 38, 18, 0xFF9CD0),
    ULTIMA_ESTRELA("ultima_estrela", "Última Estrela", 100, 600, 0x8CB8FF),
    RAPOSA_BOREAL("raposa_boreal", "Raposa Boreal", 70, 100, 0x5CF0C8),
    ARMADURA_ARIES("armadura_aries", "Armadura de Áries", 50, 60, 0xFF6A3C),
    ARMADURA_TOURO("armadura_touro", "Armadura de Touro", 50, 60, 0x8FD45A),
    ARMADURA_GEMEOS("armadura_gemeos", "Armadura de Gêmeos", 50, 60, 0xFFE36A),
    ARMADURA_CANCER("armadura_cancer", "Armadura de Câncer", 50, 60, 0x6AD8F0),
    ARMADURA_LEAO("armadura_leao", "Armadura de Leão", 50, 60, 0xFFB02E),
    ARMADURA_VIRGEM("armadura_virgem", "Armadura de Virgem", 50, 60, 0xE8C8FF),
    ARMADURA_LIBRA("armadura_libra", "Armadura de Libra", 50, 60, 0x8CF0D0),
    ARMADURA_ESCORPIAO("armadura_escorpiao", "Armadura de Escorpião", 50, 60, 0xE0305A),
    ARMADURA_SAGITARIO("armadura_sagitario", "Armadura de Sagitário", 50, 60, 0xB07CFF),
    ARMADURA_CAPRICORNIO("armadura_capricornio", "Armadura de Capricórnio", 50, 60, 0xC09A70),
    ARMADURA_AQUARIO("armadura_aquario", "Armadura de Aquário", 50, 60, 0x4C9CFF),
    ARMADURA_PEIXES("armadura_peixes", "Armadura de Peixes", 50, 60, 0xFF8AC8),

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

    /** As doze armaduras das constelações. */
    public boolean armadura() {
        return ordinal() >= ARMADURA_ARIES.ordinal() && ordinal() <= ARMADURA_PEIXES.ordinal();
    }

    public boolean feitico() {
        return this == TROVAO || this == ABISMO;
    }

    /** Ficam ligadas por um tempo; ligar uma desliga a outra. */
    public boolean transformacao() {
        return switch (this) {
            case SUPER_SAIYAJIN, KAIOKEN, BANKAI, INSTINTO_SUPERIOR, SUSANOO, QUINTA_MARCHA, OITAVO_PORTAO -> true;
            default -> armadura();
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
