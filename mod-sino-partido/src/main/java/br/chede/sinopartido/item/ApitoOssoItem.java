package br.chede.sinopartido.item;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.magia.Fx;
import net.minecraft.core.component.DataComponents;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.InteractionResultHolder;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.TamableAnimal;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.*;
import net.minecraft.world.item.component.CustomData;
import net.minecraft.world.level.Level;

import java.util.List;

/** Apito de Osso: guarda uma fera domada e a chama de volta em qualquer lugar. */
public class ApitoOssoItem extends Item {
    public ApitoOssoItem() { super(new Item.Properties().stacksTo(1).rarity(Rarity.UNCOMMON)); }
    private static CompoundTag dentro(ItemStack s) { return s.getOrDefault(DataComponents.CUSTOM_DATA, CustomData.EMPTY).copyTag().getCompound("fera"); }
    public static boolean cheio(ItemStack s) { return !dentro(s).isEmpty(); }

    public static boolean guardar(Player p, ItemStack s, LivingEntity e) {
        if (!(e instanceof TamableAnimal t) || !t.isOwnedBy(p) || !aceita(t) || cheio(s) || e.isVehicle() || !e.isAlive()) return false;
        CompoundTag f = new CompoundTag(); if (!t.save(f)) return false; f.remove("UUID"); CompoundTag c = new CompoundTag(); c.put("fera", f); c.putString("nome", t.getName().getString());
        s.set(DataComponents.CUSTOM_DATA, CustomData.of(c)); if (e.level() instanceof ServerLevel l) Fx.coluna(l, e.position(), 2, 0xE8DCC0, 30); e.playSound(SoundEvents.ENDERMAN_TELEPORT, 0.6f, 1.5f); e.discard(); return true;
    }
    private static boolean aceita(TamableAnimal t) { return t instanceof br.chede.sinopartido.entidade.Fera || t instanceof br.chede.sinopartido.entidade.Onca || t instanceof br.chede.sinopartido.entidade.Tatuacu; }

    @Override public InteractionResult interactLivingEntity(ItemStack s, Player p, LivingEntity e, InteractionHand m) {
        if (p.level().isClientSide) return InteractionResult.SUCCESS;
        // em modo criativo o item chega como cópia: grava no que está na mão
        return guardar(p, p.getItemInHand(m), e) ? InteractionResult.SUCCESS : InteractionResult.PASS;
    }

    @Override public InteractionResultHolder<ItemStack> use(Level l, Player p, InteractionHand m) {
        ItemStack s = p.getItemInHand(m);
        if (!(l instanceof ServerLevel w)) return InteractionResultHolder.success(s);
        w.playSound(null, p.blockPosition(), SoundEvents.NOTE_BLOCK_FLUTE.value(), p.getSoundSource(), 1f, 1.6f); p.getCooldowns().addCooldown(this, 30);
        if (!cheio(s)) { p.displayClientMessage(Component.translatable("msg.sinopartido.apito_vazio"), true); return InteractionResultHolder.consume(s); }
        Entity e = EntityType.loadEntityRecursive(dentro(s), w, q -> { q.moveTo(p.getX(), p.getY(), p.getZ(), p.getYRot(), 0); return q; });
        if (e == null || !w.tryAddFreshEntityWithPassengers(e)) { p.displayClientMessage(Component.translatable("msg.sinopartido.apito_falhou"), true); return InteractionResultHolder.fail(s); }
        if (e instanceof TamableAnimal t) t.setOrderedToSit(false);
        s.remove(DataComponents.CUSTOM_DATA); Fx.coluna(w, e.position(), 2, 0xE8DCC0, 40); return InteractionResultHolder.consume(s);
    }

    @Override public void appendHoverText(ItemStack s, TooltipContext c, List<Component> t, TooltipFlag f) {
        t.add((cheio(s) ? Component.translatable("item.sinopartido.apito_de_osso.cheio", s.getOrDefault(DataComponents.CUSTOM_DATA, CustomData.EMPTY).copyTag().getString("nome")) : Component.translatable("item.sinopartido.apito_de_osso.desc")).withStyle(net.minecraft.ChatFormatting.GRAY));
    }
}
