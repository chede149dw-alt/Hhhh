package br.chede.sinopartido.client;

import br.chede.sinopartido.core.Dados;
import br.chede.sinopartido.core.Especie;
import br.chede.sinopartido.core.Juramento;

import java.util.HashMap;
import java.util.Map;
import java.util.UUID;

/** Espelho, no cliente, do que o servidor mandou. */
public final class Estado {
    private Estado() {}
    public static Dados dados = new Dados();
    public static long dadosEm;
    public static final Map<UUID, Especie> ESPECIES = new HashMap<>();
    public static final Map<UUID, Juramento> JURAMENTOS = new HashMap<>();
    public static final Map<UUID, Integer> TITULO = new HashMap<>(); public static net.minecraft.nbt.ListTag grupo = new net.minecraft.nbt.ListTag();
    public static final Map<UUID, Integer> DOM = new HashMap<>();             // estágio da Forma Ancestral ativa
    public static final Map<Integer, float[]> ROLANDO = new HashMap<>();     // id -> {tick inicial, ângulo}
    public static int faltam, badalada, onda, ondas, restam; public static boolean hordaAtiva;
    public static float tremor;
    public static int feiticoAtual;
    // título grande no centro
    public static String tituloA = "", tituloB = ""; public static int tituloCor, tituloN; public static long tituloEm = -10000;
    // voz
    public static String ouvindo = ""; public static boolean microfone; public static long vozEm; public static float volume;

    public static Especie especieDe(UUID u) { return ESPECIES.getOrDefault(u, Especie.HUMANO); }
    public static void limpar() { dados = new Dados(); ESPECIES.clear(); JURAMENTOS.clear(); DOM.clear(); TITULO.clear(); grupo = new net.minecraft.nbt.ListTag(); ROLANDO.clear(); hordaAtiva = false; tremor = 0; }
}
