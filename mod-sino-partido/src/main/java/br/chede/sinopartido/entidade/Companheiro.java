package br.chede.sinopartido.entidade;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.SinoPartido;
import br.chede.sinopartido.combate.Combate;
import br.chede.sinopartido.core.*;
import br.chede.sinopartido.magia.Fx;
import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.component.DataComponents;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.network.syncher.EntityDataAccessor;
import net.minecraft.network.syncher.EntityDataSerializers;
import net.minecraft.network.syncher.SynchedEntityData;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.tags.DamageTypeTags;
import net.minecraft.tags.ItemTags;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.entity.*;
import net.minecraft.world.entity.ai.attributes.AttributeModifier;
import net.minecraft.world.entity.ai.attributes.AttributeSupplier;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.ai.goal.*;
import net.minecraft.world.entity.monster.Creeper;
import net.minecraft.world.entity.monster.Enemy;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ArmorItem;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.Vec3;
import org.jetbrains.annotations.Nullable;

import java.util.EnumSet;
import java.util.Optional;
import java.util.UUID;

/**
 * Companheiro de jornada. Começa cativo numa caravana de grilhões; pago o resgate (ou vencido o
 * carcereiro) fica livre e escolhe seguir quem o soltou. Nunca morre: cai ferido e se levanta.
 */
public class Companheiro extends PathfinderMob implements Conversavel {
    public enum Papel { LAMINA, LANCA, ARCO, CURA; public String id() { return name().toLowerCase(java.util.Locale.ROOT); } }
    public static final int SEGUIR = 0, GUARDAR = 1, ESPERAR = 2;
    private static final String[][] NOMES = {
            {"Aurélio", "Benta", "Caetano", "Dalva", "Elói", "Firmina"}, {"Anauê", "Capim", "Rubra", "Sorro", "Tição", "Vereda"},
            {"Bigorna", "Cascalho", "Dorna", "Granito", "Marreta", "Quina"}, {"Anil", "Brisa", "Cobalto", "Penacho", "Rubi", "Urucum"},
            {"Aguapé", "Barranco", "Lodo", "Juncal", "Remanso", "Vazante"},
            {"Banhado", "Capinzal", "Cochilo", "Mansa", "Paina", "Serena"}, {"Agouro", "Candeia", "Madruga", "Orvalho", "Suindara", "Vigília"}, {"Abraço", "Cupinzeiro", "Garra", "Macambira", "Sertão", "Taquara"}};
    private static final EntityDataAccessor<Integer> ESPECIE = SynchedEntityData.defineId(Companheiro.class, EntityDataSerializers.INT);
    private static final EntityDataAccessor<Integer> PAPEL = SynchedEntityData.defineId(Companheiro.class, EntityDataSerializers.INT);
    private static final EntityDataAccessor<Integer> NIVEL = SynchedEntityData.defineId(Companheiro.class, EntityDataSerializers.INT);
    private static final EntityDataAccessor<Integer> VAR = SynchedEntityData.defineId(Companheiro.class, EntityDataSerializers.INT);
    private static final EntityDataAccessor<Boolean> CATIVO = SynchedEntityData.defineId(Companheiro.class, EntityDataSerializers.BOOLEAN);
    private static final EntityDataAccessor<Boolean> FERIDO = SynchedEntityData.defineId(Companheiro.class, EntityDataSerializers.BOOLEAN);
    private static final EntityDataAccessor<Optional<UUID>> DONO = SynchedEntityData.defineId(Companheiro.class, EntityDataSerializers.OPTIONAL_UUID);

    private static final EntityDataAccessor<CompoundTag> FICHA = SynchedEntityData.defineId(Companheiro.class, EntityDataSerializers.COMPOUND_TAG);
    /** Traços de personalidade: cada um muda um detalhe em combate ou na convivência. */
    public enum Traco { CORAJOSO, ERUDITO, ROBUSTO, AGIL, SORTUDO, LEAL, FEROZ, SERENO; public String id() { return name().toLowerCase(java.util.Locale.ROOT); } }
    /** Feitiços que um companheiro consegue aprender. */
    public static final java.util.Set<br.chede.sinopartido.magia.Feitico> ENSINAVEIS = java.util.EnumSet.of(br.chede.sinopartido.magia.Feitico.CHAMA, br.chede.sinopartido.magia.Feitico.AGUA_CALMA, br.chede.sinopartido.magia.Feitico.VENTO_CORTANTE, br.chede.sinopartido.magia.Feitico.RAIZ_FUNDA, br.chede.sinopartido.magia.Feitico.ONDA_FORTE,
            br.chede.sinopartido.magia.Feitico.ESTRELA_VIVA, br.chede.sinopartido.magia.Feitico.CHUVA_DE_FOGO, br.chede.sinopartido.magia.Feitico.TOQUE_DO_SINO, br.chede.sinopartido.magia.Feitico.FOME_DA_SOMBRA);
    private static final EntityDataAccessor<Integer> PERS = SynchedEntityData.defineId(Companheiro.class, EntityDataSerializers.INT);
    public @Nullable Personagem pers() { return Personagem.de(entityData.get(PERS) - 1); }
    private int recargaAssinatura = 200;
    private int[] talento = {2, 2, 2, 2}, treino = new int[4]; // força, vitalidade, destreza, espírito
    private int pontos, feiticos, recargaMagia = 60; private Traco traco = Traco.CORAJOSO; private boolean mostrando;

    private int xp, lealdade = 20, modo, tempoFerido, recargaGolpe;
    private BlockPos posto = BlockPos.ZERO;

    public Companheiro(EntityType<? extends PathfinderMob> t, Level l) {
        super(t, l);
        setPersistenceRequired();
        for (EquipmentSlot s : EquipmentSlot.values()) setDropChance(s, 0);
    }

    public static AttributeSupplier.Builder atributos() {
        return Mob.createMobAttributes().add(Attributes.MAX_HEALTH, 24).add(Attributes.MOVEMENT_SPEED, 0.31).add(Attributes.ATTACK_DAMAGE, 3).add(Attributes.FOLLOW_RANGE, 32).add(Attributes.ARMOR, 1).add(Attributes.STEP_HEIGHT, 1);
    }

    @Override protected void defineSynchedData(SynchedEntityData.Builder b) {
        super.defineSynchedData(b);
        b.define(ESPECIE, 0); b.define(PAPEL, 0); b.define(NIVEL, 1); b.define(VAR, 0); b.define(CATIVO, false); b.define(FERIDO, false); b.define(DONO, Optional.empty()); b.define(FICHA, new CompoundTag()); b.define(PERS, 0);
    }

    public Especie especie() { return Especie.de(entityData.get(ESPECIE)); }
    public Papel papel() { return Papel.values()[Math.floorMod(entityData.get(PAPEL), 4)]; }
    public int nivel() { return entityData.get(NIVEL); }
    public int variacao() { return entityData.get(VAR); }
    public boolean cativo() { return entityData.get(CATIVO); }
    public boolean ferido() { return entityData.get(FERIDO); }
    public @Nullable UUID donoId() { return entityData.get(DONO).orElse(null); }
    public @Nullable Player dono() { UUID u = donoId(); return u == null ? null : level().getPlayerByUUID(u); }
    public int resgate() { return 10 + nivel() * 5 + soma() * 3; }

    /** Fica por perto de um lugar enquanto não viaja com ninguém. */
    public void postar(BlockPos p) { modo = GUARDAR; posto = p; restrictTo(p, 5); publicar(); }

    public Companheiro encarnar(Personagem p, int nivel) {
        configurar(p.especie, p.papel, nivel, false); entityData.set(PERS, p.ordinal() + 1); entityData.set(VAR, p.var); setCustomName(p.nome()); traco = p.traco;
        for (int i = 0; i < 4; i++) talento[i] = 4 + (i == (p.papel == Papel.CURA ? 3 : p.papel == Papel.ARCO ? 2 : p.papel == Papel.LANCA ? 1 : 0) ? 2 : 0);
        atualizar(); setHealth(getMaxHealth()); publicar(); return this;
    }

    // ---------------------------------------------------------------- assinatura dos companheiros únicos
    private void assinatura(ServerPlayer j) {
        Personagem q = pers(); LivingEntity a = getTarget();
        if (q == null || a == null || --recargaAssinatura > 0 || (Progresso.de(j).assinaturas & q.bit()) == 0 || distanceToSqr(a) > 256) return;
        recargaAssinatura = 900; ServerLevel l = (ServerLevel) level(); float p = poderMagico() * (1 + alma(0) * 0.12f); Vec3 o = a.position();
        balaoAssinatura(q, j); Fx.anel(l, position().add(0, 0.2, 0), 1.6, 0xFFD98A, 40);
        switch (q) {
            case DANDARA -> { for (int k = 0; k < 4; k++) br.chede.sinopartido.magia.Agenda.em(l, 1 + k * 6, () -> { Fx.corte(l, position().add(0, 1.2, 0), getLookAngle(), 4, Math.PI, 0.1, 0xE0703A); playSound(SoundEvents.PLAYER_ATTACK_SWEEP, 1f, 0.8f); for (LivingEntity e : hostis(position(), 4.4)) { Combate.ferir(this, e, 6 * p); if (e instanceof Mob m) m.setTarget(this); } }); }
            case PIPO -> { for (int k = 0; k < 5; k++) br.chede.sinopartido.magia.Agenda.em(l, 1 + k * 16, () -> { Fx.anel(l, position().add(0, 2.6, 0), 6, 0xFFD27A, 60); for (LivingEntity e : grupo(9)) { e.heal(3 * p); e.removeEffect(net.minecraft.world.effect.MobEffects.POISON); e.removeEffect(net.minecraft.world.effect.MobEffects.BLINDNESS); } }); }
            case SAIRA -> { for (int k = 0; k < 10; k++) br.chede.sinopartido.magia.Agenda.em(l, 1 + k * 3, () -> { var h = hostis(position(), 18); if (h.isEmpty()) return; LivingEntity e = h.get(random.nextInt(h.size())); Projetil.lancar(this, Projetil.FLECHA, e.getBoundingBox().getCenter().subtract(getEyePosition()), 2.2f, 7 * p, 0xFFB0A0); playSound(SoundEvents.ARROW_SHOOT, 0.8f, 1.4f); }); }
            case CUPIM -> { for (LivingEntity e : grupo(10)) { e.addEffect(new net.minecraft.world.effect.MobEffectInstance(net.minecraft.world.effect.MobEffects.ABSORPTION, 400, 3)); Fx.coluna(l, e.position(), 2.4, 0xC8965A, 40); } playSound(SoundEvents.WOOD_PLACE, 1.4f, 0.6f); }
            case LUA -> { int k = 0; for (LivingEntity e : hostis(position(), 14)) { if (k >= 4) break; br.chede.sinopartido.magia.Agenda.em(l, 1 + k++ * 7, () -> { if (!e.isAlive()) return; Vec3 t = e.position().subtract(e.getLookAngle().multiply(1, 0, 1).scale(1.2)); if (l.noCollision(this, getBoundingBox().move(t.subtract(position())))) teleportTo(t.x, t.y, t.z); Fx.corte(l, position().add(0, 1.2, 0), e.position().subtract(position()), 2.4, 1.4, 0.4, 0x3A3A5A); Combate.ferir(this, e, 11 * p); playSound(SoundEvents.PLAYER_ATTACK_CRIT, 1f, 0.8f); }); } }
            case OTTO -> { Fx.onda(l, position().add(0, 0.4, 0), 0.8, 0x4FA8D0, 80); for (LivingEntity e : hostis(position(), 9)) { Combate.ferirMagico(this, this, e, 7 * p); Combate.empurrar(this, e, 2); } for (LivingEntity e : grupo(10)) { e.heal(8 * p); e.addEffect(new net.minecraft.world.effect.MobEffectInstance(net.minecraft.world.effect.MobEffects.REGENERATION, 160, 1)); } }
            case ZEFA -> { for (int k = 0; k < 8; k++) br.chede.sinopartido.magia.Agenda.em(l, 4 + k * 5, () -> { Vec3 q2 = o.add(random.nextGaussian() * 3, 0, random.nextGaussian() * 3), de = q2.add(1, 16, 1); Projetil.lancarDe(this, de, Projetil.COMETA, q2.subtract(de).normalize(), 1.2f, 8 * p, new int[]{0xFF6A8A, 0x8FA8FF, 0xFFE27A, 0x7AE0A0}[random.nextInt(4)]); playSound(SoundEvents.FIREWORK_ROCKET_LAUNCH, 1f, 1f); }); }
            default -> { for (LivingEntity e : hostis(position(), 12)) { e.addEffect(new net.minecraft.world.effect.MobEffectInstance(Registros.ATORDOADO, e.getMaxHealth() > 150 ? 20 : 60), this); Combate.ferirMagico(this, this, e, 8 * p); Fx.linha(l, getEyePosition(), e.getBoundingBox().getCenter(), 0x5FF0D0, 20); } j.heal(6 * p); }
        }
    }
    private java.util.List<LivingEntity> grupo(double r) { return level().getEntitiesOfClass(LivingEntity.class, getBoundingBox().inflate(r), e -> e instanceof Player || e instanceof Companheiro c && !c.cativo()); }
    private void balaoAssinatura(Personagem q, ServerPlayer j) { j.displayClientMessage(Component.literal("").append(q.nome()).append(": ").append(q.fala("assinatura")).withStyle(ChatFormatting.GOLD), true); playSound(Registros.SOM_CONJURA, 1f, 0.8f); }

    private void pedidoPessoal(ServerPlayer j, Personagem q) {
        Dados d = Progresso.de(j); Missao m = d.missaoPessoal;
        if (m == null) { if (lealdade < 40) { Conversavel.mostrar(j, this, new Fala(q.fala("cedo")).op(0, "sair")); return; } d.missaoPessoal = q.pedido(); d.pessoalDe = q.ordinal(); d.sujo = true; Conversavel.mostrar(j, this, new Fala(q.fala("pedido", j.getDisplayName()).copy().append("\n\n").append(Component.translatable("fala.sinopartido.historia_objetivo", d.missaoPessoal.texto()).withStyle(ChatFormatting.GOLD))).op(0, "aceitar")); return; }
        if (m.capitulo != 100 || d.pessoalDe != q.ordinal()) { Conversavel.mostrar(j, this, new Fala(Component.translatable("fala.sinopartido.pessoal_ocupado")).op(0, "sair")); return; }
        if (!Historia.pronta(j, m)) { Conversavel.mostrar(j, this, new Fala(Component.translatable("fala.sinopartido.historia_objetivo", m.texto())).op(0, "sair")); return; }
        if (m.entrega && !j.hasInfiniteMaterials()) Carteira.tirar(j, net.minecraft.core.registries.BuiltInRegistries.ITEM.get(net.minecraft.resources.ResourceLocation.parse(m.alvo)), m.total);
        d.missaoPessoal = null; d.assinaturas |= q.bit(); d.sujo = true; afinidade(25); Carteira.dar(j, m.moedas); Progresso.ganharXp(j, m.xp);
        Conversavel.mostrar(j, this, new Fala(q.fala("pedido.fim", j.getDisplayName()).copy().append("\n\n").append(Component.translatable("fala.sinopartido.assinatura", q.fala("assinatura")).withStyle(ChatFormatting.GOLD))).op(0, "sair"));
    }

    // ---------------------------------------------------------------- ficha
    private int alma(int no) { return dono() instanceof ServerPlayer j ? Arvore.nivel(Progresso.de(j), Arvore.ALMA, no) : 0; }
    private int soma() { int[] t = ficha().getIntArray("t"); int n = 0; for (int x : t) n += x; return n; }
    public CompoundTag ficha() { return entityData.get(FICHA); }
    /** Avaliação do talento, de D a S. */
    public String nota() { int n = soma(); return n >= 17 ? "S" : n >= 14 ? "A" : n >= 11 ? "B" : n >= 8 ? "C" : "D"; }
    public int feiticos() { return ficha().getInt("f"); }
    public boolean sabe(br.chede.sinopartido.magia.Feitico f) { return (feiticos() & f.bit()) != 0; }
    public int vagasDeFeitico() { CompoundTag f = ficha(); int[] a = f.getIntArray("a"); return Math.min(5, 1 + nivel() / 10 + (a.length == 4 ? a[3] / 5 : 0) + (f.getInt("tr") == Traco.ERUDITO.ordinal() ? 1 : 0)); }
    public float poderMagico() { return 0.7f + nivel() * 0.02f + (talento[3] + treino[3]) * 0.05f; }
    public void afinidade(int n) { lealdade = Math.min(100, lealdade + n + alma(4)); publicar(); }
    private void publicar() {
        CompoundTag f = new CompoundTag(); f.putIntArray("t", talento.clone()); f.putIntArray("a", treino.clone()); f.putInt("p", pontos); f.putInt("f", feiticos); f.putInt("tr", traco.ordinal()); f.putInt("l", lealdade); f.putInt("x", xp); f.putInt("m", modo);
        entityData.set(FICHA, f);
    }

    /** Botões da tela do companheiro, sempre conferidos aqui no servidor. */
    public boolean botao(ServerPlayer j, int b) {
        if (b >= 0 && b < 4) { if (pontos <= 0) return false; pontos--; treino[b]++; atualizar(); publicar(); return true; }
        if (b >= MenuCompanheiro.ORDEM && b < MenuCompanheiro.ORDEM + 3) { modo = b - MenuCompanheiro.ORDEM; if (modo == GUARDAR) { posto = blockPosition(); restrictTo(posto, 12); } else clearRestriction(); publicar(); return true; }
        int k = b >= MenuCompanheiro.ESQUECER ? b - MenuCompanheiro.ESQUECER : b - MenuCompanheiro.ENSINAR;
        if (k < 0 || k >= br.chede.sinopartido.magia.Feitico.values().length) return false;
        var f = br.chede.sinopartido.magia.Feitico.de(k);
        if (b >= MenuCompanheiro.ESQUECER) { feiticos &= ~f.bit(); publicar(); return true; }
        return ensinar(j, f);
    }

    private boolean ensinar(ServerPlayer j, br.chede.sinopartido.magia.Feitico f) {
        String erro = !ENSINAVEIS.contains(f) ? "nao_da" : sabe(f) ? "ja" : !Progresso.de(j).sabe(f.ordinal()) ? "voce_nao" : nivel() < f.nivel - 4 ? "nivel" : Integer.bitCount(feiticos) >= vagasDeFeitico() ? "cheio" : !j.hasInfiniteMaterials() && j.getInventory().countItem(Registros.ESSENCIA) < 3 ? "essencia" : null;
        if (erro != null) { j.displayClientMessage(Component.translatable("ensino.sinopartido." + erro, getName(), Math.max(1, f.nivel - 4)), true); return false; }
        if (!j.hasInfiniteMaterials()) Carteira.tirar(j, Registros.ESSENCIA, 3);
        aprender(f); j.displayClientMessage(Component.translatable("ensino.sinopartido.ok", getName(), f.nome()).withStyle(ChatFormatting.AQUA), false); return true;
    }
    private void aprender(br.chede.sinopartido.magia.Feitico f) { feiticos |= f.bit(); publicar(); playSound(Registros.SOM_CONJURA, 1f, 1.2f); if (level() instanceof ServerLevel l) Fx.coluna(l, position(), 2.4, f.cor, 40); }

    public void abrirFicha(ServerPlayer j) {
        publicar();
        j.openMenu(new net.fabricmc.fabric.api.screenhandler.v1.ExtendedScreenHandlerFactory<Integer>() {
            @Override public Integer getScreenOpeningData(ServerPlayer p) { return getId(); }
            @Override public Component getDisplayName() { return getName(); }
            @Override public net.minecraft.world.inventory.AbstractContainerMenu createMenu(int id, net.minecraft.world.entity.player.Inventory i, Player p) { return new MenuCompanheiro(id, i, Companheiro.this); }
        });
    }

    // ---------------------------------------------------------------- magia própria
    private java.util.List<LivingEntity> hostis(Vec3 c, double r) { return level().getEntitiesOfClass(LivingEntity.class, new net.minecraft.world.phys.AABB(c, c).inflate(r), e -> e instanceof Enemy && e.isAlive() && e.position().distanceTo(c) <= r); }

    /** Versões do companheiro para os feitiços que ele pode aprender. */
    public br.chede.sinopartido.core.Elemento ultimaEscola = br.chede.sinopartido.core.Elemento.VEIO;
    public void lancar(br.chede.sinopartido.magia.Feitico f, float p) {
        ultimaEscola = br.chede.sinopartido.core.Elemento.daEscola(f.escola);
        ServerLevel l = (ServerLevel) level(); LivingEntity a = getTarget(); Vec3 o = a != null ? a.position() : position().add(getLookAngle().scale(5)), dir = (a != null ? a.getBoundingBox().getCenter() : o).subtract(getEyePosition()).normalize();
        Fx.anel(l, position().add(0, 0.1, 0), 1.1, f.cor, 22); Fx.nuvem(l, Registros.NOTA, position().add(0, 0.5, 0), 5, 0.8, 0.02); playSound(Registros.SOM_CONJURA, 0.7f, 1.2f); swing(InteractionHand.MAIN_HAND);
        switch (f) {
            case CHAMA -> Projetil.lancar(this, Projetil.CHAMA, dir, 1.5f, 6 * p, f.cor);
            case VENTO_CORTANTE -> { for (int k = -1; k <= 1; k++) Projetil.lancar(this, Projetil.CRESCENTE, dir.yRot(k * 0.24f), 1.6f, 4 * p, f.cor); }
            case AGUA_CALMA -> { for (LivingEntity e : l.getEntitiesOfClass(LivingEntity.class, getBoundingBox().inflate(9), e -> e instanceof Player || e instanceof Companheiro c && !c.cativo())) { e.heal(5 * p); Fx.coluna(l, e.position(), 2, f.cor, 24); } }
            case RAIZ_FUNDA -> { Fx.anel(l, o.add(0, 0.2, 0), 3.5, f.cor, 40); for (LivingEntity e : hostis(o, 3.8)) { Combate.ferirMagico(this, this, e, 3 * p); e.addEffect(new net.minecraft.world.effect.MobEffectInstance(Registros.ENRAIZADO, 70), this); } }
            case ONDA_FORTE -> { Fx.onda(l, position().add(0, 0.5, 0), 0.5, f.cor, 50); for (LivingEntity e : hostis(position(), 6)) { Combate.ferirMagico(this, this, e, 5 * p); Combate.empurrar(this, e, 1.5); } }
            case ESTRELA_VIVA -> { Fx.onda(l, position().add(0, 1, 0), 0.5, f.cor, 50); for (LivingEntity e : hostis(position(), 8)) { Combate.ferirMagico(this, this, e, 6 * p); e.addEffect(new net.minecraft.world.effect.MobEffectInstance(net.minecraft.world.effect.MobEffects.WEAKNESS, 120, 1), this); } }
            case CHUVA_DE_FOGO -> { for (int k = 0; k < 5; k++) br.chede.sinopartido.magia.Agenda.em(l, 6 + k * 6, () -> { Vec3 q = o.add(random.nextGaussian() * 2, 0, random.nextGaussian() * 2), de = q.add(3, 15, 2); Projetil.lancarDe(this, de, Projetil.METEORO, q.subtract(de).normalize(), 1.1f, 7 * p, f.cor); }); }
            case TOQUE_DO_SINO -> { Fx.onda(l, position().add(0, 0.8, 0), 0.6, f.cor, 56); playSound(Registros.SOM_BADALADA, 0.8f, 1.6f); for (LivingEntity e : hostis(position(), 8)) { Combate.ferirMagico(this, this, e, 4 * p); e.addEffect(new net.minecraft.world.effect.MobEffectInstance(Registros.ATORDOADO, e.getMaxHealth() > 150 ? 15 : 45), this); } }
            case FOME_DA_SOMBRA -> { for (LivingEntity e : hostis(position(), 7)) if (Combate.ferirMagico(this, this, e, 5 * p)) { Fx.linha(l, e.getBoundingBox().getCenter(), getEyePosition(), f.cor, 16); heal(2 * p); } }
            default -> { }
        }
    }

    private void pensarMagia(@Nullable Player p) {
        if (feiticos == 0 || --recargaMagia > 0) return;
        recargaMagia = 20;
        boolean cura = sabe(br.chede.sinopartido.magia.Feitico.AGUA_CALMA) && (getHealth() < getMaxHealth() * 0.5f || p != null && p.getHealth() < p.getMaxHealth() * 0.55f && distanceToSqr(p) < 80);
        var ops = new java.util.ArrayList<br.chede.sinopartido.magia.Feitico>(); for (var f : ENSINAVEIS) if (sabe(f) && f != br.chede.sinopartido.magia.Feitico.AGUA_CALMA) ops.add(f);
        if (!cura && (getTarget() == null || ops.isEmpty() || distanceToSqr(getTarget()) > 196 || !hasLineOfSight(getTarget()))) return;
        var f = cura ? br.chede.sinopartido.magia.Feitico.AGUA_CALMA : ops.get(random.nextInt(ops.size()));
        lancar(f, poderMagico() * (1 + alma(0) * 0.12f)); recargaMagia = (int) ((110 + f.recarga / 3) * (traco == Traco.SERENO ? 0.7 : 1));
    }

    // ---------------------------------------------------------------- audição
    private int precoAqui() { return resgate(); }
    private boolean noMercado() { return !level().getEntitiesOfClass(Morador.class, getBoundingBox().inflate(20), m -> m.oficio() == Morador.Oficio.SOMBRA).isEmpty(); }

    public void audicao(ServerPlayer j) {
        Fala f = new Fala(Component.translatable("fala.sinopartido.audicao", getName(), especie().nome(), nivel(), Component.translatable("papel.sinopartido." + papel().id()), nota())).op(20, "aud_historia").op(21, "aud_ficha").op(22, "aud_demo");
        if (noMercado()) f.op(23, "aud_comprar", resgate());
        Conversavel.mostrar(j, this, f.op(0, "sair"));
    }

    /** Demonstração: três movimentos contra um alvo de luz, com os números na tela. */
    private void demonstrar(ServerPlayer j) {
        if (mostrando) return;
        mostrando = true; ServerLevel l = (ServerLevel) level(); Vec3 d = j.position().subtract(position()).multiply(1, 0, 1).normalize(), alvo = position().add(d.yRot(0.9f).scale(2.4)).add(0, 1, 0); int[] dano = {0};
        lookAt(net.minecraft.commands.arguments.EntityAnchorArgument.Anchor.EYES, alvo); if (getMainHandItem().isEmpty()) armar();
        for (int k = 0; k < 4; k++) { int kk = k; br.chede.sinopartido.magia.Agenda.em(l, 10 + k * 16, () -> {
            if (!isAlive()) return;
            swing(InteractionHand.MAIN_HAND); int n = Math.round((float) getAttributeValue(Attributes.ATTACK_DAMAGE) * (0.85f + random.nextFloat() * 0.4f) * (kk == 3 ? 1.6f : 1)); dano[0] += n;
            var fe = ENSINAVEIS.stream().filter(this::sabe).findFirst().orElse(null); int cor = kk == 3 && fe != null ? fe.cor : 0xFFE0A0;
            Fx.nuvem(l, Fx.cor(cor), alvo, 22, 0.35, 0.12); Fx.corte(l, position().add(0, 1.3, 0), alvo.subtract(position()), 2.2, 0.9, kk % 2 == 0 ? 0.4 : -0.4, cor); playSound(kk == 3 ? Registros.SOM_CONJURA : SoundEvents.PLAYER_ATTACK_SWEEP, 1f, 1f + kk * 0.1f);
            j.displayClientMessage(Component.translatable("msg.sinopartido.demo", getName(), n), true);
        }); }
        br.chede.sinopartido.magia.Agenda.em(l, 82, () -> { mostrando = false; if (cativo()) setItemSlot(EquipmentSlot.MAINHAND, ItemStack.EMPTY); if (isAlive() && j.distanceToSqr(this) < 100) Conversavel.mostrar(j, this, new Fala(Component.translatable("fala.sinopartido.demo_fim", getName(), dano[0], nota())).op(24, "aud_voltar").op(0, "sair")); });
    }

    public Companheiro configurar(Especie e, Papel p, int nivel, boolean cativo) {
        entityData.set(ESPECIE, e.ordinal()); entityData.set(PAPEL, p.ordinal()); entityData.set(NIVEL, nivel); entityData.set(VAR, random.nextInt(2)); entityData.set(CATIVO, cativo);
        int melhor = p == Papel.CURA ? 3 : p == Papel.ARCO ? 2 : p == Papel.LANCA ? 1 : 0; for (int i = 0; i < 4; i++) talento[i] = 1 + Math.max(random.nextInt(3), random.nextInt(3)) + (i == melhor ? 1 + random.nextInt(2) : 0);
        traco = Traco.values()[random.nextInt(Traco.values().length)]; feiticos = 0; var fs = ENSINAVEIS.toArray(new br.chede.sinopartido.magia.Feitico[0]);
        if (p == Papel.CURA) feiticos |= br.chede.sinopartido.magia.Feitico.AGUA_CALMA.bit(); else if (random.nextInt(5) < 2) feiticos |= fs[random.nextInt(Math.min(5, fs.length))].bit();
        pontos = Math.max(0, nivel - 1);
        String[] n = NOMES[e.ordinal()];
        setCustomName(Component.literal(n[random.nextInt(n.length)]));
        atualizar(); setHealth(getMaxHealth());
        if (!cativo) armar();
        publicar();
        return this;
    }

    private void armar() {
        if (getMainHandItem().isEmpty()) setItemSlot(EquipmentSlot.MAINHAND, new ItemStack(switch (papel()) { case LAMINA -> Items.STONE_SWORD; case LANCA -> Items.TRIDENT; case ARCO -> Items.BOW; case CURA -> Items.BLAZE_ROD; }));
    }

    private void atualizar() {
        int n = nivel() - 1;
        m(Attributes.MAX_HEALTH, "c_vida", n * 1.4 + especie().vida + (papel() == Papel.LANCA ? 8 : 0) + (talento[1] + treino[1]) * 2 + (traco == Traco.ROBUSTO ? 8 : 0), AttributeModifier.Operation.ADD_VALUE);
        m(Attributes.ATTACK_DAMAGE, "c_dano", n * 0.25 + especie().dano + (talento[0] + treino[0]) * 0.55 + (traco == Traco.FEROZ ? 1.5 : 0), AttributeModifier.Operation.ADD_VALUE);
        m(Attributes.ARMOR, "c_arm", especie().armadura + n * 0.08 + treino[1] * 0.2, AttributeModifier.Operation.ADD_VALUE);
        m(Attributes.MOVEMENT_SPEED, "c_vel", especie().velocidade + (talento[2] + treino[2]) * 0.008 + (traco == Traco.AGIL ? 0.08 : 0), AttributeModifier.Operation.ADD_MULTIPLIED_BASE);
    }

    private void m(net.minecraft.core.Holder<net.minecraft.world.entity.ai.attributes.Attribute> a, String id, double v, AttributeModifier.Operation op) {
        var i = getAttribute(a);
        if (i == null) return;
        i.removeModifier(SinoPartido.id(id));
        if (v != 0) i.addPermanentModifier(new AttributeModifier(SinoPartido.id(id), v, op));
    }

    @Override protected void registerGoals() {
        goalSelector.addGoal(0, new FloatGoal(this));
        goalSelector.addGoal(1, new Parado());
        goalSelector.addGoal(2, new Lutar());
        goalSelector.addGoal(4, new Seguir());
        goalSelector.addGoal(6, new WaterAvoidingRandomStrollGoal(this, 0.7) { @Override public boolean canUse() { return modo == GUARDAR && super.canUse(); } });
        goalSelector.addGoal(7, new LookAtPlayerGoal(this, Player.class, 8));
        goalSelector.addGoal(8, new RandomLookAroundGoal(this));
    }

    private class Parado extends Goal {
        Parado() { setFlags(EnumSet.of(Flag.MOVE, Flag.JUMP)); }
        @Override public boolean canUse() { return cativo() || ferido() || modo == ESPERAR && getTarget() == null; }
        @Override public void start() { getNavigation().stop(); }
    }

    private class Seguir extends Goal {
        int r;
        Seguir() { setFlags(EnumSet.of(Flag.MOVE, Flag.LOOK)); }
        @Override public boolean canUse() { Player p = dono(); return modo == SEGUIR && p != null && !p.isSpectator() && distanceToSqr(p) > 25; }
        @Override public boolean canContinueToUse() { Player p = dono(); return modo == SEGUIR && p != null && distanceToSqr(p) > 9; }
        @Override public void stop() { getNavigation().stop(); }
        @Override public void tick() {
            Player p = dono();
            if (p == null || --r > 0) return;
            r = 10;
            getLookControl().setLookAt(p, 10, 30);
            getNavigation().moveTo(p, distanceToSqr(p) > 100 ? 1.45 : 1.1);
        }
    }

    private class Lutar extends Goal {
        int r;
        Lutar() { setFlags(EnumSet.of(Flag.MOVE, Flag.LOOK)); }
        @Override public boolean canUse() { return !cativo() && !ferido() && getTarget() != null && getTarget().isAlive(); }
        @Override public boolean requiresUpdateEveryTick() { return true; }
        @Override public void stop() { getNavigation().stop(); setAggressive(false); }
        @Override public void tick() {
            LivingEntity a = getTarget();
            if (a == null) return;
            setAggressive(true);
            getLookControl().setLookAt(a, 30, 30);
            double d = distanceTo(a) - a.getBbWidth() / 2;
            boolean longe = papel() == Papel.ARCO || papel() == Papel.CURA;
            double alc = longe ? 13 : papel() == Papel.LANCA ? 3.4 : 2.2;
            if (recargaGolpe > 0) recargaGolpe--;
            if (d > alc * (longe ? 0.8 : 0.9) || !hasLineOfSight(a)) { if (--r <= 0) { getNavigation().moveTo(a, 1.25); r = 6; } }
            else if (longe && d < 5) { if (--r <= 0) { Vec3 f = position().add(position().subtract(a.position()).normalize().scale(5)); getNavigation().moveTo(f.x, f.y, f.z, 1.2); r = 8; } }
            else getNavigation().stop();
            if (recargaGolpe > 0 || d > alc || !hasLineOfSight(a)) return;
            swing(InteractionHand.MAIN_HAND);
            float dano = (float) getAttributeValue(Attributes.ATTACK_DAMAGE); int agil = Math.min(6, (talento[2] + treino[2]) / 4);
            switch (papel()) {
                case LAMINA -> { golpear(a); recargaGolpe = 15 - agil; }
                case LANCA -> { for (LivingEntity v : Combate.emLinha(Companheiro.this, 4, 0.7)) if (v instanceof Enemy) golpear(v); recargaGolpe = 22 - agil; }
                case ARCO -> { Vec3 v = a.getBoundingBox().getCenter().subtract(getEyePosition()); Projetil.lancar(Companheiro.this, Projetil.FLECHA, v, 1.9f, dano * 1.1f, 0xE8E0C0); playSound(SoundEvents.ARROW_SHOOT, 1f, 1.1f); recargaGolpe = 26 - agil; }
                case CURA -> { Projetil.lancar(Companheiro.this, Projetil.ORBE, a.getBoundingBox().getCenter().subtract(getEyePosition()), 1.1f, dano * 0.8f, 0x8BF0C0); recargaGolpe = 30 - agil; }
            }
        }
    }

    /** Usa sempre a arma equipada: o dano dela entra pelo atributo. */
    private void golpear(LivingEntity v) { doHurtTarget(v); if (alma(0) > 0) Combate.ferir(this, v, (float) getAttributeValue(Attributes.ATTACK_DAMAGE) * alma(0) * 0.12f); if (traco == Traco.CORAJOSO && getHealth() < getMaxHealth() * 0.4f) Combate.ferir(this, v, 3 + nivel() * 0.2f); if (traco == Traco.SORTUDO && !v.isAlive() && random.nextInt(3) == 0) spawnAtLocation(new ItemStack(Registros.DOBRAO, 1 + random.nextInt(3))); }

    @Override protected void customServerAiStep() {
        super.customServerAiStep();
        if (cativo()) { if (tickCount % 90 == 0) playSound(Registros.SOM_CORRENTE, 0.4f, 1f); return; }
        if (ferido()) {
            setTarget(null);
            if (--tempoFerido <= 0) { entityData.set(FERIDO, false); setHealth(getMaxHealth() * 0.6f); Fx.coluna((ServerLevel) level(), position(), 2, 0x8BF0C0, 30); }
            return;
        }
        Player p = dono();
        if (p != null && modo == SEGUIR && distanceToSqr(p) > 28 * 28 && p.onGround()) { teleportTo(p.getX() + random.nextDouble() - 0.5, p.getY(), p.getZ() + random.nextDouble() - 0.5); getNavigation().stop(); setTarget(null); }
        if (tickCount % 8 == 0) alvo(p);
        pensarMagia(p); if (p instanceof ServerPlayer sj) assinatura(sj);
        if (tickCount % 60 == 0 && getTarget() == null) heal((1 + nivel() * 0.1f) * (1 + alma(1) * 0.5f));
        if (papel() == Papel.CURA && tickCount % 90 == 0) {
            LivingEntity q = p != null && p.getHealth() < p.getMaxHealth() * 0.75f && distanceToSqr(p) < 144 ? p : null;
            if (q == null) for (Companheiro c : level().getEntitiesOfClass(Companheiro.class, getBoundingBox().inflate(10), c -> !c.ferido() && c.getHealth() < c.getMaxHealth() * 0.7f)) { q = c; break; }
            if (q != null) { q.heal(3 + nivel() * 0.35f); swing(InteractionHand.MAIN_HAND); Fx.linha((ServerLevel) level(), getEyePosition(), q.getEyePosition(), 0x8BF0C0, 20); Fx.coluna((ServerLevel) level(), q.position(), 2, 0x8BF0C0, 20); }
        }
    }

    private void alvo(@Nullable Player p) {
        LivingEntity a = getTarget();
        if (a != null && (!a.isAlive() || distanceToSqr(a) > 32 * 32 || p != null && modo == SEGUIR && p.distanceToSqr(a) > 24 * 24)) setTarget(a = null);
        if (a != null) return;
        if (p != null) {
            LivingEntity x = p.getLastHurtByMob(), y = p.getLastHurtMob();
            if (x != null && bom(x) && distanceToSqr(x) < 400) { setTarget(x); return; }
            if (y != null && bom(y) && p.tickCount - p.getLastHurtMobTimestamp() < 100 && distanceToSqr(y) < 400) { setTarget(y); return; }
        }
        LivingEntity z = getLastHurtByMob();
        if (z != null && bom(z)) { setTarget(z); return; }
        setTarget(level().getNearestEntity(level().getEntitiesOfClass(Mob.class, getBoundingBox().inflate(modo == GUARDAR ? 14 : 9), m -> m instanceof Enemy && !(m instanceof Creeper) && bom(m)), net.minecraft.world.entity.ai.targeting.TargetingConditions.forCombat().range(16), this, getX(), getY(), getZ()));
    }

    private boolean bom(LivingEntity v) { return v.isAlive() && v != this && !(v instanceof Player) && !(v instanceof Companheiro) && !(v instanceof Tatuacu) && !(v instanceof Morador m && m.oficio() != Morador.Oficio.CARCEREIRO) && !(v instanceof TamableAnimal t && t.isTame()); }

    // ---------------------------------------------------------------- liberdade, xp e conversa
    public void libertar(ServerPlayer j) {
        if (!cativo()) return;
        entityData.set(CATIVO, false);
        ServerLevel l = (ServerLevel) level();
        playSound(Registros.SOM_CORRENTE, 1.4f, 0.8f); playSound(SoundEvents.CHAIN_BREAK, 1.2f, 0.7f);
        Fx.onda(l, position().add(0, 1, 0), 0.25, 0xF2D35B, 36);
        Fx.nuvem(l, new net.minecraft.core.particles.ItemParticleOption(net.minecraft.core.particles.ParticleTypes.ITEM, new ItemStack(Items.CHAIN)), position().add(0, 1, 0), 24, 0.3, 0.2);
        Dados d = Progresso.de(j);
        d.libertos++; d.sujo = true;
        armar();
        // sai da jaula ao lado de quem o soltou
        teleportTo(j.getX() + 1, j.getY(), j.getZ() + 1);
        Progresso.ganharXp(j, 30);
        falar(j);
    }

    private long meus(ServerPlayer j) {
        long n = 0;
        for (ServerLevel l : j.server.getAllLevels()) n += l.getEntities(Registros.COMPANHEIRO, c -> j.getUUID().equals(c.donoId())).size();
        return n;
    }

    @Override public InteractionResult mobInteract(Player p, InteractionHand m) {
        if (m != InteractionHand.MAIN_HAND) return InteractionResult.PASS;
        if (!(p instanceof ServerPlayer j)) return InteractionResult.SUCCESS;
        ItemStack s = p.getItemInHand(m);
        if (!cativo() && j.getUUID().equals(donoId())) {
            if (s.has(DataComponents.FOOD)) {
                float cura = s.get(DataComponents.FOOD).nutrition();
                s.consume(1, p); heal(cura * 1.5f); lealdade = Math.min(100, lealdade + 2);
                playSound(SoundEvents.GENERIC_EAT, 1f, 1f); Fx.nuvem((ServerLevel) level(), net.minecraft.core.particles.ParticleTypes.HEART, position().add(0, 1.8, 0), 3, 0.3, 0);
                return InteractionResult.SUCCESS;
            }
            EquipmentSlot vaga = s.getItem() instanceof ArmorItem a ? a.getEquipmentSlot() : s.is(ItemTags.SWORDS) || s.is(ItemTags.AXES) || s.is(Items.TRIDENT) || s.is(Items.BOW) ? EquipmentSlot.MAINHAND : null;
            if (s.is(Registros.PERGAMINHO)) { // pergaminho ensina direto, sem gastar essência
                var f = br.chede.sinopartido.magia.Feitico.de(s.getOrDefault(Registros.FEITICO, 0));
                if (!ENSINAVEIS.contains(f) || sabe(f) || Integer.bitCount(feiticos) >= vagasDeFeitico()) j.displayClientMessage(Component.translatable("ensino.sinopartido." + (!ENSINAVEIS.contains(f) ? "nao_da" : sabe(f) ? "ja" : "cheio"), getName()), true);
                else { s.consume(1, p); aprender(f); j.displayClientMessage(Component.translatable("ensino.sinopartido.ok", getName(), f.nome()).withStyle(ChatFormatting.AQUA), false); }
                return InteractionResult.SUCCESS;
            }
            if (vaga != null && !(s.getItem() instanceof br.chede.sinopartido.item.ReliquiaItem)) {
                ItemStack velho = getItemBySlot(vaga).copy();
                setItemSlot(vaga, s.copyWithCount(1)); s.consume(1, p);
                if (!velho.isEmpty()) j.getInventory().placeItemBackInInventory(velho);
                playSound(SoundEvents.ARMOR_EQUIP_IRON.value(), 1f, 1f);
                return InteractionResult.SUCCESS;
            }
        }
        falar(j);
        return InteractionResult.SUCCESS;
    }

    private void falar(ServerPlayer j) {
        Fala f;
        if (cativo()) { audicao(j); return; }
        Personagem q = pers();
        if (q != null && donoId() == null) { boolean ok = q.aceita(Progresso.de(j)); Conversavel.mostrar(j, this, new Fala(q.fala(ok ? "aceita" : "ola", j.getDisplayName())).op(ok ? 1 : 0, ok ? "jornada" : "sair").op(8, "abrir_ficha_ver").op(0, "sair")); return; }
        if (donoId() == null) f = new Fala(Component.translatable("fala.sinopartido.livre", j.getDisplayName(), getName(), Component.translatable("papel.sinopartido." + papel().id()))).op(1, "jornada").op(2, "partir");
        else if (!j.getUUID().equals(donoId())) f = new Fala(Component.translatable("fala.sinopartido.de_outro"));
        else f = new Fala(Component.translatable("fala.sinopartido.companheiro", getName(), nivel(), especie().nome(), Component.translatable("papel.sinopartido." + papel().id()), (int) getHealth(), (int) getMaxHealth(), lealdade, xp, xpProximo())
                    .append("\n").append(Component.translatable("modo.sinopartido." + modo)))
                    .op(7, "abrir_ficha").op(3, "seguir").op(4, "guardar").op(5, "esperar").op(6, "despedir");
        if (q != null && j.getUUID().equals(donoId())) { if ((Progresso.de(j).assinaturas & q.bit()) == 0) f.op(9, "pessoal"); f.op(10, "papo"); }
        Conversavel.mostrar(j, this, f.op(0, "sair"));
    }

    @Override public void responder(ServerPlayer j, int o) {
        if (o == 0) { Conversavel.fechar(j); return; }
        if (cativo()) {
            switch (o) {
                case 20 -> Conversavel.mostrar(j, this, new Fala(Component.translatable("fala.sinopartido.cativo." + especie().id, getName()).append("\n\n").append(Component.translatable("traco.sinopartido." + traco.id() + ".fala"))).op(24, "aud_voltar").op(0, "sair"));
                case 21 -> { Conversavel.fechar(j); abrirFicha(j); }
                case 22 -> { Conversavel.fechar(j); demonstrar(j); }
                case 23 -> { if (!noMercado()) return; if (!Carteira.pagar(j, resgate())) { Conversavel.mostrar(j, this, new Fala(Component.translatable("fala.sinopartido.sem_dobroes", resgate())).op(24, "aud_voltar").op(0, "sair")); return; } libertar(j); }
                case 24 -> audicao(j);
                default -> Conversavel.fechar(j);
            }
            return;
        }
        if (pers() != null && o == 8) { Conversavel.fechar(j); abrirFicha(j); return; }
        if (pers() != null && donoId() == null && (o != 1 || !pers().aceita(Progresso.de(j)))) { Conversavel.fechar(j); return; }
        if (donoId() == null) {
            if (o == 1) {
                if (meus(j) >= Config.ATUAL.maximoDeCompanheiros + Arvore.nivel(Progresso.de(j), Arvore.ALMA, Arvore.APICE)) { Conversavel.mostrar(j, this, new Fala(Component.translatable("fala.sinopartido.cheio", Config.ATUAL.maximoDeCompanheiros)).op(0, "sair")); return; }
                entityData.set(DONO, Optional.of(j.getUUID())); modo = SEGUIR; clearRestriction(); if (pers() != null) { Progresso.de(j).recrutados |= pers().bit(); Progresso.de(j).sujo = true; }
                j.sendSystemMessage(Component.translatable("msg.sinopartido.companheiro", getName()).withStyle(ChatFormatting.GREEN));
                Fx.coluna((ServerLevel) level(), position(), 2, 0xF2D35B, 40);
            } else if (o == 2) { j.getInventory().placeItemBackInInventory(new ItemStack(Registros.ESTILHACO_VEIO, 6)); Progresso.reputacao(j, Reino.de(especie().ordinal() % 4), 8); Fx.nuvem((ServerLevel) level(), net.minecraft.core.particles.ParticleTypes.CLOUD, position().add(0, 1, 0), 16, 0.3, 0.05); discard(); }
            Conversavel.fechar(j);
            return;
        }
        if (!j.getUUID().equals(donoId())) return;
        switch (o) {
            case 7 -> { Conversavel.fechar(j); abrirFicha(j); return; }
            case 9 -> { if (pers() != null) pedidoPessoal(j, pers()); return; }
            case 10 -> { if (pers() != null) Conversavel.mostrar(j, this, new Fala(pers().fala("papo." + random.nextInt(3), j.getDisplayName())).op(0, "sair")); return; }
            case 3 -> modo = SEGUIR;
            case 4 -> { modo = GUARDAR; posto = blockPosition(); restrictTo(posto, 12); }
            case 5 -> modo = ESPERAR;
            case 6 -> { if (pers() != null) { Progresso.de(j).recrutados &= ~pers().bit(); Progresso.de(j).sujo = true; } for (EquipmentSlot s : EquipmentSlot.values()) { ItemStack i = getItemBySlot(s); if (!i.isEmpty()) j.getInventory().placeItemBackInInventory(i.copy()); } Fx.nuvem((ServerLevel) level(), net.minecraft.core.particles.ParticleTypes.CLOUD, position().add(0, 1, 0), 16, 0.3, 0.05); discard(); Conversavel.fechar(j); return; }
            default -> { return; }
        }
        if (modo != GUARDAR) clearRestriction();
        j.displayClientMessage(Component.translatable("modo.sinopartido." + modo), true);
        Conversavel.fechar(j);
    }

    public int xpProximo() { return 30 + nivel() * 18; }

    public void ganharXp(int q) {
        if (cativo() || donoId() == null) return;
        xp += q; if (tickCount % 5 == 0) publicar(); lealdade = Math.min(100, lealdade + (random.nextInt(4) == 0 ? 1 : 0));
        while (xp >= xpProximo() && nivel() < Dados.NIVEL_MAX) {
            xp -= xpProximo(); entityData.set(NIVEL, nivel() + 1); pontos += 2; atualizar(); setHealth(getMaxHealth());
            Fx.anel((ServerLevel) level(), position().add(0, 0.2, 0), 1, 0xF2D35B, 24); playSound(Registros.SOM_NIVEL, 0.5f, 1.3f);
            if (dono() instanceof ServerPlayer j) j.displayClientMessage(Component.translatable("msg.sinopartido.comp_subiu", getName(), nivel()), true);
        }
    }

    @Override public boolean hurt(DamageSource s, float q) {
        if (!s.is(DamageTypeTags.BYPASSES_INVULNERABILITY)) {
            if (cativo() || ferido()) return false;
            if (s.getEntity() instanceof Player p && (p.getUUID().equals(donoId()) || donoId() == null)) return false;
        }
        return super.hurt(s, q * (1 - lealdade * (traco == Traco.LEAL ? 0.0035f : 0.002f)));
    }

    @Override public void die(DamageSource s) {
        if (!level().isClientSide && !s.is(DamageTypeTags.BYPASSES_INVULNERABILITY)) {
            setHealth(1); entityData.set(FERIDO, true); tempoFerido = 20 * (45 - alma(1) * 8); setTarget(null); getNavigation().stop(); removeAllEffects();
            if (dono() instanceof ServerPlayer j) j.sendSystemMessage(Component.translatable("msg.sinopartido.ferido", getName()).withStyle(ChatFormatting.RED));
            return;
        }
        super.die(s);
    }

    @Override public boolean isDeadOrDying() { return super.isDeadOrDying(); }
    @Override public boolean isPushable() { return !cativo() && super.isPushable(); }
    @Override public boolean removeWhenFarAway(double d) { return false; }
    @Override public boolean canBeLeashed() { return false; }
    @Override public boolean causeFallDamage(float a, float b, DamageSource s) { return especie() != Especie.ARARI && super.causeFallDamage(a, b, s); }
    @Override protected int decreaseAirSupply(int ar) { return especie() == Especie.JACARIN ? ar : super.decreaseAirSupply(ar); }
    @Override protected @Nullable SoundEvent getHurtSound(DamageSource d) { return SoundEvents.PLAYER_HURT; }

    @Override public void addAdditionalSaveData(CompoundTag t) {
        super.addAdditionalSaveData(t);
        t.putInt("especie", especie().ordinal()); t.putInt("papel", papel().ordinal()); t.putInt("nivel", nivel()); t.putInt("var", variacao());
        t.putBoolean("cativo", cativo()); t.putBoolean("ferido", ferido()); t.putInt("tempoFerido", tempoFerido);
        t.putInt("xpc", xp); t.putInt("lealdade", lealdade); t.putInt("modo", modo); t.putLong("posto", posto.asLong());
        t.putIntArray("talento", talento.clone()); t.putIntArray("treino", treino.clone()); t.putInt("pontosC", pontos); t.putInt("feiticosC", feiticos); t.putInt("traco", traco.ordinal()); t.putInt("pers", entityData.get(PERS));
        if (donoId() != null) t.putUUID("dono", donoId());
    }

    @Override public void readAdditionalSaveData(CompoundTag t) {
        super.readAdditionalSaveData(t);
        entityData.set(ESPECIE, t.getInt("especie")); entityData.set(PAPEL, t.getInt("papel")); entityData.set(NIVEL, Math.max(1, t.getInt("nivel"))); entityData.set(VAR, t.getInt("var"));
        entityData.set(CATIVO, t.getBoolean("cativo")); entityData.set(FERIDO, t.getBoolean("ferido")); tempoFerido = t.getInt("tempoFerido");
        xp = t.getInt("xpc"); lealdade = t.getInt("lealdade"); modo = t.getInt("modo"); posto = BlockPos.of(t.getLong("posto"));
        entityData.set(DONO, t.hasUUID("dono") ? Optional.of(t.getUUID("dono")) : Optional.empty());
        entityData.set(PERS, t.getInt("pers"));
        if (t.contains("talento")) { talento = java.util.Arrays.copyOf(t.getIntArray("talento"), 4); treino = java.util.Arrays.copyOf(t.getIntArray("treino"), 4); pontos = t.getInt("pontosC"); feiticos = t.getInt("feiticosC"); traco = Traco.values()[Math.floorMod(t.getInt("traco"), 8)]; } else pontos = nivel() * 2;
        atualizar(); publicar();
        if (modo == GUARDAR) restrictTo(posto, 12);
    }
}
