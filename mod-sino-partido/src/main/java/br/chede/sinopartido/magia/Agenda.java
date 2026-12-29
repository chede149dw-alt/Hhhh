package br.chede.sinopartido.magia;

import net.fabricmc.fabric.api.event.lifecycle.v1.ServerLifecycleEvents;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.minecraft.server.level.ServerLevel;

import java.util.ArrayList;
import java.util.List;
import java.util.function.BooleanSupplier;

/** Tarefas para daqui a N ticks, usadas por golpes e feitiços com várias etapas. */
public final class Agenda {
    private Agenda() {}
    private static final class Tarefa { ServerLevel l; int falta, limite; BooleanSupplier faz; }
    private static final List<Tarefa> FILA = new ArrayList<>();
    private static final List<Tarefa> NOVAS = new ArrayList<>();

    public static void iniciar() {
        ServerTickEvents.END_SERVER_TICK.register(s -> {
            FILA.addAll(NOVAS); NOVAS.clear();
            FILA.removeIf(t -> { if (--t.falta > 0) return false; return t.faz.getAsBoolean() || --t.limite <= 0; });
        });
        ServerLifecycleEvents.SERVER_STOPPED.register(s -> { FILA.clear(); NOVAS.clear(); });
    }

    public static void em(ServerLevel l, int ticks, Runnable r) { ate(l, ticks, 1, () -> { r.run(); return true; }); }

    /** Depois de "espera" ticks, repete a cada tick até devolver true ou estourar o limite. */
    public static void ate(ServerLevel l, int espera, int limite, BooleanSupplier f) {
        Tarefa t = new Tarefa(); t.l = l; t.falta = espera; t.limite = limite; t.faz = f; NOVAS.add(t);
    }
}
