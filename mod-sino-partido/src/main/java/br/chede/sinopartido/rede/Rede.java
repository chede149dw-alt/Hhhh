package br.chede.sinopartido.rede;

import br.chede.sinopartido.SinoPartido;
import br.chede.sinopartido.combate.Combate;
import br.chede.sinopartido.combate.Habilidades;
import br.chede.sinopartido.core.*;
import br.chede.sinopartido.entidade.Conversavel;
import br.chede.sinopartido.magia.Conjuracao;
import net.fabricmc.fabric.api.networking.v1.PayloadTypeRegistry;
import net.fabricmc.fabric.api.networking.v1.PlayerLookup;
import net.fabricmc.fabric.api.networking.v1.ServerPlayNetworking;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.RegistryFriendlyByteBuf;
import net.minecraft.network.codec.ByteBufCodecs;
import net.minecraft.network.codec.StreamCodec;
import net.minecraft.network.protocol.common.custom.CustomPacketPayload;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.Entity;

/** Dois pacotes genéricos: um que leva estado ao cliente e outro que leva intenções ao servidor. */
public final class Rede {
    private Rede() {}

    /** Servidor -> cliente. canal: "dados", "aparencia", "escolha", "dialogo", "horda", "fx", "titulo". */
    public record Estado(String canal, CompoundTag dados) implements CustomPacketPayload {
        public static final Type<Estado> TIPO = new Type<>(SinoPartido.id("estado"));
        public static final StreamCodec<RegistryFriendlyByteBuf, Estado> CODEC = StreamCodec.composite(
                ByteBufCodecs.STRING_UTF8, Estado::canal, ByteBufCodecs.COMPOUND_TAG, Estado::dados, Estado::new);
        @Override public Type<Estado> type() { return TIPO; }
    }

    /** Cliente -> servidor. Tudo é validado de novo no servidor. */
    public record Acao(int tipo, int a, int b, float f) implements CustomPacketPayload {
        public static final Type<Acao> TIPO = new Type<>(SinoPartido.id("acao"));
        public static final StreamCodec<RegistryFriendlyByteBuf, Acao> CODEC = StreamCodec.composite(
                ByteBufCodecs.VAR_INT, Acao::tipo, ByteBufCodecs.VAR_INT, Acao::a, ByteBufCodecs.VAR_INT, Acao::b, ByteBufCodecs.FLOAT, Acao::f, Acao::new);
        @Override public Type<Acao> type() { return TIPO; }
    }

    public static final int ESCOLHER = 0, ESQUIVA = 1, HABILIDADE = 2, FEITICO = 3, ATRIBUTO = 4, RESPOSTA = 5, ABANDONAR_MISSAO = 6, SUPREMA = 7, ECO = 8, CAMINHO = 9, DUPLA = 10, RELICARIO = 11, TALENTO = 12, DOM = 13, TITULO = 14;

    public static void registrarTipos() {
        PayloadTypeRegistry.playS2C().register(Estado.TIPO, Estado.CODEC);
        PayloadTypeRegistry.playC2S().register(Acao.TIPO, Acao.CODEC);
        ServerPlayNetworking.registerGlobalReceiver(Acao.TIPO, (p, ctx) -> receber(ctx.player(), p));
    }

    private static void receber(ServerPlayer j, Acao p) {
        Dados d = Progresso.de(j);
        if (p.tipo == ESCOLHER) { Progresso.escolher(j, Especie.de(p.a), Juramento.de(p.b)); return; }
        if (!d.temJuramento() || !j.isAlive() || j.isSpectator()) return;
        switch (p.tipo) {
            case ESQUIVA -> { if (Float.isFinite(p.f)) Combate.esquivar(j, d, p.f); }
            case HABILIDADE -> Habilidades.usar(j, d, p.a);
            case FEITICO -> Conjuracao.conjurar(j, d, p.a, p.b == 1);
            case ATRIBUTO -> Progresso.gastarPonto(j, d, p.a);
            case RESPOSTA -> {
                Entity e = j.serverLevel().getEntity(p.a);
                if (e instanceof Conversavel c && e.isAlive() && e.distanceToSqr(j) < 100) c.responder(j, p.b);
            }
            case ABANDONAR_MISSAO -> { d.missao = null; d.sujo = true; }
            case SUPREMA -> br.chede.sinopartido.combate.Supremas.usar(j, d);
            case ECO -> br.chede.sinopartido.combate.Supremas.eco(j, d);
            case TITULO -> br.chede.sinopartido.core.Conquista.escolher(j, d, p.a - 1);
            case DOM -> br.chede.sinopartido.core.Ancestral.usar(j, d);
            case TALENTO -> Progresso.talento(j, d, p.a);
            case RELICARIO -> { if (br.chede.sinopartido.combate.Formas.reliquia(j, d).isEmpty()) j.displayClientMessage(net.minecraft.network.chat.Component.translatable("msg.sinopartido.precisa_reliquia"), true); else j.openMenu(new net.minecraft.world.SimpleMenuProvider((id, i, q) -> new br.chede.sinopartido.entidade.MenuRelicario(id, i), net.minecraft.network.chat.Component.translatable("tela.sinopartido.relicario"))); }
            case DUPLA -> br.chede.sinopartido.magia.Dupla.conjurar(j, d, p.a, p.b == 1);
            case CAMINHO -> Progresso.escolherCaminho(j, d, p.a);
            default -> { }
        }
    }

    public static void enviar(ServerPlayer j, String canal, CompoundTag t) {
        if (ServerPlayNetworking.canSend(j, Estado.TIPO)) ServerPlayNetworking.send(j, new Estado(canal, t));
    }

    public static void aoRedor(Entity e, String canal, CompoundTag t) {
        for (ServerPlayer j : PlayerLookup.tracking(e)) enviar(j, canal, t);
        if (e instanceof ServerPlayer j) enviar(j, canal, t);
    }
}
