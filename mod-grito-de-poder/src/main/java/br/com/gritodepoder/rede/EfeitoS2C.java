package br.com.gritodepoder.rede;

import br.com.gritodepoder.GritoDePoder;
import net.minecraft.network.RegistryFriendlyByteBuf;
import net.minecraft.network.codec.StreamCodec;
import net.minecraft.network.protocol.common.custom.CustomPacketPayload;
import net.minecraft.world.phys.Vec3;

/** Efeito visual de uma vez só: explosão, onda de choque, estouro. */
public record EfeitoS2C(byte tipo, Vec3 pos, float tamanho, int cor) implements CustomPacketPayload {
    public static final byte EXPLOSAO = 0, ONDA = 1, ESPIRAL = 2, TRANSFORMACAO = 3;

    public static final Type<EfeitoS2C> TYPE = new Type<>(GritoDePoder.id("efeito"));
    public static final StreamCodec<RegistryFriendlyByteBuf, EfeitoS2C> CODEC =
            StreamCodec.ofMember(EfeitoS2C::escrever, EfeitoS2C::ler);

    private void escrever(RegistryFriendlyByteBuf b) {
        b.writeByte(tipo);
        b.writeVec3(pos);
        b.writeFloat(tamanho);
        b.writeInt(cor);
    }

    private static EfeitoS2C ler(RegistryFriendlyByteBuf b) {
        return new EfeitoS2C(b.readByte(), b.readVec3(), b.readFloat(), b.readInt());
    }

    @Override
    public Type<EfeitoS2C> type() {
        return TYPE;
    }
}
