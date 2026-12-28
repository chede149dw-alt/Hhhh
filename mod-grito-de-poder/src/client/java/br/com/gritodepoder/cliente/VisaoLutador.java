package br.com.gritodepoder.cliente;

import br.com.gritodepoder.poder.Fase;
import br.com.gritodepoder.poder.Poder;
import br.com.gritodepoder.rede.EstadoS2C;
import net.minecraft.util.Mth;
import net.minecraft.world.phys.Vec3;

import java.util.ArrayDeque;
import java.util.Deque;

/** O que este computador sabe sobre um lutador, suavizado para desenhar entre um tick e outro. */
public final class VisaoLutador {
    public final int entidade;
    public Poder poder;
    public Fase fase;
    /** Transformação ligada (Super Saiyajin, Kaioken, Bankai) ou null. */
    public Poder transformacao;
    public float ki = 100, volume;
    public int ticksFase;
    public int semNoticias;
    /** Ticks desde que a transformação atual começou. */
    public int vestindo;

    private float cargaAnt, carga, cargaAlvo;
    private float alcanceAnt, alcance, alcanceAlvo;
    private float auraAnt, aura;
    /** De quem é a aura que está aparecendo (ou sumindo). */
    public Poder corAura = Poder.SUPER_SAIYAJIN;

    /** Feixe que acabou de terminar: some afinando em vez de sumir de uma vez. */
    public static final int TICKS_APAGANDO = 7;
    public int apagando;
    public Poder feixeApagando;
    public float cargaApagando, alcanceApagando;

    /** Rastro do Chidori. */
    public final Deque<Vec3> rastro = new ArrayDeque<>();

    VisaoLutador(int entidade) {
        this.entidade = entidade;
    }

    void receber(EstadoS2C e) {
        Poder novo = Poder.porIndice(e.poder());
        Fase novaFase = novo == null ? null : Fase.TODAS[Mth.clamp(e.fase(), 0, Fase.TODAS.length - 1)];
        semNoticias = 0;
        ki = e.ki();
        volume = e.volume();
        Poder antes = transformacao;
        transformacao = Poder.porIndice(e.aura());
        if (transformacao != antes) vestindo = 0;
        if (transformacao != null) corAura = transformacao;
        if (novo != poder || novaFase != fase) {
            if ((poder == Poder.KAMEHAMEHA || poder == Poder.FINAL_FLASH || poder == Poder.MASENKO || poder == Poder.GRAN_REY_CERO) && fase == Fase.SOLTANDO) {
                feixeApagando = poder;
                apagando = TICKS_APAGANDO;
                cargaApagando = carga;
                alcanceApagando = alcance;
            }
            if (novo != poder) {
                carga = cargaAnt = e.carga();
                rastro.clear();
            }
            alcance = alcanceAnt = e.alcance();
            poder = novo;
            fase = novaFase;
            ticksFase = 0;
        }
        cargaAlvo = e.carga();
        alcanceAlvo = e.alcance();
    }

    void tick() {
        semNoticias++;
        ticksFase++;
        vestindo++;
        if (apagando > 0) apagando--;
        cargaAnt = carga;
        carga = cargaAlvo;
        alcanceAnt = alcance;
        alcance = alcanceAlvo;
        auraAnt = aura;
        boolean virando = poder != null && poder.transformacao();
        if (virando) corAura = poder;
        float alvo = virando ? 0.4F + 1.1F * carga : transformacao != null ? 1F : 0F;
        aura += (alvo - aura) * 0.2F;
    }

    public float carga(float parcial) {
        return Mth.lerp(parcial, cargaAnt, carga);
    }

    public float alcance(float parcial) {
        return Mth.lerp(parcial, alcanceAnt, alcance);
    }

    public float aura(float parcial) {
        return Mth.lerp(parcial, auraAnt, aura);
    }

    public boolean com(Poder p) {
        return transformacao == p;
    }

    public boolean em(Poder p, Fase f) {
        return poder == p && fase == f;
    }
}
