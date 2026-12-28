package br.com.gritodepoder.rede;

import br.com.gritodepoder.GritoDePoder;
import net.minecraft.network.RegistryFriendlyByteBuf;
import net.minecraft.network.codec.ByteBufCodecs;
import net.minecraft.network.codec.StreamCodec;
import net.minecraft.network.protocol.common.custom.CustomPacketPayload;

/** O golpe que o jogador falou, já reconhecido no computador dele: o poder, a ação e o volume (0 a 1). */
public record VozC2S(byte poder, byte acao, float volume) implements CustomPacketPayload {
    public static final byte INICIAR = 0, VOLUME = 1, SOLTAR = 2;
    /** Verso de feitiço ouvido: VERSO + 2, + 3 e + 4 (o primeiro é INICIAR e o último é SOLTAR). */
    public static final byte VERSO = 10;

    public static final Type<VozC2S> TYPE = new Type<>(GritoDePoder.id("voz"));
    public static final StreamCodec<RegistryFriendlyByteBuf, VozC2S> CODEC = StreamCodec.composite(
            ByteBufCodecs.BYTE, VozC2S::poder,
            ByteBufCodecs.BYTE, VozC2S::acao,
            ByteBufCodecs.FLOAT, VozC2S::volume,
            VozC2S::new);

    @Override
    public Type<VozC2S> type() {
        return TYPE;
    }
}
