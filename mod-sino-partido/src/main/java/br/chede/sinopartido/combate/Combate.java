package br.chede.sinopartido.combate;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.core.Dados;
import br.chede.sinopartido.core.Juramento;
import br.chede.sinopartido.core.Progresso;
import br.chede.sinopartido.entidade.Companheiro;
import br.chede.sinopartido.entidade.Morador;
import br.chede.sinopartido.entidade.Tatuacu;
import br.chede.sinopartido.item.ReliquiaItem;
import br.chede.sinopartido.magia.Fx;
import br.chede.sinopartido.rede.Rede;
import net.fabricmc.fabric.api.entity.event.v1.ServerLivingEntityEvents;
import net.fabricmc.fabric.api.event.player.AttackEntityCallback;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.network.protocol.game.ClientboundSetEntityMotionPacket;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.sounds.SoundSource;
import net.minecraft.tags.DamageTypeTags;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;

import java.util.List;

/** Combo, aparo perfeito, bloqueio, esquiva com invulnerabilidade e runas. */
public final class Combate {
    private Combate() {}

    public static final int JANELA_APARO = 7, TICKS_ESQUIVA = 8;
    public static final float CUSTO_ESQUIVA = 25;
    private static boolean interno;

    public static void iniciar() {
        ServerLivingEntityEvents.ALLOW_DAMAGE.register((e, f, q) -> !(e instanceof ServerPlayer j) || interno || defender(j, f, q));
        ServerLivingEntityEvents.AFTER_DAMAGE.register((v, f, antes, q, bloqueado) -> {
            Boolean perfeita = f.getDirectEntity() == null ? null : br.chede.sinopartido.item.ReliquiaArco.FLECHAS.remove(f.getDirectEntity());
            if (perfeita != null && f.getEntity() instanceof ServerPlayer j && v.isAlive()) { Dados d = Progresso.de(j); if (perfeita) br.chede.sinopartido.core.Tutorial.marcar(j, br.chede.sinopartido.core.Tutorial.COMBO); Formas.acertar(j, d, v, q * 0.6f, perfeita); }
        });
        AttackEntityCallback.EVENT.register((p, mundo, mao, alvo, hit) -> {
            if (p.isSpectator() || !(p.getMainHandItem().getItem() instanceof ReliquiaItem r)) return InteractionResult.PASS;
            if (!(p instanceof ServerPlayer j)) return InteractionResult.PASS;
            Dados d = Progresso.de(j);
            if (d.juramento != r.juramento) {
                j.displayClientMessage(Component.translatable("msg.sinopartido.reliquia_recusa"), true);
                return InteractionResult.FAIL;
            }
            if (alvo instanceof LivingEntity v) golpe(j, d, v, p.getMainHandItem());
            return InteractionResult.PASS;
        });
    }

    // ---------------------------------------------------------------- ataque
    private static void golpe(ServerPlayer j, Dados d, LivingEntity alvo, ItemStack arma) {
        if (j.getAttackStrengthScale(0.5f) < 0.8f || !inimigo(j, alvo)) return;
        float custoGolpe = 4 - br.chede.sinopartido.core.Arvore.nivel(d, br.chede.sinopartido.core.Arvore.ARMA, 2);
        if (d.vigor < custoGolpe) { d.combo = 0; return; }
        d.vigor -= custoGolpe; d.combo++; d.comboTempo = 34 + br.chede.sinopartido.core.Arvore.nivel(d, br.chede.sinopartido.core.Arvore.ARMA, 2) * 5 + (Formas.tem(d, br.chede.sinopartido.core.Forma.PRISMA) ? 10 : 0); d.sujo = true;
        if (j.getRandom().nextFloat() < br.chede.sinopartido.core.Arvore.nivel(d, br.chede.sinopartido.core.Arvore.ARMA, 3) * 0.07f) { ferir(j, alvo, danoBase(j) * 0.7f); Fx.nuvem(j.serverLevel(), ParticleTypes.CRIT, alvo.getBoundingBox().getCenter(), 14, 0.3, 0.35); }
        Formas.acertar(j, d, alvo, danoBase(j), d.combo >= 3);
        ServerLevel l = j.serverLevel();
        Vec3 olho = j.getEyePosition(), dir = j.getLookAngle();
        aplicarRuna(j, alvo, arma, 4);
        if (d.proximoForte > 0) { d.proximoForte = 0; ferir(j, alvo, danoBase(j) * 1.5f); Fx.nuvem(l, ParticleTypes.CRIT, alvo.getBoundingBox().getCenter(), 20, 0.3, 0.4); }
        if (d.eco > 0) j.heal(1);
        if (br.chede.sinopartido.core.Tempera.de(arma) == 2) d.mana = Math.min(d.manaMax(), d.mana + 1.5f);
        if (d.combo < 3) {
            Fx.corte(l, olho, dir, 2.4, 0.9, d.combo == 1 ? 0.35 : -0.35, d.juramento.cor);
            return;
        }
        d.combo = 0; d.comboTempo = 0;
        float dano = danoBase(j) * 0.6f * (1 + br.chede.sinopartido.core.Arvore.nivel(d, br.chede.sinopartido.core.Arvore.ARMA, 0) * 0.12f);
        br.chede.sinopartido.core.Tutorial.marcar(j, br.chede.sinopartido.core.Tutorial.COMBO);
        if (br.chede.sinopartido.core.Arvore.nivel(d, br.chede.sinopartido.core.Arvore.ARMA, br.chede.sinopartido.core.Arvore.APICE) > 0) { Vec3 onde = alvo.position(); br.chede.sinopartido.magia.Agenda.em(l, 8, () -> { Fx.corte(l, onde.add(0, 1.2, 0), dir, 3, Math.PI, 0.2, 0xFFE0A0); for (LivingEntity v : perto(j, onde, 3)) ferir(j, v, dano * 0.7f); som(j, net.minecraft.sounds.SoundEvents.PLAYER_ATTACK_SWEEP, 0.8f, 1.3f); }); }
        switch (d.juramento) {
            case GUERREIRO -> { // giro amplo
                Fx.corte(l, olho, dir, 3.4, 2.2, 0.1, 0xFFB070);
                for (LivingEntity v : perto(j, 3.6)) if (naFrente(j, v, -0.2)) { ferir(j, v, dano); empurrar(j, v, 0.6); }
            }
            case LANCEIRO -> { // estocada que atravessa
                Fx.linha(l, olho.add(0, -0.3, 0), olho.add(dir.scale(6.5)), 0x9FE4FF, 40);
                for (LivingEntity v : emLinha(j, 6.5, 0.9)) ferir(j, v, dano * 1.2f);
            }
            case GUARDIAO -> { // pancada que atordoa
                Fx.onda(l, alvo.position().add(0, 0.3, 0), 0.25, 0xFFE08A, 28);
                for (LivingEntity v : perto(j, 3.2)) if (naFrente(j, v, 0.1)) {
                    ferir(j, v, dano * 0.7f); empurrar(j, v, 1.0);
                    v.addEffect(new MobEffectInstance(Registros.ATORDOADO, 24), j);
                }
            }
            default -> { }
        }
        if (d.caminho == br.chede.sinopartido.core.Caminho.TEMPESTADE) br.chede.sinopartido.entidade.Projetil.lancar(j, br.chede.sinopartido.entidade.Projetil.CRESCENTE, dir, 1.4f, dano, 0xFF9A50);
        if (br.chede.sinopartido.core.Tempera.de(arma) == 3) Supremas.cadente(j, alvo.position(), dano * 0.9f);
        som(j, net.minecraft.sounds.SoundEvents.PLAYER_ATTACK_CRIT, 1f, 0.8f);
        tremer(j, 0.35f);
    }

    public static float danoBase(ServerPlayer j) {
        return (float) j.getAttributeValue(net.minecraft.world.entity.ai.attributes.Attributes.ATTACK_DAMAGE);
    }

    public static void aplicarRuna(LivingEntity autor, LivingEntity alvo, ItemStack arma, float forca) {
        int r = arma.getOrDefault(Registros.RUNA, 0);
        if (r == 0 || !(autor.level() instanceof ServerLevel l)) return;
        Vec3 c = alvo.getBoundingBox().getCenter();
        switch (r) {
            case 1 -> { alvo.igniteForSeconds(4); Fx.nuvem(l, ParticleTypes.FLAME, c, 8, 0.3, 0.03); }
            case 2 -> { alvo.addEffect(new MobEffectInstance(MobEffects.MOVEMENT_SLOWDOWN, 50, 1), autor); Fx.nuvem(l, Fx.cor(0x4FC3F7), c, 8, 0.3, 0.03); }
            case 3 -> { autor.heal(forca * 0.25f); Fx.nuvem(l, Fx.cor(0x9A4FD0), c, 8, 0.3, 0.03); }
            case 4 -> { if (autor instanceof ServerPlayer j) { Dados d = Progresso.de(j); d.veio = Math.min(100, d.veio + 1.5f); d.mana = Math.min(d.manaMax(), d.mana + 2); } Fx.nuvem(l, Fx.cor(0x5FF0D0), c, 8, 0.3, 0.03); }
            default -> { }
        }
    }

    // ---------------------------------------------------------------- defesa
    private static boolean defender(ServerPlayer j, DamageSource f, float q) {
        if (f.getEntity() instanceof Player a && br.chede.sinopartido.core.Grupo.juntos(a, j)) return false;
        Dados d = Progresso.de(j);
        if (!d.temJuramento() || f.is(DamageTypeTags.BYPASSES_INVULNERABILITY)) return true;
        if (d.caminho != br.chede.sinopartido.core.Caminho.BASTIAO && f.getEntity() != null) for (net.minecraft.world.entity.player.Player o : j.level().players()) if (o != j && o.distanceToSqr(j) < 100 && Progresso.de(o).caminho == br.chede.sinopartido.core.Caminho.BASTIAO) {
            interno = true; try { j.hurt(f, q * 0.85f); } finally { interno = false; }
            return false;
        }
        Entity direto = f.getDirectEntity();
        LivingEntity autor = f.getEntity() instanceof LivingEntity v ? v : null;
        if (d.esquiva > 0 && direto != null) {
            d.vigor = Math.min(d.vigorMax(), d.vigor + 15); d.sujo = true;
            if (d.caminho == br.chede.sinopartido.core.Caminho.BRUMA) d.proximoForte = 80;
            if (autor != null) autor.addEffect(new MobEffectInstance(MobEffects.MOVEMENT_SLOWDOWN, 30, 2), j);
            som(j, Registros.SOM_ESQUIVA, 1f, 1.4f);
            Fx.anel(j.serverLevel(), j.position().add(0, 1, 0), 1, 0xE8F6FF, 20);
            j.displayClientMessage(Component.translatable("msg.sinopartido.esquiva_perfeita"), true);
            return false;
        }
        if (direto == null || f.is(DamageTypeTags.BYPASSES_SHIELD) || !j.isUsingItem() || !(j.getUseItem().getItem() instanceof ReliquiaItem r) || r.juramento != d.juramento) return true;
        Vec3 para = direto.position().subtract(j.position());
        if (new Vec3(para.x, 0, para.z).normalize().dot(Vec3.directionFromRotation(0, j.getYRot())) < 0.1) return true;
        ServerLevel l = j.serverLevel();
        Vec3 frente = j.getEyePosition().add(j.getLookAngle().scale(0.9));
        int janela = JANELA_APARO + (d.juramento == Juramento.GUARDIAO ? 3 : 0) + br.chede.sinopartido.core.Arvore.nivel(d, br.chede.sinopartido.core.Arvore.CORPO, 2);
        if (j.getTicksUsingItem() <= janela) { // aparo perfeito
            d.vigor = Math.min(d.vigorMax(), d.vigor + 25); d.combo = 2; d.comboTempo = 40; d.sujo = true;
            if (d.caminho == br.chede.sinopartido.core.Caminho.DUELISTA) d.proximoForte = 60;
            som(j, Registros.SOM_APARO, 1.2f, 1f);
            Fx.nuvem(l, ParticleTypes.CRIT, frente, 14, 0.2, 0.4);
            Fx.onda(l, frente, 0.2, 0xFFF0B0, 24);
            tremer(j, 0.5f);
            if (autor != null && autor.distanceToSqr(j) < 64) {
                autor.addEffect(new MobEffectInstance(Registros.ATORDOADO, autor.getMaxHealth() > 150 ? 20 : 45), j);
                if (d.juramento == Juramento.GUARDIAO) ferir(j, autor, q * 0.8f);
            }
            j.displayClientMessage(Component.translatable("msg.sinopartido.aparo"), true);
            return false;
        }
        float custo = q * (d.juramento == Juramento.GUARDIAO ? 2.2f : 4f);
        float passa = switch (d.juramento) { case GUARDIAO -> 0.08f; case GUERREIRO -> 0.4f; default -> 0.5f; };
        if (d.vigor < custo) { // guarda quebrada
            d.vigor = 0; d.semVigor = 40; d.sujo = true;
            j.stopUsingItem(); j.getCooldowns().addCooldown(r, 40);
            som(j, net.minecraft.sounds.SoundEvents.SHIELD_BREAK, 1f, 0.8f);
            j.displayClientMessage(Component.translatable("msg.sinopartido.guarda_quebrada"), true);
            return true;
        }
        d.vigor -= custo; d.sujo = true;
        if (d.caminho == br.chede.sinopartido.core.Caminho.RETALIADOR && autor != null && autor.distanceToSqr(j) < 36) ferir(j, autor, q * 0.4f);
        som(j, net.minecraft.sounds.SoundEvents.SHIELD_BLOCK, 1f, 0.9f + j.getRandom().nextFloat() * 0.2f);
        Fx.nuvem(l, ParticleTypes.CRIT, frente, 4, 0.15, 0.2);
        interno = true;
        try { j.hurt(f, q * passa); } finally { interno = false; }
        return false;
    }

    private static float custoEsquiva(Dados d) { return CUSTO_ESQUIVA - br.chede.sinopartido.core.Arvore.nivel(d, br.chede.sinopartido.core.Arvore.CORPO, 3) * 4; }

    public static void esquivar(ServerPlayer j, Dados d, float angulo) {
        if (d.esquivaRecarga > 0 || d.semVigor > 0 || d.vigor < custoEsquiva(d) || j.isPassenger() || j.isInWater()) return;
        d.vigor -= custoEsquiva(d); br.chede.sinopartido.core.Tutorial.marcar(j, br.chede.sinopartido.core.Tutorial.ESQUIVA); d.esquiva = TICKS_ESQUIVA; d.esquivaRecarga = 14; d.sujo = true;
        j.stopUsingItem();
        Vec3 v = Vec3.directionFromRotation(0, angulo).scale((j.onGround() ? 0.95 : 0.6) * (Formas.tem(d, br.chede.sinopartido.core.Forma.VAZIO) ? 1.35 : 1));
        if (d.forma == br.chede.sinopartido.core.Forma.VAZIO) Fx.nuvem(j.serverLevel(), ParticleTypes.REVERSE_PORTAL, j.position().add(0, 1, 0), 30, 0.4, 0.05);
        impulso(j, new Vec3(v.x, j.onGround() ? 0.18 : j.getDeltaMovement().y, v.z));
        som(j, Registros.SOM_ESQUIVA, 0.7f, 1f);
        Fx.nuvem(j.serverLevel(), ParticleTypes.CLOUD, j.position().add(0, 0.1, 0), 6, 0.2, 0.02);
        CompoundTag t = new CompoundTag();
        t.putString("tipo", "rolar"); t.putInt("quem", j.getId()); t.putFloat("ang", angulo - j.getYRot());
        Rede.aoRedor(j, "fx", t);
    }

    // ---------------------------------------------------------------- utilidades
    public static void impulso(LivingEntity e, Vec3 v) {
        e.setDeltaMovement(v); e.hasImpulse = true;
        if (e instanceof ServerPlayer j) j.connection.send(new ClientboundSetEntityMotionPacket(j));
    }

    public static boolean inimigo(LivingEntity autor, Entity e) {
        if (!(e instanceof LivingEntity v) || e == autor || !e.isAlive() || e.isSpectator() || e.isInvulnerable()) return false;
        if (autor instanceof Companheiro k) return e instanceof net.minecraft.world.entity.monster.Enemy || e == k.getTarget();
        if (e instanceof Companheiro c) return c.dono() != autor && !c.cativo() && c.getTarget() == autor;
        if (e instanceof Morador m) return m.getTarget() == autor;
        if (e instanceof Tatuacu t && t.isTame()) return false;
        if (e instanceof Player p && autor instanceof Player a && br.chede.sinopartido.core.Grupo.juntos(a, p)) return false;
        if (e instanceof Player p) return autor instanceof Player a && a.canHarmPlayer(p) && !p.isCreative() && autor.getServer() != null && autor.getServer().isPvpAllowed() && Progresso.de(p).temJuramento() && p.getLastHurtMob() == autor;
        if (e instanceof net.minecraft.world.entity.TamableAnimal t && t.isTame()) return false;
        return !(v instanceof net.minecraft.world.entity.decoration.ArmorStand);
    }

    public static List<LivingEntity> perto(LivingEntity j, double r) { return perto(j, j.position(), r); }

    public static List<LivingEntity> perto(LivingEntity j, Vec3 c, double r) {
        return j.level().getEntitiesOfClass(LivingEntity.class, new AABB(c, c).inflate(r), v -> inimigo(j, v) && v.getBoundingBox().distanceToSqr(c) <= r * r);
    }

    public static boolean naFrente(LivingEntity j, Entity v, double cosseno) {
        Vec3 p = v.position().subtract(j.position());
        return new Vec3(p.x, 0, p.z).normalize().dot(Vec3.directionFromRotation(0, j.getYRot())) > cosseno;
    }

    public static List<LivingEntity> emLinha(LivingEntity j, double alcance, double largura) {
        Vec3 a = j.getEyePosition(), b = a.add(j.getLookAngle().scale(alcance));
        return j.level().getEntitiesOfClass(LivingEntity.class, new AABB(a, b).inflate(largura + 1), v -> inimigo(j, v) && (v.getBoundingBox().inflate(largura).contains(a) || v.getBoundingBox().inflate(largura).clip(a, b).isPresent()));
    }

    /** Dano de habilidade: ignora o intervalo de invulnerabilidade do golpe comum. */
    public static boolean ferir(LivingEntity autor, LivingEntity v, float q) {
        v.invulnerableTime = 0;
        return v.hurt(autor instanceof Player p ? autor.damageSources().playerAttack(p) : autor.damageSources().mobAttack(autor), q);
    }

    public static boolean ferirMagico(LivingEntity autor, Entity meio, LivingEntity v, float q) {
        v.invulnerableTime = 0;
        return v.hurt(autor.damageSources().indirectMagic(meio, autor), q);
    }

    public static void empurrar(LivingEntity de, LivingEntity v, double f) {
        Vec3 p = de.position().subtract(v.position());
        v.knockback(f, p.x, p.z);
        if (v instanceof ServerPlayer j) j.connection.send(new ClientboundSetEntityMotionPacket(j));
    }

    public static void som(Entity e, SoundEvent s, float vol, float tom) { e.level().playSound(null, e.getX(), e.getY(), e.getZ(), s, e instanceof Player ? SoundSource.PLAYERS : SoundSource.HOSTILE, vol, tom); }
    public static void som(Entity e, net.minecraft.core.Holder<SoundEvent> s, float vol, float tom) { som(e, s.value(), vol, tom); }

    public static void tremer(ServerPlayer j, float forca) {
        CompoundTag t = new CompoundTag(); t.putString("tipo", "tremor"); t.putFloat("f", forca);
        Rede.enviar(j, "fx", t);
    }

    public static void tremerArea(ServerLevel l, Vec3 c, double r, float forca) {
        for (ServerPlayer j : l.players()) if (j.position().distanceToSqr(c) < r * r) tremer(j, forca);
    }
}
