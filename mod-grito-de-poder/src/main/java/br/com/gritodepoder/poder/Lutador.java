package br.com.gritodepoder.poder;

import java.util.HashSet;
import java.util.Set;

/** Estado de um jogador no servidor. */
final class Lutador {
    static final float KI_MAX = 100F;

    float ki = KI_MAX;
    Poder poder;
    Fase fase;
    float carga;
    float alcance;
    float volume;
    /** Ticks desde o começo da fase atual. */
    int ticks;
    /** Ticks que ainda faltam na fase atual. */
    int restante;
    /** Ticks sem ouvir a voz do jogador. */
    int silencio;
    /** O jogador já gritou o final: solta assim que a carga mínima ficar pronta. */
    boolean soltarLogo;
    /** Feitiço: quantos versos já foram ditos na ordem, e há quantos ticks foi o último. */
    int versos, semVerso;
    br.com.gritodepoder.entidade.Invocado invocado;
    /** Transformação ligada: Super Saiyajin, Kaioken ou Bankai. Uma troca a outra. */
    Poder aura;
    /** Ticks restantes da transformação. */
    int transformado;
    final Set<Integer> jaAcertados = new HashSet<>();

    /** Ticks que faltam para cada golpe poder sair de novo, na ordem de Poder. */
    final int[] esperas = new int[Poder.TODOS.length];
    boolean esperasMudaram = true;
    /** O golpe que já gastou ki: quando ele acabar, começa a espera dele. Desistir de carregar não custa nada. */
    private Poder pago;

    boolean sujo = true;

    void pagar(Poder p) {
        if (pago != null && pago != p) esperar(pago);
        pago = p;
    }

    private void esperar(Poder p) {
        esperas[p.ordinal()] = p.espera * 20;
        esperasMudaram = true;
    }

    /** Segundos que faltam, arredondados para cima; 0 = liberado. */
    int faltam(Poder p) {
        return (esperas[p.ordinal()] + 19) / 20;
    }

    void liberarTudo() {
        java.util.Arrays.fill(esperas, 0);
        esperasMudaram = true;
    }

    void passarTempo() {
        for (int i = 0; i < esperas.length; i++) if (esperas[i] > 0) esperas[i]--;
    }

    void comecar(Poder p, Fase f, int duracao) {
        poder = p;
        carga = 0;
        alcance = 0;
        silencio = 0;
        soltarLogo = false;
        versos = 1;
        semVerso = 0;
        jaAcertados.clear();
        mudarFase(f, duracao);
    }

    void mudarFase(Fase f, int duracao) {
        fase = f;
        ticks = 0;
        restante = duracao;
        sujo = true;
    }

    void parar() {
        // A espera da transformação só começa quando ela termina.
        if (pago != null && !pago.transformacao()) esperar(pago);
        pago = null;
        poder = null;
        fase = null;
        carga = 0;
        alcance = 0;
        sujo = true;
    }

    float forca() {
        return transformado <= 0 ? 1F : aura == Poder.OITAVO_PORTAO ? 2.5F : aura == Poder.KAIOKEN ? 1.7F : aura == Poder.INSTINTO_SUPERIOR || aura == Poder.QUINTA_MARCHA ? 1.6F : 1.5F;
    }

    boolean com(Poder p) {
        return transformado > 0 && aura == p;
    }

    void transformar(Poder p, int ticks) {
        destransformar();
        aura = p;
        transformado = ticks;
        sujo = true;
    }

    void destransformar() {
        if (aura != null) esperar(aura);
        aura = null;
        transformado = 0;
        sujo = true;
    }
}
