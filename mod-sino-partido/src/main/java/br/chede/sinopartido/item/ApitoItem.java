package br.chede.sinopartido.item;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.entidade.Tatuacu;
import net.minecraft.ChatFormatting;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResultHolder;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.level.Level;

import java.util.List;

/** Chama ou recolhe a montaria Tatuaçu do jogador. */
public class ApitoItem extends Item {
    public ApitoItem(Properties p) { super(p); }

    @Override public InteractionResultHolder<ItemStack> use(Level l, Player j, InteractionHand m) {
        ItemStack s = j.getItemInHand(m);
        if (!(l instanceof ServerLevel w)) return InteractionResultHolder.success(s);
        j.getCooldowns().addCooldown(this, 40);
        w.playSound(null, j.blockPosition(), SoundEvents.NOTE_BLOCK_FLUTE.value(), j.getSoundSource(), 1f, 1.5f);
        List<Tatuacu> meus = w.getEntitiesOfClass(Tatuacu.class, j.getBoundingBox().inflate(96), t -> j.getUUID().equals(t.getOwnerUUID()));
        if (!meus.isEmpty()) { meus.forEach(t -> { t.ejectPassengers(); t.discard(); }); return InteractionResultHolder.consume(s); }
        Tatuacu t = Registros.TATUACU.create(w);
        if (t == null) return InteractionResultHolder.fail(s);
        t.moveTo(j.getX(), j.getY(), j.getZ(), j.getYRot(), 0);
        t.tame(j);
        w.addFreshEntity(t);
        return InteractionResultHolder.consume(s);
    }

    @Override public void appendHoverText(ItemStack s, TooltipContext c, List<Component> t, TooltipFlag f) {
        t.add(Component.translatable("dica.sinopartido.apito").withStyle(ChatFormatting.GRAY));
    }
}
