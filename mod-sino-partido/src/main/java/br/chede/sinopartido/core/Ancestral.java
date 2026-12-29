package br.chede.sinopartido.core;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.combate.Combate;
import br.chede.sinopartido.entidade.Companheiro;
import br.chede.sinopartido.magia.Fx;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.phys.Vec3;

import java.util.List;

/** Forma Ancestral: por alguns segundos o corpo lembra do povo de origem. Cresce no nível 15 e no 35. */
public final class Ancestral {
    private Ancestral() {}
    public static final int NIVEL = 5, RECARGA = 1800;
    public static int estagio(int nivel) { return nivel >= 35 ? 3 : nivel >= 15 ? 2 : 1; }
    public static int duracao(int nivel) { return 160 + estagio(nivel) * 40; }

    private static List<LivingEntity> amigos(ServerPlayer j, double r) { return j.level().getEntitiesOfClass(LivingEntity.class, j.getBoundingBox().inflate(r), e -> e == j || e instanceof Player p && !p.isSpectator() || e instanceof Companheiro c && c.dono() == j && !c.ferido()); }
    private static void efeito(LivingEntity e, net.minecraft.core.Holder<net.minecraft.world.effect.MobEffect> f, int t, int n) { e.addEffect(new MobEffectInstance(f, t, n, true, false, true)); }

    public static boolean usar(ServerPlayer j, Dados d) {
        if (d.nivel < NIVEL) { j.displayClientMessage(Component.translatable("msg.sinopartido.dom_nivel", NIVEL), true); return false; }
        if (d.dom > 0) return false;
        if (d.recargaDom > 0) { j.displayClientMessage(Component.translatable("msg.sinopartido.recarregando", nome(d.especie), d.recargaDom / 20 + 1), true); return false; }
        int e = estagio(d.nivel), t = duracao(d.nivel); d.dom = t; d.recargaDom = RECARGA; d.sujo = true; ServerLevel l = j.serverLevel(); Vec3 c = j.position();
        switch (d.especie) {
            case HUMANO -> { d.vigor = d.vigorMax(); d.recargaHab = new int[3]; if (e >= 2) d.mana = Math.min(d.manaMax(), d.mana + d.manaMax() * 0.4f); for (LivingEntity a : amigos(j, 12)) efeito(a, MobEffects.DAMAGE_BOOST, t, 0); }
            case GUARA -> { Combate.som(j, SoundEvents.WOLF_HOWL, 1.5f, 0.8f); for (LivingEntity v : Combate.perto(j, 10 + e * 2)) { v.addEffect(new MobEffectInstance(MobEffects.WEAKNESS, t, 0), j); v.addEffect(new MobEffectInstance(MobEffects.MOVEMENT_SLOWDOWN, 80, 1), j); } }
            case TATUM -> { efeito(j, MobEffects.DAMAGE_RESISTANCE, t, e >= 3 ? 2 : 1); efeito(j, MobEffects.ABSORPTION, t, e); }
            case ARARI -> { Combate.impulso(j, new Vec3(j.getLookAngle().x * 0.4, 1.15, j.getLookAngle().z * 0.4)); efeito(j, MobEffects.JUMP, t, 1); }
            case JACARIN -> { efeito(j, MobEffects.REGENERATION, t, e >= 3 ? 1 : 0); efeito(j, MobEffects.DOLPHINS_GRACE, t, 0); Fx.onda(l, c.add(0, 0.3, 0), 0.6, 0x4FA8D0, 60); }
            case CAPIVAR -> { for (LivingEntity v : Combate.perto(j, 9 + e)) { v.addEffect(new MobEffectInstance(MobEffects.WEAKNESS, t, 1), j); v.addEffect(new MobEffectInstance(MobEffects.MOVEMENT_SLOWDOWN, t, 0), j); } for (LivingEntity a : amigos(j, 10)) efeito(a, MobEffects.REGENERATION, t, e >= 2 ? 1 : 0); }
            case CORUJAL -> { efeito(j, MobEffects.NIGHT_VISION, t + 200, 0); for (LivingEntity v : Combate.perto(j, 24)) v.addEffect(new MobEffectInstance(MobEffects.GLOWING, t, 0), j); }
            case BANDEIRIM -> { for (LivingEntity v : Combate.perto(j, 6 + e)) { if (v.getMaxHealth() < 200) { Vec3 p = c.subtract(v.position()); v.setDeltaMovement(p.normalize().scale(Math.min(1.1, p.length() * 0.2)).add(0, 0.2, 0)); v.hurtMarked = true; } v.addEffect(new MobEffectInstance(Registros.ATORDOADO, v.getMaxHealth() > 150 ? 15 : 35), j); } }
        }
        Fx.coluna(l, c, 3, d.especie.cor, 60); Fx.anel(l, c.add(0, 0.2, 0), 2, d.especie.cor, 40); Combate.som(j, Registros.SOM_CONJURA, 1.2f, 0.6f);
        j.displayClientMessage(Component.translatable("msg.sinopartido.dom", nome(d.especie)).withColor(d.especie.cor), true);
        Progresso.aplicarAtributos(j, d); Progresso.aparencia(j, d); return true;
    }

    /** Chamado a cada tick enquanto a forma dura. */
    public static void tick(ServerPlayer j, Dados d) {
        if (d.recargaDom > 0) d.recargaDom--;
        if (d.dom <= 0) return;
        ServerLevel l = j.serverLevel(); int e = estagio(d.nivel);
        if (d.dom % 5 == 0) Fx.nuvem(l, Fx.cor(d.especie.cor), j.position().add(0, 1, 0), 2 + e, 0.45, 0.01);
        if (d.especie == Especie.JACARIN && d.dom % 40 == 0) { Fx.onda(l, j.position().add(0, 0.3, 0), 0.4, 0x4FA8D0, 40); for (LivingEntity v : Combate.perto(j, 5)) { d.ultimaEscola = Elemento.MARE; Combate.ferirMagico(j, j, v, (2 + e * 2) * d.poderFisico()); Combate.empurrar(j, v, 0.6); } for (LivingEntity a : amigos(j, 6)) a.heal(1 + e); }
        if (d.especie == Especie.ARARI && d.dom % 16 == 0) { int n = 0; for (LivingEntity v : Combate.perto(j, 12)) { if (n++ >= e) break; br.chede.sinopartido.entidade.Projetil.lancar(j, br.chede.sinopartido.entidade.Projetil.FLECHA, v.getBoundingBox().getCenter().subtract(j.getEyePosition()), 2f, (3 + e) * d.poderFisico(), 0x5FB0F0); } }
        if (d.especie == Especie.ARARI) j.fallDistance = 0;
        if (d.especie == Especie.BANDEIRIM && d.dom % 60 == 0) for (LivingEntity v : Combate.perto(j, 4)) { Vec3 p = j.position().subtract(v.position()); if (v.getMaxHealth() < 200) { v.setDeltaMovement(p.normalize().scale(0.45)); v.hurtMarked = true; } }
        if (--d.dom == 0) { d.sujo = true; Progresso.aplicarAtributos(j, d); Progresso.aparencia(j, d); Fx.nuvem(l, ParticleTypes.CLOUD, j.position().add(0, 1, 0), 10, 0.4, 0.02); }
    }

    /** O Guará fica mais tempo na caçada a cada presa. */
    public static void aoAbater(Dados d) { if (d.dom > 0 && d.especie == Especie.GUARA) d.dom = Math.min(400, d.dom + 40); }
    public static Component nome(Especie e) { return Component.translatable("dom.sinopartido." + e.id); }
    public static Component descricao(Especie e) { return Component.translatable("dom.sinopartido." + e.id + ".desc"); }
}
