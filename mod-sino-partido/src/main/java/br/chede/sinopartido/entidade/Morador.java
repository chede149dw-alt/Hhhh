package br.chede.sinopartido.entidade;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.core.*;
import br.chede.sinopartido.item.PergaminhoItem;
import br.chede.sinopartido.magia.Feitico;
import br.chede.sinopartido.magia.Fx;
import net.minecraft.ChatFormatting;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.network.syncher.EntityDataAccessor;
import net.minecraft.network.syncher.EntityDataSerializers;
import net.minecraft.network.syncher.SynchedEntityData;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.entity.*;
import net.minecraft.world.entity.ai.attributes.AttributeSupplier;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.ai.goal.*;
import net.minecraft.world.entity.ai.goal.target.HurtByTargetGoal;
import net.minecraft.world.entity.ai.goal.target.NearestAttackableTargetGoal;
import net.minecraft.world.entity.monster.Monster;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.item.trading.ItemCost;
import net.minecraft.world.item.trading.Merchant;
import net.minecraft.world.item.trading.MerchantOffer;
import net.minecraft.world.item.trading.MerchantOffers;
import net.minecraft.world.level.Level;
import org.jetbrains.annotations.Nullable;

import java.util.List;
import java.util.Optional;

/** Gente dos reinos: reis, artesãos, guardas, a guilda e o carcereiro das caravanas. */
public class Morador extends PathfinderMob implements Merchant, Conversavel {
    public enum Oficio { CIDADAO, FERREIRO, MAGO, MERCADOR, GUILDA, REI, GUARDA, ESTALAJADEIRO, CARCEREIRO;
        public String id() { return name().toLowerCase(java.util.Locale.ROOT); } }

    private static final EntityDataAccessor<Integer> OFICIO = SynchedEntityData.defineId(Morador.class, EntityDataSerializers.INT);
    private static final EntityDataAccessor<Integer> POVO = SynchedEntityData.defineId(Morador.class, EntityDataSerializers.INT);
    private static final EntityDataAccessor<Integer> REINO = SynchedEntityData.defineId(Morador.class, EntityDataSerializers.INT);
    private static final EntityDataAccessor<Integer> VAR = SynchedEntityData.defineId(Morador.class, EntityDataSerializers.INT);
    private @Nullable Player cliente;
    private @Nullable MerchantOffers ofertas;
    private long reabastece;

    public Morador(EntityType<? extends PathfinderMob> t, Level l) { super(t, l); setPersistenceRequired(); }

    public static AttributeSupplier.Builder atributos() {
        return Mob.createMobAttributes().add(Attributes.MAX_HEALTH, 30).add(Attributes.MOVEMENT_SPEED, 0.27).add(Attributes.ATTACK_DAMAGE, 5).add(Attributes.FOLLOW_RANGE, 24).add(Attributes.STEP_HEIGHT, 1);
    }

    @Override protected void defineSynchedData(SynchedEntityData.Builder b) { super.defineSynchedData(b); b.define(OFICIO, 0); b.define(POVO, 0); b.define(REINO, 0); b.define(VAR, 0); }

    public Oficio oficio() { return Oficio.values()[Math.floorMod(entityData.get(OFICIO), Oficio.values().length)]; }
    public Especie povo() { return Especie.de(entityData.get(POVO)); }
    public Reino reino() { return Reino.de(entityData.get(REINO)); }
    public int variacao() { return entityData.get(VAR); }

    public Morador configurar(Oficio o, Especie e, Reino r, int var) {
        entityData.set(OFICIO, o.ordinal()); entityData.set(POVO, e.ordinal()); entityData.set(REINO, r.ordinal()); entityData.set(VAR, Math.floorMod(var, 2));
        if (o == Oficio.GUARDA || o == Oficio.CARCEREIRO) {
            getAttribute(Attributes.MAX_HEALTH).setBaseValue(o == Oficio.GUARDA ? 50 : 70);
            getAttribute(Attributes.ATTACK_DAMAGE).setBaseValue(o == Oficio.GUARDA ? 8 : 7);
            setHealth(getMaxHealth());
            setItemSlot(EquipmentSlot.MAINHAND, new ItemStack(o == Oficio.GUARDA ? Items.IRON_SWORD : Items.IRON_AXE));
            setDropChance(EquipmentSlot.MAINHAND, 0);
        }
        return this;
    }

    @Override protected Component getTypeName() { return Component.translatable("oficio.sinopartido." + oficio().id()); }

    @Override protected void registerGoals() {
        goalSelector.addGoal(0, new FloatGoal(this));
        goalSelector.addGoal(1, new AvoidEntityGoal<>(this, Monster.class, 8, 1.1, 1.4) { @Override public boolean canUse() { return !lutador() && super.canUse(); } });
        goalSelector.addGoal(2, new MeleeAttackGoal(this, 1.25, true) { @Override public boolean canUse() { return lutador() && super.canUse(); } });
        goalSelector.addGoal(3, new MoveTowardsRestrictionGoal(this, 0.9));
        goalSelector.addGoal(5, new WaterAvoidingRandomStrollGoal(this, 0.7) { @Override public boolean canUse() { return cliente == null && super.canUse(); } });
        goalSelector.addGoal(6, new LookAtPlayerGoal(this, Player.class, 7));
        goalSelector.addGoal(7, new RandomLookAroundGoal(this));
        targetSelector.addGoal(1, new HurtByTargetGoal(this, Morador.class) { @Override public boolean canUse() { return lutador() && super.canUse(); } }.setAlertOthers());
        targetSelector.addGoal(2, new NearestAttackableTargetGoal<>(this, Mob.class, 5, true, false, e -> oficio() == Oficio.GUARDA && e instanceof net.minecraft.world.entity.monster.Enemy && !(e instanceof net.minecraft.world.entity.monster.Creeper)));
    }

    private boolean lutador() { return oficio() == Oficio.GUARDA || oficio() == Oficio.CARCEREIRO; }

    // ---------------------------------------------------------------- conversa
    @Override public InteractionResult mobInteract(Player p, InteractionHand m) {
        if (m != InteractionHand.MAIN_HAND || p.isSecondaryUseActive()) return InteractionResult.PASS;
        if (p instanceof ServerPlayer j && getTarget() != p) { getLookControl().setLookAt(p); getNavigation().stop(); falar(j); }
        return InteractionResult.sidedSuccess(level().isClientSide);
    }

    private void falar(ServerPlayer j) {
        Dados d = Progresso.de(j);
        int rep = d.reputacao[reino().ordinal()];
        Oficio o = oficio();
        if (rep <= -50 && o != Oficio.CARCEREIRO) { Conversavel.mostrar(j, this, new Fala(Component.translatable("fala.sinopartido.malvisto", reino().nome())).op(0, "sair")); return; }
        Fala f = new Fala(Component.translatable("fala.sinopartido." + o.id() + "." + (o == Oficio.CIDADAO ? Math.floorMod(getId(), 6) : 0), j.getDisplayName(), reino().nome()));
        switch (o) {
            case FERREIRO, MAGO, MERCADOR -> f.op(1, "negociar");
            case ESTALAJADEIRO -> f.op(1, "negociar").op(2, "descansar", 4);
            case GUILDA -> {
                if (d.missao == null) f.op(3, "pedir_missao");
                else { f = new Fala(Component.translatable("fala.sinopartido.guilda.ativa", d.missao.texto(), d.missao.entrega ? contar(j, d.missao.alvo) : d.missao.feito, d.missao.total)); f.op(4, "entregar_missao").op(5, "abandonar_missao"); }
                f.op(1, "negociar");
            }
            case REI -> {
                f = new Fala(Component.translatable("fala.sinopartido.rei." + reino().id, j.getDisplayName()).append("\n\n").append(Component.translatable("fala.sinopartido.rei.rep", rep)));
                f.op(6, "doar", 10).op(7, "recompensa").op(8, "sobre_sino");
            }
            case CARCEREIRO -> {
                List<Companheiro> c = cativos();
                if (c.isEmpty()) f = new Fala(Component.translatable("fala.sinopartido.carcereiro.vazio"));
                for (int i = 0; i < Math.min(3, c.size()); i++) f.op(20 + i, "resgatar", c.get(i).getName(), c.get(i).especie().nome(), c.get(i).nivel(), c.get(i).resgate());
                f.op(9, "enfrentar");
            }
            default -> { }
        }
        Conversavel.mostrar(j, this, f.op(0, "sair"));
    }

    private List<Companheiro> cativos() { return level().getEntitiesOfClass(Companheiro.class, getBoundingBox().inflate(20), Companheiro::cativo); }

    @Override public void responder(ServerPlayer j, int o) {
        Dados d = Progresso.de(j);
        int r = reino().ordinal();
        Oficio of = oficio();
        if (o == 0) { Conversavel.fechar(j); return; }
        if (o == 1 && vende()) { Conversavel.fechar(j); abrirLoja(j); return; }
        if (o == 2 && of == Oficio.ESTALAJADEIRO && pagar(j, 4)) { j.heal(j.getMaxHealth()); j.getFoodData().eat(20, 1f); d.mana = d.manaMax(); d.vigor = d.vigorMax(); d.sujo = true; Fx.coluna((ServerLevel) level(), j.position(), 2, 0xFFE27A, 30); dizer(j, "descansou"); return; }
        if (of == Oficio.GUILDA) switch (o) {
            case 3 -> { if (d.missao == null) { d.missao = sortear(j, d); d.sujo = true; Conversavel.mostrar(j, this, new Fala(Component.translatable("fala.sinopartido.guilda.nova", d.missao.texto(), d.missao.moedas, d.missao.xp)).op(0, "aceitar").op(5, "recusar")); } return; }
            case 4 -> { entregar(j, d); return; }
            case 5 -> { d.missao = null; d.sujo = true; dizer(j, "missao_largada"); return; }
            default -> { }
        }
        if (of == Oficio.REI) switch (o) {
            case 6 -> { if (pagar(j, 10)) { Progresso.reputacao(j, reino(), 3); falar(j); } return; }
            case 7 -> { recompensar(j, d, r); return; }
            case 8 -> { Conversavel.mostrar(j, this, new Fala(Component.translatable("fala.sinopartido.rei.sino")).op(0, "sair")); return; }
            default -> { }
        }
        if (of == Oficio.CARCEREIRO) {
            if (o == 9) { Conversavel.fechar(j); setTarget(j); for (Morador m : level().getEntitiesOfClass(Morador.class, getBoundingBox().inflate(16), m -> m.oficio() == Oficio.CARCEREIRO)) m.setTarget(j); return; }
            List<Companheiro> c = cativos();
            int i = o - 20;
            if (i >= 0 && i < c.size() && pagar(j, c.get(i).resgate())) { c.get(i).libertar(j); Conversavel.fechar(j); }
        }
    }

    private boolean vende() { return switch (oficio()) { case FERREIRO, MAGO, MERCADOR, ESTALAJADEIRO, GUILDA -> true; default -> false; }; }
    private void dizer(ServerPlayer j, String k, Object... a) { Conversavel.mostrar(j, this, new Fala(Component.translatable("fala.sinopartido." + k, a)).op(0, "sair")); }

    static int contar(ServerPlayer j, String item) { return j.getInventory().countItem(BuiltInRegistries.ITEM.get(net.minecraft.resources.ResourceLocation.parse(item))); }

    static void tirar(ServerPlayer j, Item i, int n) { j.getInventory().clearOrCountMatchingItems(s -> s.is(i), n, j.inventoryMenu.getCraftSlots()); }

    boolean pagar(ServerPlayer j, int n) {
        if (j.isCreative()) return true;
        if (j.getInventory().countItem(Registros.DOBRAO) < n) { dizer(j, "sem_dobroes", n); return false; }
        tirar(j, Registros.DOBRAO, n);
        playSound(SoundEvents.CHAIN_PLACE, 0.8f, 1.6f);
        return true;
    }

    // ---------------------------------------------------------------- missões
    private Missao sortear(ServerPlayer j, Dados d) {
        Missao m = new Missao();
        m.reino = reino().ordinal();
        m.entrega = random.nextInt(3) == 0;
        int f = 1 + d.nivel / 8;
        if (m.entrega) {
            Item[] op = {Registros.ESSENCIA, Registros.ESTILHACO_VEIO, Items.IRON_INGOT, Items.WHEAT, Items.LEATHER, Registros.SONANTE_BRUTO};
            Item i = op[random.nextInt(op.length)];
            m.alvo = BuiltInRegistries.ITEM.getKey(i).toString(); m.total = Math.min(32, 5 + random.nextInt(5) + f * 2);
        } else {
            EntityType<?>[] op = {EntityType.ZOMBIE, EntityType.SKELETON, EntityType.SPIDER, Registros.MONSTROS.get(TipoMonstro.RASTEJO), Registros.MONSTROS.get(TipoMonstro.ESTILHACO), Registros.MONSTROS.get(TipoMonstro.LAMPARINO)};
            m.alvo = BuiltInRegistries.ENTITY_TYPE.getKey(op[random.nextInt(op.length)]).toString(); m.total = Math.min(20, 4 + random.nextInt(4) + f);
        }
        m.moedas = 8 + m.total + f * 4; m.xp = 40 + d.nivel * 14;
        return m;
    }

    private void entregar(ServerPlayer j, Dados d) {
        Missao m = d.missao;
        if (m == null) return;
        Item item = m.entrega ? BuiltInRegistries.ITEM.get(net.minecraft.resources.ResourceLocation.parse(m.alvo)) : null;
        if (m.entrega ? contar(j, m.alvo) < m.total : m.feito < m.total) { dizer(j, "guilda.falta"); return; }
        if (item != null) tirar(j, item, m.total);
        d.missao = null; d.missoesFeitas++; d.sujo = true;
        j.getInventory().placeItemBackInInventory(new ItemStack(Registros.DOBRAO, Math.min(64, m.moedas)));
        Progresso.ganharXp(j, m.xp);
        Progresso.reputacao(j, Reino.de(m.reino), 6);
        dizer(j, "guilda.paga", m.moedas, m.xp);
    }

    private void recompensar(ServerPlayer j, Dados d, int r) {
        int rep = d.reputacao[r];
        int ja = d.premios[r];
        int[] degrau = {15, 40, 75};
        if (ja >= 3) { dizer(j, "rei.nada_mais"); return; }
        if (rep < degrau[ja]) { dizer(j, "rei.falta_rep", degrau[ja]); return; }
        d.premios[r]++; d.sujo = true;
        ItemStack s = switch (ja) {
            case 0 -> new ItemStack(Registros.LINGOTE_SONANTE, 8);
            case 1 -> new ItemStack(Registros.APITO);
            default -> new ItemStack(switch (reino()) { case VALMORIA -> Registros.RUNA_VEIO; case KESSENDRA -> Registros.RUNA_BRASA; case ORMHALD -> Registros.RUNA_MARE; default -> Registros.RUNA_PENUMBRA; });
        };
        Component n = s.getHoverName();
        j.getInventory().placeItemBackInInventory(s);
        dizer(j, "rei.premio", n);
    }

    // ---------------------------------------------------------------- loja
    private void abrirLoja(ServerPlayer j) {
        if (cliente != null && cliente != j) { dizer(j, "ocupado"); return; }
        MerchantOffers o = getOffers();
        if (level().getGameTime() > reabastece) { o.forEach(MerchantOffer::resetUses); reabastece = level().getGameTime() + 12000; }
        int rep = Progresso.de(j).reputacao[reino().ordinal()];
        for (MerchantOffer m : o) { m.resetSpecialPriceDiff(); if (m.getBaseCostA().is(Registros.DOBRAO)) m.addToSpecialPriceDiff(-Math.round(m.getBaseCostA().getCount() * rep / 100f * 0.35f)); }
        setTradingPlayer(j);
        openTradingScreen(j, getDisplayName(), 1);
    }

    private static MerchantOffer vende(Item i, int n, int preco) { return vende(new ItemStack(i, n), preco); }
    private static MerchantOffer vende(ItemStack s, int preco) {
        if (preco > 64) return new MerchantOffer(new ItemCost(Registros.DOBRAO, 64), Optional.of(new ItemCost(Registros.DOBRAO, Math.min(64, preco - 64))), s, 4, 0, 0);
        return new MerchantOffer(new ItemCost(Registros.DOBRAO, preco), s, 12, 0, 0);
    }
    private static MerchantOffer compra(Item i, int n, int paga) { return new MerchantOffer(new ItemCost(i, n), new ItemStack(Registros.DOBRAO, paga), 16, 0, 0); }

    @Override public MerchantOffers getOffers() {
        if (ofertas != null) return ofertas;
        MerchantOffers o = new MerchantOffers();
        switch (oficio()) {
            case FERREIRO -> {
                o.add(compra(Items.IRON_INGOT, 4, 2)); o.add(compra(Registros.SONANTE_BRUTO, 3, 4)); o.add(compra(Items.COAL, 12, 1));
                o.add(vende(Registros.LINGOTE_SONANTE, 1, 6)); o.add(vende(Items.SHIELD, 1, 5)); o.add(vende(Items.IRON_SWORD, 1, 8));
                o.add(vende(Registros.ELMO, 1, 26)); o.add(vende(Registros.PEITORAL, 1, 42)); o.add(vende(Registros.CALCA, 1, 36)); o.add(vende(Registros.BOTAS, 1, 22));
                Item runa = switch (reino()) { case KESSENDRA -> Registros.RUNA_BRASA; case ORMHALD, IGARAUNA -> Registros.RUNA_MARE; default -> Registros.RUNA_VEIO; };
                o.add(new MerchantOffer(new ItemCost(Registros.DOBRAO, 48), Optional.of(new ItemCost(Registros.FRAGMENTO, 1)), new ItemStack(runa), 2, 0, 0));
            }
            case MAGO -> {
                o.add(compra(Registros.ESTILHACO_VEIO, 6, 3)); o.add(compra(Registros.ESSENCIA, 4, 3)); o.add(vende(Registros.POCAO_MANA, 1, 4));
                for (Feitico f : Feitico.values()) if (!f.porNivel && f != Feitico.DRAGAO_ANTIGO && (f.ordinal() + reino().ordinal()) % 2 == 0) o.add(vende(PergaminhoItem.de(f), 18 + f.nivel * 3));
            }
            case MERCADOR -> {
                o.add(vende(Registros.POCAO_VIDA, 1, 4)); o.add(vende(Items.TORCH, 16, 1)); o.add(vende(Registros.BUSSOLA, 1, 10));
                switch (reino()) {
                    case VALMORIA -> { o.add(compra(Items.WHEAT, 18, 1)); o.add(vende(Items.BOOK, 2, 3)); o.add(vende(Items.SADDLE, 1, 14)); }
                    case KESSENDRA -> { o.add(compra(Items.GOLD_INGOT, 2, 3)); o.add(vende(Items.GLASS, 16, 3)); o.add(vende(Items.ENDER_PEARL, 1, 9)); o.add(vende(Items.GUNPOWDER, 6, 5)); }
                    case ORMHALD -> { o.add(compra(Items.LEATHER, 6, 2)); o.add(vende(Items.DIAMOND, 1, 22)); o.add(vende(Items.PACKED_ICE, 16, 4)); }
                    case IGARAUNA -> { o.add(compra(Items.COCOA_BEANS, 12, 2)); o.add(vende(Items.EXPERIENCE_BOTTLE, 2, 6)); o.add(vende(Items.GOLDEN_APPLE, 1, 14)); o.add(vende(Items.SLIME_BALL, 6, 4)); }
                }
            }
            case ESTALAJADEIRO -> { o.add(vende(Items.BREAD, 6, 1)); o.add(vende(Items.COOKED_BEEF, 6, 3)); o.add(vende(Items.HONEY_BOTTLE, 2, 2)); o.add(vende(Items.CAKE, 1, 4)); o.add(compra(Items.COD, 8, 2)); }
            case GUILDA -> { o.add(compra(Registros.ESSENCIA, 3, 2)); o.add(vende(Registros.BUSSOLA, 1, 8)); o.add(vende(Registros.POCAO_VIDA, 3, 11)); o.add(vende(Items.NAME_TAG, 1, 10)); }
            default -> { }
        }
        return ofertas = o;
    }

    @Override public void setTradingPlayer(@Nullable Player p) { cliente = p; }
    @Override public @Nullable Player getTradingPlayer() { return cliente; }
    @Override public void overrideOffers(MerchantOffers o) { ofertas = o; }
    @Override public void notifyTrade(MerchantOffer o) { o.increaseUses(); ambientSoundTime = -getAmbientSoundInterval(); if (cliente instanceof ServerPlayer j && random.nextInt(4) == 0) Progresso.reputacao(j, reino(), 1); }
    @Override public void notifyTradeUpdated(ItemStack s) { }
    @Override public int getVillagerXp() { return 0; }
    @Override public void overrideXp(int x) { }
    @Override public boolean showProgressBar() { return false; }
    @Override public SoundEvent getNotifyTradeSound() { return SoundEvents.VILLAGER_YES; }
    @Override public boolean isClientSide() { return level().isClientSide; }

    // ---------------------------------------------------------------- vida
    @Override protected void customServerAiStep() {
        super.customServerAiStep();
        if (cliente != null && (!cliente.isAlive() || cliente.distanceToSqr(this) > 100 || !(cliente.containerMenu instanceof net.minecraft.world.inventory.MerchantMenu))) cliente = null;
        if (tickCount % 100 == 0 && getHealth() < getMaxHealth()) heal(2);
        if (!hasRestriction()) restrictTo(blockPosition(), oficio() == Oficio.GUARDA || oficio() == Oficio.CIDADAO ? 22 : oficio() == Oficio.CARCEREIRO ? 6 : 4);
    }

    @Override public boolean hurt(DamageSource s, float q) {
        boolean r = super.hurt(s, q);
        if (r && s.getEntity() instanceof ServerPlayer j && oficio() != Oficio.CARCEREIRO) Progresso.reputacao(j, reino(), -5);
        return r;
    }

    @Override public void die(DamageSource s) {
        super.die(s);
        if (level().isClientSide) return;
        Entity a = s.getEntity() instanceof Companheiro c ? c.dono() : s.getEntity();
        if (oficio() == Oficio.CARCEREIRO && a instanceof ServerPlayer j) {
            boolean ultimo = level().getEntitiesOfClass(Morador.class, getBoundingBox().inflate(24), m -> m != this && m.isAlive() && m.oficio() == Oficio.CARCEREIRO).isEmpty();
            if (ultimo) { cativos().forEach(c -> c.libertar(j)); for (Reino r : Reino.values()) Progresso.reputacao(j, r, 4); j.sendSystemMessage(Component.translatable("msg.sinopartido.caravana").withStyle(ChatFormatting.GOLD)); }
            spawnAtLocation(new ItemStack(Registros.DOBRAO, 6 + random.nextInt(8)));
        } else if (a instanceof ServerPlayer j) Progresso.reputacao(j, reino(), -20);
    }

    @Override public boolean removeWhenFarAway(double d) { return false; }
    @Override public boolean canBeLeashed() { return false; }
    @Override protected @Nullable SoundEvent getHurtSound(DamageSource d) { return SoundEvents.PLAYER_HURT; }
    @Override protected SoundEvent getDeathSound() { return SoundEvents.PLAYER_DEATH; }

    @Override public void addAdditionalSaveData(CompoundTag t) {
        super.addAdditionalSaveData(t);
        t.putInt("oficio", oficio().ordinal()); t.putInt("povo", povo().ordinal()); t.putInt("reino", reino().ordinal()); t.putInt("var", variacao());
        if (hasRestriction()) { t.putIntArray("casa", new int[]{getRestrictCenter().getX(), getRestrictCenter().getY(), getRestrictCenter().getZ()}); t.putFloat("raio", getRestrictRadius()); }
    }
    @Override public void readAdditionalSaveData(CompoundTag t) {
        super.readAdditionalSaveData(t);
        entityData.set(OFICIO, t.getInt("oficio")); entityData.set(POVO, t.getInt("povo")); entityData.set(REINO, t.getInt("reino")); entityData.set(VAR, t.getInt("var"));
        int[] c = t.getIntArray("casa");
        if (c.length == 3) restrictTo(new net.minecraft.core.BlockPos(c[0], c[1], c[2]), (int) t.getFloat("raio"));
    }
}
