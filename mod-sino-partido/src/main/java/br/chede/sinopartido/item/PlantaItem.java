package br.chede.sinopartido.item;

import br.chede.sinopartido.core.Reino;
import br.chede.sinopartido.mundo.Eventos;
import br.chede.sinopartido.mundo.Peca;
import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.item.*;
import net.minecraft.world.item.context.UseOnContext;
import net.minecraft.world.level.ChunkPos;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.levelgen.structure.BoundingBox;

import java.util.List;
import java.util.Locale;

/** Ergue um prédio inteiro, com morador. Agachar + usar troca o estilo do reino. Só constrói em espaço livre. */
public class PlantaItem extends Item {
    private final Peca.Tipo tipo;
    public PlantaItem(String n) { super(new Properties().stacksTo(16).rarity(Rarity.UNCOMMON)); tipo = Peca.Tipo.valueOf(n.toUpperCase(Locale.ROOT)); }
    private static Reino estilo(ItemStack s) { return Reino.de(s.getOrDefault(br.chede.sinopartido.Registros.FEITICO, 0)); }

    @Override public InteractionResult useOn(UseOnContext c) {
        if (!(c.getLevel() instanceof ServerLevel l) || !(c.getPlayer() instanceof ServerPlayer j)) return InteractionResult.SUCCESS;
        ItemStack s = c.getItemInHand();
        if (j.isShiftKeyDown()) { s.set(br.chede.sinopartido.Registros.FEITICO, (estilo(s).ordinal() + 1) % 4); j.displayClientMessage(Component.translatable("msg.sinopartido.estilo", estilo(s).nome()), true); return InteractionResult.CONSUME; }
        Direction f = j.getDirection().getOpposite(); int lado = tipo == Peca.Tipo.HORTA ? 8 : 7;
        BlockPos o = c.getClickedPos().above().relative(j.getDirection(), lado);
        int alto = tipo == Peca.Tipo.TORRE_MAGO ? 25 : tipo == Peca.Tipo.ESTALAGEM ? 17 : 12, cheios = 0, vazios = 0;
        for (int x = -6; x <= 6; x++) for (int z = -lado; z <= lado; z++) {
            for (int y = 0; y < alto; y++) { BlockPos p = o.offset(x, y, z); BlockState b = l.getBlockState(p); if (!l.mayInteract(j, p)) return nao(j, "protegido"); if (!b.canBeReplaced() && !b.is(net.minecraft.tags.BlockTags.LEAVES)) cheios++; }
            BlockPos p = o.offset(x, -1, z); if (l.getBlockEntity(p) != null) return nao(j, "ocupado"); if (l.getBlockState(p).canBeReplaced()) vazios++;
        }
        if (cheios > 0) return nao(j, "ocupado");
        if (vazios > 45) return nao(j, "torto");
        for (int x = -6; x <= 6; x++) for (int z = -lado; z <= lado; z++) for (int y = 1; y < 6; y++) { BlockPos p = o.offset(x, -y, z); if (l.getBlockState(p).canBeReplaced()) l.setBlock(p, net.minecraft.world.level.block.Blocks.DIRT.defaultBlockState(), 2); }
        new Peca(tipo, estilo(s), o.getX(), o.getY(), o.getZ(), f, l.random.nextInt(8) * 2).postProcess(l, l.structureManager(), l.getChunkSource().getGenerator(), l.random, new BoundingBox(o).inflatedBy(40), new ChunkPos(o), o);
        Eventos.fundar(j, o); s.consume(1, j);
        l.playSound(null, o, SoundEvents.ANVIL_USE, SoundSource.BLOCKS, 1f, 0.7f); br.chede.sinopartido.magia.Fx.anel(l, net.minecraft.world.phys.Vec3.atBottomCenterOf(o).add(0, 0.3, 0), 8, estilo(s).cor, 90);
        j.displayClientMessage(Component.translatable("msg.sinopartido.construiu").withStyle(ChatFormatting.GREEN), true);
        return InteractionResult.CONSUME;
    }
    private static InteractionResult nao(ServerPlayer j, String k) { j.displayClientMessage(Component.translatable("msg.sinopartido.planta_" + k), true); return InteractionResult.FAIL; }
    @Override public void appendHoverText(ItemStack s, TooltipContext c, List<Component> t, TooltipFlag f) { t.add(Component.translatable("msg.sinopartido.estilo", estilo(s).nome()).withStyle(ChatFormatting.AQUA)); t.add(Component.translatable("dica.sinopartido.planta").withStyle(ChatFormatting.GRAY)); }
}
