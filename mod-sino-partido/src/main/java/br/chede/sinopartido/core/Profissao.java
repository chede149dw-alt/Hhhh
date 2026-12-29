package br.chede.sinopartido.core;

import br.chede.sinopartido.Registros;
import net.minecraft.ChatFormatting;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundSource;

import java.util.Locale;

/** Ofícios aprendidos na prática, do nível 0 ao 10. */
public enum Profissao {
    CACADOR(0xE0703A), COZINHEIRO(0xF2C84A), MINERADOR(0x8FA8C8), EXPLORADOR(0x5FF0A0);
    public static final int MAX = 10;
    public final int cor; Profissao(int c) { cor = c; }
    public Component nome() { return Component.translatable("profissao.sinopartido." + name().toLowerCase(Locale.ROOT)); }
    public Component descricao() { return Component.translatable("profissao.sinopartido." + name().toLowerCase(Locale.ROOT) + ".desc"); }
    /** XP total para chegar ao nível n. */
    public static int preciso(int n) { return 12 * n * (n + 1); }
    public static int nivelDe(int xp) { int n = 0; while (n < MAX && xp >= preciso(n + 1)) n++; return n; }
    public int nivel(Dados d) { return nivelDe(d.oficios[ordinal()]); }

    public static void ganhar(ServerPlayer j, Profissao p, int xp) {
        Dados d = Progresso.de(j); if (!d.temJuramento() || xp <= 0) return; int antes = p.nivel(d); d.oficios[p.ordinal()] = Math.min(preciso(MAX), d.oficios[p.ordinal()] + xp); d.sujo = true;
        if (p.nivel(d) > antes) { j.sendSystemMessage(Component.translatable("msg.sinopartido.oficio", p.nome(), p.nivel(d)).withStyle(ChatFormatting.GREEN)); j.level().playSound(null, j.blockPosition(), Registros.SOM_NIVEL, SoundSource.PLAYERS, 0.6f, 1.3f); }
    }

    /** Patente na guilda, de 0 a 4, conforme os contratos cumpridos. */
    public static int patente(Dados d) { int n = 0; for (int x : new int[]{3, 8, 16, 30}) if (d.missoesFeitas >= x) n++; return n; }
}
