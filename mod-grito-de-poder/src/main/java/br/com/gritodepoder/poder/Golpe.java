package br.com.gritodepoder.poder;

import net.minecraft.server.level.ServerPlayer;

import java.util.function.BiConsumer;
import java.util.function.BiFunction;

/** Um golpe de "fala e sai": um instante de preparo, a hora em que ele sai e, se precisar, o que acontece enquanto dura. */
final class Golpe {
    static final BiConsumer<ServerPlayer, Lutador> NADA = (p, l) -> {
    };

    final int preparo, duracao;
    BiConsumer<ServerPlayer, Lutador> comeco = NADA, preparando = NADA, soltar = NADA, saindo = NADA;
    /** Devolve a chave do aviso quando não dá para usar agora (por exemplo, ninguém na mira). */
    BiFunction<ServerPlayer, Lutador, String> impedimento = (p, l) -> null;

    Golpe(int preparo, int duracao, BiConsumer<ServerPlayer, Lutador> soltar) {
        this.preparo = preparo;
        this.duracao = duracao;
        this.soltar = soltar;
    }

    Golpe comeco(BiConsumer<ServerPlayer, Lutador> f) {
        comeco = f;
        return this;
    }

    Golpe preparando(BiConsumer<ServerPlayer, Lutador> f) {
        preparando = f;
        return this;
    }

    Golpe saindo(BiConsumer<ServerPlayer, Lutador> f) {
        saindo = f;
        return this;
    }

    Golpe so(BiFunction<ServerPlayer, Lutador, String> f) {
        impedimento = f;
        return this;
    }
}
