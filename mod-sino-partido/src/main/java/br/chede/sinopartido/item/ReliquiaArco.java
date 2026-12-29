package br.chede.sinopartido.item;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.combate.Combate;
import br.chede.sinopartido.core.Dados;
import br.chede.sinopartido.core.Juramento;
import br.chede.sinopartido.core.Progresso;
import br.chede.sinopartido.magia.Fx;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResultHolder;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.entity.projectile.AbstractArrow;
import net.minecraft.world.entity.projectile.Arrow;
import net.minecraft.world.item.BowItem;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.item.UseAnim;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.Vec3;

/** Arco jurado: tece as próprias flechas com vigor. Soltar logo ao completar a mira é um tiro perfeito. */
public class ReliquiaArco extends ReliquiaItem {
    public static final int CHEIO = 20, JANELA = 7;

    public ReliquiaArco() { super(Juramento.ARQUEIRO, 2, -2.0, 0); }

    @Override public UseAnim getUseAnimation(ItemStack s) { return UseAnim.BOW; }

    @Override public InteractionResultHolder<ItemStack> use(Level l, Player j, InteractionHand m) {
        if (!l.isClientSide) {
            Dados d = Progresso.de(j);
            if (d.juramento != juramento) { j.displayClientMessage(Component.translatable("msg.sinopartido.reliquia_recusa"), true); return InteractionResultHolder.fail(j.getItemInHand(m)); }
            if (d.vigor < 6) { j.displayClientMessage(Component.translatable("msg.sinopartido.sem_vigor"), true); return InteractionResultHolder.fail(j.getItemInHand(m)); }
        }
        return super.use(l, j, m);
    }

    @Override public void releaseUsing(ItemStack s, Level l, LivingEntity e, int resta) {
        if (!(e instanceof ServerPlayer j)) return;
        Dados d = Progresso.de(j);
        int t = getUseDuration(s, e) - resta;
        float forca = BowItem.getPowerForTime(t);
        if (forca < 0.2f || d.juramento != juramento || d.vigor < 6) return;
        d.vigor -= 6; d.sujo = true;
        boolean perfeito = t >= CHEIO && t <= CHEIO + JANELA;
        disparar(j, s, 0, 0, forca * 3.2f, perfeito ? 1.7f : 1f, perfeito);
        l.playSound(null, j.getX(), j.getY(), j.getZ(), SoundEvents.ARROW_SHOOT, j.getSoundSource(), 1f, perfeito ? 1.4f : 1f);
        if (perfeito) {
            j.displayClientMessage(Component.translatable("msg.sinopartido.tiro_perfeito"), true);
            Fx.onda(j.serverLevel(), j.getEyePosition().add(j.getLookAngle()), 0.15, 0xB6FFB6, 20);
            Combate.som(j, Registros.SOM_APARO, 0.6f, 1.6f);
        }
    }

    public static void disparar(ServerPlayer j, ItemStack arco, float giro, float sobe, float vel, float mult, boolean brilho) {
        Dados d = Progresso.de(j);
        Arrow f = new Arrow(j.level(), j, new ItemStack(Items.ARROW), arco);
        f.pickup = AbstractArrow.Pickup.DISALLOWED;
        f.shootFromRotation(j, j.getXRot() + sobe, j.getYRot() + giro, 0, vel, 0.4f);
        f.setBaseDamage((2.2 + d.nivel * 0.05) * d.poderFisico() * mult * br.chede.sinopartido.core.Tempera.arco(arco) * (1 + br.chede.sinopartido.core.Arvore.nivel(d, br.chede.sinopartido.core.Arvore.ARMA, 0) * 0.06) * (d.proximoForte > 0 ? 2 : 1) * (d.eco > 0 ? 1.5f : 1));
        d.proximoForte = 0;
        if (d.caminho == br.chede.sinopartido.core.Caminho.FALCOEIRO) f.addEffect(new net.minecraft.world.effect.MobEffectInstance(net.minecraft.world.effect.MobEffects.GLOWING, 160));
        if (brilho) { f.setCritArrow(true); f.setGlowingTag(true); }
        if (arco.getOrDefault(Registros.RUNA, 0) == 1) f.igniteForSeconds(100);
        FLECHAS.put(f, brilho); j.level().addFreshEntity(f);
    }
    /** Flechas juramentadas em voo: levam o efeito da forma até o alvo; true = tiro perfeito. */
    public static final java.util.Map<net.minecraft.world.entity.Entity, Boolean> FLECHAS = java.util.Collections.synchronizedMap(new java.util.WeakHashMap<>());

    public static void cair(ServerPlayer j, Vec3 de, float dano) {
        Arrow f = new Arrow(j.level(), de.x, de.y, de.z, new ItemStack(Items.ARROW), null);
        f.setOwner(j); f.pickup = AbstractArrow.Pickup.DISALLOWED;
        f.setBaseDamage(dano / 2); f.setCritArrow(false);
        f.shoot(0, -1, 0, 2f, 0);
        j.level().addFreshEntity(f);
    }
}
