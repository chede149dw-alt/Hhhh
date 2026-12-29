package br.chede.sinopartido.magia;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.combate.Combate;
import br.chede.sinopartido.combate.Habilidades;
import br.chede.sinopartido.core.Dados;
import br.chede.sinopartido.entidade.Companheiro;
import br.chede.sinopartido.entidade.Projetil;
import net.minecraft.core.BlockPos;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.Mob;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;

import java.util.ArrayList;
import java.util.List;

/** Executa os feitiços no servidor. Conjurar falando dá 25% a mais de poder. */
public final class Conjuracao {
    private Conjuracao() {}
    private static final String ESPIRITO = "sino_espirito";
    private static final java.util.Set<java.util.UUID> ESPIRITOS = new java.util.HashSet<>();
    /** Espíritos que sobraram de um mundo fechado antes da hora se desfazem ao carregar. */
    public static void iniciar() { net.fabricmc.fabric.api.event.lifecycle.v1.ServerEntityEvents.ENTITY_LOAD.register((e, l) -> { if (e.getTags().contains(ESPIRITO) && !ESPIRITOS.contains(e.getUUID())) e.discard(); }); }

    public static boolean conjurar(ServerPlayer j, Dados d, int qual, boolean voz) {
        if (qual < 0 || qual >= Feitico.values().length) return false;
        Feitico f = Feitico.de(qual);
        if (!d.sabe(qual)) return aviso(j, Component.translatable("msg.sinopartido.nao_sabe", f.nome()));
        if (d.recargaFeitico[qual] > 0) return aviso(j, Component.translatable("msg.sinopartido.recarregando", f.nome(), d.recargaFeitico[qual] / 20 + 1));
        if (f.veio > 0 && d.veio < f.veio) return aviso(j, Component.translatable("msg.sinopartido.sem_veio", f.veio));
        if (d.mana < f.mana) return aviso(j, Component.translatable("msg.sinopartido.sem_mana"));
        d.mana -= f.mana; d.veio -= f.veio; int nf = d.nivelFeitico(qual); d.recargaFeitico[qual] = (int) (f.recarga * (1 - (nf - 1) * 0.06) * (1 - br.chede.sinopartido.core.Arvore.nivel(d, br.chede.sinopartido.core.Arvore.MAGIA, 3) * 0.07)); d.usos[qual]++; d.sujo = true;
        if (d.nivelFeitico(qual) > nf) { j.sendSystemMessage(Component.translatable("msg.sinopartido.feitico_subiu", f.nome(), nf + 1).withColor(f.cor)); Combate.som(j, Registros.SOM_NIVEL, 0.6f, 1.5f); }
        br.chede.sinopartido.core.Tutorial.marcar(j, br.chede.sinopartido.core.Tutorial.MAGIA);
        float p = d.poderMagico() * (voz ? 1.25f : 1f);
        ServerLevel l = j.serverLevel(); d.ultimaEscola = br.chede.sinopartido.core.Elemento.daEscola(f.escola);
        p *= coro(j, l, f) * (1 + (nf - 1) * 0.12f);
        Fx.anel(l, j.position().add(0, 0.1, 0), 1.3, f.cor, 28);
        Fx.nuvem(l, Registros.NOTA, j.position().add(0, 0.5, 0), voz ? 14 : 6, 0.9, 0.02);
        Combate.som(j, Registros.SOM_CONJURA, 0.9f, 0.9f + (f.ordinal() % 5) * 0.08f);
        j.swing(net.minecraft.world.InteractionHand.MAIN_HAND, true);
        if (voz) j.displayClientMessage(Component.literal("« " + f.palavras + " »").withColor(f.cor), true);
        efeito(j, d, l, f, p);
        if (br.chede.sinopartido.core.Arvore.nivel(d, br.chede.sinopartido.core.Arvore.MAGIA, br.chede.sinopartido.core.Arvore.APICE) > 0 && f.recarga <= 600 && j.getRandom().nextInt(4) == 0) { float pp = p * 0.6f; Agenda.em(l, 12, () -> { if (j.isAlive()) { Fx.anel(l, j.position().add(0, 0.2, 0), 1.8, 0xFFFFFF, 30); efeito(j, d, l, f, pp); } }); }
        return true;
    }

    private record Voz(java.util.UUID quem, long quando, net.minecraft.world.phys.Vec3 onde) {}
    private static final java.util.Map<Feitico, Voz> ULTIMAS = new java.util.EnumMap<>(Feitico.class);
    /** Magia em coro: outra pessoa no mesmo feitiço em até 4 s dobra o poder; um companheiro curandeiro por perto ajuda um pouco. */
    private static float coro(ServerPlayer j, ServerLevel l, Feitico f) {
        long t = l.getGameTime(); Voz v = ULTIMAS.put(f, new Voz(j.getUUID(), t, j.position()));
        if (v != null && !v.quem.equals(j.getUUID()) && t - v.quando >= 0 && t - v.quando <= 80 && v.onde.distanceToSqr(j.position()) < 400) {
            j.displayClientMessage(Component.translatable("msg.sinopartido.coro"), false); Fx.anel(l, j.position().add(0, 0.2, 0), 4, f.cor, 90); Fx.coluna(l, j.position(), 7, f.cor, 80); return 2f;
        }
        return l.getEntitiesOfClass(Companheiro.class, new AABB(j.blockPosition()).inflate(8), c -> c.papel() == Companheiro.Papel.CURA && !c.cativo() && !c.ferido() && j.getUUID().equals(c.donoId())).isEmpty() ? 1f : 1.15f;
    }

    private static boolean aviso(ServerPlayer j, Component c) { j.displayClientMessage(c, true); return false; }

    private static List<LivingEntity> aliados(ServerPlayer j, double r) {
        List<LivingEntity> v = new ArrayList<>(j.level().getEntitiesOfClass(LivingEntity.class, new AABB(j.blockPosition()).inflate(r), e -> e != j && (e instanceof Player || e instanceof Companheiro)));
        v.add(j);
        return v;
    }

    static void efeito(ServerPlayer j, Dados d, ServerLevel l, Feitico f, float p) {
        Vec3 dir = j.getLookAngle(), olho = j.getEyePosition();
        switch (f) {
            case CHAMA -> { Projetil.lancar(j, Projetil.CHAMA, dir, 1.6f, 6 * p, f.cor); Combate.som(j, SoundEvents.BLAZE_SHOOT, 0.7f, 1.2f); }
            case AGUA_CALMA -> aliados(j, 7).forEach(e -> {
                e.heal(6 * p); e.addEffect(new MobEffectInstance(MobEffects.REGENERATION, 100, 0)); e.clearFire();
                Fx.coluna(l, e.position(), 2.2, f.cor, 34);
            });
            case VENTO_CORTANTE -> {
                for (int k = -1; k <= 1; k++) Projetil.lancar(j, Projetil.CRESCENTE, Vec3.directionFromRotation(j.getXRot(), j.getYRot() + k * 14), 1.8f, 4 * p, f.cor);
                Combate.som(j, SoundEvents.BREEZE_SHOOT, 1f, 1.3f);
            }
            case RAIZ_FUNDA -> {
                Vec3 c = Habilidades.mira(j, 24);
                Fx.anel(l, c.add(0, 0.2, 0), 4, f.cor, 50);
                for (LivingEntity e : Combate.perto(j, c, 4.5)) {
                    Combate.ferirMagico(j, j, e, 4 * p); e.addEffect(new MobEffectInstance(Registros.ENRAIZADO, 90), j);
                    Fx.nuvem(l, new net.minecraft.core.particles.BlockParticleOption(ParticleTypes.BLOCK, Blocks.MANGROVE_ROOTS.defaultBlockState()), e.position().add(0, 0.4, 0), 24, 0.4, 0.1);
                }
                l.playSound(null, BlockPos.containing(c), SoundEvents.ROOTED_DIRT_BREAK, j.getSoundSource(), 1.4f, 0.6f);
            }
            case ONDA_FORTE -> {
                Fx.onda(l, j.position().add(0, 0.5, 0), 0.55, f.cor, 60);
                Fx.nuvem(l, ParticleTypes.SPLASH, j.position().add(0, 0.5, 0), 80, 2.5, 0.3);
                for (LivingEntity e : Combate.perto(j, 7)) { Combate.ferirMagico(j, j, e, 5 * p); Combate.empurrar(j, e, 1.8); e.clearFire(); }
                Combate.som(j, SoundEvents.PLAYER_SPLASH_HIGH_SPEED, 1f, 0.8f);
            }
            case ESTRELA_VIVA -> {
                Fx.nuvem(l, Fx.cor(f.cor), j.position().add(0, 1.5, 0), 90, 3, 0.1);
                Fx.onda(l, j.position().add(0, 1, 0), 0.5, f.cor, 50);
                for (LivingEntity e : Combate.perto(j, 9)) { Combate.ferirMagico(j, j, e, (e.isInvertedHealAndHarm() ? 12 : 7) * p); e.addEffect(new MobEffectInstance(MobEffects.GLOWING, 200), j); e.addEffect(new MobEffectInstance(MobEffects.WEAKNESS, 160, 1), j); }
                aliados(j, 9).forEach(e -> { e.removeEffect(MobEffects.POISON); e.removeEffect(MobEffects.WITHER); e.removeEffect(MobEffects.BLINDNESS); });
            }
            case CHUVA_DE_FOGO -> {
                Vec3 c = Habilidades.mira(j, 40);
                for (int k = 0; k < 9; k++) Agenda.em(l, 10 + k * 5, () -> {
                    double a = l.random.nextDouble() * Math.PI * 2, r = l.random.nextDouble() * 5;
                    Vec3 alvo = c.add(Math.cos(a) * r, 0, Math.sin(a) * r), de = alvo.add(4, 18, 2);
                    Projetil.lancarDe(j, de, Projetil.METEORO, alvo.subtract(de).normalize(), 1.1f, 9 * p, f.cor);
                    Fx.anel(l, alvo.add(0, 0.2, 0), 2, f.cor, 20);
                });
            }
            case ASAS_DO_VENTO -> {
                Combate.impulso(j, dir.scale(0.9).add(0, 1.05, 0));
                j.addEffect(new MobEffectInstance(MobEffects.SLOW_FALLING, 160, 0)); j.addEffect(new MobEffectInstance(MobEffects.MOVEMENT_SPEED, 200, 1));
                Fx.nuvem(l, ParticleTypes.GUST, j.position(), 1, 0, 0); Fx.onda(l, j.position(), 0.35, f.cor, 40);
                Combate.som(j, SoundEvents.BREEZE_JUMP, 1f, 1f);
            }
            case TERRA_FIRME -> muralha(j, l);
            case TOQUE_DO_SINO -> {
                Combate.som(j, Registros.SOM_BADALADA, 1.2f, 1.4f);
                for (int k = 0; k < 3; k++) { int kk = k; Agenda.em(l, 1 + k * 5, () -> Fx.onda(l, j.position().add(0, 0.4 + kk * 0.5, 0), 0.6, f.cor, 56)); }
                for (LivingEntity e : Combate.perto(j, 10)) { Combate.ferirMagico(j, j, e, 6 * p); e.addEffect(new MobEffectInstance(Registros.ATORDOADO, e.getMaxHealth() > 150 ? 25 : 70), j); }
                Combate.tremer(j, 0.6f);
            }
            case MANTO_DA_NOITE -> {
                j.addEffect(new MobEffectInstance(MobEffects.INVISIBILITY, 200)); j.addEffect(new MobEffectInstance(MobEffects.MOVEMENT_SPEED, 200, 0));
                for (Mob m : l.getEntitiesOfClass(Mob.class, new AABB(j.blockPosition()).inflate(24), m -> m.getTarget() == j)) m.setTarget(null);
                Fx.nuvem(l, ParticleTypes.LARGE_SMOKE, j.position().add(0, 1, 0), 50, 0.6, 0.04);
            }
            case FOME_DA_SOMBRA -> {
                float total = 0;
                for (LivingEntity e : Combate.perto(j, 8)) if (Combate.naFrente(j, e, 0.3) && Combate.ferirMagico(j, j, e, 6 * p)) {
                    total += 3 * p; Fx.linha(l, e.getBoundingBox().getCenter(), olho.add(0, -0.5, 0), f.cor, 20);
                    e.addEffect(new MobEffectInstance(MobEffects.WITHER, 60, 0), j);
                }
                j.heal(Math.min(total, 14));
            }
            case PULSO_DO_MUNDO -> {
                Fx.anel(l, j.position().add(0, 0.2, 0), 12, f.cor, 120);
                aliados(j, 16).forEach(e -> {
                    e.heal(e.getMaxHealth()); e.addEffect(new MobEffectInstance(MobEffects.REGENERATION, 300, 1)); e.addEffect(new MobEffectInstance(Registros.FURIA, 400, 0)); e.addEffect(new MobEffectInstance(MobEffects.ABSORPTION, 400, 2));
                    Fx.coluna(l, e.position(), 5, f.cor, 70);
                });
            }
            case LUA_CHEIA -> { j.addEffect(new MobEffectInstance(MobEffects.NIGHT_VISION, 1200)); for (LivingEntity e : l.getEntitiesOfClass(LivingEntity.class, new AABB(j.blockPosition()).inflate(32), e -> e instanceof net.minecraft.world.entity.monster.Enemy)) e.addEffect(new MobEffectInstance(MobEffects.GLOWING, 300), j); Fx.anel(l, j.position().add(0, 3, 0), 1.6, f.cor, 40); }
            case PASSO_LEVE -> aliados(j, 10).forEach(e -> { e.addEffect(new MobEffectInstance(MobEffects.MOVEMENT_SPEED, (int) (300 * p), 1)); e.addEffect(new MobEffectInstance(MobEffects.JUMP, (int) (300 * p), 1)); Fx.onda(l, e.position().add(0, 0.1, 0), 0.2, f.cor, 24); });
            case CASCA_DURA -> aliados(j, 10).forEach(e -> { e.addEffect(new MobEffectInstance(MobEffects.DAMAGE_RESISTANCE, (int) (240 * p), 1)); Fx.coluna(l, e.position(), 2, f.cor, 34); });
            case SANGUE_QUENTE -> aliados(j, 10).forEach(e -> { e.addEffect(new MobEffectInstance(Registros.FURIA, (int) (240 * p), 1)); Fx.coluna(l, e.position(), 2.4, f.cor, 34); });
            case FOLHA_LIMPA -> aliados(j, 10).forEach(e -> { for (var x : List.copyOf(e.getActiveEffects())) if (!x.getEffect().value().isBeneficial()) e.removeEffect(x.getEffect()); e.clearFire(); e.heal(2 * p); Fx.coluna(l, e.position(), 2, f.cor, 28); });
            case OLHO_FECHADO -> { Vec3 c = Habilidades.mira(j, 24); Fx.nuvem(l, ParticleTypes.LARGE_SMOKE, c.add(0, 1, 0), 60, 2.4, 0.02); for (LivingEntity e : Combate.perto(j, c, 6)) { Combate.ferirMagico(j, j, e, 2 * p); e.addEffect(new MobEffectInstance(MobEffects.BLINDNESS, 160), j); e.addEffect(new MobEffectInstance(MobEffects.WEAKNESS, 160, 1), j); if (e instanceof Mob m && e.getMaxHealth() < 150) { m.setTarget(null); m.addEffect(new MobEffectInstance(Registros.ATORDOADO, 40), j); } } }
            case AREIA_MOVEDICA -> { Vec3 c = Habilidades.mira(j, 24); for (int t = 0; t < 120; t += 6) { int k = t; Agenda.em(l, 1 + t, () -> { Fx.anel(l, c.add(0, 0.15, 0), 5 - k % 30 * 0.15, f.cor, 40); for (LivingEntity e : Combate.perto(j, c, 5.5)) { Vec3 v = c.subtract(e.position()).multiply(1, 0, 1); if (v.length() > 0.6) e.setDeltaMovement(e.getDeltaMovement().add(v.normalize().scale(0.12))); e.addEffect(new MobEffectInstance(MobEffects.MOVEMENT_SLOWDOWN, 20, 3), j); if (k % 24 == 0) Combate.ferirMagico(j, j, e, 2.5f * p); } }); } }
            case RAIO_AZUL -> { Vec3 de = olho.add(0, -0.3, 0); var v = Combate.emLinha(j, 22, 1.2); LivingEntity a = v.stream().min(java.util.Comparator.comparingDouble(e -> e.distanceToSqr(j))).orElse(null); Combate.som(j, SoundEvents.LIGHTNING_BOLT_IMPACT, 0.7f, 1.6f); if (a == null) { Fx.linha(l, de, olho.add(dir.scale(18)), f.cor, 50); break; }
                java.util.Set<Integer> ja = new java.util.HashSet<>(); for (int k = 0; k < 5 && a != null; k++) { ja.add(a.getId()); Vec3 ate = a.getBoundingBox().getCenter(); Fx.linha(l, de, ate, f.cor, 34); Fx.nuvem(l, ParticleTypes.ELECTRIC_SPARK, ate, 14, 0.3, 0.2); Combate.ferirMagico(j, j, a, 9 * p * (1 - k * 0.12f)); de = ate; LivingEntity x = a; a = Combate.perto(j, x.position(), 7).stream().filter(e -> !ja.contains(e.getId())).findFirst().orElse(null); } }
            case LOBO_DA_MATA -> { for (int k = 0; k < 2; k++) { var w = net.minecraft.world.entity.EntityType.WOLF.create(l); if (w == null) continue; Vec3 q = j.position().add(k == 0 ? 1.2 : -1.2, 0, 0.6); w.moveTo(q.x, q.y, q.z, j.getYRot(), 0); w.tame(j); w.addTag(ESPIRITO); w.setCustomName(Component.translatable("msg.sinopartido.espirito")); w.addEffect(new MobEffectInstance(MobEffects.GLOWING, 800)); w.addEffect(new MobEffectInstance(MobEffects.DAMAGE_BOOST, 800, (int) p)); w.addEffect(new MobEffectInstance(MobEffects.DAMAGE_RESISTANCE, 800, 1)); ESPIRITOS.add(w.getUUID()); l.addFreshEntity(w); Fx.coluna(l, q, 2, f.cor, 40); Agenda.em(l, 700, () -> { if (w.isAlive()) { Fx.nuvem(l, Fx.cor(f.cor), w.position().add(0, 0.6, 0), 30, 0.4, 0.05); w.discard(); } ESPIRITOS.remove(w.getUUID()); }); } }
            case CAMINHO_DE_CASA -> { Vec3 parado = j.position(); for (int t = 0; t < 100; t += 5) { int k = t; Agenda.em(l, 1 + t, () -> { if (j.position().distanceToSqr(parado) < 1) Fx.anel(l, j.position().add(0, k * 0.02, 0), 1.3, f.cor, 24); }); }
                Agenda.em(l, 102, () -> { if (!j.isAlive() || j.serverLevel() != l) return; if (j.position().distanceToSqr(parado) > 1.5) { j.displayClientMessage(Component.translatable("msg.sinopartido.casa_moveu"), true); return; } j.changeDimension(j.findRespawnPositionAndUseSpawnBlock(true, net.minecraft.world.level.portal.DimensionTransition.PLAY_PORTAL_SOUND)); }); }
            case DRAGAO_ANTIGO -> dragao(j, l, f, p);
        }
    }

    /** Parede de pedra que se desfaz depois de 10 segundos. Só ocupa ar ou plantas baixas. */
    private static void muralha(ServerPlayer j, ServerLevel l) {
        Vec3 f = Vec3.directionFromRotation(0, j.getYRot()), lado = new Vec3(-f.z, 0, f.x), c = j.position().add(f.scale(3));
        List<BlockPos> postos = new ArrayList<>();
        BlockState pedra = Registros.TIJOLO_REINO.defaultBlockState();
        for (int x = -3; x <= 3; x++) for (int y = 0; y < 3; y++) {
            BlockPos b = BlockPos.containing(c.add(lado.scale(x)).add(0, y, 0));
            if (l.getBlockState(b).canBeReplaced() && l.getFluidState(b).isEmpty() && l.getBlockEntity(b) == null && l.mayInteract(j, b) && l.setBlockAndUpdate(b, pedra)) postos.add(b);
        }
        l.playSound(null, j.blockPosition(), SoundEvents.DEEPSLATE_PLACE, j.getSoundSource(), 1.5f, 0.6f);
        Agenda.em(l, 200, () -> postos.forEach(b -> { if (l.getBlockState(b) == pedra) l.destroyBlock(b, false); }));
    }

    /** O espectro do dragão varre uma linha à frente do conjurador. */
    private static void dragao(ServerPlayer j, ServerLevel l, Feitico f, float p) {
        Vec3 o = j.getEyePosition(), v = Vec3.directionFromRotation(Math.clamp(j.getXRot(), -30, 30), j.getYRot());
        Combate.som(j, Registros.SOM_RUGIDO, 2f, 0.7f);
        CompoundTag t = new CompoundTag();
        t.putString("tipo", "dragao"); t.putDouble("x", o.x); t.putDouble("y", o.y + 1); t.putDouble("z", o.z); t.putDouble("dx", v.x); t.putDouble("dy", v.y); t.putDouble("dz", v.z);
        br.chede.sinopartido.rede.Rede.aoRedor(j, "fx", t);
        for (int k = 0; k < 24; k++) { int kk = k; Agenda.em(l, 6 + k, () -> {
            Vec3 c = o.add(v.scale(kk * 1.3 + 1));
            Fx.nuvem(l, Fx.cor(f.cor), c, 26, 1.3, 0.05); Fx.nuvem(l, ParticleTypes.SOUL_FIRE_FLAME, c, 10, 1.2, 0.04);
            for (LivingEntity e : Combate.perto(j, c, 3.6)) if (e.invulnerableTime <= 10) { e.hurt(j.damageSources().indirectMagic(j, j), 22 * p); Combate.empurrar(j, e, 0.7); }
            if (kk % 6 == 0) Combate.tremerArea(l, c, 30, 0.6f);
        }); }
    }
}
