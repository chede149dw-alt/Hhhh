package br.chede.sinopartido.entidade;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.combate.Combate;
import br.chede.sinopartido.magia.Fx;
import net.minecraft.core.BlockPos;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.DifficultyInstance;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.*;
import net.minecraft.world.entity.ai.attributes.AttributeSupplier;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.ai.goal.*;
import net.minecraft.world.entity.monster.Monster;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.ServerLevelAccessor;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;
import org.jetbrains.annotations.Nullable;

import java.util.EnumSet;

/** As criaturas comuns do mundo e das fendas. Cada tipo tem um golpe próprio, sempre anunciado. */
public class Monstro extends Criatura {
    public final TipoMonstro tipo;

    public Monstro(EntityType<? extends Monster> t, Level l, TipoMonstro tipo) {
        super(t, l);
        this.tipo = tipo;
        xpReward = 5;
        if (tipo.voa() || tipo.nada()) setNoGravity(true);
        // o construtor de Mob chama registerGoals antes de "tipo" existir
        if (!l.isClientSide) objetivos();
    }

    public static AttributeSupplier.Builder atributos(TipoMonstro t) {
        return Monster.createMonsterAttributes().add(Attributes.MAX_HEALTH, t.vida).add(Attributes.ATTACK_DAMAGE, t.dano).add(Attributes.MOVEMENT_SPEED, t.vel)
                .add(Attributes.FOLLOW_RANGE, 40).add(Attributes.KNOCKBACK_RESISTANCE, t.pesado() ? 0.8 : t == TipoMonstro.ESCUDEIRO ? 0.7 : 0).add(Attributes.ARMOR, t == TipoMonstro.BADALO || t == TipoMonstro.SENTINELA ? 6 : t == TipoMonstro.CAITETU ? 8 : t == TipoMonstro.ESCUDEIRO ? 10 : 1).add(Attributes.STEP_HEIGHT, 1.0);
    }

    private void objetivos() {
        if (!tipo.nada()) goalSelector.addGoal(0, new FloatGoal(this));
        goalSelector.addGoal(2, new Atacar());
        goalSelector.addGoal(6, new WaterAvoidingRandomStrollGoal(this, 0.8));
        goalSelector.addGoal(7, new LookAtPlayerGoal(this, Player.class, 10));
        goalSelector.addGoal(8, new RandomLookAroundGoal(this));
        mirar();
    }

    public int duracao() { return tipo.duracao; }

    private class Atacar extends Goal {
        int recalc;
        Atacar() { setFlags(EnumSet.of(Flag.MOVE, Flag.LOOK)); }
        @Override public boolean canUse() { LivingEntity a = getTarget(); return a != null && a.isAlive(); }
        @Override public boolean requiresUpdateEveryTick() { return true; }
        @Override public void stop() { getNavigation().stop(); iniciarGolpe(0); }
        @Override public void tick() {
            LivingEntity a = getTarget();
            if (a == null) return;
            getLookControl().setLookAt(a, 30, 30);
            if (golpe() == CAIDO) return;
            if (hasEffect(Registros.ATORDOADO)) { iniciarGolpe(0); getNavigation().stop(); return; }
            double d = distanceTo(a) - a.getBbWidth() / 2 - getBbWidth() / 2 + 0.3;
            if (golpe() != 0) {
                getNavigation().stop();
                if (tempoGolpe == 1 && tipo == TipoMonstro.BADALO) Fx.anel((ServerLevel) level(), pontoImpacto(), 3, 0xFF5030, 30);
                if (tipo == TipoMonstro.TOUPEIRA) cavar(a);
                if (tipo == TipoMonstro.CEIFADOR && tempoGolpe == 2) Fx.anel((ServerLevel) level(), position().add(0, 0.15, 0), 3.4, 0xB48AFF, 34);
                durante(a);
                if (tempoGolpe == tipo.momento) acertar(a);
                if ((tipo == TipoMonstro.ESTILHACO || tipo == TipoMonstro.VITRALHO) && tempoGolpe > 9 && tempoGolpe < 20 && getBoundingBox().inflate(0.4).intersects(a.getBoundingBox())) { if (a.invulnerableTime <= 10) doHurtTarget(a); }
                if (tempoGolpe >= duracao()) { iniciarGolpe(0); recarga = tipo.pausa + random.nextInt(14); }
                return;
            }
            if (recarga > 0) recarga--;
            if (tipo == TipoMonstro.CEIFADOR && d > 6 && d < 26 && --salto <= 0 && surgir(a)) { salto = 110; return; }
            boolean longe = tipo.longe();
            if (d <= tipo.alcance && hasLineOfSight(a) && recarga <= 0) { iniciarGolpe(1); return; }
            if (longe && d < 6) {
                Vec3 f = position().subtract(a.position()).normalize().scale(5).add(position());
                if (--recalc <= 0) { getNavigation().moveTo(f.x, f.y, f.z, 1.1); recalc = 10; }
            } else if (d > tipo.alcance * 0.8 && --recalc <= 0) { getNavigation().moveTo(a, 1.15); recalc = 8; }
            else if (longe && d <= tipo.alcance * 0.8) getNavigation().stop();
        }
    }

    // ---------------------------------------------------------------- criaturas do mundo
    public static final int CAIDO = 9;
    private Vec3 rumo = Vec3.ZERO; private boolean preso, voltou;

    private void durante(LivingEntity a) {
        ServerLevel l = (ServerLevel) level(); int t = tempoGolpe;
        if (t < tipo.momento && (tipo == TipoMonstro.GELADICO || tipo == TipoMonstro.OSSADO || tipo == TipoMonstro.COGUMELARGO)) { Vec3 q = a.position().subtract(position()); setYRot(net.minecraft.util.Mth.approachDegrees(getYRot(), (float) Math.toDegrees(Math.atan2(-q.x, q.z)), 18)); yBodyRot = getYRot(); }
        switch (tipo) {
            case CAITETU -> { // marca a linha, trava o rumo e atropela
                if (t < 13) { rumo = a.position().subtract(position()).multiply(1, 0, 1).normalize(); if (t % 4 == 1) { Fx.nuvem(l, ParticleTypes.CAMPFIRE_COSY_SMOKE, position().subtract(rumo.scale(0.6)), 2, 0.2, 0.02); playSound(SoundEvents.HOGLIN_STEP, 0.8f, 1.3f); } }
                if (t >= 14 && t < 30) { setDeltaMovement(rumo.x * 0.62, getDeltaMovement().y, rumo.z * 0.62); setYRot((float) Math.toDegrees(Math.atan2(-rumo.x, rumo.z))); yBodyRot = getYRot(); atropelar(l, 0.4, 1.2f, 1.4); if (horizontalCollision && t > 16) { tempoGolpe = 30; addEffect(new MobEffectInstance(Registros.ATORDOADO, 40)); playSound(SoundEvents.ANVIL_LAND, 0.6f, 1.4f); } }
            }
            case SANGUESSU -> { // gruda e bebe; sai com qualquer golpe
                if (!preso && t > 8 && t < 18 && getBoundingBox().inflate(0.4).intersects(a.getBoundingBox())) { preso = true; tempoGolpe = 18; }
                if (!preso && t >= 18) tempoGolpe = tipo.duracao;
                if (preso) { Vec3 p = a.position().add(Vec3.directionFromRotation(0, a.getVisualRotationYInDegrees()).scale(-0.35)).add(0, a.getBbHeight() * 0.55, 0); teleportTo(p.x, p.y, p.z); setDeltaMovement(Vec3.ZERO); resetFallDistance(); if (t % 9 == 0 && a.hurt(damageSources().mobAttack(this), dano())) { heal(dano()); Fx.nuvem(l, Fx.cor(0xC02A3A), p, 6, 0.15, 0.02); } if (t >= tipo.duracao - 1) preso = false; }
            }
            case ARRAIA -> { if (t == 3) Fx.anel(l, a.position().add(0, 0.15, 0), 1.6, 0xFF4030, 24); if (t > 12 && t < 22 && getBoundingBox().inflate(0.5).intersects(a.getBoundingBox()) && a.invulnerableTime <= 10 && doHurtTarget(a)) a.addEffect(new MobEffectInstance(MobEffects.POISON, 80, 0), this); }
            case GELADICO -> { if (t >= 14 && t < 32) { Vec3 d = Vec3.directionFromRotation(0, yBodyRot), b = getEyePosition().add(d.scale(0.6)); for (int k = 0; k < 3; k++) l.sendParticles(ParticleTypes.SNOWFLAKE, b.x, b.y - 0.2, b.z, 0, d.x + random.nextGaussian() * 0.18, -0.08 + random.nextGaussian() * 0.08, d.z + random.nextGaussian() * 0.18, 0.45); if (t % 6 == 0) { playSound(SoundEvents.PLAYER_BREATH, 0.8f, 0.6f); for (LivingEntity v : l.getEntitiesOfClass(LivingEntity.class, getBoundingBox().inflate(7), this::alvoValido)) if (distanceTo(v) < 7 && Combate.naFrente(this, v, 0.75) && hasLineOfSight(v) && v.hurt(damageSources().mobAttack(this), dano() * 0.6f)) { v.setTicksFrozen(Math.min(200, v.getTicksFrozen() + 60)); v.addEffect(new MobEffectInstance(MobEffects.MOVEMENT_SLOWDOWN, 60, 1), this); } } } }
            case MORCEGAL -> { if (t == 2) playSound(SoundEvents.BAT_AMBIENT, 1.5f, 0.4f); }
            case SENTINELA -> { // a linha de mira segue o alvo, trava e só então dispara
                Vec3 o = getEyePosition(); if (t < 22) rumo = a.getBoundingBox().getCenter().subtract(o).normalize(); if (t < 29 && t % 2 == 0) Fx.linha(l, o, o.add(rumo.scale(18)), t < 22 ? 0x5FF0D0 : 0xFF4030, t < 22 ? 16 : 34);
            }
            case PIRANHEIRA -> { if (t >= 6 && t < 11 && getBoundingBox().inflate(0.35).intersects(a.getBoundingBox()) && a.invulnerableTime <= 10) doHurtTarget(a); }
            default -> { }
        }
    }
    private void atropelar(ServerLevel l, double r, float m, double forca) { for (LivingEntity v : l.getEntitiesOfClass(LivingEntity.class, getBoundingBox().inflate(r), this::alvoValido)) if (v.invulnerableTime <= 10 && v.hurt(damageSources().mobAttack(this), dano() * m)) { Combate.empurrar(this, v, forca); playSound(SoundEvents.HOGLIN_ATTACK, 1f, 1.1f); } }

    /** O Ossado se remonta uma vez, a menos que caia por eco ou brasa. */
    @Override public void die(DamageSource s) {
        if (tipo == TipoMonstro.OSSADO && !voltou && level() instanceof ServerLevel l && !s.is(net.minecraft.tags.DamageTypeTags.BYPASSES_INVULNERABILITY)) {
            var e = br.chede.sinopartido.core.Elemento.de(s);
            if (e != tipo.fraco && e != br.chede.sinopartido.core.Elemento.BRASA) { voltou = true; setHealth(1); removeAllEffects(); iniciarGolpe(CAIDO); getNavigation().stop(); playSound(SoundEvents.SKELETON_DEATH, 1f, 0.7f); Fx.nuvem(l, ParticleTypes.POOF, position().add(0, 0.6, 0), 14, 0.4, 0.04); return; }
        }
        super.die(s);
    }
    private void levantar() {
        if (golpe() != CAIDO || !(level() instanceof ServerLevel l)) return;
        getNavigation().stop(); if (tempoGolpe > 30 && tempoGolpe % 5 == 0) Fx.nuvem(l, Fx.cor(0x5FB08A), position().add(0, 0.4, 0), 6, 0.4, 0.03);
        if (tempoGolpe >= 60) { iniciarGolpe(0); setHealth(getMaxHealth() * 0.5f); playSound(SoundEvents.SKELETON_AMBIENT, 1f, 0.5f); recarga = 10; }
    }

    private int salto = 40; private Vec3 toca = Vec3.ZERO;

    /** Toupeirão: afunda, marca o chão e emerge debaixo do alvo. */
    private void cavar(LivingEntity a) {
        ServerLevel l = (ServerLevel) level();
        if (tempoGolpe == 8) { setInvisible(true); playSound(SoundEvents.ROOTED_DIRT_PLACE, 1.3f, 0.6f); }
        if (tempoGolpe < 8 || tempoGolpe % 3 == 0 && tempoGolpe < 30) Fx.nuvem(l, new net.minecraft.core.particles.BlockParticleOption(ParticleTypes.BLOCK, net.minecraft.world.level.block.Blocks.DIRT.defaultBlockState()), position().add(0, 0.2, 0), 10, 0.4, 0.1);
        if (tempoGolpe == 16) { toca = a.position(); if (l.noCollision(this, getBoundingBox().move(toca.subtract(position())))) teleportTo(toca.x, toca.y, toca.z); }
        if (tempoGolpe >= 16 && tempoGolpe < 30 && tempoGolpe % 4 == 0) Fx.anel(l, position().add(0, 0.15, 0), 1.9, 0xFF4030, 26);
        if (tempoGolpe == 29) setInvisible(false);
    }
    private boolean enterrado() { return tipo == TipoMonstro.TOUPEIRA && golpe() != 0 && tempoGolpe >= 8 && tempoGolpe < 30; }

    /** Ceifador: some na bruma e surge atrás da vítima. */
    private boolean surgir(LivingEntity a) {
        ServerLevel l = (ServerLevel) level(); Vec3 p = a.position().subtract(Vec3.directionFromRotation(0, a.getYRot()).scale(2.4));
        if (!l.noCollision(this, getBoundingBox().move(p.subtract(position())))) return false;
        Fx.nuvem(l, ParticleTypes.LARGE_SMOKE, position().add(0, 1, 0), 24, 0.4, 0.02); teleportTo(p.x, p.y, p.z); Fx.nuvem(l, ParticleTypes.LARGE_SMOKE, p.add(0, 1, 0), 24, 0.4, 0.02);
        playSound(SoundEvents.ENDERMAN_TELEPORT, 0.8f, 0.6f); recarga = 12; return true;
    }

    @Override public boolean hurt(DamageSource s, float q) {
        if (golpe() == CAIDO && !level().isClientSide && !s.is(net.minecraft.tags.DamageTypeTags.BYPASSES_INVULNERABILITY)) { var e = br.chede.sinopartido.core.Elemento.de(s); if (e != tipo.fraco && e != br.chede.sinopartido.core.Elemento.BRASA) return false; }
        if (preso && !level().isClientSide && s.getEntity() != null) { preso = false; iniciarGolpe(0); recarga = 50; }
        if (level() instanceof ServerLevel l && s.getEntity() instanceof LivingEntity v && isAlive()) {
            if (tipo == TipoMonstro.PE_VIRADO && golpe() == 0 && random.nextInt(5) < 2) { for (int k = 0; k < 8; k++) if (randomTeleport(getX() + random.nextGaussian() * 6, getY() + random.nextInt(4) - 2, getZ() + random.nextGaussian() * 6, false)) { Fx.nuvem(l, ParticleTypes.CHERRY_LEAVES, position().add(0, 1, 0), 14, 0.4, 0.05); playSound(SoundEvents.FOX_SCREECH, 0.8f, 1.6f); return false; } }
            if (tipo == TipoMonstro.ESPELHADO && s.getDirectEntity() == v && random.nextInt(10) < 3 && surgir(v)) { Fx.nuvem(l, ParticleTypes.END_ROD, position().add(0, 1, 0), 14, 0.4, 0.1); playSound(SoundEvents.GLASS_BREAK, 0.9f, 1.5f); return false; }
        }
        if (enterrado() && !s.is(net.minecraft.tags.DamageTypeTags.BYPASSES_INVULNERABILITY)) return false;
        // a porta do Escudeiro segura golpes frontais, menos quando ele ataca ou está atordoado
        if (tipo == TipoMonstro.ESCUDEIRO && !level().isClientSide && golpe() == 0 && !hasEffect(Registros.ATORDOADO) && s.getDirectEntity() != null && !s.is(net.minecraft.tags.DamageTypeTags.BYPASSES_SHIELD)) {
            Vec3 p = s.getDirectEntity().position().subtract(position());
            if (new Vec3(p.x, 0, p.z).normalize().dot(Vec3.directionFromRotation(0, yBodyRot)) > 0.35) { playSound(SoundEvents.SHIELD_BLOCK, 1f, 0.7f); q *= 0.25f; }
        }
        return super.hurt(s, q);
    }

    @Override public void travel(Vec3 v) {
        if (tipo.nada() && isInWater()) {
            if (isControlledByLocalInstance()) {
                LivingEntity a = getTarget(); boolean caca = a != null && a.isInWater();
                if (!level().isClientSide && (golpe() == 0 || golpe() != 0 && tempoGolpe < 6)) { Vec3 p = caca ? a.getEyePosition().subtract(0, 0.4, 0) : position().add(Math.cos(tickCount * 0.04 + getId()) * 3, Math.sin(tickCount * 0.03 + getId()) * 0.6, Math.sin(tickCount * 0.04 + getId()) * 3); Vec3 q = p.subtract(position()); setDeltaMovement(getDeltaMovement().scale(0.88).add(q.normalize().scale(caca ? 0.055 : 0.02))); if (!level().getFluidState(BlockPos.containing(position().add(0, 0.6, 0))).is(net.minecraft.tags.FluidTags.WATER)) setDeltaMovement(getDeltaMovement().add(0, -0.05, 0)); }
                virar(); move(net.minecraft.world.entity.MoverType.SELF, getDeltaMovement()); setDeltaMovement(getDeltaMovement().scale(0.95));
            }
            calculateEntityAnimation(true); return;
        }
        if (!tipo.voa()) { if (tipo.nada()) setDeltaMovement(getDeltaMovement().add(onGround() ? random.nextGaussian() * 0.12 : 0, onGround() ? 0.3 : -0.08, onGround() ? random.nextGaussian() * 0.12 : 0)); super.travel(v); return; }
        if (isControlledByLocalInstance()) {
            LivingEntity a = getTarget();
            if (!level().isClientSide && (golpe() == 0 || tipo != TipoMonstro.VITRALHO && tempoGolpe < tipo.momento)) {
                double alto = tipo == TipoMonstro.ARRAIA ? 1.6 : tipo == TipoMonstro.MORCEGAL ? 3 : 2.3, raio = tipo == TipoMonstro.MORCEGAL ? 5 : tipo == TipoMonstro.ARRAIA ? 5.5 : 3.4, w = tipo == TipoMonstro.ARRAIA ? 0.045 : 0.07;
                Vec3 p = a != null ? a.position().add(Math.cos(tickCount * w + getId()) * raio, alto + Math.sin(tickCount * 0.11 + getId()) * 0.7, Math.sin(tickCount * w + getId()) * raio) : position().add(Math.cos(tickCount * 0.05) * 2, level().getBlockState(blockPosition().below(tipo == TipoMonstro.ARRAIA ? 2 : 3)).isAir() ? -0.6 : 0.3, Math.sin(tickCount * 0.05) * 2);
                Vec3 q = p.subtract(position()); setDeltaMovement(getDeltaMovement().scale(0.86).add(q.normalize().scale(Math.min(0.075, q.length() * 0.03)))); if (a == null || tipo == TipoMonstro.ARRAIA) virar();
            }
            move(net.minecraft.world.entity.MoverType.SELF, getDeltaMovement()); setDeltaMovement(getDeltaMovement().scale(0.95));
        }
        calculateEntityAnimation(true);
    }
    private void virar() { Vec3 m = getDeltaMovement(); if (m.horizontalDistance() > 0.02) { setYRot((float) Math.toDegrees(Math.atan2(-m.x, m.z))); yBodyRot = getYRot(); } }

    private Vec3 pontoImpacto() { return position().add(Vec3.directionFromRotation(0, yBodyRot).scale(2)).add(0, 0.15, 0); }

    private void acertar(LivingEntity a) {
        ServerLevel l = (ServerLevel) level();
        switch (tipo) {
            case RASTEJO -> { if (distanceTo(a) < 2.6) doHurtTarget(a); playSound(SoundEvents.SPIDER_AMBIENT, 0.7f, 1.7f); }
            case ESTILHACO -> {
                Vec3 v = a.position().subtract(position());
                setDeltaMovement(new Vec3(v.x, 0, v.z).normalize().scale(Math.min(1.25, 0.35 + v.horizontalDistance() * 0.18)).add(0, 0.38, 0));
                playSound(SoundEvents.AMETHYST_BLOCK_CHIME, 1f, 0.6f);
            }
            case LAMPARINO -> {
                Vec3 de = getEyePosition(), v = a.getEyePosition().subtract(0, 0.3, 0).subtract(de).normalize();
                Projetil.lancarDe(this, de.add(v.scale(0.7)), Projetil.ORBE, v, 0.85f, dano(), 0xFFB040);
                playSound(SoundEvents.FIRECHARGE_USE, 0.8f, 1.4f);
            }
            case FIANDEIRA -> {
                Vec3 de = getEyePosition(), v = a.getBoundingBox().getCenter().subtract(de).normalize();
                Projetil.lancarDe(this, de.add(v.scale(0.9)), Projetil.TEIA, v, 1.0f, dano() * 0.8f, 0xF0E4FF); playSound(SoundEvents.SPIDER_HURT, 0.9f, 1.4f);
            }
            case ESCUDEIRO -> { if (distanceTo(a) < 3.6 && Combate.naFrente(this, a, 0.2)) { doHurtTarget(a); Combate.empurrar(this, a, 1.0); } playSound(SoundEvents.SHIELD_BLOCK, 1f, 0.6f); }
            case VITRALHO -> { Vec3 v = a.getEyePosition().subtract(position()); setDeltaMovement(v.normalize().scale(Math.min(1.1, 0.3 + v.length() * 0.14))); playSound(SoundEvents.GLASS_HIT, 0.8f, 1.6f); }
            case CEIFADOR -> {
                Fx.corte(l, position().add(0, 1.4, 0), Vec3.directionFromRotation(0, yBodyRot), 3.4, 2.4, 0.2, 0xB48AFF); playSound(SoundEvents.PLAYER_ATTACK_SWEEP, 1f, 0.6f);
                for (LivingEntity v : l.getEntitiesOfClass(LivingEntity.class, getBoundingBox().inflate(3), this::alvoValido)) if (Combate.naFrente(this, v, -0.3) && v.hurt(damageSources().mobAttack(this), dano())) v.addEffect(new MobEffectInstance(MobEffects.BLINDNESS, 30, 0), this);
            }
            case TOUPEIRA -> {
                Fx.onda(l, position().add(0, 0.2, 0), 0.3, 0xFFB040, 34); Fx.nuvem(l, ParticleTypes.CAMPFIRE_COSY_SMOKE, position(), 12, 0.7, 0.03); playSound(SoundEvents.ROOTED_DIRT_BREAK, 1.5f, 0.5f); Combate.tremerArea(l, position(), 10, 0.4f);
                for (LivingEntity v : l.getEntitiesOfClass(LivingEntity.class, getBoundingBox().inflate(1.3), this::alvoValido)) if (v.hurt(damageSources().mobAttack(this), dano())) { v.setDeltaMovement(v.getDeltaMovement().add(0, 0.75, 0)); v.hurtMarked = true; }
            }
            case CAITETU -> playSound(SoundEvents.HOGLIN_ANGRY, 1f, 1.3f);
            case SANGUESSU -> { Vec3 v = a.getEyePosition().subtract(0, 0.5, 0).subtract(position()); setDeltaMovement(v.normalize().scale(Math.min(0.9, 0.3 + v.length() * 0.14)).add(0, 0.18, 0)); playSound(SoundEvents.SLIME_JUMP, 0.8f, 1.4f); }
            case PE_VIRADO -> { Vec3 de = getEyePosition(), v = a.getEyePosition().subtract(0, 0.3, 0).subtract(de).normalize(); for (int k = -1; k <= 1; k++) Projetil.lancarDe(this, de.add(v.scale(0.5)), Projetil.FERRAO, v.yRot(k * 0.16f), 1.1f, dano() * 0.7f, 0x8FD04A); playSound(SoundEvents.LLAMA_SPIT, 0.8f, 1.4f); }
            case OSSADO -> { if (distanceTo(a) < 3.4 && Combate.naFrente(this, a, 0.1)) { doHurtTarget(a); a.addEffect(new MobEffectInstance(MobEffects.WEAKNESS, 60, 0), this); } Fx.corte(l, position().add(0, 1.2, 0), Vec3.directionFromRotation(0, yBodyRot), 2.6, 1.8, 0.2, 0x8FE0B8); playSound(SoundEvents.PLAYER_ATTACK_SWEEP, 0.8f, 0.8f); }
            case PIRANHEIRA -> { Vec3 v = a.getBoundingBox().getCenter().subtract(position()); setDeltaMovement(v.normalize().scale(0.6)); playSound(SoundEvents.PUFFER_FISH_BLOW_UP, 0.6f, 1.6f); }
            case ARRAIA -> { Vec3 v = a.getBoundingBox().getCenter().subtract(position()); setDeltaMovement(v.normalize().scale(Math.min(1.2, 0.35 + v.length() * 0.13))); playSound(SoundEvents.PHANTOM_SWOOP, 1f, 1.3f); }
            case GELADICO -> playSound(SoundEvents.POWDER_SNOW_BREAK, 1.2f, 0.7f);
            case COGUMELARGO -> {
                Vec3 c = pontoImpacto(); Fx.onda(l, c, 0.3, 0xD8C890, 36); Combate.tremerArea(l, c, 10, 0.4f); playSound(SoundEvents.SLIME_BLOCK_FALL, 1.4f, 0.5f);
                for (LivingEntity v : l.getEntitiesOfClass(LivingEntity.class, new AABB(c, c).inflate(2.8, 2, 2.8), this::alvoValido)) if (v.hurt(damageSources().mobAttack(this), dano())) Combate.empurrar(this, v, 0.7);
                AreaEffectCloud n = new AreaEffectCloud(l, c.x, c.y, c.z); n.setOwner(this); n.setRadius(2.6f); n.setDuration(90); n.setWaitTime(8); n.setParticle(ParticleTypes.SPORE_BLOSSOM_AIR); n.addEffect(new MobEffectInstance(MobEffects.POISON, 60, 0)); l.addFreshEntity(n);
            }
            case MORCEGAL -> {
                Vec3 o = getEyePosition(), v = a.getEyePosition().subtract(o).normalize(); for (int k = 1; k < 8; k++) l.sendParticles(ParticleTypes.SONIC_BOOM, o.x + v.x * k * 1.1, o.y + v.y * k * 1.1, o.z + v.z * k * 1.1, k % 3 == 1 ? 1 : 0, 0, 0, 0, 0); Fx.linha(l, o, o.add(v.scale(8)), 0xE85A5A, 40); playSound(SoundEvents.BAT_HURT, 1.8f, 0.4f);
                if (distanceTo(a) < 9 && a.hurt(damageSources().mobAttack(this), dano())) { a.addEffect(new MobEffectInstance(MobEffects.CONFUSION, 90, 0), this); a.addEffect(new MobEffectInstance(MobEffects.MOVEMENT_SLOWDOWN, 40, 1), this); }
            }
            case ESPELHADO -> { if (distanceTo(a) < 3.4) doHurtTarget(a); for (int k = -1; k <= 1; k++) Fx.linha(l, position().add(0, 1.2 + k * 0.3, 0), a.getBoundingBox().getCenter().add(0, k * 0.3, 0), 0xD8ECFF, 10); playSound(SoundEvents.AMETHYST_BLOCK_BREAK, 1f, 1.5f); }
            case SENTINELA -> {
                Vec3 o = getEyePosition(), f = o.add(rumo.scale(18)); var b = l.clip(new net.minecraft.world.level.ClipContext(o, f, net.minecraft.world.level.ClipContext.Block.COLLIDER, net.minecraft.world.level.ClipContext.Fluid.NONE, this)).getLocation(); for (int k = 0; k < 3; k++) Fx.linha(l, o.add(0, k * 0.06 - 0.06, 0), b, 0xBFFFF0, 60); Fx.onda(l, b, 0.2, 0x5FF0D0, 20); playSound(SoundEvents.BEACON_DEACTIVATE, 1.4f, 1.8f);
                for (LivingEntity v : l.getEntitiesOfClass(LivingEntity.class, new AABB(o, b).inflate(1), this::alvoValido)) if (v.getBoundingBox().inflate(0.3).clip(o, b).isPresent()) v.hurt(damageSources().mobAttack(this), dano());
            }
            case CORNETEIRO -> {
                playSound(Registros.SOM_RUGIDO, 0.8f, 1.6f);
                Fx.onda(l, position().add(0, 1.6, 0), 0.4, 0xE3C070, 40);
                for (Criatura c : l.getEntitiesOfClass(Criatura.class, getBoundingBox().inflate(14))) { c.addEffect(new MobEffectInstance(MobEffects.MOVEMENT_SPEED, 120, 0)); c.addEffect(new MobEffectInstance(MobEffects.DAMAGE_BOOST, 120, 0)); c.heal(6); }
            }
            case BADALO -> {
                Vec3 c = pontoImpacto();
                Fx.onda(l, c, 0.35, 0xE0B050, 40); Fx.nuvem(l, ParticleTypes.CAMPFIRE_COSY_SMOKE, c, 14, 1, 0.02);
                Combate.tremerArea(l, c, 14, 0.6f);
                playSound(Registros.SOM_BADALADA, 0.8f, 0.8f);
                for (LivingEntity v : l.getEntitiesOfClass(LivingEntity.class, new AABB(c, c).inflate(3.2, 2, 3.2), this::alvoValido)) if (v.hurt(damageSources().mobAttack(this), dano())) Combate.empurrar(this, v, 1.1);
            }
        }
    }

    @Override public void aiStep() {
        super.aiStep(); levantar(); if (preso && golpe() == 0) preso = false;
        if (level().isClientSide) {
            if (tipo == TipoMonstro.LAMPARINO && random.nextInt(3) == 0) level().addParticle(ParticleTypes.SMALL_FLAME, getRandomX(0.4), getY() + 1.2, getRandomZ(0.4), 0, 0.02, 0);
            if (tipo == TipoMonstro.ESTILHACO && random.nextInt(8) == 0) level().addParticle(ParticleTypes.END_ROD, getRandomX(0.5), getRandomY(), getRandomZ(0.5), 0, 0, 0);
        } else if (tipo == TipoMonstro.LAMPARINO && getDeltaMovement().y < 0) setDeltaMovement(getDeltaMovement().multiply(1, 0.6, 1));
    }

    @Override public boolean causeFallDamage(float a, float b, DamageSource s) { return tipo != TipoMonstro.LAMPARINO && tipo != TipoMonstro.ESTILHACO && !tipo.voa() && super.causeFallDamage(a, b, s); }

    @Override public @Nullable SpawnGroupData finalizeSpawn(ServerLevelAccessor l, DifficultyInstance d, MobSpawnType m, @Nullable SpawnGroupData g) {
        SpawnGroupData r = super.finalizeSpawn(l, d, m, g);
        if (m == MobSpawnType.NATURAL) {
            Player p = l.getNearestPlayer(this, 128);
            var mundo = br.chede.sinopartido.mundo.Avesso.Destino.onde(l.getLevel()); if (p != null) definirNivel(Math.max(1, br.chede.sinopartido.core.Progresso.de(p).nivel * (mundo == null ? 2 : 3) / 3 + (mundo == null ? 0 : mundo.extra)));
        }
        return r;
    }

    public static boolean podeNascer(EntityType<? extends Monster> t, ServerLevelAccessor l, MobSpawnType m, BlockPos p, net.minecraft.util.RandomSource r) {
        return Monster.checkMonsterSpawnRules(t, l, m, p, r);
    }

    public static boolean podeNascerNaAgua(EntityType<? extends Monster> t, ServerLevelAccessor l, MobSpawnType m, BlockPos p, net.minecraft.util.RandomSource r) {
        return l.getDifficulty() != net.minecraft.world.Difficulty.PEACEFUL && l.getFluidState(p).is(net.minecraft.tags.FluidTags.WATER) && l.getFluidState(p.above()).is(net.minecraft.tags.FluidTags.WATER) && (m == MobSpawnType.SPAWNER || r.nextInt(3) == 0);
    }
    @Override public boolean checkSpawnObstruction(net.minecraft.world.level.LevelReader l) { return tipo != null && tipo.nada() ? l.isUnobstructed(this) : super.checkSpawnObstruction(l); }

    @Override protected void dropCustomDeathLoot(ServerLevel l, DamageSource s, boolean porJogador) {
        super.dropCustomDeathLoot(l, s, porJogador);
        if (!porJogador && !(s.getEntity() instanceof Companheiro)) return;
        int m = tipo == TipoMonstro.BADALO ? 3 + random.nextInt(4) : random.nextInt(3);
        if (elite() > 0) { m += 6 + nivel() / 3; spawnAtLocation(new ItemStack(Registros.ESSENCIA, 2)); if (random.nextInt(6) == 0) spawnAtLocation(new ItemStack(Registros.FERRO_CADENTE)); if (random.nextInt(8) == 0) spawnAtLocation(new ItemStack(br.chede.sinopartido.item.RunaItem.doTipo(1 + random.nextInt(4)))); }
        net.minecraft.world.item.Item ing = switch (tipo) { case CAITETU -> Registros.INGREDIENTES.get(0); case PIRANHEIRA -> Registros.INGREDIENTES.get(1); case PE_VIRADO -> Registros.INGREDIENTES.get(2); case COGUMELARGO -> Registros.INGREDIENTES.get(3); case MORCEGAL -> Registros.INGREDIENTES.get(4); case GELADICO -> Registros.INGREDIENTES.get(5); default -> null; };
        int cn = s.getEntity() instanceof net.minecraft.server.level.ServerPlayer j ? br.chede.sinopartido.core.Profissao.CACADOR.nivel(br.chede.sinopartido.core.Progresso.de(j)) : 0; if (ing != null) spawnAtLocation(new ItemStack(ing, 1 + (random.nextInt(100) < 25 + cn * 6 ? 1 : 0))); if (random.nextInt(100) < cn * 5) m += 1 + cn / 4;
        if (m > 0) spawnAtLocation(new ItemStack(Registros.DOBRAO, Math.min(64, m)));
        if (random.nextInt(3) == 0) spawnAtLocation(new ItemStack(Registros.ESSENCIA));
    }

    @Override protected @Nullable SoundEvent getAmbientSound() {
        return switch (tipo) { case RASTEJO -> SoundEvents.SILVERFISH_AMBIENT; case ESTILHACO -> SoundEvents.AMETHYST_CLUSTER_STEP; case LAMPARINO -> SoundEvents.ALLAY_AMBIENT_WITHOUT_ITEM; case CORNETEIRO -> SoundEvents.PILLAGER_AMBIENT; case BADALO -> SoundEvents.IRON_GOLEM_STEP; case FIANDEIRA -> SoundEvents.SPIDER_AMBIENT; case ESCUDEIRO -> SoundEvents.CHAIN_STEP; case VITRALHO -> SoundEvents.GLASS_STEP; case CEIFADOR -> SoundEvents.SOUL_ESCAPE.value(); case TOUPEIRA -> SoundEvents.SNIFFER_SCENTING; case CAITETU -> SoundEvents.HOGLIN_AMBIENT; case SANGUESSU -> SoundEvents.SLIME_SQUISH_SMALL; case PE_VIRADO -> SoundEvents.FOX_AMBIENT; case OSSADO -> SoundEvents.SKELETON_AMBIENT; case PIRANHEIRA -> SoundEvents.COD_FLOP; case ARRAIA -> SoundEvents.PHANTOM_AMBIENT; case GELADICO -> SoundEvents.STRAY_AMBIENT; case COGUMELARGO -> SoundEvents.PANDA_AMBIENT; case MORCEGAL -> SoundEvents.BAT_AMBIENT; case ESPELHADO -> SoundEvents.AMETHYST_BLOCK_CHIME; case SENTINELA -> SoundEvents.GRINDSTONE_USE; };
    }
    @Override protected SoundEvent getHurtSound(DamageSource d) { return switch (tipo) { case ESTILHACO, VITRALHO, ESPELHADO, GELADICO -> SoundEvents.GLASS_HIT; case BADALO, ESCUDEIRO, SENTINELA -> SoundEvents.IRON_GOLEM_HURT; case CAITETU -> SoundEvents.HOGLIN_HURT; case OSSADO -> SoundEvents.SKELETON_HURT; case MORCEGAL -> SoundEvents.BAT_HURT; case ARRAIA -> SoundEvents.PHANTOM_HURT; case SANGUESSU, COGUMELARGO -> SoundEvents.SLIME_HURT; case PE_VIRADO -> SoundEvents.FOX_HURT; case LAMPARINO -> SoundEvents.LANTERN_HIT; default -> SoundEvents.ZOMBIE_VILLAGER_HURT; }; }
    @Override protected SoundEvent getDeathSound() { return switch (tipo) { case ESTILHACO, VITRALHO, ESPELHADO, GELADICO -> SoundEvents.GLASS_BREAK; case BADALO, ESCUDEIRO, SENTINELA -> SoundEvents.IRON_GOLEM_DEATH; case CAITETU -> SoundEvents.HOGLIN_DEATH; case OSSADO -> SoundEvents.SKELETON_DEATH; case MORCEGAL -> SoundEvents.BAT_DEATH; case ARRAIA -> SoundEvents.PHANTOM_DEATH; case SANGUESSU, COGUMELARGO -> SoundEvents.SLIME_DEATH; case PE_VIRADO -> SoundEvents.FOX_DEATH; case LAMPARINO -> SoundEvents.LANTERN_BREAK; default -> SoundEvents.SILVERFISH_DEATH; }; }
    @Override public float getVoicePitch() { return super.getVoicePitch() * 0.75f; }
}
