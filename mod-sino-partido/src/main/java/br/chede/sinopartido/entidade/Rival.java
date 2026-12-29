package br.chede.sinopartido.entidade;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.combate.Combate;
import br.chede.sinopartido.core.Missao;
import br.chede.sinopartido.core.Progresso;
import br.chede.sinopartido.magia.Agenda;
import br.chede.sinopartido.magia.Fx;
import net.minecraft.ChatFormatting;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerBossEvent;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.BossEvent;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.EquipmentSlot;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.ai.attributes.AttributeSupplier;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.ai.goal.FloatGoal;
import net.minecraft.world.entity.monster.Monster;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.Vec3;

import java.util.UUID;

/** Jaciara Lume: duelista de outro mundo. Apara, avança e corta à distância. Nunca morre: quando perde, baixa a lança. */
public class Rival extends Criatura {
    private UUID alvo; private boolean rendida; private int r, defesa, sozinha;
    private final ServerBossEvent barra = new ServerBossEvent(Component.translatable("personagem.sinopartido.jaciara"), BossEvent.BossBarColor.WHITE, BossEvent.BossBarOverlay.NOTCHED_6);

    public Rival(EntityType<? extends Monster> t, Level l) { super(t, l); setPersistenceRequired(); if (!l.isClientSide) goalSelector.addGoal(0, new FloatGoal(this)); setItemSlot(EquipmentSlot.MAINHAND, new ItemStack(Registros.LANCA)); setDropChance(EquipmentSlot.MAINHAND, 0); }
    public static AttributeSupplier.Builder atributos() { return Monster.createMonsterAttributes().add(Attributes.MAX_HEALTH, 180).add(Attributes.ATTACK_DAMAGE, 8).add(Attributes.MOVEMENT_SPEED, 0.34).add(Attributes.FOLLOW_RANGE, 60).add(Attributes.ARMOR, 6).add(Attributes.KNOCKBACK_RESISTANCE, 0.6).add(Attributes.STEP_HEIGHT, 1.2); }

    public void desafiar(ServerPlayer j) { alvo = j.getUUID(); setTarget(j); }
    public boolean rendida() { return rendida; }
    @Override public boolean alvoValido(net.minecraft.world.entity.Entity e) { return e.getUUID().equals(alvo) || e instanceof Companheiro c && !c.cativo() && !c.ferido(); }

    @Override protected void customServerAiStep() {
        super.customServerAiStep(); barra.setProgress(getHealth() / getMaxHealth());
        if (rendida) { getNavigation().stop(); return; }
        ServerPlayer j = alvo == null ? null : (ServerPlayer) level().getPlayerByUUID(alvo);
        if (j == null || !j.isAlive() || distanceToSqr(j) > 80 * 80) { if (++sozinha > 200) discard(); return; }
        sozinha = 0; setTarget(j); getLookControl().setLookAt(j, 40, 40); double d = distanceTo(j); ServerLevel l = (ServerLevel) level(); boolean bravo = getHealth() < getMaxHealth() * 0.5f;
        if (defesa > 0) defesa--;
        if (hasEffect(Registros.ATORDOADO)) { iniciarGolpe(0); getNavigation().stop(); return; }
        int g = golpe(), t = tempoGolpe;
        if (g == 0) {
            if (d < 2.6) getNavigation().stop(); else if (--r <= 0) { getNavigation().moveTo(j, 1.3); r = 6; }
            if (--recarga > 0) return;
            int q = d < 4 ? 1 + random.nextInt(bravo ? 3 : 2) : d < 16 ? 2 + random.nextInt(3) : 0; if (q > 0) iniciarGolpe(q); return;
        }
        getNavigation().stop(); yBodyRot = getYRot();
        switch (g) {
            case 1 -> { // três estocadas
                if (t == 8 || t == 16 || t == 24) { swing(InteractionHand.MAIN_HAND); Vec3 v = j.position().subtract(position()).multiply(1, 0, 1).normalize(); setDeltaMovement(v.scale(0.55)); Fx.linha(l, getEyePosition().add(0, -0.4, 0), getEyePosition().add(v.scale(4)), 0xC8D8E8, 20); if (distanceTo(j) < 4) bater(j, 0.8f); playSound(SoundEvents.PLAYER_ATTACK_STRONG, 1f, 1.2f); }
                if (t > 34) fim(14);
            }
            case 2 -> { // avanço anunciado por uma linha no chão
                if (t == 2) Fx.linha(l, position().add(0, 0.2, 0), position().add(dirDe(j).scale(12)).add(0, 0.2, 0), 0xFF4030, 50);
                if (t == 14) { setDeltaMovement(dirDe(j).scale(1.7).add(0, 0.12, 0)); playSound(Registros.SOM_ESQUIVA, 1.2f, 0.8f); swing(InteractionHand.MAIN_HAND); }
                if (t > 14 && t < 24) { Fx.nuvem(l, Fx.cor(0x5FF0D0), position().add(0, 1, 0), 5, 0.3, 0.02); if (getBoundingBox().inflate(0.7).intersects(j.getBoundingBox()) && j.invulnerableTime <= 10) bater(j, 1.3f); }
                if (t > 32) fim(18);
            }
            case 3 -> { // leque de lâminas
                if (t < 14 && t % 3 == 0) Fx.nuvem(l, Fx.cor(0x5FF0D0), getEyePosition(), 10, 0.5, 0.02);
                if (t == 14) { swing(InteractionHand.MAIN_HAND); for (int k = -2; k <= 2; k++) Projetil.lancar(this, Projetil.CRESCENTE, j.getBoundingBox().getCenter().subtract(getEyePosition()).yRot(k * 0.25f), 1.1f, dano() * 0.7f, 0x5FF0D0); playSound(SoundEvents.PLAYER_ATTACK_SWEEP, 1f, 0.7f); }
                if (t > 26) fim(bravo ? 12 : 24);
            }
            default -> { // guarda: quem bater agora leva o troco
                if (t == 1) { defesa = 34; playSound(SoundEvents.ARMOR_EQUIP_CHAIN.value(), 1f, 1.4f); }
                if (t % 6 == 0) Fx.anel(l, position().add(0, 1, 0), 0.9, 0xC8D8E8, 14); if (t > 36) fim(10);
            }
        }
    }
    private Vec3 dirDe(LivingEntity j) { return j.position().subtract(position()).multiply(1, 0, 1).normalize(); }
    private void fim(int pausa) { iniciarGolpe(0); recarga = pausa + random.nextInt(8); }
    private void bater(LivingEntity v, float m) { if (v.hurt(damageSources().mobAttack(this), dano() * m)) Combate.empurrar(this, v, 0.5); }

    @Override public boolean hurt(DamageSource s, float q) {
        if (rendida || s.getEntity() instanceof Morador) return false;
        if (defesa > 0 && s.getDirectEntity() != null && s.getEntity() instanceof LivingEntity v && level() instanceof ServerLevel l) {
            defesa = 0; playSound(Registros.SOM_APARO, 1.2f, 0.9f); Fx.onda(l, position().add(0, 1.2, 0), 0.25, 0xC8D8E8, 30); if (v.distanceToSqr(this) < 25) { Combate.empurrar(this, v, 1.1); bater(v, 0.6f); } fim(16); return false;
        }
        return super.hurt(s, q);
    }

    @Override public void die(DamageSource s) {
        if (level().isClientSide || s.is(net.minecraft.tags.DamageTypeTags.BYPASSES_INVULNERABILITY)) { super.die(s); return; }
        if (rendida) return;
        rendida = true; setHealth(1); iniciarGolpe(0); setTarget(null); removeAllEffects(); barra.removeAllPlayers(); ServerLevel l = (ServerLevel) level(); Fx.onda(l, position().add(0, 0.5, 0), 0.4, 0xC8D8E8, 60);
        if (alvo != null && level().getPlayerByUUID(alvo) instanceof ServerPlayer j) {
            Progresso.marcar(j, Missao.DUELO, "-"); Progresso.ganharXp(j, 300 + nivel() * 10);
            for (int k = 0; k < 3; k++) { int kk = k; Agenda.em(l, 20 + k * 70, () -> j.sendSystemMessage(Component.translatable("personagem.sinopartido.jaciara.rende." + kk).withStyle(ChatFormatting.ITALIC, ChatFormatting.GRAY))); }
        }
        Agenda.em(l, 230, () -> { if (!isRemoved()) { Fx.coluna(l, position(), 4, 0x5FF0D0, 80); playSound(Registros.SOM_FENDA, 1.4f, 1.2f); discard(); } });
    }

    @Override public Component getName() { return Component.translatable("personagem.sinopartido.jaciara"); }
    @Override public void startSeenByPlayer(ServerPlayer j) { super.startSeenByPlayer(j); if (!rendida) barra.addPlayer(j); }
    @Override public void stopSeenByPlayer(ServerPlayer j) { super.stopSeenByPlayer(j); barra.removePlayer(j); }
    @Override public boolean removeWhenFarAway(double d) { return false; }
    @Override public void addAdditionalSaveData(CompoundTag t) { super.addAdditionalSaveData(t); if (alvo != null) t.putUUID("alvo", alvo); }
    @Override public void readAdditionalSaveData(CompoundTag t) { super.readAdditionalSaveData(t); if (t.hasUUID("alvo")) alvo = t.getUUID("alvo"); }
}
