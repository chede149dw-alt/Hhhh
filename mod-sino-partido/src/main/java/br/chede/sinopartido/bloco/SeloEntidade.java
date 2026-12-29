package br.chede.sinopartido.bloco;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.SinoPartido;
import br.chede.sinopartido.combate.Combate;
import br.chede.sinopartido.core.*;
import br.chede.sinopartido.entidade.*;
import br.chede.sinopartido.horda.Horda;
import br.chede.sinopartido.magia.Agenda;
import br.chede.sinopartido.magia.Fx;
import br.chede.sinopartido.mundo.Masmorra;
import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.HolderLookup;
import net.minecraft.core.registries.Registries;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.ResourceKey;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.Difficulty;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.levelgen.Heightmap;
import net.minecraft.world.level.storage.loot.LootParams;
import net.minecraft.world.level.storage.loot.LootTable;
import net.minecraft.world.level.storage.loot.parameters.LootContextParamSets;
import net.minecraft.world.level.storage.loot.parameters.LootContextParams;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;

import java.util.ArrayList;
import java.util.List;

/** O coração de cada sala da masmorra: fecha as portas, conduz o desafio, paga a recompensa e rearma dias depois. */
public class SeloEntidade extends BlockEntity {
    public static final int ESPERA = 0, ATIVO = 1, PRONTO = 2;
    public static final int[] CORES = {0xFF7A5A, 0xFFD24A, 0x5FF0A0, 0x6AB4FF};
    public int tipo = Masmorra.COMBATE, tema, portas, estado; public boolean chave;
    private int onda, tempo, vazio, passo, tocando = -1; private long quando; private BlockPos saida;
    private final List<Criatura> vivos = new ArrayList<>(); private int[] melodia = new int[0];

    public SeloEntidade(BlockPos p, BlockState s) { super(Registros.SELO_ENTIDADE, p, s); }
    public void configurar(int tipo, int tema, int portas, boolean chave, BlockPos saida) { this.tipo = tipo; this.tema = tema; this.portas = portas; this.chave = chave; this.saida = saida; setChanged(); }

    private int meia() { return tipo == Masmorra.CHEFE ? 13 : 6; }
    private AABB sala(double folga) { int m = meia(); return new AABB(worldPosition).inflate(m - 1 + folga, 0, m - 1 + folga).expandTowards(0, tipo == Masmorra.CHEFE ? 12 : 6, 0); }
    private List<ServerPlayer> dentro(ServerLevel l, double folga) { AABB a = sala(folga); return l.getPlayers(j -> !j.isSpectator() && !j.isCreative() && j.isAlive() && Progresso.de(j).temJuramento() && a.contains(j.position())); }
    private Vec3 centro() { return Vec3.atBottomCenterOf(worldPosition).add(0, 1.1, 0); }
    public List<Criatura> vivos() { return vivos; }
    public int[] melodia() { return melodia; }
    public boolean tocando() { return tocando >= 0; }

    public static void tick(net.minecraft.world.level.Level w, BlockPos p, BlockState s, SeloEntidade e) { if (w instanceof ServerLevel l) e.andar(l); }

    private void andar(ServerLevel l) {
        tempo++;
        if (tipo == Masmorra.ESPINHOS) { espinhos(l); return; }
        if (tipo == Masmorra.ENIGMA && tocando >= 0) soar(l);
        if (tempo % 10 != 0) return;
        if (estado == PRONTO) { // rearma quando ninguém está por perto
            long dias = tipo == Masmorra.CHEFE ? 5 : 3; if (l.getGameTime() - quando > dias * 24000 && l.getNearestPlayer(worldPosition.getX(), worldPosition.getY(), worldPosition.getZ(), 48, false) == null) { estado = ESPERA; mudou(l); } return;
        }
        if (estado == ESPERA) { if (tipo != Masmorra.ENIGMA && l.getDifficulty() != Difficulty.PEACEFUL && !dentro(l, tipo == Masmorra.CHEFE ? -2 : -0.6).isEmpty()) comecar(l); return; }
        if (tipo == Masmorra.ENIGMA) { if (dentro(l, 3).isEmpty() && ++vazio > 30) { estado = ESPERA; vazio = 0; tocando = -1; mudou(l); } return; }
        vivos.removeIf(c -> !c.isAlive() || c.isRemoved());
        if (dentro(l, 1.5).isEmpty()) { if (++vazio > 12) reiniciar(l); return; } vazio = 0;
        for (Criatura c : vivos) if (!sala(2).contains(c.position())) c.teleportTo(centro().x, centro().y, centro().z);
        if (vivos.isEmpty()) { if (tipo == Masmorra.COMBATE && onda < (chave ? 3 : 2)) proxima(l); else vencer(l); }
    }

    public void comecar(ServerLevel l) {
        estado = ATIVO; onda = 0; vazio = 0; vivos.clear(); fechar(l, true); mudou(l);
        l.playSound(null, worldPosition, SoundEvents.IRON_DOOR_CLOSE, SoundSource.BLOCKS, 1.4f, 0.5f); l.playSound(null, worldPosition, Registros.SOM_CORRENTE, SoundSource.BLOCKS, 1f, 0.8f);
        if (tipo == Masmorra.CHEFE) { Chefe c = Horda.invocarChefe(l, Masmorra.Tema.de(tema).chefe, worldPosition.above().offset(0, Masmorra.Tema.de(tema).chefe.voa ? -3 : 0, 4), Math.max(5, nivel(l) + 2)); if (c != null) vivos.add(c); }
        else proxima(l);
    }
    private int nivel(ServerLevel l) { return dentro(l, 3).stream().mapToInt(j -> Progresso.de(j).nivel).max().orElse(1); }

    private void proxima(ServerLevel l) {
        onda++; int nv = nivel(l), g = dentro(l, 3).size(), n = Math.min(9, 2 + onda + Math.max(0, g - 1) * 2 + nv / 15); TipoMonstro[] b = Masmorra.Tema.de(tema).bichos;
        for (int i = 0; i < n; i++) {
            Monstro m = Registros.MONSTROS.get(b[l.random.nextInt(b.length)]).create(l); if (m == null) continue;
            double a = i * 6.283 / n + l.random.nextDouble() * 0.4; Vec3 q = centro().add(Math.cos(a) * 3.6, 0, Math.sin(a) * 3.6); m.moveTo(q.x, q.y, q.z, l.random.nextFloat() * 360, 0); m.definirNivel(Math.max(1, (int) (nv * 0.9))); m.setPersistenceRequired();
            if (chave && onda == 3 && i == 0) m.tornarElite(1 + l.random.nextInt(4));
            l.addFreshEntity(m); vivos.add(m); Fx.coluna(l, q, 2, 0xB48AFF, 24);
        }
        l.playSound(null, worldPosition, Registros.SOM_FENDA, SoundSource.HOSTILE, 0.9f, 1.1f);
    }

    public void vencer(ServerLevel l) {
        estado = PRONTO; quando = l.getGameTime(); fechar(l, false); mudou(l); Fx.onda(l, centro(), 0.5, 0xFFE27A, 50); l.playSound(null, worldPosition, Registros.SOM_NIVEL, SoundSource.BLOCKS, 1f, 1f); l.playSound(null, worldPosition, SoundEvents.IRON_DOOR_OPEN, SoundSource.BLOCKS, 1.2f, 0.7f);
        LootTable t = l.getServer().reloadableRegistries().getLootTable(ResourceKey.create(Registries.LOOT_TABLE, SinoPartido.id(tipo == Masmorra.CHEFE ? "masmorra_chefe" : "masmorra_sala")));
        for (ServerPlayer j : dentro(l, 4)) { // cada pessoa recebe a própria parte
            Dados d = Progresso.de(j); Carteira.dar(j, tipo == Masmorra.CHEFE ? 60 : 8 + d.nivel / 4); Progresso.ganharXp(j, tipo == Masmorra.CHEFE ? 400 + d.nivel * 30 : 40 + d.nivel * 8);
            t.getRandomItems(new LootParams.Builder(l).withParameter(LootContextParams.ORIGIN, j.position()).create(LootContextParamSets.CHEST), l.random.nextLong(), i -> j.getInventory().placeItemBackInInventory(i));
            Profissao.ganhar(j, Profissao.EXPLORADOR, tipo == Masmorra.CHEFE ? 40 : 6);
            if (chave) { j.getInventory().placeItemBackInInventory(new ItemStack(Registros.CHAVE_PARTIDA)); j.sendSystemMessage(Component.translatable("msg.sinopartido.masmorra_chave").withStyle(ChatFormatting.GOLD)); }
            if (tipo == Masmorra.CHEFE) { j.getInventory().placeItemBackInInventory(new ItemStack(Registros.TALISMAS.get(tema))); d.masmorras++; d.sujo = true; Progresso.marcar(j, Missao.MASMORRA, "-"); j.sendSystemMessage(Component.translatable("msg.sinopartido.masmorra_fim").withStyle(ChatFormatting.GOLD)); }
            else j.displayClientMessage(Component.translatable("msg.sinopartido.masmorra_sala"), true);
        }
    }
    private void reiniciar(ServerLevel l) { for (Criatura c : vivos) c.discard(); vivos.clear(); estado = ESPERA; vazio = 0; fechar(l, false); mudou(l); }

    /** Fecha ou abre os vãos da sala com barreiras que ninguém quebra. */
    private void fechar(ServerLevel l, boolean sim) {
        int m = meia(); BlockPos c = worldPosition.above();
        for (int k = 0; k < 4; k++) if ((portas >> k & 1) == 1) for (int a = -1; a <= 1; a++) for (int y = 0; y < 3; y++) {
            BlockPos q = switch (k) { case 0 -> c.offset(a, y, -m); case 1 -> c.offset(m, y, a); case 2 -> c.offset(a, y, m); default -> c.offset(-m, y, a); }; BlockState s = l.getBlockState(q);
            if (sim && s.isAir()) l.setBlock(q, Registros.BARREIRA.defaultBlockState(), 3); else if (!sim && s.is(Registros.BARREIRA)) l.setBlock(q, net.minecraft.world.level.block.Blocks.AIR.defaultBlockState(), 3);
        }
    }

    // ---------------------------------------------------------------- espinhos: ande só onde não há linha vermelha
    private void espinhos(ServerLevel l) {
        if (estado == PRONTO || tempo % 34 != 0) { if (estado == PRONTO && tempo % 200 == 0 && l.getGameTime() - quando > 72000 && dentro(l, 20).isEmpty()) { estado = ESPERA; mudou(l); } return; }
        List<ServerPlayer> v = dentro(l, 0.5); if (v.isEmpty()) return;
        boolean emX = l.random.nextBoolean(); int fase = l.random.nextInt(3); Vec3 c = centro(); float dano = 4 + nivel(l) * 0.35f;
        for (int k = -5; k <= 5; k++) if (Math.floorMod(k + fase, 3) != 0) { double q = k; Vec3 a = emX ? c.add(q, 0.05, -5) : c.add(-5, 0.05, q), b = emX ? c.add(q, 0.05, 5) : c.add(5, 0.05, q); Fx.linha(l, a, b, 0xFF4030, 16); }
        Agenda.em(l, 22, () -> {
            if (estado == PRONTO) return; l.playSound(null, worldPosition, SoundEvents.TRIDENT_HIT_GROUND, SoundSource.BLOCKS, 1.2f, 0.7f);
            for (int k = -5; k <= 5; k++) if (Math.floorMod(k + fase, 3) != 0) for (int t = -5; t <= 5; t += 2) { Vec3 p = emX ? c.add(k, 0, t) : c.add(t, 0, k); Fx.uma(l, net.minecraft.core.particles.ParticleTypes.CRIT, p, new Vec3(0, 0.5, 0)); }
            for (LivingEntity e : l.getEntitiesOfClass(LivingEntity.class, sala(0), e -> e instanceof ServerPlayer j && !j.isCreative() && !j.isSpectator() || e instanceof Companheiro k && !k.ferido())) { double q = emX ? e.getX() - c.x : e.getZ() - c.z; int k = (int) Math.round(q); if (Math.floorMod(k + fase, 3) != 0 && e.getY() < c.y + 0.5 && Math.abs(q - k) < 0.42) e.hurt(l.damageSources().magic(), dano); }
        });
    }

    // ---------------------------------------------------------------- enigma das sinetas
    /** Clique no selo: começa o enigma, repete a melodia, desarma os espinhos ou leva de volta à superfície. */
    public void usar(ServerPlayer j) {
        ServerLevel l = j.serverLevel();
        if (tipo == Masmorra.CHEFE && estado == PRONTO && saida != null) { BlockPos q = l.getHeightmapPos(Heightmap.Types.MOTION_BLOCKING_NO_LEAVES, saida); Fx.coluna(l, j.position(), 3, 0x5FF0D0, 50); j.teleportTo(q.getX() + 0.5, q.getY() + 0.1, q.getZ() + 0.5); Fx.coluna(l, j.position(), 3, 0x5FF0D0, 50); l.playSound(null, q, SoundEvents.ENDERMAN_TELEPORT, SoundSource.PLAYERS, 1f, 1f); return; }
        if (estado == PRONTO) { j.displayClientMessage(Component.translatable("msg.sinopartido.selo_quieto"), true); return; }
        if (tipo == Masmorra.ESPINHOS) { vencer(l); return; }
        if (tipo != Masmorra.ENIGMA || tocando >= 0) return;
        if (estado == ESPERA) { estado = ATIVO; compor(l); mudou(l); }
        passo = 0; tocando = 0; tempo = 0; j.displayClientMessage(Component.translatable("msg.sinopartido.enigma"), true);
    }
    private void compor(ServerLevel l) { melodia = new int[4 + Math.min(3, nivel(l) / 15)]; for (int i = 0; i < melodia.length; i++) melodia[i] = l.random.nextInt(4); }
    private void soar(ServerLevel l) {
        if (tempo % 13 != 0) return; if (tocando >= melodia.length) { tocando = -1; return; }
        int n = melodia[tocando++]; for (BlockPos q : BlockPos.betweenClosed(worldPosition.offset(-5, 0, -5), worldPosition.offset(5, 2, 5))) if (l.getBlockState(q).getBlock() instanceof Sineta && l.getBlockState(q).getValue(Sineta.NOTA) == n) Sineta.tinir(l, q.immutable(), n);
    }
    public void nota(ServerPlayer j, int n) {
        if (tipo != Masmorra.ENIGMA || estado != ATIVO || tocando >= 0 || melodia.length == 0) return; ServerLevel l = j.serverLevel();
        if (melodia[passo] == n) { if (++passo >= melodia.length) vencer(l); return; }
        passo = 0; compor(l); l.playSound(null, worldPosition, SoundEvents.BELL_RESONATE, SoundSource.BLOCKS, 1f, 0.6f); j.displayClientMessage(Component.translatable("msg.sinopartido.enigma_errou"), true); j.addEffect(new MobEffectInstance(MobEffects.MOVEMENT_SLOWDOWN, 40, 1));
        TipoMonstro[] b = Masmorra.Tema.de(tema).bichos; for (int i = 0; i < 2; i++) { Monstro m = Registros.MONSTROS.get(b[l.random.nextInt(b.length)]).create(l); if (m == null) continue; Vec3 q = centro().add(i * 4 - 2, 0, 4); m.moveTo(q.x, q.y, q.z); m.definirNivel(Math.max(1, nivel(l) - 2)); l.addFreshEntity(m); }
        tocando = 0; tempo = -20;
    }

    private void mudou(ServerLevel l) { setChanged(); BlockState s = getBlockState(); if (s.hasProperty(Selo.ESTADO)) l.setBlock(worldPosition, s.setValue(Selo.ESTADO, estado), Block.UPDATE_CLIENTS); }

    @Override protected void saveAdditional(CompoundTag t, HolderLookup.Provider p) { super.saveAdditional(t, p); t.putInt("tipo", tipo); t.putInt("tema", tema); t.putInt("portas", portas); t.putInt("estado", estado); t.putBoolean("chave", chave); t.putLong("quando", quando); if (saida != null) t.putLong("saida", saida.asLong()); }
    @Override protected void loadAdditional(CompoundTag t, HolderLookup.Provider p) {
        super.loadAdditional(t, p); tipo = t.getInt("tipo"); tema = t.getInt("tema"); portas = t.getInt("portas"); estado = t.getInt("estado"); chave = t.getBoolean("chave"); quando = t.getLong("quando"); saida = t.contains("saida") ? BlockPos.of(t.getLong("saida")) : null;
        // o combate não atravessa um recarregamento: a sala percebe que está sem monstros e recomeça
        if (estado == ATIVO) { onda = 0; if (tipo != Masmorra.COMBATE) reabrir = true; }
    }
    private boolean reabrir;
    @Override public void setLevel(net.minecraft.world.level.Level l) { super.setLevel(l); if (reabrir && l instanceof ServerLevel w) { reabrir = false; Agenda.em(w, 2, () -> { if (!isRemoved()) reiniciar(w); }); } }
}
