package br.com.gritodepoder.poder;

import br.com.gritodepoder.Sons;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvent;

import java.util.EnumMap;
import java.util.Map;
import java.util.function.BiConsumer;

/** Tempos e regras de cada golpe de "fala e sai". Tempos em ticks (20 = 1 segundo). */
final class Golpes {
    private static final Map<Poder, Golpe> TODOS = new EnumMap<>(Poder.class);

    static {
        TODOS.put(Poder.MURALHA_DE_TERRA, new Golpe(6, 14, Terra::muralha));
        TODOS.put(Poder.ESTACAS_DE_PEDRA, new Golpe(7, 16, Terra::estacas));
        TODOS.put(Poder.TERREMOTO, new Golpe(10, 50, Terra::terremoto).saindo(Terra::tremer));
        TODOS.put(Poder.PRISAO_DE_TERRA, new Golpe(5, 20, Terra::prisao).so(Terra::alvoDaPrisao));
        TODOS.put(Poder.METEORO, new Golpe(16, 22, Terra::meteoro).comeco(som(Sons.CONJURAR, 1.5F, 0.7F)));

        TODOS.put(Poder.BOLA_DE_FOGO, new Golpe(12, 14, Elementos::bolaDeFogo).comeco(som(Sons.CONJURAR, 1F, 1.2F)));
        TODOS.put(Poder.AMATERASU, new Golpe(12, 14, Elementos::amaterasu).comeco(som(Sons.CONJURAR, 1F, 0.6F)));
        TODOS.put(Poder.DRAGAO_DE_AGUA, new Golpe(16, 24, Elementos::dragaoDeAgua).comeco(som(Sons.AGUA, 1.2F, 1.2F)));
        TODOS.put(Poder.ERA_DO_GELO, new Golpe(10, 18, Elementos::eraDoGelo));
        TODOS.put(Poder.TORNADO, new Golpe(12, 18, Elementos::tornado).comeco(som(Sons.CORTE, 1.2F, 0.6F)));
        TODOS.put(Poder.KIRIN, new Golpe(26, 20, Elementos::kirin).comeco(som(Sons.TROVAO, 1.4F, 0.7F)));

        TODOS.put(Poder.FINAL_FLASH, new Golpe(26, 40, Anime::finalFlash));
        TODOS.put(Poder.MAKANKOSAPPO, new Golpe(28, 16, Anime::makankosappo).saindo(Anime::perfurar));
        TODOS.put(Poder.KAIOKEN, new Golpe(16, 0, Anime::transformar).so((p, l) -> Anime.jaTransformado(l, Poder.KAIOKEN)));
        TODOS.put(Poder.TELETRANSPORTE, new Golpe(6, 4, Anime::teletransporte));
        TODOS.put(Poder.GETSUGA_TENSHOU, new Golpe(7, 9, Anime::getsugaTenshou));
        TODOS.put(Poder.BANKAI, new Golpe(26, 0, Anime::transformar).so((p, l) -> Anime.jaTransformado(l, Poder.BANKAI)).comeco(som(Sons.TRANSFORMAR, 1.6F, 1.15F)));
        TODOS.put(Poder.GOMU_GOMU, new Golpe(8, 13, Anime::gomuGomu).saindo(Anime::esticar));
        TODOS.put(Poder.HAKI_DO_REI, new Golpe(10, 16, Anime::hakiDoRei));
        TODOS.put(Poder.VAZIO_ROXO, new Golpe(36, 16, Anime::vazioRoxo).comeco(som(Sons.CONJURAR, 1.6F, 0.8F)));
        TODOS.put(Poder.ZA_WARUDO, new Golpe(14, 22, Anime::zaWarudo));
        TODOS.put(Poder.EXPANSAO_DE_DOMINIO, new Golpe(24, 30, Dominio::abrir).comeco(som(Sons.CONJURAR, 1.6F, 0.5F)));
    }

    private Golpes() {
    }

    static Golpe de(Poder p) {
        return TODOS.get(p);
    }

    private static BiConsumer<ServerPlayer, Lutador> som(SoundEvent s, float volume, float tom) {
        return (p, l) -> Lutadores.tocar(p, s, volume, tom);
    }
}
