package br.chede.sinopartido.core;

import br.chede.sinopartido.rede.Rede;
import com.mojang.brigadier.CommandDispatcher;
import net.fabricmc.fabric.api.command.v2.CommandRegistrationCallback;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.fabricmc.fabric.api.event.player.UseEntityCallback;
import net.minecraft.ChatFormatting;
import net.minecraft.commands.CommandSourceStack;
import net.minecraft.commands.Commands;
import net.minecraft.commands.arguments.EntityArgument;
import net.minecraft.core.HolderLookup;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.nbt.ListTag;
import net.minecraft.nbt.NbtUtils;
import net.minecraft.nbt.Tag;
import net.minecraft.network.chat.Component;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.saveddata.SavedData;

import java.util.*;

/** Grupo de até seis jogadores: XP inteiro, caçadas contadas para todos, sem fogo amigo e painel com a vida de cada um. */
public final class Grupo {
    private Grupo() {}
    public static final int MAX = 6;
    private static final Map<UUID, UUID> CONVITES = new HashMap<>(); // convidado -> quem convidou

    public static class Estado extends SavedData {
        final List<Set<UUID>> grupos = new ArrayList<>();
        static Estado ler(CompoundTag t, HolderLookup.Provider p) { Estado e = new Estado(); for (Tag g : t.getList("grupos", Tag.TAG_LIST)) { Set<UUID> s = new LinkedHashSet<>(); for (Tag u : (ListTag) g) s.add(NbtUtils.loadUUID(u)); if (s.size() > 1) e.grupos.add(s); } return e; }
        @Override public CompoundTag save(CompoundTag t, HolderLookup.Provider p) { ListTag l = new ListTag(); for (Set<UUID> g : grupos) { ListTag s = new ListTag(); for (UUID u : g) s.add(NbtUtils.createUUID(u)); l.add(s); } t.put("grupos", l); return t; }
        Set<UUID> de(UUID u) { for (Set<UUID> g : grupos) if (g.contains(u)) return g; return null; }
    }
    private static Estado estado(MinecraftServer s) { return s.overworld().getDataStorage().computeIfAbsent(new SavedData.Factory<>(Estado::new, Estado::ler, null), "sinopartido_grupos"); }

    public static boolean juntos(Player a, Player b) { if (a == b || a.getServer() == null) return false; Set<UUID> g = estado(a.getServer()).de(a.getUUID()); return g != null && g.contains(b.getUUID()); }
    /** Outros integrantes no mesmo mundo e dentro do raio. */
    public static List<ServerPlayer> perto(ServerPlayer j, double raio) { List<ServerPlayer> r = new ArrayList<>(); Set<UUID> g = estado(j.server).de(j.getUUID()); if (g != null) for (ServerPlayer o : j.serverLevel().players()) if (o != j && g.contains(o.getUUID()) && o.distanceToSqr(j) < raio * raio) r.add(o); return r; }

    public static boolean convidar(ServerPlayer j, ServerPlayer o) {
        if (j == o || juntos(j, o)) return false; Set<UUID> g = estado(j.server).de(j.getUUID()); if (g != null && g.size() >= MAX) { avisa(j, "grupo_cheio"); return false; }
        if (o.getUUID().equals(CONVITES.get(j.getUUID()))) return aceitar(j); // quem já foi convidado aceita com o mesmo gesto
        CONVITES.put(o.getUUID(), j.getUUID()); avisa(j, "grupo_convidou", o.getName()); avisa(o, "grupo_convite", j.getName()); return true;
    }
    public static boolean aceitar(ServerPlayer j) {
        UUID u = CONVITES.remove(j.getUUID()); ServerPlayer c = u == null ? null : j.server.getPlayerList().getPlayer(u); return c != null && unir(c, j);
    }
    public static boolean unir(ServerPlayer c, ServerPlayer j) {
        Estado e = estado(j.server); sair(j.server, j.getUUID()); Set<UUID> g = e.de(c.getUUID()); if (g == null) { g = new LinkedHashSet<>(Set.of(c.getUUID())); e.grupos.add(g); } if (g.size() >= MAX) return false; g.add(j.getUUID()); e.setDirty();
        for (UUID x : g) { ServerPlayer o = j.server.getPlayerList().getPlayer(x); if (o != null) avisa(o, "grupo_entrou", j.getName()); } return true;
    }
    public static boolean sair(MinecraftServer s, UUID u) { Estado e = estado(s); Set<UUID> g = e.de(u); if (g == null) return false; g.remove(u); if (g.size() < 2) e.grupos.remove(g); e.setDirty(); return true; }
    private static void avisa(ServerPlayer j, String k, Object... a) { j.sendSystemMessage(Component.translatable("msg.sinopartido." + k, a).withStyle(ChatFormatting.AQUA)); }

    public static void iniciar() {
        CommandRegistrationCallback.EVENT.register((d, a, e) -> comandos(d));
        UseEntityCallback.EVENT.register((p, w, m, e, h) -> { if (m != InteractionHand.MAIN_HAND || !p.isShiftKeyDown() || !p.getMainHandItem().isEmpty() || !(e instanceof Player o)) return InteractionResult.PASS; if (p instanceof ServerPlayer j && o instanceof ServerPlayer q && h == null) convidar(j, q); return InteractionResult.SUCCESS; });
        ServerTickEvents.END_SERVER_TICK.register(s -> { if (s.getTickCount() % 10 == 0) for (ServerPlayer j : s.getPlayerList().getPlayers()) painel(j); });
    }
    private static final Set<UUID> MOSTRANDO = new HashSet<>();
    private static void painel(ServerPlayer j) {
        Set<UUID> g = estado(j.server).de(j.getUUID()); if (g == null) { if (MOSTRANDO.remove(j.getUUID())) Rede.enviar(j, "grupo", new CompoundTag()); return; }
        MOSTRANDO.add(j.getUUID()); ListTag l = new ListTag(); for (UUID u : g) { if (u.equals(j.getUUID())) continue; ServerPlayer o = j.server.getPlayerList().getPlayer(u); if (o == null) continue; Dados d = Progresso.de(o); CompoundTag t = new CompoundTag(); t.putString("nome", o.getGameProfile().getName()); t.putFloat("vida", o.isDeadOrDying() ? 0 : o.getHealth() / o.getMaxHealth()); t.putFloat("mana", d.mana / d.manaMax()); t.putInt("nivel", d.nivel); t.putInt("juramento", d.juramento.ordinal()); t.putInt("dist", o.level() == j.level() ? (int) o.distanceTo(j) : -1); l.add(t); }
        CompoundTag t = new CompoundTag(); t.put("g", l); Rede.enviar(j, "grupo", t);
    }
    private static void comandos(CommandDispatcher<CommandSourceStack> d) {
        d.register(Commands.literal("grupo").then(Commands.literal("convidar").then(Commands.argument("jogador", EntityArgument.player()).executes(c -> convidar(c.getSource().getPlayerOrException(), EntityArgument.getPlayer(c, "jogador")) ? 1 : 0)))
                .then(Commands.literal("aceitar").executes(c -> aceitar(c.getSource().getPlayerOrException()) ? 1 : 0))
                .then(Commands.literal("sair").executes(c -> { ServerPlayer j = c.getSource().getPlayerOrException(); boolean r = sair(j.server, j.getUUID()); if (r) avisa(j, "grupo_saiu"); return r ? 1 : 0; })));
    }
}
