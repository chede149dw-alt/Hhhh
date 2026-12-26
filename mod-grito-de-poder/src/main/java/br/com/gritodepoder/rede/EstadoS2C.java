package br.com.gritodepoder.rede;

import br.com.gritodepoder.GritoDePoder;
import net.minecraft.network.RegistryFriendlyByteBuf;
import net.minecraft.network.codec.StreamCodec;
import net.minecraft.network.protocol.common.custom.CustomPacketPayload;

/** Estado de um lutador, para todo mundo por perto desenhar o golpe. poder = -1 quando não há golpe ativo. */
public record EstadoS2C(int entidade, byte poder, byte fase, float carga, float alcance, float volume,
                        boolean transformado, float ki) implements CustomPacketPayload {
    public static final Type<EstadoS2C> TYPE = new Type<>(GritoDePoder.id("estado"));
    public static final StreamCodec<RegistryFriendlyByteBuf, EstadoS2C> CODEC =
            StreamCodec.ofMember(EstadoS2C::escrever, EstadoS2C::ler);

    private void escrever(RegistryFriendlyByteBuf b) {
        b.writeVarInt(entidade);
        b.writeByte(poder);
        b.writeByte(fase);
        b.writeFloat(carga);
        b.writeFloat(alcance);
        b.writeFloat(volume);
        b.writeBoolean(transformado);
        b.writeFloat(ki);
    }

    private static EstadoS2C ler(RegistryFriendlyByteBuf b) {
        return new EstadoS2C(b.readVarInt(), b.readByte(), b.readByte(), b.readFloat(), b.readFloat(),
                b.readFloat(), b.readBoolean(), b.readFloat());
    }

    @Override
    public Type<EstadoS2C> type() {
        return TYPE;
    }
}
