package br.chede.sinopartido.core;

import com.mojang.serialization.Codec;
import net.minecraft.nbt.CompoundTag;

import java.util.Arrays;

/** Tudo que o mod guarda sobre um jogador. Salvo no mundo e espelhado no cliente. */
public class Dados {
    public static final int NIVEL_MAX = 60;
    public static final Codec<Dados> CODEC = CompoundTag.CODEC.xmap(Dados::ler, Dados::salvar);

    public Juramento juramento = Juramento.NENHUM;
    public Especie especie = Especie.HUMANO;
    public int nivel = 1;
    public int xp;
    public int pontos;
    public int forca, vitalidade, destreza, espirito;
    public float mana = 80, vigor = 100, veio;
    public int feiticos;           // bits de Feitico
    public int fragmentos;         // bits dos chefes vencidos
    public int[] reputacao = new int[4];
    public int[] premios = new int[4];   // recompensas reais já recebidas por reino
    public int badaladas;          // hordas vencidas
    public int libertos;           // cativos libertados
    public Missao missao;
    public int missoesFeitas;
    public Missao missaoReal;              // capítulo em andamento da campanha
    public int[] campanha = new int[4];    // capítulos concluídos por reino
    public Caminho caminho = Caminho.NENHUM;
    public float rachadura;                // preço do Eco Rachado, 0 a 100
    public int arenas;
    public int formas;                     // bits das formas descobertas
    public int[] dominio = new int[16];
    public int[] arvore = new int[Arvore.RAMOS * Arvore.NOS];
    public int[] usos = new int[32];       // vezes que cada feitiço foi lançado
    public int tutorial;
    public int historia, fim, licoes, recrutados, assinaturas, talentosBonus; public Missao missaoHistoria, missaoPessoal; public int pessoalDe;

    public int mundos, masmorras, receitas, titulo = -1; public int[] oficios = new int[4], andado = new int[32]; // andado: marcas das regiões já visitadas
    public int[] abates = new int[32];     // por TipoMonstro, para o bestiário

    // --- estado que não precisa ser salvo ---
    public Elemento ultimaEscola = Elemento.VEIO; public int dom, recargaDom; public boolean emCidade;
    public int[] recargaHab = new int[3];
    public Forma forma; public int ultimaMuralha;
    public int recargaSuprema, recargaDupla, eco, proximoForte, conjunto;
    public int[] recargaFeitico = new int[32];
    public int combo, comboTempo, esquiva, esquivaRecarga, guardaTempo, semVigor, provocar;
    public float veioAqui;
    public long olhoLiberado;
    public boolean sujo = true;

    public int xpProximo() { return 40 + nivel * 22 + nivel * nivel * 3; }
    public int manaMax() { return Math.max(1, juramento.mana) + espirito * 8 + nivel * 2 + Arvore.nivel(this, Arvore.MAGIA, 0) * 12 + (dominou(Forma.PRISMA) ? 15 : 0) + (especie == Especie.CORUJAL ? 20 : 0); }
    public int vigorMax() { return Math.max(100, juramento.vigor) + destreza * 4 + (dominou(Forma.FERA) ? 15 : 0); }
    public float poderFisico() { return 1f + forca * 0.05f + nivel * 0.02f; }
    public float poderMagico() { return 1f + espirito * 0.06f + nivel * 0.025f + Arvore.nivel(this, Arvore.MAGIA, 2) * 0.06f + (dom > 0 && especie == Especie.CORUJAL ? 0.2f + Ancestral.estagio(nivel) * 0.1f : 0); }
    public boolean descobriu(Forma f) { return (formas & f.bit()) != 0; }
    public boolean dominou(Forma f) { return dominio[f.ordinal()] >= Forma.MESTRE; }
    private static final int[] DEGRAUS = {10, 35, 90, 200};
    /** Nível do feitiço, de 1 a 5, conforme o uso. */
    public int nivelFeitico(int i) { int n = 1; for (int x : DEGRAUS) if (usos[i] >= x) n++; return n; }
    public static int degrau(int nivel) { return nivel >= 5 ? DEGRAUS[3] : DEGRAUS[nivel - 1]; }
    public boolean temJuramento() { return juramento != Juramento.NENHUM; }
    public boolean sabe(int bit) { return (feiticos & (1 << bit)) != 0; }

    public CompoundTag salvar() {
        CompoundTag t = new CompoundTag();
        t.putInt("juramento", juramento.ordinal()); t.putInt("especie", especie.ordinal());
        t.putInt("nivel", nivel); t.putInt("xp", xp); t.putInt("pontos", pontos);
        t.putInt("forca", forca); t.putInt("vitalidade", vitalidade); t.putInt("destreza", destreza); t.putInt("espirito", espirito);
        t.putFloat("mana", mana); t.putFloat("vigor", vigor); t.putFloat("veio", veio);
        t.putInt("feiticos", feiticos); t.putInt("fragmentos", fragmentos); t.putIntArray("reputacao", reputacao.clone()); t.putIntArray("premios", premios.clone());
        t.putInt("badaladas", badaladas); t.putInt("libertos", libertos); t.putInt("missoes", missoesFeitas);
        if (missao != null) t.put("missao", missao.salvar());
        if (missaoReal != null) t.put("missaoReal", missaoReal.salvar());
        t.putIntArray("campanha", campanha.clone()); t.putInt("caminho", caminho.ordinal()); t.putFloat("rachadura", rachadura); t.putInt("arenas", arenas); t.putInt("formas", formas); t.putIntArray("dominio", dominio.clone()); t.putIntArray("arvore", arvore.clone()); t.putIntArray("usos", usos.clone()); t.putInt("tutorial", tutorial); t.putIntArray("abates", abates.clone()); t.putInt("masmorras", masmorras); t.putInt("mundos", mundos); t.putInt("receitas", receitas); t.putInt("titulo", titulo); t.putIntArray("oficios", oficios.clone()); t.putIntArray("andado", andado.clone()); t.putInt("historia", historia); t.putInt("fim", fim); t.putInt("licoes", licoes); t.putInt("recrutados", recrutados); t.putInt("assinaturas", assinaturas); t.putInt("talentosBonus", talentosBonus); t.putInt("pessoalDe", pessoalDe);
        if (missaoHistoria != null) t.put("missaoHistoria", missaoHistoria.salvar()); if (missaoPessoal != null) t.put("missaoPessoal", missaoPessoal.salvar());
        return t;
    }

    public static Dados ler(CompoundTag t) {
        Dados d = new Dados();
        d.juramento = Juramento.de(t.getInt("juramento")); d.especie = Especie.de(t.getInt("especie"));
        d.nivel = Math.max(1, t.getInt("nivel")); d.xp = t.getInt("xp"); d.pontos = t.getInt("pontos");
        d.forca = t.getInt("forca"); d.vitalidade = t.getInt("vitalidade"); d.destreza = t.getInt("destreza"); d.espirito = t.getInt("espirito");
        d.mana = t.getFloat("mana"); d.vigor = t.getFloat("vigor"); d.veio = t.getFloat("veio");
        d.feiticos = t.getInt("feiticos"); d.fragmentos = t.getInt("fragmentos");
        d.reputacao = Arrays.copyOf(t.getIntArray("reputacao"), 4);
        d.premios = Arrays.copyOf(t.getIntArray("premios"), 4);
        d.badaladas = t.getInt("badaladas"); d.libertos = t.getInt("libertos"); d.missoesFeitas = t.getInt("missoes");
        d.missao = Missao.ler(t.getCompound("missao")); d.missaoReal = Missao.ler(t.getCompound("missaoReal"));
        d.campanha = Arrays.copyOf(t.getIntArray("campanha"), 4); d.caminho = Caminho.de(t.getInt("caminho")); d.rachadura = t.getFloat("rachadura"); d.arenas = t.getInt("arenas");
        d.historia = t.getInt("historia"); d.fim = t.getInt("fim"); d.licoes = t.getInt("licoes"); d.recrutados = t.getInt("recrutados"); d.assinaturas = t.getInt("assinaturas"); d.talentosBonus = t.getInt("talentosBonus"); d.pessoalDe = t.getInt("pessoalDe"); d.missaoHistoria = Missao.ler(t.getCompound("missaoHistoria")); d.missaoPessoal = Missao.ler(t.getCompound("missaoPessoal"));
        d.masmorras = t.getInt("masmorras"); d.mundos = t.getInt("mundos"); d.receitas = t.getInt("receitas"); d.titulo = t.contains("titulo") ? t.getInt("titulo") : -1; d.oficios = Arrays.copyOf(t.getIntArray("oficios"), 4); d.andado = Arrays.copyOf(t.getIntArray("andado"), 32); d.abates = Arrays.copyOf(t.getIntArray("abates"), 32);
        d.formas = t.getInt("formas"); d.dominio = Arrays.copyOf(t.getIntArray("dominio"), 16); d.arvore = Arrays.copyOf(t.getIntArray("arvore"), Arvore.RAMOS * Arvore.NOS); d.usos = Arrays.copyOf(t.getIntArray("usos"), 32); d.tutorial = t.contains("tutorial") || d.nivel < 4 ? t.getInt("tutorial") : Tutorial.FIM;
        return d;
    }

    /** Pacote para o cliente: o que é salvo mais recargas, combo e força do veio local. */
    public CompoundTag paraCliente() {
        CompoundTag t = salvar();
        t.putIntArray("rh", recargaHab.clone()); t.putIntArray("rf", recargaFeitico.clone());
        t.putInt("combo", combo); t.putFloat("veioAqui", veioAqui); t.putInt("semVigor", semVigor); t.putInt("rs", recargaSuprema); t.putInt("rd", recargaDupla); t.putInt("eco", eco); t.putInt("dom", dom); t.putBoolean("cidade", emCidade); t.putInt("rdom", recargaDom);
        return t;
    }

    public static Dados doServidor(CompoundTag t) {
        Dados d = ler(t);
        d.recargaHab = Arrays.copyOf(t.getIntArray("rh"), 3); d.recargaFeitico = Arrays.copyOf(t.getIntArray("rf"), 32);
        d.combo = t.getInt("combo"); d.veioAqui = t.getFloat("veioAqui"); d.semVigor = t.getInt("semVigor"); d.recargaSuprema = t.getInt("rs"); d.recargaDupla = t.getInt("rd"); d.eco = t.getInt("eco"); d.dom = t.getInt("dom"); d.emCidade = t.getBoolean("cidade"); d.recargaDom = t.getInt("rdom");
        return d;
    }
}
