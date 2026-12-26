package br.com.gritodepoder.poder;

/** Todos os poderes do mod. A ordem é usada na rede: só acrescente no fim. */
public enum Poder {
    KAMEHAMEHA("kamehameha", "Kamehameha", 20, 0x2FA8FF),
    GENKI_DAMA("genki_dama", "Genki Dama", 45, 0x7FE0FF),
    RASENGAN("rasengan", "Rasengan", 20, 0x3F9BFF),
    CHIDORI("chidori", "Chidori", 20, 0x9FC4FF),
    SHINRA_TENSEI("shinra_tensei", "Shinra Tensei", 35, 0xA77BFF),
    SUPER_SAIYAJIN("super_saiyajin", "Super Saiyajin", 15, 0xFFC928);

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
