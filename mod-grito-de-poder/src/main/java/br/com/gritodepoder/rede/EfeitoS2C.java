package br.com.gritodepoder.rede;

import br.com.gritodepoder.GritoDePoder;
import net.minecraft.network.RegistryFriendlyByteBuf;
import net.minecraft.network.codec.StreamCodec;
import net.minecraft.network.protocol.common.custom.CustomPacketPayload;
import net.minecraft.world.phys.Vec3;

/**
 * Efeito visual que não depende de um jogador fazendo pose: explosão, onda, domínio aberto, gente congelada.
 *
 * @param dir      direção ou ponto de origem, conforme o tipo
 * @param duracao  em ticks; 0 usa a duração normal do tipo
 * @param entidade quem o efeito acompanha (ou quem o criou), -1 se fica parado no lugar
 */
public record EfeitoS2C(byte tipo, Vec3 pos, Vec3 dir, float tamanho, int cor, int duracao, int entidade) implements CustomPacketPayload {
    public static final byte EXPLOSAO = 0, ONDA = 1, ESPIRAL = 2, TRANSFORMACAO = 3,
            POEIRA = 4, CHAMAS_NEGRAS = 5, GELO = 6, ESPLASH = 7, KIRIN = 8, TELEPORTE = 9, HAKI = 10,
            TEMPO = 11, DOMINIO = 12, CORTE = 13, ONDA_GELO = 14, TONTO = 15,
            CLARAO = 16, CLONE = 17, TSUKUYOMI = 18, ARCO = 19, SOCO = 20, AZUL = 21, RAIO_NEGRO = 22, LINGUA = 23, BATE_ESCUDO = 24, SOMBRA = 25, FUMACA = 26,
            FEIXE = 27, CORRENTES = 28, DIMENSAO = 29, GALAXIA = 30, SUBIDA = 31, RAJADA = 32, AREIA = 33, TRIGRAMA = 34, DRAGAO_SOBE = 35, QUADRADO = 36,
            INVESTIDA = 37, MANADA = 38, ESPELHO = 39, MARE = 40, RUGIDO = 41, JARDIM = 42, BALANCA = 43, FERRAO = 44, CHUVA = 45, PICOS = 46, RIO = 47, ULTIMA = 48;

    public static final Type<EfeitoS2C> TYPE = new Type<>(GritoDePoder.id("efeito"));
    public static final StreamCodec<RegistryFriendlyByteBuf, EfeitoS2C> CODEC =
            StreamCodec.ofMember(EfeitoS2C::escrever, EfeitoS2C::ler);

    public EfeitoS2C(byte tipo, Vec3 pos, float tamanho, int cor) {
        this(tipo, pos, Vec3.ZERO, tamanho, cor, 0, -1);
    }

    private void escrever(RegistryFriendlyByteBuf b) {
        b.writeByte(tipo);
        b.writeVec3(pos);
        b.writeVec3(dir);
        b.writeFloat(tamanho);
        b.writeInt(cor);
        b.writeVarInt(duracao);
        b.writeInt(entidade);
    }

    private static EfeitoS2C ler(RegistryFriendlyByteBuf b) {
        return new EfeitoS2C(b.readByte(), b.readVec3(), b.readVec3(), b.readFloat(), b.readInt(), b.readVarInt(), b.readInt());
    }

    @Override
    public Type<EfeitoS2C> type() {
        return TYPE;
    }
}
