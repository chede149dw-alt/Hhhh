package br.chede.sinopartido.magia;

import net.minecraft.network.chat.Component;
import net.minecraft.network.chat.MutableComponent;

import java.text.Normalizer;
import java.util.HashSet;
import java.util.Locale;
import java.util.Set;

/**
 * Feitiços e as palavras que os conjuram. As frases foram escolhidas por serem bem
 * reconhecidas pelo modelo de voz offline em português.
 */
public enum Feitico {
    //        id              palavras          escola       cor       mana veio recarga nível porNível
    CHAMA("chama_acesa", "chama acesa", "brasa", 0xFF7A2E, 12, 0, 20, 1, true),
    AGUA_CALMA("agua_calma", "água calma", "mare", 0x5AC8F5, 28, 0, 160, 1, true),
    VENTO_CORTANTE("vento_cortante", "vento cortante", "vento", 0xCFF5E7, 16, 0, 40, 3, true),
    RAIZ_FUNDA("raiz_funda", "raiz funda", "raiz", 0x7FA650, 24, 0, 180, 6, true),
    ONDA_FORTE("onda_forte", "onda forte", "mare", 0x2F9BE0, 22, 0, 140, 9, true),
    ESTRELA_VIVA("estrela_viva", "estrela viva", "eco", 0xFFE27A, 34, 0, 240, 13, true),
    CHUVA_DE_FOGO("chuva_de_fogo", "chuva de fogo", "brasa", 0xFF5722, 55, 0, 500, 18, true),
    ASAS_DO_VENTO("asas_do_vento", "asas do vento", "vento", 0xE8FFF8, 20, 0, 200, 5, false),
    TERRA_FIRME("terra_firme", "terra firme", "raiz", 0x9A7B4F, 26, 0, 240, 8, false),
    TOQUE_DO_SINO("toque_do_sino", "toque do sino", "eco", 0xF2D35B, 40, 0, 360, 12, false),
    MANTO_DA_NOITE("manto_da_noite", "manto da noite", "penumbra", 0x6A4FB0, 30, 0, 400, 10, false),
    FOME_DA_SOMBRA("fome_da_sombra", "fome da sombra", "penumbra", 0x8E3FC0, 32, 0, 200, 15, false),
    PULSO_DO_MUNDO("pulso_do_mundo", "pulso do mundo", "veio", 0x4FF0C8, 0, 50, 900, 10, false),
    DRAGAO_ANTIGO("dragao_antigo", "dragão antigo", "veio", 0x2FE0D0, 0, 90, 1200, 20, false),
    LUA_CHEIA("lua_cheia", "lua cheia", "eco", 0xDCE6FF, 14, 0, 300, 2, true),
    PASSO_LEVE("passo_leve", "passo leve", "vento", 0xB8F0D8, 18, 0, 400, 4, true),
    CASCA_DURA("casca_dura", "casca dura", "raiz", 0xA88A5A, 26, 0, 500, 7, true),
    SANGUE_QUENTE("sangue_quente", "sangue quente", "brasa", 0xE8503A, 32, 0, 600, 11, true),
    RAIO_AZUL("raio_azul", "raio azul", "vento", 0x6AA8FF, 36, 0, 120, 16, true),
    FOLHA_LIMPA("folha_limpa", "folha limpa", "raiz", 0xA8E07A, 20, 0, 300, 5, false),
    OLHO_FECHADO("olho_fechado", "olho fechado", "penumbra", 0x5A4A8A, 28, 0, 400, 8, false),
    AREIA_MOVEDICA("areia_movedica", "areia movediça", "raiz", 0xD8B878, 34, 0, 360, 14, false),
    LOBO_DA_MATA("lobo_da_mata", "lobo da mata", "veio", 0xE08A3A, 50, 0, 1200, 12, false),
    CAMINHO_DE_CASA("caminho_de_casa", "caminho de casa", "eco", 0xF2D8A0, 40, 0, 6000, 10, false);

    public final String id, palavras, escola;
    public final int cor, mana, veio, recarga, nivel;
    public final boolean porNivel;

    Feitico(String id, String palavras, String escola, int cor, int mana, int veio, int recarga, int nivel, boolean porNivel) {
        this.id = id; this.palavras = palavras; this.escola = escola; this.cor = cor; this.mana = mana; this.veio = veio;
        this.recarga = recarga; this.nivel = nivel; this.porNivel = porNivel;
    }

    public int bit() { return 1 << ordinal(); }
    public MutableComponent nome() { return Component.translatable("feitico.sinopartido." + id); }
    public MutableComponent descricao() { return Component.translatable("feitico.sinopartido." + id + ".desc"); }
    public static Feitico de(int i) { return i >= 0 && i < values().length ? values()[i] : CHAMA; }

    // ---------------------------------------------------------------- casamento da fala
    private static final Set<String> LIGACAO = Set.of("de", "do", "da", "dos", "das", "o", "a", "unk");

    public static String limpar(String s) {
        return Normalizer.normalize(s.toLowerCase(Locale.ROOT), Normalizer.Form.NFD).replaceAll("\\p{M}", "").replaceAll("[^a-z ]", " ").trim();
    }

    private static Set<String> termos(String s) {
        Set<String> r = new HashSet<>();
        for (String p : limpar(s).split("\\s+")) if (!p.isEmpty() && !LIGACAO.contains(p)) r.add(p);
        return r;
    }

    /**
     * Encontra o feitiço falado. Aceita frase parcial quando a palavra ouvida só existe
     * em um feitiço (ex.: só "estrela"); em caso de empate devolve null.
     */
    public static Feitico ouvir(String fala) {
        Set<String> dito = termos(fala);
        if (dito.isEmpty()) return null;
        Feitico melhor = null; double nota = 0; boolean empate = false;
        for (Feitico f : values()) {
            Set<String> t = termos(f.palavras);
            int n = 0; for (String p : t) if (dito.contains(p)) n++;
            double q = n / (double) t.size();
            if (q > nota + 1e-6) { melhor = f; nota = q; empate = false; }
            else if (n > 0 && Math.abs(q - nota) < 1e-6) empate = true;
        }
        if (empate) { // "do vento" só cabe em "asas do vento"
            String s = limpar(fala.replace("[unk]", " ")).replaceAll(" +", " "); melhor = null;
            for (Feitico f : values()) if (limpar(f.palavras).contains(s)) { if (melhor != null) return null; melhor = f; }
            return melhor;
        }
        return nota >= 0.5 ? melhor : null;
    }
}
