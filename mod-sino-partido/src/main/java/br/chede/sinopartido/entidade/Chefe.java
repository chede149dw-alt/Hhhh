package br.chede.sinopartido.entidade;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.combate.Combate;
import br.chede.sinopartido.core.Dados;
import br.chede.sinopartido.core.Progresso;
import br.chede.sinopartido.item.PergaminhoItem;
import br.chede.sinopartido.item.RunaItem;
import br.chede.sinopartido.magia.Agenda;
import br.chede.sinopartido.magia.Feitico;
import br.chede.sinopartido.magia.Fx;
import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerBossEvent;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.BossEvent;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.ai.attributes.AttributeSupplier;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.ai.goal.FloatGoal;
import net.minecraft.world.entity.monster.Monster;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.levelgen.Heightmap;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;

/** Chefe com fases. Todo golpe tem preparo visível, instante de impacto e recuperação. */
public class Chefe extends Criatura {
    public enum Golpe {
        NADA(0, 0, 0), ESMAGAR(40, 22, 6), ONDA(44, 24, 14), INVESTIDA(50, 18, 22), INVOCAR(50, 26, 40), CHUVA(54, 20, 30),
        MORDIDA(26, 11, 5.5), PROJETEIS(50, 18, 28), SOPRO(64, 20, 14), MERGULHO(48, 24, 28), SALTO(46, 24, 20), RAIOS(84, 26, 24), POCAS(46, 20, 18);
        public final int duracao, impacto; public final double alcance;
        Golpe(int d, int i, double a) { duracao = d; impacto = i; alcance = a; }
    }

    public final TipoChefe tipo;
    private final ServerBossEvent barra;
    private int fase = 1, reuso;
    private Golpe ultimo = Golpe.NADA;
    private Vec3 alvoFixo = Vec3.ZERO;

    public Chefe(EntityType<? extends Monster> t, Level l, TipoChefe tipo) {
        super(t, l);
        this.tipo = tipo;
        xpReward = 80;
        barra = new ServerBossEvent(getDisplayName(), BossEvent.BossBarColor.YELLOW, BossEvent.BossBarOverlay.NOTCHED_10);
        setNoGravity(tipo.voa);
        setPersistenceRequired();
        if (!l.isClientSide) { goalSelector.addGoal(0, new FloatGoal(this)); mirar(); }
    }

    public static AttributeSupplier.Builder atributos(TipoChefe t) {
        return Monster.createMonsterAttributes().add(Attributes.MAX_HEALTH, t.vida).add(Attributes.ATTACK_DAMAGE, t.dano).add(Attributes.MOVEMENT_SPEED, t.vel).add(Attributes.FLYING_SPEED, 0.6)
                .add(Attributes.FOLLOW_RANGE, 64).add(Attributes.KNOCKBACK_RESISTANCE, 1).add(Attributes.ARMOR, 8).add(Attributes.STEP_HEIGHT, 1.6).add(Attributes.WATER_MOVEMENT_EFFICIENCY, t == TipoChefe.NAUFRAGA ? 1 : 0);
    }

    public int fase() { return fase; }

    @Override protected void customServerAiStep() {
        super.customServerAiStep();
        barra.setProgress(getHealth() / getMaxHealth());
        barra.setName(getDisplayName());
        float v = getHealth() / getMaxHealth();
        int nova = v > 0.66f ? 1 : v > 0.33f ? 2 : 3;
        if (nova > fase) virarFase(nova);
        LivingEntity a = getTarget();
        if (a == null || !a.isAlive()) { iniciarGolpe(0); if (tipo.voa) flutuar(position().add(0, Math.sin(tickCount * 0.1) * 0.3, 0), 0.05); return; }
        Golpe g = Golpe.values()[golpe()];
        if (hasEffect(Registros.ATORDOADO)) { getNavigation().stop(); if (g != Golpe.NADA && tempoGolpe < g.impacto) { iniciarGolpe(0); recarga = 25; } return; }
        if (g != Golpe.NADA) {
            getNavigation().stop();
            executar(g, tempoGolpe, a);
            if (tempoGolpe >= g.duracao) { iniciarGolpe(0); ultimo = g; recarga = (fase == 3 ? 10 : fase == 2 ? 20 : 32) + random.nextInt(14); }
            return;
        }
        getLookControl().setLookAt(a, 30, 30);
        double d = distanceTo(a);
        if (tipo.voa) {
            double ang = tickCount * 0.025;
            double r = tipo == TipoChefe.IGNAROC ? 9 : 7;
            flutuar(a.position().add(Math.cos(ang) * r, tipo == TipoChefe.IGNAROC ? 4.5 : 3.2, Math.sin(ang) * r), 0.14);
            encarar(a.position());
        } else if (--reuso <= 0) { if (d > 3) getNavigation().moveTo(a, 1.15 + fase * 0.08); reuso = 8; }
        if (--recarga <= 0) escolher(d);
    }

    private void escolher(double d) {
        java.util.List<Golpe> op = new java.util.ArrayList<>(java.util.List.of(tipo.fase1));
        if (fase >= 2) op.addAll(java.util.List.of(tipo.fase2));
        op.removeIf(g -> g == ultimo || d > g.alcance || (g == Golpe.INVESTIDA && d < 4));
        if (op.isEmpty()) { recarga = 8; ultimo = Golpe.NADA; return; }
        iniciarGolpe(op.get(random.nextInt(op.size())).ordinal());
    }

    private void virarFase(int n) {
        fase = n;
        ServerLevel l = (ServerLevel) level();
        playSound(Registros.SOM_RUGIDO, 2.5f, 0.8f - n * 0.05f);
        Fx.onda(l, position().add(0, 1, 0), 0.8, tipo.cor2, 80); Fx.nuvem(l, Fx.cor(tipo.cor2), getBoundingBox().getCenter(), 120, 2, 0.2);
        Combate.tremerArea(l, position(), 40, 1f);
        for (LivingEntity v : alvos(position(), 8)) Combate.empurrar(this, v, 1.6);
        addEffect(new MobEffectInstance(MobEffects.MOVEMENT_SPEED, 20 * 600, n - 2));
        barra.setColor(n == 3 ? BossEvent.BossBarColor.RED : BossEvent.BossBarColor.PINK);
        for (ServerPlayer j : l.players()) if (j.distanceToSqr(this) < 64 * 64) j.displayClientMessage(Component.translatable("chefe.sinopartido." + tipo.id + ".fase" + n).withStyle(ChatFormatting.RED), false);
    }

    private java.util.List<LivingEntity> alvos(Vec3 c, double r) {
        return level().getEntitiesOfClass(LivingEntity.class, new AABB(c, c).inflate(r), e -> alvoValido(e) && e.getBoundingBox().distanceToSqr(c) < r * r);
    }

    private void bater(LivingEntity v, float mult, double empurra) {
        if (v.hurt(damageSources().mobAttack(this), dano() * mult) && empurra > 0) Combate.empurrar(this, v, empurra);
    }

    private Vec3 frente() { return Vec3.directionFromRotation(0, yBodyRot); }
    private void encarar(Vec3 p) { float y = (float) Math.toDegrees(Math.atan2(-(p.x - getX()), p.z - getZ())); setYRot(net.minecraft.util.Mth.approachDegrees(getYRot(), y, 12)); yBodyRot = getYRot(); yHeadRot = getYRot(); }
    private void flutuar(Vec3 p, double f) { Vec3 v = p.subtract(position()); double m = Math.min(1, v.length() / 4) * (0.35 + fase * 0.05); setDeltaMovement(getDeltaMovement().scale(1 - f).add(v.normalize().scale(m * f * 2))); }
    private Vec3 chao(Vec3 p) {
        // debaixo da terra o mapa de altura não serve: procura o piso logo abaixo
        BlockPos o = BlockPos.containing(p.add(0, 0.5, 0)); if (!level().canSeeSky(o)) { for (int k = 0; k < 14; k++) if (level().getBlockState(o.below(k + 1)).isSolid()) return new Vec3(p.x, o.getY() - k, p.z); return p; }
        BlockPos b = level().getHeightmapPos(Heightmap.Types.MOTION_BLOCKING_NO_LEAVES, BlockPos.containing(p)); return new Vec3(p.x, Math.abs(b.getY() - p.y) < 12 ? b.getY() : p.y, p.z); }

    private void executar(Golpe g, int t, LivingEntity a) {
        ServerLevel l = (ServerLevel) level();
        boolean preparo = t < g.impacto;
        if (preparo && g != Golpe.INVESTIDA || g == Golpe.INVESTIDA && t < g.impacto - 4) encarar(a.position());
        if (tipo.voa && g != Golpe.MERGULHO && g != Golpe.SALTO) flutuar(new Vec3(getX(), g == Golpe.MORDIDA ? a.getY() + 0.5 : Math.max(getY(), a.getY() + 2.5), getZ()), 0.12);
        switch (g) {
            case ESMAGAR -> {
                if (t == 2) alvoFixo = position().add(frente().scale(3.4)).add(0, 0.15, 0);
                if (preparo && t % 5 == 2) Fx.anel(l, alvoFixo, 4, 0xFF4030, 44);
                if (t == g.impacto) {
                    impacto(l, alvoFixo, 4.2, 1.35f);
                    playSound(Registros.SOM_BADALADA, 1.6f, 0.7f);
                }
            }
            case ONDA -> { // pule para escapar
                if (preparo && t % 6 == 1) Fx.anel(l, position().add(0, 0.2, 0), 2 + t * 0.12, 0xFFC040, 40);
                if (t == g.impacto) { Combate.tremerArea(l, position(), 24, 0.9f); playSound(SoundEvents.GENERIC_EXPLODE.value(), 1.4f, 0.6f); }
                if (t >= g.impacto && t < g.impacto + 16) {
                    double r = (t - g.impacto) * 0.95 + 1.5;
                    Fx.anel(l, position().add(0, 0.25, 0), r, tipo.cor2, (int) (r * 10) + 12);
                    for (LivingEntity v : alvos(position(), r + 1)) { double h = v.position().subtract(position()).horizontalDistance(); if (Math.abs(h - r) < 1.1 && v.onGround()) { bater(v, 0.9f, 0.6); v.setDeltaMovement(v.getDeltaMovement().add(0, 0.45, 0)); } }
                }
            }
            case INVESTIDA -> {
                if (t == g.impacto - 4) { alvoFixo = a.position().subtract(position()).multiply(1, 0, 1).normalize(); playSound(Registros.SOM_RUGIDO, 1.5f, 1.1f); }
                if (t == g.impacto - 3) Fx.linha(l, position().add(0, 0.3, 0), position().add(alvoFixo.scale(18)).add(0, 0.3, 0), 0xFF4030, 60);
                if (t >= g.impacto && t < g.impacto + 18) {
                    setDeltaMovement(alvoFixo.x * 0.95, getDeltaMovement().y, alvoFixo.z * 0.95); hasImpulse = true;
                    Fx.nuvem(l, ParticleTypes.CAMPFIRE_COSY_SMOKE, position().add(0, 0.3, 0), 4, 0.8, 0.02);
                    for (LivingEntity v : level().getEntitiesOfClass(LivingEntity.class, getBoundingBox().inflate(0.8), this::alvoValido)) if (v.invulnerableTime <= 10) bater(v, 1.2f, 1.6);
                }
            }
            case INVOCAR -> {
                if (preparo && t % 4 == 0) Fx.coluna(l, position(), getBbHeight(), tipo.cor2, 24);
                if (t == g.impacto) {
                    playSound(Registros.SOM_FENDA, 1.4f, 1f);
                    int n = 2 + fase;
                    TipoMonstro m = tipo.lacaio(random);
                    if (l.getEntitiesOfClass(Monstro.class, getBoundingBox().inflate(30)).size() < 12) for (int i = 0; i < n; i++) {
                        double an = i * Math.PI * 2 / n; Vec3 p = chao(position().add(Math.cos(an) * 4, 0, Math.sin(an) * 4));
                        Monstro e = Registros.MONSTROS.get(m).create(l);
                        if (e == null) continue;
                        e.moveTo(p.x, p.y, p.z, random.nextFloat() * 360, 0); e.definirNivel(Math.max(1, nivel() / 2)); e.setTarget(a);
                        l.addFreshEntity(e); Fx.coluna(l, p, 2, tipo.cor2, 24);
                    }
                }
            }
            case CHUVA -> {
                if (t >= 8 && t < 8 + 6 * (3 + fase) && (t - 8) % 6 == 0) {
                    java.util.List<LivingEntity> v = alvos(position(), 30);
                    LivingEntity q = v.isEmpty() ? a : v.get(random.nextInt(v.size()));
                    Vec3 p = chao(q.position().add(q.getDeltaMovement().multiply(8, 0, 8)).add(random.nextGaussian(), 0, random.nextGaussian())).add(0, 0.15, 0);
                    for (int k = 0; k < 4; k++) Agenda.em(l, 1 + k * 5, () -> Fx.anel(l, p, 2.4, 0xFF4030, 28));
                    Agenda.em(l, 22, () -> { if (isAlive()) { Fx.coluna(l, p, 8, tipo.cor2, 60); impacto(l, p, 2.6, 0.9f); } });
                }
            }
            case MORDIDA -> {
                if (t == g.impacto - 2) { Vec3 v = a.position().add(0, tipo.voa ? 0.5 : 0, 0).subtract(position()); setDeltaMovement(v.normalize().scale(Math.min(1.1, v.length() * 0.28))); }
                if (t == g.impacto + 1) { playSound(SoundEvents.EVOKER_FANGS_ATTACK, 1.4f, 0.6f); for (LivingEntity v : level().getEntitiesOfClass(LivingEntity.class, getBoundingBox().inflate(1.6), this::alvoValido)) { bater(v, 1.1f, 0.6); if (tipo != TipoChefe.IGNAROC) v.addEffect(new MobEffectInstance(MobEffects.POISON, 80, 0), this); } }
            }
            case PROJETEIS -> {
                if (preparo && t % 4 == 0) Fx.nuvem(l, Fx.cor(tipo.cor2), getEyePosition(), 14, 0.8, 0.02);
                int salvas = 2 + fase;
                if (t >= g.impacto && (t - g.impacto) % 7 == 0 && (t - g.impacto) / 7 < salvas) {
                    playSound(tipo == TipoChefe.ZUARANA ? SoundEvents.BEE_STING : SoundEvents.EVOKER_CAST_SPELL, 1.4f, 0.8f);
                    Vec3 de = getEyePosition().add(frente().scale(getBbWidth() * 0.5)), v = a.getEyePosition().subtract(0, 0.5, 0).subtract(de).normalize();
                    for (int k = -2; k <= 2; k++) Projetil.lancarDe(this, de, tipo == TipoChefe.ZUARANA ? Projetil.FERRAO : Projetil.ORBE, v.yRot(k * 0.2f), 0.95f, dano() * 0.55f, tipo.cor2);
                }
            }
            case SOPRO -> {
                if (preparo && t % 3 == 0) Fx.nuvem(l, Fx.cor(tipo.cor2), getEyePosition().add(frente().scale(getBbWidth() * 0.6)), 10, 0.4, 0.02);
                if (t == g.impacto) playSound(Registros.SOM_RUGIDO, 2f, 0.7f);
                if (t >= g.impacto && t < g.impacto + 34) {
                    Vec3 boca = getEyePosition().add(frente().scale(getBbWidth() * 0.6));
                    if (t % 3 == 0) encarar(a.position());
                    Vec3 dir = new Vec3(frente().x, Math.clamp((a.getEyeY() - boca.y) / Math.max(3, distanceTo(a)), -0.9, 0.5), frente().z).normalize();
                    for (int k = 0; k < 9; k++) { Vec3 e = dir.add(random.nextGaussian() * 0.12, random.nextGaussian() * 0.08, random.nextGaussian() * 0.12).scale(0.9); Fx.uma(l, k % 3 == 0 ? (tipo == TipoChefe.BOIUNA ? ParticleTypes.SNEEZE : ParticleTypes.SOUL_FIRE_FLAME) : Fx.cor(tipo.cor2), boca, e); }
                    if (t % 5 == 0) for (LivingEntity v : alvos(boca, 13)) { Vec3 p = v.getBoundingBox().getCenter().subtract(boca); if (p.normalize().dot(dir) > 0.86 && hasLineOfSight(v)) { bater(v, 0.45f, 0); if (tipo == TipoChefe.BOIUNA) v.addEffect(new MobEffectInstance(MobEffects.POISON, 60, 1), this); else v.igniteForSeconds(3); } }
                }
            }
            case MERGULHO -> {
                if (t == 1) playSound(tipo == TipoChefe.IGNAROC ? Registros.SOM_RUGIDO : SoundEvents.BEE_LOOP_AGGRESSIVE, 1.6f, 1.2f);
                if (preparo) { flutuar(new Vec3(getX(), a.getY() + 9, getZ()), 0.25); if (t == g.impacto - 9) alvoFixo = chao(a.position()).add(0, 0.15, 0); if (t >= g.impacto - 9 && t % 3 == 0) Fx.anel(l, alvoFixo, 4.4, 0xFF4030, 46); }
                else if (t < g.impacto + 12) {
                    Vec3 v = alvoFixo.subtract(position());
                    setDeltaMovement(v.normalize().scale(Math.min(1.7, v.length())));
                    if (v.length() < 1.8) { impacto(l, alvoFixo, 4.6, 1.3f); tempoGolpe = g.impacto + 12; }
                } else setDeltaMovement(getDeltaMovement().multiply(0.6, 0.6, 0.6).add(0, 0.05, 0));
            }
            case SALTO -> { // some do chão e cai onde o círculo fechar
                if (t == 6) playSound(SoundEvents.GOAT_LONG_JUMP, 1.6f, 0.5f);
                if (t == 8) setDeltaMovement(getDeltaMovement().add(0, tipo.voa ? 0.6 : 1.05, 0));
                if (t == 12) alvoFixo = chao(a.position()).add(0, 0.15, 0);
                if (t >= 12 && t < g.impacto) { if (t % 3 == 0) Fx.anel(l, alvoFixo, 5 - (t - 12) * 0.12, 0xFF4030, 48); Vec3 v = alvoFixo.subtract(position()); setDeltaMovement(v.x * 0.22, t < 19 ? Math.max(getDeltaMovement().y, -0.1) : -1.3, v.z * 0.22); }
                if (t == g.impacto) { teleportTo(alvoFixo.x, alvoFixo.y, alvoFixo.z); setDeltaMovement(Vec3.ZERO); impacto(l, alvoFixo, 4.8, 1.3f); }
            }
            case RAIOS -> { // cruz de luz que gira devagar; ande junto com ela
                double w = (t - g.impacto) * (0.022 + fase * 0.004); Vec3 c = chao(position()).add(0, 0.7, 0); int n = 3 + (fase > 1 ? 1 : 0);
                if (t % 2 == 0) for (int k = 0; k < n; k++) { double an = k * 6.2832 / n + (preparo ? 0 : w); Fx.linha(l, c, c.add(Math.cos(an) * 13, 0, Math.sin(an) * 13), preparo ? 0xFF4030 : tipo.cor2, preparo ? 16 : 34); }
                if (t == g.impacto) playSound(SoundEvents.BEACON_ACTIVATE, 2f, 1.6f);
                if (!preparo && t < g.duracao - 6 && t % 4 == 0) for (LivingEntity v : alvos(c, 13.5)) { Vec3 q = v.position().subtract(c); double an = Math.atan2(q.z, q.x), dist = q.horizontalDistance(); if (q.y > 1.6 || dist < 0.6) continue; for (int k = 0; k < n; k++) { double e = net.minecraft.util.Mth.wrapDegrees(Math.toDegrees(an - k * 6.2832 / n - w)); if (Math.abs(Math.toRadians(e)) * dist < 0.75 && Math.abs(e) < 60 && v.invulnerableTime <= 10) { bater(v, 0.6f, 0.3); break; } } }
            }
            case POCAS -> { // três poças que ficam no chão
                if (t == 4) { for (int k = 0; k < 2 + fase; k++) { Vec3 p = chao(k == 0 ? a.position() : a.position().add(random.nextGaussian() * 4, 0, random.nextGaussian() * 4)).add(0, 0.12, 0); for (int q = 0; q < 4; q++) Agenda.em(l, 1 + q * 4, () -> Fx.anel(l, p, 2.4, 0xFF4030, 26));
                    for (int q = 0; q < 14; q++) { int qq = q; Agenda.em(l, 18 + q * 8, () -> { if (!isAlive()) return; Fx.nuvem(l, tipo == TipoChefe.FORNALHA ? ParticleTypes.FLAME : Fx.cor(tipo.cor2), p, 14, 1.1, 0.01); if (qq % 2 == 0) for (LivingEntity v : alvos(p, 2.3)) { bater(v, 0.35f, 0); if (tipo == TipoChefe.FORNALHA) v.igniteForSeconds(2); else v.addEffect(new MobEffectInstance(MobEffects.MOVEMENT_SLOWDOWN, 40, 1), this); } }); } } }
                if (t == g.impacto) playSound(tipo == TipoChefe.FORNALHA ? SoundEvents.LAVA_POP : SoundEvents.SLIME_BLOCK_PLACE, 1.6f, 0.6f);
            }
            default -> { }
        }
    }

    private void impacto(ServerLevel l, Vec3 c, double r, float mult) {
        Fx.onda(l, c, 0.4, tipo.cor2, 50); Fx.nuvem(l, ParticleTypes.CAMPFIRE_COSY_SMOKE, c, 20, r * 0.35, 0.03); Fx.nuvem(l, ParticleTypes.EXPLOSION, c, 3, 0.8, 0);
        l.playSound(null, c.x, c.y, c.z, SoundEvents.GENERIC_EXPLODE.value(), getSoundSource(), 1f, 0.8f);
        Combate.tremerArea(l, c, 24, 0.9f);
        for (LivingEntity v : alvos(c, r)) bater(v, mult, 1.1);
    }

    @Override public void travel(Vec3 v) {
        if (!tipo.voa) { super.travel(v); return; }
        if (isControlledByLocalInstance()) { move(net.minecraft.world.entity.MoverType.SELF, getDeltaMovement()); setDeltaMovement(getDeltaMovement().scale(0.94)); }
        calculateEntityAnimation(true);
    }

    @Override public void die(DamageSource s) {
        super.die(s);
        if (!(level() instanceof ServerLevel l)) return;
        Combate.tremerArea(l, position(), 50, 1.2f);
        Fx.nuvem(l, Fx.cor(tipo.cor2), getBoundingBox().getCenter(), 200, 2.5, 0.25); Fx.onda(l, position().add(0, 1, 0), 1, 0xFFF0B0, 90);
        for (ServerPlayer j : l.players()) if (j.distanceToSqr(this) < 80 * 80) {
            Dados d = Progresso.de(j);
            if (!d.temJuramento()) continue;
            boolean novo = (d.fragmentos & (1 << tipo.ordinal())) == 0;
            d.fragmentos |= 1 << tipo.ordinal(); d.sujo = true;
            j.getInventory().placeItemBackInInventory(new ItemStack(Registros.FRAGMENTO));
            j.sendSystemMessage(Component.translatable(tipo == TipoChefe.MAPINGUARI ? "msg.sinopartido.tita" : tipo.ordinal() >= TipoChefe.ARAUTOS ? "msg.sinopartido.tombou" : novo ? "msg.sinopartido.chefe_novo" : "msg.sinopartido.chefe", getName(), Integer.bitCount(d.fragmentos & 15)).withStyle(ChatFormatting.GOLD));
            if (novo && Integer.bitCount(d.fragmentos & 15) == 4 && tipo.ordinal() < TipoChefe.ARAUTOS) j.sendSystemMessage(Component.translatable("msg.sinopartido.final").withStyle(ChatFormatting.AQUA));
        }
    }

    @Override protected void dropCustomDeathLoot(ServerLevel l, DamageSource s, boolean p) {
        super.dropCustomDeathLoot(l, s, p); if (tipo == TipoChefe.REVERSO) spawnAtLocation(new ItemStack(Registros.TALISMAS.get(4))); if (tipo == TipoChefe.NAUFRAGA) spawnAtLocation(new ItemStack(Registros.TALISMAS.get(5)));
        spawnAtLocation(new ItemStack(Registros.DOBRAO, 30 + random.nextInt(25)));
        spawnAtLocation(new ItemStack(Registros.LINGOTE_SONANTE, 4 + random.nextInt(4)));
        spawnAtLocation(new ItemStack(RunaItem.doTipo(tipo == TipoChefe.VORGRUN ? 1 : tipo == TipoChefe.BOIUNA ? 2 : tipo == TipoChefe.ZUARANA ? 3 : 4)));
        spawnAtLocation(new ItemStack(Registros.FERRO_CADENTE, tipo == TipoChefe.MAPINGUARI ? 6 : 2)); if (tipo == TipoChefe.MAPINGUARI) spawnAtLocation(new ItemStack(Registros.COROA, 6));
        spawnAtLocation(PergaminhoItem.de(switch (tipo) { case VORGRUN -> Feitico.TOQUE_DO_SINO; case BOIUNA -> Feitico.FOME_DA_SOMBRA; case ZUARANA -> Feitico.PULSO_DO_MUNDO; default -> Feitico.DRAGAO_ANTIGO; }));
    }

    @Override public boolean canBeAffected(MobEffectInstance e) { return !e.is(MobEffects.POISON) && !e.is(MobEffects.WITHER) && !e.is(MobEffects.LEVITATION) && super.canBeAffected(e); }
    @Override public boolean causeFallDamage(float a, float b, DamageSource s) { return false; }
    @Override public boolean canChangeDimensions(Level a, Level b) { return false; }
    @Override protected boolean canRide(net.minecraft.world.entity.Entity e) { return false; }
    @Override public void startSeenByPlayer(ServerPlayer j) { super.startSeenByPlayer(j); barra.addPlayer(j); }
    @Override public void stopSeenByPlayer(ServerPlayer j) { super.stopSeenByPlayer(j); barra.removePlayer(j); }
    @Override public void readAdditionalSaveData(CompoundTag t) { super.readAdditionalSaveData(t); setNoGravity(tipo.voa); fase = Math.max(1, t.getInt("fase")); }
    @Override public void addAdditionalSaveData(CompoundTag t) { super.addAdditionalSaveData(t); t.putInt("fase", fase); }
    @Override protected SoundEvent getAmbientSound() { return Registros.SOM_RUGIDO; }
    @Override public int getAmbientSoundInterval() { return 220; }
    @Override protected SoundEvent getHurtSound(DamageSource d) { return tipo == TipoChefe.VORGRUN ? SoundEvents.IRON_GOLEM_HURT : SoundEvents.RAVAGER_HURT; }
    @Override protected SoundEvent getDeathSound() { return Registros.SOM_RUGIDO; }
    @Override protected float getSoundVolume() { return 1.6f; }
}
