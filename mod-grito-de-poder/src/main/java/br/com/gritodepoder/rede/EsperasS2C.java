package br.com.gritodepoder.rede;

import br.com.gritodepoder.GritoDePoder;
import net.minecraft.network.RegistryFriendlyByteBuf;
import net.minecraft.network.codec.StreamCodec;
import net.minecraft.network.protocol.common.custom.CustomPacketPayload;

/** Quanto falta para cada golpe do próprio jogador poder sair de novo, em ticks, na ordem de Poder. Só vai quando muda. */
public record EsperasS2C(int[] ticks) implements CustomPacketPayload {
    public static final Type<EsperasS2C> TYPE = new Type<>(GritoDePoder.id("esperas"));
    public static final StreamCodec<RegistryFriendlyByteBuf, EsperasS2C> CODEC =
            StreamCodec.of((b, e) -> b.writeVarIntArray(e.ticks), b -> new EsperasS2C(b.readVarIntArray(256)));

    @Override
    public Type<EsperasS2C> type() {
        return TYPE;
    }
}
