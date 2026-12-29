package br.chede.sinopartido.combate;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.core.Dados;
import br.chede.sinopartido.core.Forma;
import br.chede.sinopartido.core.Progresso;
import br.chede.sinopartido.entidade.Companheiro;
import br.chede.sinopartido.magia.Fx;
import net.minecraft.ChatFormatting;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;

import java.util.List;

/** Efeitos das formas em combate, domínio e oferenda de materiais. */
public final class Formas {
    private Formas() {}

    /** Vale com a forma na mão ou com o domínio completo. */
    public static boolean tem(Dados d, Forma f) { return d.forma == f || d.dominou(f); }

    public static void acertar(ServerPlayer j, Dados d, LivingEntity v, float dano, boolean fim) {
        ServerLevel l = j.serverLevel(); Forma f = d.forma;
        dominar(j, d, fim ? 2 : 1);
        if (d.dominou(Forma.BRASEIRO) && f != Forma.BRASEIRO && j.getRandom().nextInt(4) == 0) v.igniteForSeconds(3);
        if (d.dominou(Forma.ABISMO) && f != Forma.ABISMO && fim) j.heal(1.5f);
        if (d.dominou(Forma.OSSADA) && v.isInvertedHealAndHarm()) Combate.ferir(j, v, dano * 0.2f);
        if (fim) {
            if (d.dominou(Forma.TEAR) && f != Forma.TEAR) v.addEffect(new MobEffectInstance(Registros.ENRAIZADO, 15), j);
            if (d.dominou(Forma.AUREOLA) && f != Forma.AUREOLA) amigos(j, 8).forEach(e -> e.heal(1));
            if (d.dominou(Forma.TROVAO) && f != Forma.TROVAO && j.getRandom().nextInt(3) == 0) perto(j, v, 6).stream().findFirst().ifPresent(e -> { Fx.linha(l, v.getBoundingBox().getCenter(), e.getBoundingBox().getCenter(), Forma.TROVAO.cor, 22); Combate.ferir(j, e, dano * 0.6f); });
        }
        if (f == null) return;
        Fx.nuvem(l, Fx.cor(f.cor), v.getBoundingBox().getCenter(), fim ? 18 : 6, 0.3, 0.08);
        switch (f) {
            case BRASEIRO -> { v.igniteForSeconds(5); if (fim) perto(j, v, 3).forEach(e -> { e.igniteForSeconds(5); Combate.ferir(j, e, dano * 0.4f); }); }
            case GEADA -> { v.addEffect(new MobEffectInstance(MobEffects.MOVEMENT_SLOWDOWN, 60, fim ? 4 : 1), j); if (fim) { v.setTicksFrozen(260); Combate.som(j, SoundEvents.GLASS_BREAK, 0.8f, 1.5f); } }
            case CORAL -> { if (j.isInWaterOrRain() || v.isInWaterOrRain()) Combate.ferir(j, v, dano * 0.4f); if (fim) Combate.empurrar(j, v, 1.4); }
            case TEAR -> { if (fim || j.getRandom().nextInt(5) == 0) v.addEffect(new MobEffectInstance(Registros.ENRAIZADO, fim ? 50 : 25), j); }
            case OSSADA -> { if (v.isInvertedHealAndHarm()) Combate.ferir(j, v, dano * 0.5f); if (fim) v.addEffect(new MobEffectInstance(MobEffects.WEAKNESS, 100, 1), j); }
            case COLMEIA -> { v.addEffect(new MobEffectInstance(MobEffects.POISON, fim ? 120 : 50, fim ? 1 : 0), j); if (v.isInvertedHealAndHarm()) v.addEffect(new MobEffectInstance(MobEffects.WITHER, 60, 0), j); }
            case TROVAO -> { if (fim) { LivingEntity de = v; int n = 0; for (LivingEntity e : perto(j, v, 7)) { if (n++ >= 4) break; Fx.linha(l, de.getBoundingBox().getCenter(), e.getBoundingBox().getCenter(), f.cor, 22); Combate.ferir(j, e, dano * 0.7f); de = e; } Combate.som(j, SoundEvents.LIGHTNING_BOLT_IMPACT, 0.5f, 1.8f); } }
            case PRISMA -> { if (fim) { Fx.onda(l, v.position().add(0, 0.4, 0), 0.4, f.cor, 40); perto(j, v, 4).forEach(e -> Combate.ferir(j, e, dano * 0.6f)); Combate.som(j, SoundEvents.AMETHYST_BLOCK_CHIME, 1f, 0.8f); } }
            case ABISMO -> { j.heal(fim ? 3 : 0.8f); if (fim) v.addEffect(new MobEffectInstance(MobEffects.DARKNESS, 60, 0), j); }
            case SOLAR -> { if (fim) { Fx.anel(l, j.position().add(0, 0.2, 0), 5, f.cor, 50); amigos(j, 6).forEach(e -> e.heal(3)); } }
            case FERA -> { if (fim) j.addEffect(new MobEffectInstance(MobEffects.MOVEMENT_SPEED, 80, 1)); Combate.ferir(j, v, 1 + d.combo); }
            case TITA -> { if (fim) { Fx.onda(l, v.position().add(0, 0.3, 0), 0.6, f.cor, 60); Combate.tremer(j, 0.7f); perto(j, v, 5).forEach(e -> { Combate.ferir(j, e, dano * 0.9f); e.addEffect(new MobEffectInstance(Registros.ATORDOADO, 20), j); }); } }
            case RACHADA -> { Combate.ferir(j, v, dano * 0.45f); if (j.getHealth() > 4) j.setHealth(j.getHealth() - (fim ? 1.5f : 0.5f)); }
            case AUREOLA -> { amigos(j, 8).forEach(e -> { e.heal(fim ? 2.5f : 0.5f); if (fim) e.addEffect(new MobEffectInstance(MobEffects.ABSORPTION, 160, 0)); }); }
            default -> { }
        }
    }

    private static List<LivingEntity> perto(ServerPlayer j, LivingEntity v, double r) { return Combate.perto(j, v.position(), r).stream().filter(e -> e != v).toList(); }
    private static List<LivingEntity> amigos(ServerPlayer j, double r) { return j.level().getEntitiesOfClass(LivingEntity.class, new AABB(j.blockPosition()).inflate(r), e -> e instanceof Player || e instanceof Companheiro c && !c.cativo()); }

    public static void dominar(ServerPlayer j, Dados d, int n) {
        Forma f = d.forma;
        if (f == null || d.dominou(f)) return;
        d.dominio[f.ordinal()] = Math.min(Forma.MESTRE, d.dominio[f.ordinal()] + n); d.sujo = true;
        if (!d.dominou(f)) return;
        Progresso.aplicarAtributos(j, d); Fx.coluna(j.serverLevel(), j.position(), 5, f.cor, 80); Combate.som(j, Registros.SOM_NIVEL, 1f, 0.8f);
        j.sendSystemMessage(Component.translatable("msg.sinopartido.dominou", f.nome(), f.dom()).withStyle(ChatFormatting.GOLD));
    }

    /** Oferece a pilha à relíquia. Só consome o material quando ele desperta ou fortalece uma forma. */
    public static void oferecer(ServerPlayer j, Dados d, ItemStack s) {
        if (s.isEmpty()) return;
        for (Forma f : Forma.values()) {
            if (!s.is(f.item())) continue;
            if (d.descobriu(f)) {
                if (d.dominou(f)) { diga(j, "msg.sinopartido.oferta_cheia", f.nome()); return; }
                int n = Math.max(1, f.quanto / 2); if (s.getCount() < n) { diga(j, "msg.sinopartido.oferta_pouco"); return; }
                s.shrink(n); d.dominio[f.ordinal()] = Math.min(Forma.MESTRE - 1, d.dominio[f.ordinal()] + 12); d.sujo = true; diga(j, "msg.sinopartido.oferta_dominio", f.nome(), d.dominio[f.ordinal()]); return;
            }
            if (d.nivel < f.nivel) { diga(j, "msg.sinopartido.oferta_nivel", f.nivel); return; }
            if (f == Forma.RACHADA && d.rachadura < 50) { diga(j, "msg.sinopartido.oferta_rachada"); return; }
            if (f == Forma.AUREOLA && d.libertos < 3) { diga(j, "msg.sinopartido.oferta_aureola"); return; }
            if (s.getCount() < f.quanto) { diga(j, "msg.sinopartido.oferta_pouco"); return; }
            s.shrink(f.quanto); d.formas |= f.bit(); d.sujo = true; usar(j, d, f);
            ServerLevel l = j.serverLevel(); Fx.coluna(l, j.position(), 4, f.cor, 80); Fx.onda(l, j.position().add(0, 1, 0), 0.4, f.cor, 60); Combate.som(j, Registros.SOM_BADALADA, 0.9f, 1.5f);
            Progresso.ganharXp(j, 40 + f.raridade * 60);
            j.sendSystemMessage(Component.translatable("msg.sinopartido.descobriu", f.nome(), f.efeito()).withStyle(ChatFormatting.AQUA)); return;
        }
        diga(j, "msg.sinopartido.oferta_nada");
    }

    public static ItemStack reliquia(ServerPlayer j, Dados d) { for (int i = 0; i < j.getInventory().getContainerSize(); i++) { ItemStack s = j.getInventory().getItem(i); if (s.is(Registros.RELIQUIAS.get(d.juramento))) return s; } return ItemStack.EMPTY; }

    public static void usar(ServerPlayer j, Dados d, Forma f) {
        ItemStack s = j.getMainHandItem().is(Registros.RELIQUIAS.get(d.juramento)) ? j.getMainHandItem() : reliquia(j, d);
        if (s.isEmpty() || f != null && !d.descobriu(f)) return;
        if (f == null) s.remove(Registros.FORMA); else s.set(Registros.FORMA, f.ordinal() + 1);
        Combate.som(j, SoundEvents.SMITHING_TABLE_USE, 0.7f, 1.4f); d.sujo = true;
    }

    private static void diga(ServerPlayer j, String k, Object... a) { j.displayClientMessage(Component.translatable(k, a), false); }

    /** Aura discreta de quem empunha uma forma rara ou melhor. */
    public static void aura(ServerPlayer j, Dados d) {
        if (d.dominou(Forma.COLMEIA) && j.tickCount % 10 == 0) j.removeEffect(MobEffects.POISON);
        if (d.dominou(Forma.SOLAR) && j.tickCount % 100 == 0 && j.level().isDay() && j.level().canSeeSky(j.blockPosition())) j.heal(1);
        if (d.forma == null || d.forma.raridade == 0 || j.tickCount % (d.forma.raridade == 3 ? 4 : 8) != 0) return;
        Vec3 m = j.position().add(Vec3.directionFromRotation(0, j.yBodyRot + 60).scale(0.55)).add(0, 0.9, 0); Fx.nuvem(j.serverLevel(), Fx.cor(d.forma.cor), m, 1, 0.18, 0.01);
    }
}
