package br.chede.sinopartido.mixin;

import net.minecraft.server.MinecraftServer;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.ModifyArg;

import java.util.function.BooleanSupplier;

/**
 * Evita um travamento do jogo base ao fechar o mundo com terreno ainda em geração. Ao parar, o servidor manda
 * descarregar "sem limite de tempo", e um pedaço em geração volta para a fila sem parar, na mesma linha que
 * teria de concluir a geração. Com um limite por volta, o laço de fora roda as tarefas pendentes e tudo é salvo.
 */
@Mixin(MinecraftServer.class)
public class MinecraftServerMixin {
    @ModifyArg(method = "stopServer", at = @At(value = "INVOKE", target = "Lnet/minecraft/server/level/ServerChunkCache;tick(Ljava/util/function/BooleanSupplier;Z)V"), index = 0)
    private BooleanSupplier sinopartido$limitarVolta(BooleanSupplier original) {
        long fim = System.nanoTime() + 50_000_000L;
        return () -> System.nanoTime() < fim;
    }
}
