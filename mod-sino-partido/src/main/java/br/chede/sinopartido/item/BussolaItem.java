package br.chede.sinopartido.item;

import br.chede.sinopartido.mundo.ModMundo;
import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.registries.Registries;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResultHolder;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.levelgen.structure.Structure;
import net.minecraft.tags.TagKey;

import java.util.List;

/** Agachar + usar troca o destino; usar aponta a direção e a distância. */
public class BussolaItem extends Item {
    public BussolaItem(Properties p) { super(p); }

    @Override public InteractionResultHolder<ItemStack> use(Level l, Player j, InteractionHand m) {
        ItemStack s = j.getItemInHand(m);
        if (!(l instanceof ServerLevel w)) return InteractionResultHolder.success(s);
        int modo = s.getOrDefault(br.chede.sinopartido.Registros.FEITICO, 0) % 8;
        if (j.isShiftKeyDown()) {
            modo = (modo + 1) % 8;
            s.set(br.chede.sinopartido.Registros.FEITICO, modo);
            j.displayClientMessage(Component.translatable("bussola.sinopartido.modo", Component.translatable("bussola.sinopartido." + modo)), true);
            return InteractionResultHolder.consume(s);
        }
        net.minecraft.core.HolderSet<Structure> alvo = null; Component nomeAlvo = Component.translatable("bussola.sinopartido." + modo);
        if (modo == 4) {
            var pr = j instanceof net.minecraft.server.level.ServerPlayer sj ? br.chede.sinopartido.core.Historia.procurar(br.chede.sinopartido.core.Progresso.de(sj)) : null;
            if (pr == null) { j.displayClientMessage(Component.translatable("bussola.sinopartido.sem_missao"), true); return InteractionResultHolder.consume(s); }
            nomeAlvo = pr.nome(); if (pr.reino != null) alvo = net.minecraft.core.HolderSet.direct(w.registryAccess().registryOrThrow(Registries.STRUCTURE).getHolderOrThrow(net.minecraft.resources.ResourceKey.create(Registries.STRUCTURE, br.chede.sinopartido.SinoPartido.id("reino_" + pr.reino.id))));
        }
        TagKey<Structure> tag = TagKey.create(Registries.STRUCTURE, ModMundo.TAGS_BUSSOLA[modo == 4 ? 0 : modo > 4 ? modo - 1 : modo]);
        if (alvo == null) alvo = w.registryAccess().registryOrThrow(Registries.STRUCTURE).getTag(tag).map(t -> (net.minecraft.core.HolderSet<Structure>) t).orElse(net.minecraft.core.HolderSet.direct());
        j.getCooldowns().addCooldown(this, 60); j.displayClientMessage(Component.translatable("bussola.sinopartido.girando"), true);
        if (j instanceof net.minecraft.server.level.ServerPlayer sj) br.chede.sinopartido.core.Tutorial.marcar(sj, br.chede.sinopartido.core.Tutorial.BUSSOLA);
        Component nome = nomeAlvo; br.chede.sinopartido.mundo.Busca.procurar(w, alvo, j.blockPosition(), 60, p -> { if (!j.isRemoved()) apontar(j, p, nome); });
        return InteractionResultHolder.consume(s);
    }

    private static void apontar(Player j, BlockPos p, Component nome) {
        if (p == null) { j.displayClientMessage(Component.translatable("bussola.sinopartido.nada"), true); return; }
        double dx = p.getX() - j.getX(), dz = p.getZ() - j.getZ(); String[] rumo = {"s", "so", "o", "no", "n", "ne", "l", "se"}; int k = Math.floorMod((int) Math.round(Math.toDegrees(Math.atan2(-dx, dz)) / 45.0), 8);
        j.displayClientMessage(Component.translatable("bussola.sinopartido.achou", nome, (int) Math.sqrt(dx * dx + dz * dz), Component.translatable("rumo.sinopartido." + rumo[k]), p.getX(), p.getZ()).withStyle(ChatFormatting.GOLD), false);
    }

    @Override public void appendHoverText(ItemStack s, TooltipContext c, List<Component> t, TooltipFlag f) {
        t.add(Component.translatable("dica.sinopartido.bussola").withStyle(ChatFormatting.GRAY));
    }
}
