package br.chede.sinopartido.combate;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.core.Dados;
import br.chede.sinopartido.core.Progresso;
import br.chede.sinopartido.core.Tempera;
import br.chede.sinopartido.entidade.Companheiro;
import br.chede.sinopartido.entidade.Projetil;
import br.chede.sinopartido.magia.Agenda;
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
import net.minecraft.world.entity.projectile.Projectile;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;

import java.util.HashSet;
import java.util.Set;

/** Golpes supremos das relíquias cadentes e o Eco Rachado. */
public final class Supremas {
    private Supremas() {}
    public static final int RECARGA = 1200, OURO = 0xFFD98A, AZUL = 0x8FA8FF;

    public static void usar(ServerPlayer j, Dados d) {
        ItemStack s = j.getMainHandItem();
        if (s.getItem() != Registros.RELIQUIAS.get(d.juramento) || Tempera.de(s) < Tempera.CADENTE) { j.displayClientMessage(Component.translatable("msg.sinopartido.precisa_cadente"), true); return; }
        if (d.recargaSuprema > 0) { j.displayClientMessage(Component.translatable("msg.sinopartido.suprema_espera", d.recargaSuprema / 20 + 1), true); return; }
        d.recargaSuprema = (int) (RECARGA * (1 - br.chede.sinopartido.core.Arvore.nivel(d, br.chede.sinopartido.core.Arvore.ARMA, 4) * 0.12)); d.sujo = true;
        ServerLevel l = j.serverLevel(); float base = Combate.danoBase(j);
        Combate.som(j, Registros.SOM_BADALADA, 1.2f, 1.6f); Fx.anel(l, j.position().add(0, 0.2, 0), 2, OURO, 50);
        switch (d.juramento) {
            case GUERREIRO -> { // Queda do Firmamento: um gume de luz desaba onde você mira
                Vec3 c = Habilidades.mira(j, 26);
                for (int t = 0; t < 14; t += 2) Agenda.em(l, 1 + t, () -> Fx.anel(l, c.add(0, 0.2, 0), 6, OURO, 60));
                for (int t = 0; t < 10; t++) { int k = t; Agenda.em(l, 8 + t, () -> { double y = 26 - k * 2.7; Fx.linha(l, c.add(0, y, 0), c.add(0, y + 9, 0), OURO, 24); Fx.linha(l, c.add(-2.4, y + 7.5, 0), c.add(2.4, y + 7.5, 0), AZUL, 12); }); }
                Agenda.em(l, 18, () -> { estouro(l, c, 6); for (LivingEntity e : Combate.perto(j, c, 6.5)) { Combate.ferir(j, e, base * 4.5f); Combate.empurrar(j, e, 1.4); e.addEffect(new MobEffectInstance(Registros.ATORDOADO, 40), j); } });
            }
            case ARQUEIRO -> { // Pranto de Cometas: doze cometas que procuram alvos
                for (int t = 0; t < 12; t++) { int k = t; Agenda.em(l, 2 + t * 3, () -> {
                    var v = Combate.perto(j, 26); Vec3 de = j.position().add(l.random.nextGaussian() * 3, 9 + l.random.nextDouble() * 4, l.random.nextGaussian() * 3);
                    Vec3 a = v.isEmpty() ? Habilidades.mira(j, 30) : v.get(k % v.size()).getBoundingBox().getCenter();
                    Projetil.lancarDe(j, de, Projetil.COMETA, a.subtract(de).normalize(), 1.9f, 13 * d.poderFisico(), AZUL); Combate.som(j, SoundEvents.FIREWORK_ROCKET_LAUNCH, 0.8f, 1.3f);
                }); }
            }
            case LANCEIRO -> { // Constelação: salta de inimigo em inimigo, ligando estrelas
                Set<Integer> ja = new HashSet<>(); Vec3 volta = j.position(); d.esquiva = 60;
                for (int t = 0; t < 7; t++) Agenda.em(l, 2 + t * 5, () -> {
                    LivingEntity alvo = null; double q = 14 * 14;
                    for (LivingEntity e : Combate.perto(j, 14)) if (!ja.contains(e.getId()) && j.hasLineOfSight(e) && e.distanceToSqr(j) < q) { q = e.distanceToSqr(j); alvo = e; }
                    if (alvo == null || !j.isAlive()) return;
                    ja.add(alvo.getId()); d.esquiva = 10; Vec3 de = j.position().add(0, 1, 0), dir = alvo.position().subtract(j.position()).normalize(), p = alvo.position().subtract(dir.scale(alvo.getBbWidth() / 2 + 0.9));
                    if (l.noCollision(j, j.getBoundingBox().move(p.subtract(j.position())))) j.teleportTo(p.x, p.y, p.z);
                    Fx.linha(l, de, alvo.getBoundingBox().getCenter(), AZUL, 34); Fx.nuvem(l, Fx.cor(OURO), alvo.getBoundingBox().getCenter(), 26, 0.3, 0.15); Combate.ferir(j, alvo, base * 2.2f); Combate.som(j, SoundEvents.TRIDENT_HIT, 1f, 1.5f);
                });
                Agenda.em(l, 40, () -> { if (j.isAlive() && j.position().y < volta.y - 6) j.teleportTo(volta.x, volta.y, volta.z); });
            }
            default -> { // Abóbada: cúpula de estrelas que barra projéteis, cura e repele
                Vec3 c = j.position();
                for (int t = 0; t < 160; t += 4) { int k = t; Agenda.em(l, 1 + t, () -> {
                    double fase = k * 0.05; for (int i = 0; i < 46; i++) { double y = i / 46.0, a = i * 2.4 + fase, r = Math.sqrt(1 - y * y) * 6; Fx.uma(l, Fx.cor(i % 4 == 0 ? OURO : AZUL), c.add(Math.cos(a) * r, y * 6, Math.sin(a) * r), Vec3.ZERO); }
                    for (Projectile p : l.getEntitiesOfClass(Projectile.class, new AABB(c, c).inflate(6.5))) if (p.getOwner() instanceof net.minecraft.world.entity.monster.Enemy) p.discard();
                    for (LivingEntity e : Combate.perto(j, c, 6.6)) { Vec3 f = e.position().subtract(c).multiply(1, 0, 1).normalize(); e.setDeltaMovement(f.scale(0.7).add(0, 0.15, 0)); if (k % 20 == 0) Combate.ferir(j, e, base * 0.6f); }
                    if (k % 20 == 0) for (LivingEntity e : l.getEntitiesOfClass(LivingEntity.class, new AABB(c, c).inflate(6), e -> e instanceof Player || e instanceof Companheiro)) { e.heal(3); e.addEffect(new MobEffectInstance(MobEffects.DAMAGE_RESISTANCE, 30, 1)); }
                }); }
            }
        }
    }

    private static void estouro(ServerLevel l, Vec3 c, double r) {
        Fx.onda(l, c.add(0, 0.3, 0), 0.6, OURO, 70); Fx.onda(l, c.add(0, 0.6, 0), 0.35, AZUL, 50); Fx.nuvem(l, ParticleTypes.EXPLOSION, c, 5, r * 0.3, 0); Fx.nuvem(l, Fx.cor(OURO), c.add(0, 1, 0), 60, 1, 0.3);
        l.playSound(null, c.x, c.y, c.z, SoundEvents.GENERIC_EXPLODE.value(), net.minecraft.sounds.SoundSource.PLAYERS, 1.4f, 0.8f); Combate.tremerArea(l, c, 30, 1f);
    }

    /** Pequena estrela que cai no terceiro golpe das relíquias cadentes. */
    public static void cadente(ServerPlayer j, Vec3 c, float dano) {
        ServerLevel l = j.serverLevel();
        for (int t = 0; t < 5; t++) { int k = t; Agenda.em(l, 1 + t, () -> Fx.linha(l, c.add(3 - k * 0.6, 10 - k * 2, 0), c.add(2.4 - k * 0.6, 8 - k * 2, 0), OURO, 8)); }
        Agenda.em(l, 6, () -> { Fx.onda(l, c.add(0, 0.3, 0), 0.25, OURO, 26); Combate.som(j, SoundEvents.AMETHYST_CLUSTER_BREAK, 1f, 0.7f); for (LivingEntity e : Combate.perto(j, c, 2.4)) Combate.ferir(j, e, dano); });
    }

    /** Eco Rachado: +50% de dano e roubo de vida por 10 s, ao preço de rachar a vida máxima até descansar. */
    public static void eco(ServerPlayer j, Dados d) {
        if (d.nivel < 12) { j.displayClientMessage(Component.translatable("msg.sinopartido.precisa_nivel", 12), true); return; }
        if (d.eco > 0) { d.eco = 0; Progresso.aplicarAtributos(j, d); d.sujo = true; return; }
        if (d.rachadura >= 70) { j.displayClientMessage(Component.translatable("msg.sinopartido.eco_negado"), true); return; }
        d.eco = 200; d.sujo = true; Progresso.aplicarAtributos(j, d);
        ServerLevel l = j.serverLevel(); Fx.onda(l, j.position().add(0, 1, 0), 0.5, 0xB02A4A, 60); Fx.coluna(l, j.position(), 3, 0xB02A4A, 50);
        Combate.som(j, Registros.SOM_BADALADA, 1.2f, 0.5f); Combate.tremer(j, 0.8f);
        j.displayClientMessage(Component.translatable("msg.sinopartido.eco").withColor(0xE05070), true);
    }
}
