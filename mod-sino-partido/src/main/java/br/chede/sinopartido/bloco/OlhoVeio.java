package br.chede.sinopartido.bloco;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.core.Dados;
import br.chede.sinopartido.core.Progresso;
import br.chede.sinopartido.magia.Fx;
import net.minecraft.core.BlockPos;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundSource;
import net.minecraft.util.RandomSource;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.Vec3;

/** Ponto onde o veio aflora: enche a carga do veio e a mana de quem o toca. */
public class OlhoVeio extends Block {
    public OlhoVeio(Properties p) { super(p); }

    @Override protected InteractionResult useWithoutItem(BlockState s, Level l, BlockPos p, Player q, BlockHitResult h) {
        if (!(q instanceof ServerPlayer j)) return InteractionResult.SUCCESS;
        Dados d = Progresso.de(j);
        if (!d.temJuramento()) return InteractionResult.CONSUME;
        Progresso.marcar(j, br.chede.sinopartido.core.Missao.SANTUARIO, "");
        long agora = l.getGameTime();
        if (agora < d.olhoLiberado) { j.displayClientMessage(Component.translatable("msg.sinopartido.olho_espera", (d.olhoLiberado - agora) / 20), true); return InteractionResult.CONSUME; }
        d.olhoLiberado = agora + 3600;
        d.veio = 100; d.mana = d.manaMax(); d.sujo = true;
        l.playSound(null, p, Registros.SOM_CONJURA, SoundSource.BLOCKS, 1.5f, 0.6f);
        Vec3 c = Vec3.atBottomCenterOf(p).add(0, 1, 0);
        Fx.coluna(j.serverLevel(), c, 7, 0x5FF0D0, 90); Fx.linha(j.serverLevel(), c, j.getEyePosition(), 0x5FF0D0, 30);
        j.displayClientMessage(Component.translatable("msg.sinopartido.olho"), true);
        return InteractionResult.CONSUME;
    }

    @Override public void animateTick(BlockState s, Level l, BlockPos p, RandomSource r) {
        for (int i = 0; i < 2; i++) l.addParticle(Fx.cor(0x5FF0D0), p.getX() + r.nextDouble(), p.getY() + 1.05, p.getZ() + r.nextDouble(), 0, 0.05 + r.nextDouble() * 0.05, 0);
    }
}
