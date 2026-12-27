package br.com.gritodepoder.fala;

import br.com.gritodepoder.GritoDePoder;
import br.com.gritodepoder.rede.FalaC2S;
import br.com.gritodepoder.rede.FalaS2C;
import net.fabricmc.fabric.api.networking.v1.ServerPlayNetworking;
import net.minecraft.server.level.ServerPlayer;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.UUID;

/** O servidor só repassa a voz para quem está perto o bastante para escutar. Nada é guardado. */
public final class ChatDeVoz {
    /** A partir desta distância, em blocos, não se ouve mais nada. */
    public static final double ALCANCE = 48;

    /** Cada pacote tem 40 ms, então falar gasta 25 por segundo; a folga cobre a internet que entrega tudo junto. */
    private static final float POR_TICK = 1.5F, FOLGA = 60;

    private static final class Cota {
        float resta = FOLGA;
        int tick;
    }

    private static final Map<UUID, Cota> COTAS = new HashMap<>();

    private ChatDeVoz() {
    }

    public static void falar(ServerPlayer quem, FalaC2S fala) {
        if (fala.opus().length == 0 || !quem.serverLevel().getGameRules().getBoolean(GritoDePoder.CHAT_DE_VOZ)) return;
        if (!podeFalar(quem)) return;
        FalaS2C pacote = new FalaS2C(quem.getId(), fala.opus());
        for (ServerPlayer p : ouvintes(quem)) if (ServerPlayNetworking.canSend(p, FalaS2C.TYPE)) ServerPlayNetworking.send(p, pacote);
    }

    /** Quem escuta esta pessoa agora. Espectador só é ouvido por outro espectador. */
    public static List<ServerPlayer> ouvintes(ServerPlayer quem) {
        List<ServerPlayer> perto = new ArrayList<>();
        for (ServerPlayer p : quem.serverLevel().players()) {
            if (p == quem || quem.isSpectator() && !p.isSpectator()) continue;
            if (p.distanceToSqr(quem) < ALCANCE * ALCANCE) perto.add(p);
        }
        return perto;
    }

    /** Evita que um cliente mexido afogue os outros com pacotes. */
    private static boolean podeFalar(ServerPlayer quem) {
        Cota c = COTAS.computeIfAbsent(quem.getUUID(), u -> new Cota());
        int agora = quem.serverLevel().getServer().getTickCount();
        c.resta = Math.min(FOLGA, c.resta + (agora - c.tick) * POR_TICK);
        c.tick = agora;
        if (c.resta < 1) return false;
        c.resta--;
        return true;
    }

    public static void esquecer(ServerPlayer p) {
        COTAS.remove(p.getUUID());
    }

    public static void limpar() {
        COTAS.clear();
    }
}
