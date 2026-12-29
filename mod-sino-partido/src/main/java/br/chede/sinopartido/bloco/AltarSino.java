package br.chede.sinopartido.bloco;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.core.Dados;
import br.chede.sinopartido.core.Progresso;
import br.chede.sinopartido.entidade.Chefe;
import br.chede.sinopartido.entidade.TipoChefe;
import br.chede.sinopartido.horda.Horda;
import br.chede.sinopartido.magia.Agenda;
import br.chede.sinopartido.magia.Fx;
import net.minecraft.core.BlockPos;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.Difficulty;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.ItemInteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.Vec3;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.VoxelShape;

/** Oferecer 8 essências da fenda chama o próximo arauto que o jogador ainda não venceu. */
public class AltarSino extends Block {
    private static final VoxelShape FORMA = box(1, 0, 1, 15, 14, 15);
    public static final int CUSTO = 8;
    public AltarSino(Properties p) { super(p); }
    @Override protected VoxelShape getShape(BlockState s, BlockGetter l, BlockPos p, CollisionContext c) { return FORMA; }

    @Override protected ItemInteractionResult useItemOn(ItemStack i, BlockState s, Level l, BlockPos p, Player q, InteractionHand m, BlockHitResult h) {
        if (!(l instanceof ServerLevel w) || !(q instanceof ServerPlayer j)) return ItemInteractionResult.SUCCESS;
        if (m != InteractionHand.MAIN_HAND) return ItemInteractionResult.CONSUME;
        Dados d = Progresso.de(j);
        if (!d.temJuramento()) return ItemInteractionResult.CONSUME;
        if (!i.is(Registros.ESSENCIA) || i.getCount() < CUSTO) { j.displayClientMessage(Component.translatable("msg.sinopartido.altar", CUSTO), true); return ItemInteractionResult.CONSUME; }
        if (w.getDifficulty() == Difficulty.PEACEFUL || !w.getEntitiesOfClass(Chefe.class, new AABB(p).inflate(64)).isEmpty()) { j.displayClientMessage(Component.translatable("msg.sinopartido.altar_nao"), true); return ItemInteractionResult.CONSUME; }
        i.consume(CUSTO, j);
        TipoChefe t = TipoChefe.values()[w.random.nextInt(4)];
        for (TipoChefe x : TipoChefe.values()) if (x.ordinal() < TipoChefe.ARAUTOS && (d.fragmentos & (1 << x.ordinal())) == 0) { t = x; break; }
        if (w.dimension() == br.chede.sinopartido.mundo.Avesso.MUNDO) t = TipoChefe.REVERSO; else if (w.dimension() == br.chede.sinopartido.mundo.Avesso.CINZAL) t = TipoChefe.FORNALHA; else if (w.getBiome(p).is(net.minecraft.tags.BiomeTags.IS_OCEAN)) t = TipoChefe.NAUFRAGA;
        TipoChefe escolhido = t;
        w.playSound(null, p, Registros.SOM_BADALADA, SoundSource.BLOCKS, 2f, 0.6f);
        for (int k = 0; k < 6; k++) { int kk = k; Agenda.em(w, 1 + k * 10, () -> { Fx.onda(w, Vec3.atCenterOf(p).add(0, 0.6, 0), 0.2 + kk * 0.08, escolhido.cor2, 40); Fx.coluna(w, Vec3.atBottomCenterOf(p), 4 + kk, escolhido.cor2, 40); }); }
        Agenda.em(w, 62, () -> Horda.invocarChefe(w, escolhido, p.offset(6, 0, 0), Math.max(1, d.nivel)));
        return ItemInteractionResult.CONSUME;
    }
}
