package br.chede.sinopartido.bloco;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.core.*;
import br.chede.sinopartido.magia.Fx;
import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.HolderLookup;
import net.minecraft.core.NonNullList;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.network.chat.MutableComponent;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.ContainerHelper;
import net.minecraft.world.Containers;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.Vec3;

import java.util.ArrayList;
import java.util.List;
import java.util.UUID;

/** Panela do fogareiro: até quatro ingredientes e um tempo de fogo. */
public class FogareiroEntidade extends BlockEntity {
    public static final int VAGAS = 4, TEMPO = 80;
    private final NonNullList<ItemStack> panela = NonNullList.withSize(VAGAS, ItemStack.EMPTY); private int fogo; private UUID quem;
    public FogareiroEntidade(BlockPos p, BlockState s) { super(Registros.FOGAREIRO_ENTIDADE, p, s); }
    public List<ItemStack> dentro() { List<ItemStack> v = new ArrayList<>(); for (ItemStack s : panela) if (!s.isEmpty()) v.add(s); return v; }
    public boolean cozinhando() { return fogo > 0; }

    public static boolean ingrediente(ItemStack s) { String id = net.minecraft.core.registries.BuiltInRegistries.ITEM.getKey(s.getItem()).toString(); for (Receita r : Receita.values()) if (r.itens.contains(id)) return true; return s.has(net.minecraft.core.component.DataComponents.FOOD) && !(s.getItem() instanceof br.chede.sinopartido.item.PratoItem) && !s.is(Registros.GOROROBA); }

    public boolean por(ServerPlayer j, ItemStack s) {
        if (cozinhando()) return false; for (int i = 0; i < VAGAS; i++) if (panela.get(i).isEmpty()) { panela.set(i, s.copyWithCount(1)); s.consume(1, j); setChanged(); level.playSound(null, worldPosition, SoundEvents.GENERIC_SPLASH, SoundSource.BLOCKS, 0.4f, 1.6f); mostrar(j); return true; }
        j.displayClientMessage(Component.translatable("msg.sinopartido.panela_cheia"), true); return true;
    }
    public void mostrar(ServerPlayer j) { MutableComponent t = Component.empty(); for (ItemStack s : dentro()) { if (!t.getSiblings().isEmpty()) t.append(", "); t.append(s.getHoverName()); } j.displayClientMessage(dentro().isEmpty() ? Component.translatable("msg.sinopartido.panela_vazia") : Component.translatable("msg.sinopartido.panela", t), true); }
    public void acender(ServerPlayer j) { if (cozinhando()) return; if (dentro().size() < 3) { mostrar(j); return; } fogo = TEMPO; quem = j.getUUID(); setChanged(); level.playSound(null, worldPosition, SoundEvents.FLINTANDSTEEL_USE, SoundSource.BLOCKS, 1f, 1f); j.displayClientMessage(Component.translatable("msg.sinopartido.cozinhando"), true); }
    public void devolver() { if (level == null || cozinhando()) return; Containers.dropContents(level, worldPosition, panela); panela.clear(); setChanged(); }

    public static void tick(Level w, BlockPos p, BlockState s, FogareiroEntidade e) {
        if (!(w instanceof ServerLevel l) || e.fogo <= 0) return; Vec3 c = Vec3.atCenterOf(p).add(0, 0.5, 0);
        if (e.fogo % 6 == 0) { Fx.nuvem(l, ParticleTypes.CAMPFIRE_COSY_SMOKE, c, 1, 0.12, 0.02); Fx.nuvem(l, ParticleTypes.BUBBLE_POP, c, 3, 0.2, 0.02); } if (e.fogo % 20 == 0) l.playSound(null, p, SoundEvents.CAMPFIRE_CRACKLE, SoundSource.BLOCKS, 1f, 1.2f);
        if (--e.fogo == 0) e.pronto(l);
    }
    private void pronto(ServerLevel l) {
        Receita r = Receita.de(dentro()); panela.clear(); setChanged(); ServerPlayer j = quem == null ? null : l.getServer().getPlayerList().getPlayer(quem); int nv = j == null ? 0 : Profissao.COZINHEIRO.nivel(Progresso.de(j));
        ItemStack s = new ItemStack(r == null ? Registros.GOROROBA : r.prato());
        if (r != null) { int q = l.random.nextInt(100) < nv * 6 ? l.random.nextInt(100) < nv * 5 ? 2 : 1 : 0; if (q > 0) s.set(Registros.QUALIDADE, q); if (l.random.nextInt(100) < 10 + nv * 5) s.setCount(2); }
        Containers.dropItemStack(l, worldPosition.getX() + 0.5, worldPosition.getY() + 1, worldPosition.getZ() + 0.5, s); Vec3 c = Vec3.atCenterOf(worldPosition).add(0, 0.6, 0);
        l.playSound(null, worldPosition, r == null ? SoundEvents.SLIME_BLOCK_BREAK : Registros.SOM_NIVEL, SoundSource.BLOCKS, 0.6f, 1.6f); Fx.nuvem(l, r == null ? ParticleTypes.SQUID_INK : ParticleTypes.HAPPY_VILLAGER, c, 10, 0.3, 0.03);
        if (j == null) return; Dados d = Progresso.de(j); if (r == null) { j.displayClientMessage(Component.translatable("msg.sinopartido.gororoba"), true); Profissao.ganhar(j, Profissao.COZINHEIRO, 1); return; }
        if ((d.receitas & 1 << r.ordinal()) == 0) { d.receitas |= 1 << r.ordinal(); d.sujo = true; j.sendSystemMessage(Component.translatable("msg.sinopartido.receita_nova", r.prato().getDescription()).withStyle(ChatFormatting.GOLD)); Profissao.ganhar(j, Profissao.COZINHEIRO, 20); }
        Profissao.ganhar(j, Profissao.COZINHEIRO, r == Receita.BANQUETE ? 15 : 5);
    }
    @Override protected void saveAdditional(CompoundTag t, HolderLookup.Provider p) { super.saveAdditional(t, p); ContainerHelper.saveAllItems(t, panela, p); t.putInt("fogo", fogo); if (quem != null) t.putUUID("quem", quem); }
    @Override protected void loadAdditional(CompoundTag t, HolderLookup.Provider p) { super.loadAdditional(t, p); panela.clear(); ContainerHelper.loadAllItems(t, panela, p); fogo = t.getInt("fogo"); quem = t.hasUUID("quem") ? t.getUUID("quem") : null; }
}
