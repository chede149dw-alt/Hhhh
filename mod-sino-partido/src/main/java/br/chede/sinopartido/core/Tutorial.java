package br.chede.sinopartido.core;

import net.minecraft.ChatFormatting;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerPlayer;

/** Começo guiado: seis passos curtos, cada um com uma pequena recompensa. */
public final class Tutorial {
    private Tutorial() {}
    public static final int COMBO = 0, MAGIA = 1, ESQUIVA = 2, NIVEL = 3, BUSSOLA = 4, REINO = 5, FIM = 6;

    public static void marcar(ServerPlayer j, int passo) {
        Dados d = Progresso.de(j);
        if (d.tutorial != passo || !d.temJuramento()) return;
        // quem já chegou ao nível 2 antes da hora não fica preso no passo do nível
        d.tutorial++; if (d.tutorial == NIVEL && d.nivel >= 2) d.tutorial++;
        d.sujo = true; Carteira.dar(j, passo == REINO ? 25 : 8);
        j.displayClientMessage(Component.translatable("tutorial.sinopartido.feito", passo == REINO ? 25 : 8).withStyle(ChatFormatting.GREEN), true);
        if (d.tutorial == FIM) j.sendSystemMessage(Component.translatable("tutorial.sinopartido.fim").withStyle(ChatFormatting.GOLD));
    }
}
