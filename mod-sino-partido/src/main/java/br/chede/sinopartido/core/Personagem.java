package br.chede.sinopartido.core;

import br.chede.sinopartido.entidade.Companheiro.Papel;
import br.chede.sinopartido.entidade.Companheiro.Traco;
import net.minecraft.network.chat.Component;

import java.util.Locale;

/** O elenco: oito figuras da história e oito companheiros únicos, cada um com lugar no mundo. */
public enum Personagem {
    //          espécie       var reino           lugar na cidade
    UMBELINO(Especie.HUMANO, 0, null, -4, 12), IRAE(Especie.HUMANO, 1, Reino.VALMORIA, 5, 30), EDITE(Especie.HUMANO, 1, Reino.VALMORIA, 0, -28), TOME(Especie.GUARA, 1, Reino.VALMORIA, 9, -3),
    BALTAZAR(Especie.TATUM, 0, Reino.ORMHALD, -8, 9), NHANDU(Especie.ARARI, 1, Reino.KESSENDRA, 4, 24), CORA(Especie.JACARIN, 1, Reino.IGARAUNA, 5, 14), JACIARA(Especie.GUARA, 0, Reino.IGARAUNA, -6, 27),
    DANDARA(Especie.HUMANO, 0, Reino.VALMORIA, -7, 23, Papel.LANCA, Traco.CORAJOSO), PIPO(Especie.TATUM, 1, Reino.VALMORIA, 5, -10, Papel.CURA, Traco.SERENO),
    SAIRA(Especie.ARARI, 0, Reino.IGARAUNA, -5, -10, Papel.ARCO, Traco.AGIL), CUPIM(Especie.TATUM, 0, Reino.ORMHALD, 7, 23, Papel.LAMINA, Traco.ROBUSTO),
    LUA(Especie.GUARA, 0, Reino.KESSENDRA, -7, 23, Papel.LAMINA, Traco.FEROZ), OTTO(Especie.JACARIN, 0, Reino.IGARAUNA, 7, 23, Papel.CURA, Traco.ERUDITO),
    ZEFA(Especie.HUMANO, 1, Reino.KESSENDRA, 5, -10, Papel.ARCO, Traco.SORTUDO), IRIS(Especie.ARARI, 1, Reino.ORMHALD, -5, -10, Papel.CURA, Traco.LEAL);

    public final Especie especie; public final int var, x, z; public final Reino reino; public final Papel papel; public final Traco traco;
    Personagem(Especie e, int var, Reino r, int x, int z) { this(e, var, r, x, z, null, null); }
    Personagem(Especie e, int var, Reino r, int x, int z, Papel p, Traco t) { especie = e; this.var = var; reino = r; this.x = x; this.z = z; papel = p; traco = t; }

    public String id() { return name().toLowerCase(Locale.ROOT); }
    public int bit() { return 1 << ordinal(); }
    public boolean companheiro() { return papel != null; }
    public Component nome() { return Component.translatable("personagem.sinopartido." + id()); }
    public Component fala(String k, Object... a) { return Component.translatable("personagem.sinopartido." + id() + "." + k, a); }
    public static Personagem de(int i) { return i >= 0 && i < values().length ? values()[i] : null; }

    /** Mestre do juramento do jogador, entre os Primeiros Juramentados. */
    public Juramento mestre() { return switch (this) { case IRAE -> Juramento.GUARDIAO; case BALTAZAR -> Juramento.GUERREIRO; case NHANDU -> Juramento.LANCEIRO; case CORA -> Juramento.ARQUEIRO; default -> Juramento.NENHUM; }; }

    /** O que cada companheiro único exige para entrar no grupo. */
    public boolean aceita(Dados d) {
        return switch (this) {
            case DANDARA -> d.arenas >= 1; case PIPO -> d.missoesFeitas >= 3; case SAIRA -> d.reputacao[Reino.IGARAUNA.ordinal()] >= 20; case CUPIM -> d.reputacao[Reino.ORMHALD.ordinal()] >= 20;
            case LUA -> d.libertos >= 2; case OTTO -> d.nivel >= 8; case ZEFA -> d.nivel >= 15; case IRIS -> d.historia >= 8; default -> false;
        };
    }

    /** Missão de lealdade, que libera a assinatura do companheiro. */
    public Missao pedido() {
        Missao m = new Missao(); m.reino = ordinal(); m.capitulo = 100; m.moedas = 60; m.xp = 500; m.alvo = "-"; m.total = 1;
        switch (this) {
            case DANDARA -> { m.tipo = Missao.ARENA; m.total = 2; } case PIPO -> m.tipo = Missao.BADALADA; case SAIRA -> caca(m, "fiandeira", 6); case CUPIM -> { m.tipo = Missao.ENTREGA; m.entrega = true; m.alvo = "minecraft:oak_log"; m.total = 48; }
            case LUA -> { m.tipo = Missao.LIBERTAR; m.total = 2; } case OTTO -> { m.tipo = Missao.ENTREGA; m.entrega = true; m.alvo = "sinopartido:estilhaco_veio"; m.total = 16; } case ZEFA -> { m.tipo = Missao.ENTREGA; m.entrega = true; m.alvo = "minecraft:gunpowder"; m.total = 16; }
            default -> caca(m, "ceifador", 5);
        }
        return m;
    }
    private static void caca(Missao m, String a, int n) { m.tipo = Missao.CACA; m.alvo = "sinopartido:" + a; m.total = n; }
}
