package br.chede.sinopartido.core;

import br.chede.sinopartido.Registros;
import net.minecraft.world.item.ItemStack;

/** As missões dos soberanos: cinco capítulos por reino, um depois do outro. */
public final class Campanha {
    private Campanha() {}
    public static final int CAPITULOS = 5;
    private record Cap(int tipo, String alvo, int total, int moedas, int xp) {}
    private static Cap caca(String a, int n, int m, int x) { return new Cap(Missao.CACA, a.contains(":") ? a : "sinopartido:" + a, n, m, x); }
    private static Cap leva(String a, int n, int m, int x) { return new Cap(Missao.ENTREGA, a, n, m, x); }
    private static Cap faz(int t, String a, int n, int m, int x) { return new Cap(t, a, n, m, x); }

    private static final Cap[][] TODAS = {
            {caca("minecraft:zombie", 8, 40, 120), leva("minecraft:iron_ingot", 16, 55, 160), caca("escudeiro", 4, 80, 300), faz(Missao.MENSAGEIRO, "ormhald", 1, 110, 420), caca("vorgrun", 1, 180, 900)},
            {leva("minecraft:gold_ingot", 8, 45, 120), faz(Missao.LIBERTAR, "", 2, 70, 220), caca("estilhaco", 10, 85, 320), faz(Missao.ARENA, "", 1, 120, 450), caca("zuarana", 1, 180, 1000)},
            {caca("minecraft:skeleton", 8, 40, 120), leva("sinopartido:sonante_bruto", 12, 60, 180), caca("ceifador", 4, 90, 340), faz(Missao.BADALADA, "", 1, 130, 500), caca("ignaroc", 1, 220, 1300)},
            {faz(Missao.SANTUARIO, "", 1, 45, 140), caca("fiandeira", 5, 65, 220), leva("sinopartido:estilhaco_veio", 20, 85, 320), faz(Missao.MENSAGEIRO, "kessendra", 1, 110, 420), caca("boiuna", 1, 180, 1000)}};

    public static Missao capitulo(Reino r, int i) {
        Cap c = TODAS[r.ordinal()][i]; Missao m = new Missao();
        m.tipo = c.tipo; m.entrega = c.tipo == Missao.ENTREGA; m.alvo = c.alvo.isEmpty() ? "-" : c.alvo; m.total = c.total; m.moedas = c.moedas; m.xp = c.xp; m.reino = r.ordinal(); m.capitulo = i + 1;
        return m;
    }

    /** Presente extra de cada capítulo. */
    public static ItemStack premio(Reino r, int i) {
        return switch (i) {
            case 0 -> new ItemStack(Registros.POCAO_VIDA, 4);
            case 1 -> new ItemStack(Registros.LINGOTE_SONANTE, 6);
            case 2 -> new ItemStack(Registros.PLANTAS.get(switch (r) { case VALMORIA -> "casa"; case KESSENDRA -> "feira"; case ORMHALD -> "ferreiro"; case IGARAUNA -> "torre_mago"; }));
            case 3 -> new ItemStack(Registros.COROA, 3);
            default -> new ItemStack(switch (r) { case VALMORIA -> Registros.PEITORAL_CADENTE; case KESSENDRA -> Registros.BOTAS_CADENTE; case ORMHALD -> Registros.ELMO_CADENTE; case IGARAUNA -> Registros.CALCA_CADENTE; });
        };
    }
}
