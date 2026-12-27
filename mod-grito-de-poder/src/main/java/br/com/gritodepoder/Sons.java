package br.com.gritodepoder;

import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.sounds.SoundEvent;

public final class Sons {
    public static final SoundEvent CARGA = som("carga");
    public static final SoundEvent FEIXE_INICIO = som("feixe_inicio");
    public static final SoundEvent FEIXE = som("feixe");
    public static final SoundEvent EXPLOSAO = som("explosao");
    public static final SoundEvent RASENGAN = som("rasengan");
    public static final SoundEvent RAIO = som("raio");
    public static final SoundEvent ONDA = som("onda");
    public static final SoundEvent TRANSFORMAR = som("transformar");
    public static final SoundEvent AURA = som("aura");
    public static final SoundEvent ARREMESSO = som("arremesso");
    public static final SoundEvent SEM_KI = som("sem_ki");

    public static final SoundEvent CONJURAR = som("conjurar");
    public static final SoundEvent TERRA = som("terra");
    public static final SoundEvent TERREMOTO = som("terremoto");
    public static final SoundEvent PEDRA_QUEBRA = som("pedra_quebra");
    public static final SoundEvent FOGO = som("fogo");
    public static final SoundEvent AGUA = som("agua");
    public static final SoundEvent GELO = som("gelo");
    public static final SoundEvent VENTO = som("vento");
    public static final SoundEvent TROVAO = som("trovao");
    public static final SoundEvent PERFURAR = som("perfurar");
    public static final SoundEvent TELEPORTE = som("teleporte");
    public static final SoundEvent CORTE = som("corte");
    public static final SoundEvent ESTICAR = som("esticar");
    public static final SoundEvent IMPACTO = som("impacto");
    public static final SoundEvent HAKI = som("haki");
    public static final SoundEvent VAZIO = som("vazio");
    public static final SoundEvent TEMPO_PARA = som("tempo_para");
    public static final SoundEvent TEMPO_VOLTA = som("tempo_volta");
    public static final SoundEvent DOMINIO = som("dominio");

    private static SoundEvent som(String nome) {
        var id = GritoDePoder.id(nome);
        return Registry.register(BuiltInRegistries.SOUND_EVENT, id, SoundEvent.createVariableRangeEvent(id));
    }

    static void registrar() {
    }

    private Sons() {
    }
}
