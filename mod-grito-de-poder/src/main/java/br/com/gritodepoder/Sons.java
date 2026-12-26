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

    private static SoundEvent som(String nome) {
        var id = GritoDePoder.id(nome);
        return Registry.register(BuiltInRegistries.SOUND_EVENT, id, SoundEvent.createVariableRangeEvent(id));
    }

    static void registrar() {
    }

    private Sons() {
    }
}
