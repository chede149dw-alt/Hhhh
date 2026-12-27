package br.com.gritodepoder.rede;

import br.com.gritodepoder.GritoDePoder;
import net.minecraft.network.RegistryFriendlyByteBuf;
import net.minecraft.network.codec.StreamCodec;
import net.minecraft.network.protocol.common.custom.CustomPacketPayload;

/** Um pedacinho (40 ms) da voz do jogador, em Opus, para o chat de voz por proximidade. */
public record FalaC2S(byte[] opus) implements CustomPacketPayload {
    public static final int TAMANHO_MAX = 400;

    public static final Type<FalaC2S> TYPE = new Type<>(GritoDePoder.id("fala"));
    public static final StreamCodec<RegistryFriendlyByteBuf, FalaC2S> CODEC =
            StreamCodec.of((b, f) -> b.writeByteArray(f.opus), b -> new FalaC2S(b.readByteArray(TAMANHO_MAX)));

    @Override
    public Type<FalaC2S> type() {
        return TYPE;
    }
}
