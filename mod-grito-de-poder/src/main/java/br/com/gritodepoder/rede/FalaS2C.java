package br.com.gritodepoder.rede;

import br.com.gritodepoder.GritoDePoder;
import net.minecraft.network.RegistryFriendlyByteBuf;
import net.minecraft.network.codec.StreamCodec;
import net.minecraft.network.protocol.common.custom.CustomPacketPayload;

/** A voz de alguém que está por perto. Quem ouve calcula a distância pela posição da entidade. */
public record FalaS2C(int entidade, byte[] opus) implements CustomPacketPayload {
    public static final Type<FalaS2C> TYPE = new Type<>(GritoDePoder.id("fala_de_alguem"));
    public static final StreamCodec<RegistryFriendlyByteBuf, FalaS2C> CODEC = StreamCodec.of((b, f) -> {
        b.writeVarInt(f.entidade);
        b.writeByteArray(f.opus);
    }, b -> new FalaS2C(b.readVarInt(), b.readByteArray(FalaC2S.TAMANHO_MAX)));

    @Override
    public Type<FalaS2C> type() {
        return TYPE;
    }
}
