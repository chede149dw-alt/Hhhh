package br.chede.sinopartido.magia;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.combate.Combate;
import br.chede.sinopartido.combate.Habilidades;
import br.chede.sinopartido.core.Dados;
import br.chede.sinopartido.core.Progresso;
import br.chede.sinopartido.entidade.Companheiro;
import br.chede.sinopartido.entidade.Projetil;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;

import java.util.Comparator;
import java.util.Locale;
import java.util.Set;

/** Feitiços em dupla: a escola do seu feitiço preparado encontra a do companheiro e nasce uma magia nova. */
public enum Dupla {
    TORNADO_DE_BRASA("brasa", "vento", 0xFF8A3A), MARE_DE_RAIZES("mare", "raiz", 0x58C878), VAPOR_ARDENTE("brasa", "mare", 0xE8E0E0), ESPINHOS_DE_FOGO("brasa", "raiz", 0xE0602A), ECLIPSE("eco", "penumbra", 0x9A6FE0),
    TEMPESTADE_DE_SINOS("eco", "vento", 0xF2E08A), CHUVA_DE_LUZ("eco", "mare", 0xBFF0FF), NOITE_VORAZ("penumbra", "brasa", 0xC03A6A), CORO_SIMPLES("", "", 0xF2D35B);
    public static final int MANA = 45, RECARGA = 600, ALCANCE = 18;
    public final String a, b; public final int cor;
    Dupla(String a, String b, int cor) { this.a = a; this.b = b; this.cor = cor; }
    public String id() { return name().toLowerCase(Locale.ROOT); }
    public Component nome() { return Component.translatable("dupla.sinopartido." + id()); }

    public static Dupla de(String x, String y) { for (Dupla d : values()) if (d != CORO_SIMPLES && (d.a.equals(x) && d.b.equals(y) || d.a.equals(y) && d.b.equals(x))) return d; return CORO_SIMPLES; }

    public static boolean conjurar(ServerPlayer j, Dados d, int feitico, boolean voz) {
        Feitico f = Feitico.de(feitico); ServerLevel l = j.serverLevel();
        if (!d.sabe(f.ordinal())) return nao(j, "msg.sinopartido.nao_sabe", f.nome());
        if (d.recargaDupla > 0) return nao(j, "msg.sinopartido.recarregando", Component.translatable("msg.sinopartido.dupla_nome"), d.recargaDupla / 20 + 1);
        if (d.mana < MANA) return nao(j, "msg.sinopartido.sem_mana");
        Companheiro c = l.getEntitiesOfClass(Companheiro.class, new AABB(j.blockPosition()).inflate(ALCANCE), k -> j.getUUID().equals(k.donoId()) && !k.ferido() && !k.cativo() && k.feiticos() != 0).stream()
                .min(Comparator.comparingInt((Companheiro k) -> parceiro(k, f) == null || de(f.escola, parceiro(k, f).escola) == CORO_SIMPLES ? 1 : 0).thenComparingDouble(k -> k.distanceToSqr(j))).orElse(null);
        if (c == null) return nao(j, "msg.sinopartido.dupla_ninguem");
        Feitico g = parceiro(c, f); Dupla q = de(f.escola, g.escola);
        d.mana -= MANA; d.recargaDupla = RECARGA; d.sujo = true;
        float p = (d.poderMagico() + c.poderMagico()) * 0.75f * (voz ? 1.25f : 1);
        c.getLookControl().setLookAt(j); c.swing(net.minecraft.world.InteractionHand.MAIN_HAND); j.swing(net.minecraft.world.InteractionHand.MAIN_HAND, true);
        Fx.linha(l, j.getEyePosition(), c.getEyePosition(), q.cor, 40); for (LivingEntity e : new LivingEntity[]{j, c}) { Fx.anel(l, e.position().add(0, 0.15, 0), 1.6, q.cor, 40); Fx.coluna(l, e.position(), 4, q.cor, 50); Fx.nuvem(l, Registros.NOTA, e.position().add(0, 0.6, 0), 12, 0.9, 0.02); }
        Combate.som(j, Registros.SOM_CONJURA, 1.2f, 0.7f); Combate.som(c, Registros.SOM_CONJURA, 1.2f, 1.05f); c.afinidade(2);
        j.sendSystemMessage(Component.translatable("msg.sinopartido.dupla", j.getDisplayName(), c.getName(), q.nome()).withColor(q.cor));
        Vec3 alvo = Habilidades.mira(j, 26); Agenda.em(l, 12, () -> { if (j.isAlive()) q.efeito(j, c, l, alvo, p, f, g); });
        return true;
    }

    /** O feitiço do companheiro que melhor combina com o do jogador. */
    private static Feitico parceiro(Companheiro c, Feitico f) { Feitico r = null; for (Feitico g : Feitico.values()) if (c.sabe(g)) { if (r == null) r = g; if (de(f.escola, g.escola) != CORO_SIMPLES) return g; } return r; }
    private static boolean nao(ServerPlayer j, String k, Object... a) { j.displayClientMessage(Component.translatable(k, a), true); return false; }

    private void efeito(ServerPlayer j, Companheiro c, ServerLevel l, Vec3 o, float p, Feitico f, Feitico g) {
        Set<LivingEntity> amigos = new java.util.HashSet<>(l.getEntitiesOfClass(Companheiro.class, new AABB(j.blockPosition()).inflate(16), k -> !k.cativo())); amigos.addAll(l.getEntitiesOfClass(net.minecraft.world.entity.player.Player.class, new AABB(j.blockPosition()).inflate(16)));
        switch (this) {
            case TORNADO_DE_BRASA -> { Vec3 dir = o.subtract(j.position()).multiply(1, 0, 1).normalize(); for (int t = 0; t < 80; t += 2) { int k = t; Agenda.em(l, 1 + t, () -> { Vec3 q = o.add(dir.scale(k * 0.06)); for (int i = 0; i < 16; i++) { double a = i * 0.9 + k * 0.4, y = i * 0.5, r = 0.6 + i * 0.2; Fx.uma(l, i % 3 == 0 ? ParticleTypes.FLAME : Fx.cor(cor), q.add(Math.cos(a) * r, y, Math.sin(a) * r), new Vec3(0, 0.05, 0)); } if (k % 8 == 0) for (LivingEntity e : Combate.perto(j, q, 5)) { Combate.ferirMagico(j, j, e, 4 * p); e.igniteForSeconds(3); Vec3 v = q.subtract(e.position()).multiply(1, 0, 1).normalize(); e.setDeltaMovement(v.scale(0.4).add(0, 0.3, 0)); } if (k % 20 == 0) l.playSound(null, q.x, q.y, q.z, SoundEvents.BREEZE_WIND_CHARGE_BURST.value(), j.getSoundSource(), 1f, 0.6f); }); } }
            case MARE_DE_RAIZES -> { Fx.onda(l, o.add(0, 0.3, 0), 0.6, cor, 70); for (LivingEntity e : Combate.perto(j, o, 9)) { Combate.ferirMagico(j, j, e, 8 * p); e.addEffect(new MobEffectInstance(Registros.ENRAIZADO, 140), j); Fx.coluna(l, e.position(), 2.5, cor, 24); } amigos.forEach(e -> { e.heal(8 * p); e.addEffect(new MobEffectInstance(MobEffects.REGENERATION, 200, 1)); }); }
            case VAPOR_ARDENTE -> { for (int t = 0; t < 100; t += 5) { int k = t; Agenda.em(l, 1 + t, () -> { Fx.nuvem(l, ParticleTypes.CLOUD, o.add(0, 1, 0), 26, 2.6, 0.02); if (k % 10 == 0) for (LivingEntity e : Combate.perto(j, o, 6)) { Combate.ferirMagico(j, j, e, 2.4f * p); e.addEffect(new MobEffectInstance(MobEffects.BLINDNESS, 40), j); e.addEffect(new MobEffectInstance(MobEffects.MOVEMENT_SLOWDOWN, 40, 2), j); } }); } }
            case ESPINHOS_DE_FOGO -> { for (int t = 0; t < 6; t++) { double r = 1.5 + t * 1.3; Agenda.em(l, 1 + t * 3, () -> { for (int i = 0; i < 10; i++) { double a = i * 0.628; Vec3 q = o.add(Math.cos(a) * r, 0, Math.sin(a) * r); Fx.linha(l, q, q.add(0, 2.2, 0), cor, 7); } for (LivingEntity e : Combate.perto(j, o, r + 0.9)) if (e.position().distanceTo(o) > r - 1.4) { Combate.ferirMagico(j, j, e, 9 * p); e.igniteForSeconds(4); e.setDeltaMovement(0, 0.5, 0); } }); } }
            case ECLIPSE -> { for (int t = 0; t < 40; t += 2) Agenda.em(l, 1 + t, () -> { Fx.anel(l, o.add(0, 5, 0), 3, 0x201430, 40); Fx.anel(l, o.add(0, 5, 0), 3.4, cor, 50); }); Agenda.em(l, 42, () -> { Fx.onda(l, o.add(0, 1, 0), 0.9, cor, 90); Combate.som(j, Registros.SOM_BADALADA, 1.6f, 0.6f); Combate.tremerArea(l, o, 30, 1f); float q = 0; for (LivingEntity e : Combate.perto(j, o, 10)) { Combate.ferirMagico(j, j, e, 18 * p); e.addEffect(new MobEffectInstance(MobEffects.WITHER, 100, 1), j); e.addEffect(new MobEffectInstance(Registros.ATORDOADO, 30), j); q += 3; } float qq = Math.min(q, 16); amigos.forEach(e -> e.heal(qq)); }); }
            case TEMPESTADE_DE_SINOS -> { for (int t = 0; t < 8; t++) Agenda.em(l, 1 + t * 7, () -> { var v = Combate.perto(j, o, 12); Vec3 q = v.isEmpty() ? o : v.get(l.random.nextInt(v.size())).position(); Fx.linha(l, q.add(0, 14, 0), q, cor, 40); Fx.onda(l, q.add(0, 0.3, 0), 0.4, cor, 30); l.playSound(null, q.x, q.y, q.z, Registros.SOM_BADALADA, j.getSoundSource(), 0.8f, 1.7f); for (LivingEntity e : Combate.perto(j, q, 3)) { Combate.ferirMagico(j, j, e, 9 * p); e.addEffect(new MobEffectInstance(Registros.ATORDOADO, 25), j); } }); }
            case CHUVA_DE_LUZ -> { for (int t = 0; t < 100; t += 10) Agenda.em(l, 1 + t, () -> { for (int i = 0; i < 24; i++) Fx.uma(l, Fx.cor(cor), j.position().add(l.random.nextGaussian() * 5, 7, l.random.nextGaussian() * 5), new Vec3(0, -0.6, 0)); for (LivingEntity e : amigos) if (e.isAlive()) { e.heal(2.5f * p); e.addEffect(new MobEffectInstance(MobEffects.ABSORPTION, 200, 1)); } for (LivingEntity e : Combate.perto(j, 9)) Combate.ferirMagico(j, j, e, 2.5f * p); }); }
            case NOITE_VORAZ -> { for (int k = 0; k < 10; k++) { double a = k * 0.628; Projetil.lancarDe(j, j.position().add(Math.cos(a), 1.2, Math.sin(a)), Projetil.CRESCENTE, new Vec3(Math.cos(a), 0, Math.sin(a)), 1.1f, 11 * p, cor); } for (LivingEntity e : Combate.perto(j, 9)) { e.igniteForSeconds(5); e.addEffect(new MobEffectInstance(MobEffects.WITHER, 100, 0), j); } j.heal(6); c.heal(8); }
            default -> { Conjuracao.efeito(j, Progresso.de(j), l, f, p); c.lancar(g, p); }
        }
    }
}
