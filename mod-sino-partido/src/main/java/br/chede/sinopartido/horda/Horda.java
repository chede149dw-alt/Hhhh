package br.chede.sinopartido.horda;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.core.*;
import br.chede.sinopartido.entidade.*;
import br.chede.sinopartido.rede.Rede;
import net.fabricmc.fabric.api.entity.event.v1.ServerLivingEntityEvents;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerLifecycleEvents;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.HolderLookup;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerBossEvent;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundSource;
import net.minecraft.util.RandomSource;
import net.minecraft.world.BossEvent;
import net.minecraft.world.Difficulty;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.levelgen.Heightmap;
import net.minecraft.world.level.saveddata.SavedData;

import java.util.*;

/**
 * As badaladas. De tempos em tempos o sino toca e abre fendas perto dos juramentados.
 * Quantidade, nível e tipos crescem com o número da badalada e com o nível do grupo.
 */
public final class Horda {
    private Horda() {}

    /** Cada badalada tem um tema, que decide quem atravessa as fendas. */
    public enum Tema {
        MISTA(1), ENXAME(1.7), LEGIAO_OCA(0.8), NOITE_DE_VIDRO(1.2), CORTEJO(0.95), SUBTERRANEA(1.05), MATA_BRAVA(1.15), OSSUARIO(1), INVERNO(0.95);
        final double quantidade; Tema(double q) { quantidade = q; }
        public String id() { return name().toLowerCase(Locale.ROOT); }
        List<TipoMonstro> saco() {
            return switch (this) {
                case ENXAME -> List.of(TipoMonstro.RASTEJO, TipoMonstro.RASTEJO, TipoMonstro.VITRALHO, TipoMonstro.VITRALHO, TipoMonstro.RASTEJO);
                case LEGIAO_OCA -> List.of(TipoMonstro.ESCUDEIRO, TipoMonstro.ESCUDEIRO, TipoMonstro.BADALO, TipoMonstro.CORNETEIRO, TipoMonstro.ESCUDEIRO);
                case NOITE_DE_VIDRO -> List.of(TipoMonstro.ESTILHACO, TipoMonstro.VITRALHO, TipoMonstro.ESTILHACO, TipoMonstro.VITRALHO);
                case CORTEJO -> List.of(TipoMonstro.LAMPARINO, TipoMonstro.CEIFADOR, TipoMonstro.LAMPARINO, TipoMonstro.CORNETEIRO);
                case SUBTERRANEA -> List.of(TipoMonstro.TOUPEIRA, TipoMonstro.FIANDEIRA, TipoMonstro.RASTEJO, TipoMonstro.TOUPEIRA);
                case MATA_BRAVA -> List.of(TipoMonstro.CAITETU, TipoMonstro.PE_VIRADO, TipoMonstro.SANGUESSU, TipoMonstro.CAITETU, TipoMonstro.COGUMELARGO, TipoMonstro.SANGUESSU);
                case OSSUARIO -> List.of(TipoMonstro.OSSADO, TipoMonstro.OSSADO, TipoMonstro.OSSADO, TipoMonstro.CEIFADOR, TipoMonstro.MORCEGAL);
                case INVERNO -> List.of(TipoMonstro.GELADICO, TipoMonstro.GELADICO, TipoMonstro.ESCUDEIRO, TipoMonstro.MORCEGAL, TipoMonstro.ESPELHADO);
                default -> List.of();
            };
        }
        /** A primeira badalada é sempre mista; depois os temas se alternam sem repetir em seguida. */
        public static Tema da(int numero) { return numero <= 1 ? MISTA : values()[new int[]{1, 3, 6, 0, 7, 5, 2, 8, 4}[(numero - 2) % 9]]; }
    }

    public static class Estado extends SavedData {
        public int numero;
        public int faltam = intervalo(); public int dificuldade = 1; // 0 calma, 1 normal, 2 feroz, 3 pesadelo
        static Estado ler(CompoundTag t, HolderLookup.Provider p) { Estado e = new Estado(); e.numero = t.getInt("numero"); e.faltam = t.getInt("faltam"); e.dificuldade = t.contains("dificuldade") ? t.getInt("dificuldade") : 1; return e; }
        @Override public CompoundTag save(CompoundTag t, HolderLookup.Provider p) { t.putInt("numero", numero); t.putInt("faltam", faltam); t.putInt("dificuldade", dificuldade); return t; }
    }

    private static final Map<UUID, Criatura> VIVOS = new HashMap<>();
    private static final List<Fenda> FENDAS = new ArrayList<>();
    private static boolean ativa;
    private static int onda, ondas, pausa, total, mortes, tempo, nivelHorda;
    private static ServerBossEvent barra;
    private static Tema tema = Tema.MISTA;
    private static Reino cerco;

    private static final double[] NIVEL = {0.8, 1, 1.2, 1.45}, QUANTOS = {0.7, 1, 1.25, 1.5}, PREMIO = {0.7, 1, 1.5, 2.2};
    private static boolean chuvaNossa;
    public static int intervalo() { return Math.max(1200, (int) (Config.ATUAL.diasEntreBadaladas * 24000)); }
    public static Estado estado(MinecraftServer s) { return s.overworld().getDataStorage().computeIfAbsent(new SavedData.Factory<>(Estado::new, Estado::ler, null), "sinopartido_horda"); }
    public static boolean ativa() { return ativa; }
    public static int restantes() { int n = VIVOS.size(); for (Fenda f : FENDAS) n += f.fila.size(); return n; }
    public static boolean contem(Criatura c) { return ativa && VIVOS.containsKey(c.getUUID()); }
    public static void registrar(Criatura c) { VIVOS.put(c.getUUID(), c); }

    public static void iniciar() {
        ServerTickEvents.END_SERVER_TICK.register(Horda::tick);
        ServerLifecycleEvents.SERVER_STOPPED.register(s -> limpar());
        ServerLivingEntityEvents.AFTER_DEATH.register((m, f) -> { if (ativa && m instanceof ServerPlayer) mortes++; });
    }

    private static void limpar() {
        ativa = false; VIVOS.clear(); FENDAS.clear();
        if (barra != null) { barra.removeAllPlayers(); barra = null; }
    }

    private static List<ServerPlayer> participantes(MinecraftServer s) {
        List<ServerPlayer> r = new ArrayList<>();
        for (ServerPlayer j : s.overworld().players()) if (Progresso.de(j).temJuramento() && !j.isSpectator()) r.add(j);
        return r;
    }

    private static void tick(MinecraftServer s) {
        List<ServerPlayer> js = participantes(s);
        Estado e = estado(s);
        if (ativa) { if (js.isEmpty()) { if (++tempo > 2400) encerrar(s, false); } else andar(s, e, js); }
        else if (!js.isEmpty() && s.overworld().getDifficulty() != Difficulty.PEACEFUL) {
            e.faltam--; e.setDirty();
            if (e.faltam == 6000 || e.faltam == 1200) for (ServerPlayer j : js) j.sendSystemMessage(Component.translatable("msg.sinopartido.aviso_horda", e.faltam / 1200).withStyle(ChatFormatting.GOLD));
            if (e.faltam <= 100 && e.faltam % 40 == 0) badalar(s, 0.7f);
            if (e.faltam <= 0) comecar(s);
        }
        if (s.getTickCount() % 20 == 0) {
            CompoundTag t = new CompoundTag();
            t.putInt("faltam", e.faltam); t.putInt("numero", e.numero); t.putBoolean("ativa", ativa); t.putInt("onda", onda); t.putInt("ondas", ondas); t.putInt("restam", restantes());
            for (ServerPlayer j : s.getPlayerList().getPlayers()) Rede.enviar(j, "horda", t);
        }
    }

    private static void badalar(MinecraftServer s, float tom) {
        for (ServerPlayer j : s.overworld().players()) j.playNotifySound(Registros.SOM_BADALADA, SoundSource.AMBIENT, 1.4f, tom);
    }

    public static void comecar(MinecraftServer s) {
        if (ativa) return;
        List<ServerPlayer> js = participantes(s);
        if (js.isEmpty()) return;
        limpar();
        Estado e = estado(s);
        e.numero++; e.faltam = (int) (intervalo() * (js.stream().anyMatch(j -> Progresso.de(j).fim == 1) ? 1.5 : 1)); e.setDirty();
        tema = Tema.da(e.numero); cerco = br.chede.sinopartido.mundo.ModMundo.reinoEm(s.overworld(), js.getFirst().blockPosition());
        ativa = true; onda = 0; pausa = 60; mortes = 0; tempo = 0;
        ondas = Math.min(7, 2 + (e.numero + 1) / 2);
        double media = js.stream().mapToInt(j -> Progresso.de(j).nivel).average().orElse(1);
        nivelHorda = Math.max(1, (int) Math.round(media * 0.75 + e.numero * 0.6 * Config.ATUAL.dificuldadeDasHordas));
        nivelHorda = Math.max(1, (int) (nivelHorda * NIVEL[e.dificuldade]));
        if (e.numero >= 2 && !s.overworld().isRaining()) { s.overworld().setWeatherParameters(0, 24000, true, tema == Tema.OSSUARIO || tema == Tema.CORTEJO || e.dificuldade == 3); chuvaNossa = true; }
        barra = new ServerBossEvent(Component.translatable("horda.sinopartido.barra", e.numero, 0, ondas), BossEvent.BossBarColor.GREEN, BossEvent.BossBarOverlay.PROGRESS);
        barra.setDarkenScreen(true);
        badalar(s, 0.55f);
        CompoundTag t = titulo("horda.sinopartido.titulo", cerco != null ? "horda.sinopartido.cerco." + cerco.id : "horda.sinopartido.tema." + tema.id(), 0x5FF0D0, e.numero);
        if (cerco != null) for (ServerPlayer j : js) j.sendSystemMessage(Component.translatable("msg.sinopartido.cerco", cerco.nome()).withStyle(ChatFormatting.RED));
        for (ServerPlayer j : js) Rede.enviar(j, "titulo", t);
    }

    public static CompoundTag titulo(String a, String b, int cor, int n) {
        CompoundTag t = new CompoundTag(); t.putString("a", a); t.putString("b", b); t.putInt("cor", cor); t.putInt("n", n); return t;
    }

    private static void andar(MinecraftServer s, Estado e, List<ServerPlayer> js) {
        tempo++;
        if (tempo % 10 == 0) {
            VIVOS.values().removeIf(c -> !c.isAlive() || c.isRemoved());
            FENDAS.removeIf(f -> f.isRemoved());
            for (ServerPlayer j : js) barra.addPlayer(j);
            int r = restantes();
            barra.setProgress(total == 0 ? 1 : Math.clamp(r / (float) total, 0f, 1f));
            barra.setName(Component.translatable("horda.sinopartido.barra", e.numero, Math.max(1, onda), ondas));
            for (Criatura c : VIVOS.values()) if (r <= 3) c.addEffect(new net.minecraft.world.effect.MobEffectInstance(net.minecraft.world.effect.MobEffects.GLOWING, 40, 0, false, false));
        }
        if (mortes >= js.size() * 3 || tempo > 20 * 60 * 14) { encerrar(s, false); return; }
        if (pausa > 0) { if (--pausa == 0) { if (onda >= ondas) encerrar(s, true); else abrir(s, e, js); } return; }
        if (tempo % 10 == 0 && VIVOS.isEmpty() && FENDAS.isEmpty()) pausa = onda >= ondas ? 20 : 120;
    }

    private static void abrir(MinecraftServer s, Estado e, List<ServerPlayer> js) {
        onda++; total = 0;
        ServerLevel l = s.overworld();
        badalar(s, 0.8f + onda * 0.05f);
        List<ServerPlayer> soltos = new ArrayList<>(js);
        while (!soltos.isEmpty()) {
            ServerPlayer c = soltos.removeFirst();
            int grupo = 1;
            for (Iterator<ServerPlayer> it = soltos.iterator(); it.hasNext(); ) if (it.next().distanceToSqr(c) < 48 * 48) { it.remove(); grupo++; }
            int n = Math.max(3, (int) Math.min(Config.ATUAL.maximoDeMonstrosPorOnda * 1.5, (int) Math.round(quantos(e.numero, onda, grupo) * QUANTOS[e.dificuldade]) * tema.quantidade));
            int f = Math.clamp(n / 5 + 1, 2, 5);
            List<TipoMonstro> lista = sortear(l.random, e.numero, onda, n, tema);
            for (int i = 0; i < f; i++) {
                BlockPos p = lugar(l, c.blockPosition(), l.random, i * Math.PI * 2 / f);
                Fenda x = Registros.FENDA.create(l);
                if (x == null) continue;
                x.moveTo(p.getX() + 0.5, p.getY(), p.getZ() + 0.5, l.random.nextFloat() * 360, 0);
                x.nivel = nivelHorda; x.elites = i == 0 && e.numero >= 2 ? Math.min(4, (e.numero + onda) / 4 + 1) : 0;
                for (int k = i; k < lista.size(); k += f) x.fila.add(lista.get(k));
                l.addFreshEntity(x); FENDAS.add(x);
                x.playSound(Registros.SOM_FENDA, 2f, 0.8f);
            }
            total += n;
            boolean tita = e.numero % 5 == 0;
            if (onda == ondas && (tita || e.numero % 3 == 0)) {
                TipoChefe t = tita ? TipoChefe.MAPINGUARI : TipoChefe.values()[(e.numero / 3 - 1) % 4];
                BlockPos p = lugar(l, c.blockPosition(), l.random, l.random.nextDouble() * 6);
                Chefe b = invocarChefe(l, t, p, nivelHorda);
                if (b != null) { b.daHorda = true; registrar(b); b.setTarget(c); total++; }
            }
        }
        for (ServerPlayer j : js) j.displayClientMessage(Component.translatable("horda.sinopartido.onda", onda, ondas).withStyle(ChatFormatting.AQUA), true);
    }

    /** Fórmula de crescimento: mais monstros a cada badalada, a cada onda e por jogador a mais. */
    public static int quantos(int numero, int onda, int grupo) {
        double n = (4 + numero * 1.4 + onda * 1.8) * Config.ATUAL.dificuldadeDasHordas * (1 + 0.5 * (grupo - 1));
        return (int) Math.clamp(Math.round(n), 3L, Math.max(3, Config.ATUAL.maximoDeMonstrosPorOnda * (1 + (grupo - 1) / 2)));
    }

    public static List<TipoMonstro> sortear(RandomSource r, int numero, int onda, int n, Tema tema) {
        if (tema == Tema.MISTA) return sortear(r, numero, onda, n);
        List<TipoMonstro> saco = tema.saco(), v = new ArrayList<>();
        while (v.size() < n) v.add(saco.get(r.nextInt(saco.size())));
        return v;
    }

    public static List<TipoMonstro> sortear(RandomSource r, int numero, int onda, int n) {
        List<TipoMonstro> saco = new ArrayList<>(List.of(TipoMonstro.RASTEJO, TipoMonstro.RASTEJO, TipoMonstro.RASTEJO));
        if (numero >= 2 || onda >= 2) { saco.add(TipoMonstro.ESTILHACO); saco.add(TipoMonstro.ESTILHACO); }
        if (numero >= 2) saco.add(TipoMonstro.LAMPARINO);
        if (numero >= 4) { saco.remove(0); saco.add(TipoMonstro.LAMPARINO); saco.add(TipoMonstro.BADALO); }
        if (numero >= 7) { saco.remove(0); saco.add(TipoMonstro.BADALO); }
        if (numero >= 5) { saco.add(TipoMonstro.ESCUDEIRO); saco.add(TipoMonstro.FIANDEIRA); }
        if (numero >= 6) { saco.add(TipoMonstro.CEIFADOR); saco.add(TipoMonstro.TOUPEIRA); saco.add(TipoMonstro.VITRALHO); }
        if (numero >= 3) { saco.add(TipoMonstro.OSSADO); saco.add(TipoMonstro.CAITETU); }
        if (numero >= 8) { saco.add(TipoMonstro.ESPELHADO); saco.add(TipoMonstro.COGUMELARGO); saco.add(TipoMonstro.MORCEGAL); }
        List<TipoMonstro> v = new ArrayList<>();
        if (numero >= 3) { v.add(TipoMonstro.CORNETEIRO); if (onda >= 2) v.add(TipoMonstro.BADALO); }
        while (v.size() < n) v.add(saco.get(r.nextInt(saco.size())));
        return v;
    }

    public static BlockPos lugar(ServerLevel l, BlockPos c, RandomSource r, double ang) {
        BlockPos melhor = c;
        for (int t = 0; t < 12; t++) {
            double a = ang + r.nextDouble() * 0.9, d = 15 + r.nextDouble() * 9 - t * 0.6;
            BlockPos p = l.getHeightmapPos(Heightmap.Types.MOTION_BLOCKING_NO_LEAVES, c.offset((int) (Math.cos(a) * d), 0, (int) (Math.sin(a) * d)));
            if (Math.abs(p.getY() - c.getY()) <= 10 && l.getFluidState(p.below()).isEmpty()) return p;
            // em cavernas ou construções fechadas: procura chão perto da altura do jogador
            for (int y = 4; y > -5; y--) { BlockPos q = new BlockPos(p.getX(), c.getY() + y, p.getZ()); if (l.isEmptyBlock(q) && l.isEmptyBlock(q.above()) && l.getBlockState(q.below()).isSolidRender(l, q.below())) return q; }
            melhor = p;
        }
        return melhor;
    }

    public static Chefe invocarChefe(ServerLevel l, TipoChefe t, BlockPos p, int nivel) {
        Chefe b = Registros.CHEFES.get(t).create(l);
        if (b == null) return null;
        b.moveTo(p.getX() + 0.5, p.getY() + (t.voa ? 6 : 0.1), p.getZ() + 0.5, 0, 0);
        b.definirNivel(nivel);
        l.addFreshEntity(b);
        b.playSound(Registros.SOM_RUGIDO, 3f, 0.7f);
        CompoundTag x = titulo("entity.sinopartido." + t.id, "chefe.sinopartido." + t.id + ".sub", t.cor2, nivel);
        for (ServerPlayer j : l.players()) if (j.blockPosition().distSqr(p) < 80 * 80) Rede.enviar(j, "titulo", x);
        return b;
    }

    public static void encerrar(MinecraftServer s, boolean venceu) {
        if (!ativa) return;
        Estado e = estado(s);
        if (chuvaNossa) { s.overworld().setWeatherParameters(12000, 0, false, false); chuvaNossa = false; }
        for (Criatura c : new ArrayList<>(VIVOS.values())) if (c.isAlive()) c.discard();
        for (Fenda f : FENDAS) f.discard();
        for (ServerPlayer j : participantes(s)) {
            Dados d = Progresso.de(j);
            if (venceu) {
                d.badaladas++; if (d.fim == 2) Carteira.dar(j, 20 + e.numero * 3); Progresso.marcar(j, Missao.BADALADA, "");
                if (cerco != null) { d.reputacao[cerco.ordinal()] = Math.min(100, d.reputacao[cerco.ordinal()] + 12); Carteira.dar(j, 20 + e.numero * 4); j.sendSystemMessage(Component.translatable("msg.sinopartido.cerco_vencido", cerco.nome(), 20 + e.numero * 4).withStyle(ChatFormatting.GOLD)); }
                Progresso.ganharXp(j, (int) ((60 + e.numero * 25) * PREMIO[e.dificuldade]));
                j.getInventory().placeItemBackInInventory(new ItemStack(Registros.DOBRAO, Math.min(64, (int) ((10 + e.numero * 3) * PREMIO[e.dificuldade]))));
                j.getInventory().placeItemBackInInventory(new ItemStack(Registros.ESSENCIA, Math.min(16, 2 + e.numero)));
                for (int i = 0; i < 4; i++) d.reputacao[i] = Math.min(100, d.reputacao[i] + 2);
            } else for (int i = 0; i < 4; i++) d.reputacao[i] = Math.max(-100, d.reputacao[i] - 3);
            d.sujo = true;
            Rede.enviar(j, "titulo", titulo(venceu ? "horda.sinopartido.vitoria" : "horda.sinopartido.derrota", venceu ? "horda.sinopartido.vitoria.sub" : "horda.sinopartido.derrota.sub", venceu ? 0xF2D35B : 0xC04040, e.numero));
        }
        limpar();
    }
}
