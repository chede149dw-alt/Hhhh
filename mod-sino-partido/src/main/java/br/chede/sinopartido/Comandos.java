package br.chede.sinopartido;

import br.chede.sinopartido.core.*;
import br.chede.sinopartido.entidade.*;
import br.chede.sinopartido.horda.Horda;
import br.chede.sinopartido.magia.Feitico;
import br.chede.sinopartido.rede.Rede;
import com.mojang.brigadier.arguments.IntegerArgumentType;
import com.mojang.brigadier.arguments.StringArgumentType;
import net.fabricmc.fabric.api.command.v2.CommandRegistrationCallback;
import net.minecraft.commands.CommandSourceStack;
import net.minecraft.commands.Commands;
import net.minecraft.commands.SharedSuggestionProvider;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerPlayer;

import java.util.Arrays;

/** /sino — administração e testes. */
public final class Comandos {
    private Comandos() {}

    public static void iniciar() {
        CommandRegistrationCallback.EVENT.register((d, a, e) -> d.register(Commands.literal("sino").requires(s -> s.hasPermission(2))
                .then(Commands.literal("horda").executes(c -> { Horda.comecar(c.getSource().getServer()); return 1; })
                        .then(Commands.argument("numero", IntegerArgumentType.integer(1, 999)).executes(c -> { Horda.estado(c.getSource().getServer()).numero = IntegerArgumentType.getInteger(c, "numero") - 1; Horda.comecar(c.getSource().getServer()); return 1; })))
                .then(Commands.literal("encerrar").executes(c -> { Horda.encerrar(c.getSource().getServer(), true); return 1; }))
                .then(Commands.literal("proxima").then(Commands.argument("segundos", IntegerArgumentType.integer(1)).executes(c -> { Horda.Estado h = Horda.estado(c.getSource().getServer()); h.faltam = IntegerArgumentType.getInteger(c, "segundos") * 20; h.setDirty(); return ok(c.getSource(), "ok"); })))
                .then(Commands.literal("nivel").then(Commands.argument("n", IntegerArgumentType.integer(1, Dados.NIVEL_MAX)).executes(c -> {
                    ServerPlayer j = c.getSource().getPlayerOrException(); Dados x = Progresso.de(j); int n = IntegerArgumentType.getInteger(c, "n");
                    x.pontos += Math.max(0, n - x.nivel) * 2; x.nivel = n; x.xp = 0; Progresso.aoSubir(j, x); return ok(c.getSource(), "nível " + n); })))
                .then(Commands.literal("chefe").then(Commands.argument("qual", StringArgumentType.word()).suggests((c, b) -> SharedSuggestionProvider.suggest(Arrays.stream(TipoChefe.values()).map(t -> t.id), b)).executes(c -> {
                    for (TipoChefe t : TipoChefe.values()) if (t.id.equals(StringArgumentType.getString(c, "qual"))) { ServerPlayer j = c.getSource().getPlayerOrException(); Horda.invocarChefe(j.serverLevel(), t, j.blockPosition().relative(j.getDirection(), 9), Progresso.de(j).nivel); return 1; }
                    return 0; })))
                .then(Commands.literal("historia").then(Commands.argument("cap", IntegerArgumentType.integer(0, Historia.TOTAL)).executes(c -> { Dados x = Progresso.de(c.getSource().getPlayerOrException()); x.historia = IntegerArgumentType.getInteger(c, "cap"); x.missaoHistoria = null; x.fim = 0; x.sujo = true; return 1; })))
                .then(Commands.literal("masmorra").then(Commands.argument("tema", IntegerArgumentType.integer(0, 3)).executes(c -> { ServerPlayer j = c.getSource().getPlayerOrException(); br.chede.sinopartido.mundo.Masmorra.construir(j.serverLevel(), j.blockPosition(), IntegerArgumentType.getInteger(c, "tema"), j.getRandom().nextLong()); return 1; })))
                .then(Commands.literal("estrela").executes(c -> { ServerPlayer j = c.getSource().getPlayerOrException(); return br.chede.sinopartido.mundo.Eventos.estrela(j.serverLevel(), j) ? 1 : 0; }))
                .then(Commands.literal("fenda").executes(c -> br.chede.sinopartido.mundo.Eventos.abrirErrante(c.getSource().getPlayerOrException()) ? 1 : 0))
                .then(Commands.literal("tempera").then(Commands.argument("t", IntegerArgumentType.integer(0, 3)).executes(c -> { ServerPlayer j = c.getSource().getPlayerOrException(); br.chede.sinopartido.core.Tempera.aplicar(j.getMainHandItem(), IntegerArgumentType.getInteger(c, "t"), br.chede.sinopartido.core.Tempera.refino(j.getMainHandItem())); return 1; })))
                .then(Commands.literal("avesso").executes(c -> { br.chede.sinopartido.mundo.Avesso.atravessar(c.getSource().getPlayerOrException()); return 1; }))
                .then(Commands.literal("mundo").then(Commands.argument("qual", IntegerArgumentType.integer(0, 2)).executes(c -> br.chede.sinopartido.mundo.Avesso.atravessar(c.getSource().getPlayerOrException(), br.chede.sinopartido.mundo.Avesso.Destino.de(IntegerArgumentType.getInteger(c, "qual"))) ? 1 : 0)))
                .then(Commands.literal("feiticos").executes(c -> { ServerPlayer j = c.getSource().getPlayerOrException(); Dados x = Progresso.de(j); x.feiticos = (1 << Feitico.values().length) - 1; x.veio = 100; x.sujo = true; return ok(c.getSource(), "todos os feitiços"); }))
                .then(Commands.literal("companheiro").then(Commands.argument("especie", StringArgumentType.word()).suggests((c, b) -> SharedSuggestionProvider.suggest(Arrays.stream(Especie.values()).map(t -> t.id), b)).executes(c -> {
                    ServerPlayer j = c.getSource().getPlayerOrException(); Companheiro k = Registros.COMPANHEIRO.create(j.serverLevel());
                    for (Especie x : Especie.values()) if (k != null && x.id.equals(StringArgumentType.getString(c, "especie"))) { k.configurar(x, Companheiro.Papel.values()[j.getRandom().nextInt(4)], Math.max(1, Progresso.de(j).nivel), false); k.moveTo(j.position()); j.serverLevel().addFreshEntity(k); return 1; }
                    return 0; })))
                .then(Commands.literal("recomecar").executes(c -> {
                    ServerPlayer j = c.getSource().getPlayerOrException(); j.setAttached(Progresso.DADOS, new Dados()); Dados x = Progresso.de(j);
                    Progresso.aplicarAtributos(j, x); Progresso.sincronizar(j, x); Rede.enviar(j, "escolha", new CompoundTag()); return ok(c.getSource(), "recomeçou"); }))));
    }

    private static int ok(CommandSourceStack s, String t) { s.sendSuccess(() -> Component.literal("[Sino] " + t), false); return 1; }
}
