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
    public enum Oficio { CIDADAO, FERREIRO, MAGO, MERCADOR, GUILDA, REI, GUARDA, ESTALAJADEIRO, CARCEREIRO, ARMEIRO, ARENA, SOMBRA;
        public String id() { return name().toLowerCase(java.util.Locale.ROOT); } }

    private static final EntityDataAccessor<Integer> OFICIO = SynchedEntityData.defineId(Morador.class, EntityDataSerializers.INT);
    private static final EntityDataAccessor<Integer> POVO = SynchedEntityData.defineId(Morador.class, EntityDataSerializers.INT);
    private static final EntityDataAccessor<Integer> REINO = SynchedEntityData.defineId(Morador.class, EntityDataSerializers.INT);
    private static final EntityDataAccessor<Integer> VAR = SynchedEntityData.defineId(Morador.class, EntityDataSerializers.INT);
    private static final EntityDataAccessor<Integer> BALAO = SynchedEntityData.defineId(Morador.class, EntityDataSerializers.INT);
    private static final EntityDataAccessor<Boolean> PEDE = SynchedEntityData.defineId(Morador.class, EntityDataSerializers.BOOLEAN);
    private static final EntityDataAccessor<Integer> PERS = SynchedEntityData.defineId(Morador.class, EntityDataSerializers.INT);
    public @Nullable Personagem pers() { return Personagem.de(entityData.get(PERS) - 1); }
    public Morador encarnar(Personagem p, Reino r) {
        Oficio o = p == Personagem.EDITE ? Oficio.REI : p == Personagem.TOME ? Oficio.GUILDA : Oficio.CIDADAO;
        configurar(o, p.especie, r, p.var); entityData.set(PERS, p.ordinal() + 1); getAttribute(Attributes.MAX_HEALTH).setBaseValue(200); setHealth(200); return this;
    }
    private int balaoResta; private int pedido = -1; private long proximoPedido;
    /** Favores do dia: item, quantidade e pagamento. */
    private static final Object[][] FAVORES = {{Items.BREAD, 6, 9}, {Items.APPLE, 5, 8}, {Items.WHITE_WOOL, 4, 8}, {Items.OAK_LOG, 12, 9}, {Items.COAL, 10, 10}, {Items.LEATHER, 3, 9}, {Items.COOKED_BEEF, 4, 10}, {Items.STRING, 6, 9}, {Items.GLASS_BOTTLE, 5, 8}, {Items.PAPER, 6, 8}};
    private @Nullable Player cliente;
    private @Nullable MerchantOffers ofertas;
    private long reabastece;

    public Morador(EntityType<? extends PathfinderMob> t, Level l) { super(t, l); setPersistenceRequired(); }

    public static AttributeSupplier.Builder atributos() {
        return Mob.createMobAttributes().add(Attributes.MAX_HEALTH, 30).add(Attributes.MOVEMENT_SPEED, 0.27).add(Attributes.ATTACK_DAMAGE, 5).add(Attributes.FOLLOW_RANGE, 32).add(Attributes.STEP_HEIGHT, 1);
    }

    @Override protected void defineSynchedData(SynchedEntityData.Builder b) { super.defineSynchedData(b); b.define(OFICIO, 0); b.define(POVO, 0); b.define(REINO, 0); b.define(VAR, 0); b.define(BALAO, 0); b.define(PERS, 0); b.define(PEDE, false); }
    public int balao() { return entityData.get(BALAO); }
    public void balao(int k, int ticks) { entityData.set(BALAO, k); balaoResta = ticks; }
    public boolean pede() { return entityData.get(PEDE); }
    boolean ocupado() { return cliente != null; }
    boolean anda() { return pers() == null && (oficio() == Oficio.CIDADAO || oficio() == Oficio.GUARDA && !fixo); }
    private boolean fixo;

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
            fixo = o == Oficio.GUARDA && getRandom().nextInt(3) == 0;
            setItemSlot(EquipmentSlot.MAINHAND, new ItemStack(o == Oficio.GUARDA ? Items.IRON_SWORD : Items.IRON_AXE));
            setDropChance(EquipmentSlot.MAINHAND, 0);
        }
        return this;
    }

    @Override protected Component getTypeName() { return pers() != null ? pers().nome() : Component.translatable("oficio.sinopartido." + oficio().id()); }

    @Override protected void registerGoals() {
        goalSelector.addGoal(0, new FloatGoal(this));
        goalSelector.addGoal(1, new AvoidEntityGoal<>(this, Monster.class, 8, 1.1, 1.4) { @Override public boolean canUse() { return !lutador() && super.canUse(); } });
        goalSelector.addGoal(2, new MeleeAttackGoal(this, 1.25, true) { @Override public boolean canUse() { return lutador() && super.canUse(); } });
        goalSelector.addGoal(3, new MoveTowardsRestrictionGoal(this, 0.9));
        goalSelector.addGoal(4, new Rotina(this));
        goalSelector.addGoal(5, new WaterAvoidingRandomStrollGoal(this, 0.7) { @Override public boolean canUse() { return cliente == null && super.canUse(); } });
        goalSelector.addGoal(6, new LookAtPlayerGoal(this, Player.class, 7));
        goalSelector.addGoal(7, new RandomLookAroundGoal(this));
        targetSelector.addGoal(1, new HurtByTargetGoal(this, Morador.class) { @Override public boolean canUse() { return lutador() && super.canUse(); } }.setAlertOthers());
        targetSelector.addGoal(2, new NearestAttackableTargetGoal<>(this, Mob.class, 5, true, false, e -> oficio() == Oficio.GUARDA && e instanceof net.minecraft.world.entity.monster.Enemy && !(e instanceof net.minecraft.world.entity.monster.Creeper)));
    }

    private boolean lutador() { return oficio() == Oficio.GUARDA || oficio() == Oficio.CARCEREIRO || oficio() == Oficio.ARENA; }

    // ---------------------------------------------------------------- conversa
    @Override public InteractionResult mobInteract(Player p, InteractionHand m) {
        if (m != InteractionHand.MAIN_HAND || p.isSecondaryUseActive()) return InteractionResult.PASS;
        if (p instanceof ServerPlayer j && getTarget() != p) { getLookControl().setLookAt(p); getNavigation().stop(); falar(j); }
        return InteractionResult.sidedSuccess(level().isClientSide);
    }

    private void falar(ServerPlayer j) {
        Dados d = Progresso.de(j);
        int rep = d.reputacao[reino().ordinal()];
        Oficio o = oficio(); Personagem pe = pers();
        if (pe != null && o == Oficio.CIDADAO) { falarPersonagem(j, d, pe); return; }
        if (rep <= -50 && o != Oficio.CARCEREIRO && o != Oficio.SOMBRA) { Conversavel.mostrar(j, this, new Fala(Component.translatable("fala.sinopartido.malvisto", reino().nome())).op(0, "sair")); return; }
        Fala f = new Fala(Component.translatable("fala.sinopartido." + o.id() + "." + (o == Oficio.CIDADAO ? Math.floorMod(getId(), 6) : 0), j.getDisplayName(), reino().nome()));
        switch (o) {
            case MAGO, MERCADOR, ARMEIRO -> f.op(1, "negociar");
            case FERREIRO -> { f.op(1, "negociar").op(30, "temperar").op(31, "refinar"); }
            case ARENA -> { if (br.chede.sinopartido.mundo.Arena.lutando(j)) f = new Fala(Component.translatable("fala.sinopartido.arena.lutando")); else f.op(35, "apostar", 10).op(36, "apostar", 30).op(37, "apostar", 80); }
            case SOMBRA -> {
                f.op(1, "negociar"); List<Companheiro> c = cativos();
                for (int i = 0; i < Math.min(5, c.size()); i++) f.op(40 + i, "cativo_ver", c.get(i).getName(), c.get(i).especie().nome(), c.get(i).nivel(), c.get(i).nota());
            }
            case CIDADAO -> { if (pede() && pedido >= 0) { Object[] q = FAVORES[pedido]; f = new Fala(Component.translatable("fala.sinopartido.favor", (int) q[1], ((Item) q[0]).getDescription(), (int) q[2])); f.op(33, "favor_entregar"); } }
            case ESTALAJADEIRO -> f.op(1, "negociar").op(2, "descansar", 4);
            case GUILDA -> {
                if (pe != null) f = new Fala(pe.fala("ola.0", j.getDisplayName()));
                if (d.missao == null) f.op(3, "pedir_missao");
                else { f = new Fala(Component.translatable("fala.sinopartido.guilda.ativa", d.missao.texto(), d.missao.entrega ? contar(j, d.missao.alvo) : d.missao.feito, d.missao.total)); f.op(4, "entregar_missao").op(5, "abandonar_missao"); }
                f.op(1, "negociar");
            }
            case REI -> {
                f = new Fala((pe != null ? pe.fala("ola.0", j.getDisplayName()).copy() : Component.translatable("fala.sinopartido.rei." + reino().id, j.getDisplayName())).append("\n\n").append(Component.translatable("fala.sinopartido.rei.rep", rep)));
                if (d.missaoReal != null && d.missaoReal.reino == reino().ordinal()) f.op(11, "real_entregar", d.missaoReal.texto()).op(12, "real_desistir");
                else if (d.missaoReal != null && d.missaoReal.tipo == Missao.MENSAGEIRO && d.missaoReal.alvo.equals(reino().id)) f.op(13, "real_mensagem", Reino.de(d.missaoReal.reino).nome());
                else if (d.missaoReal == null && d.campanha[reino().ordinal()] < Campanha.CAPITULOS) f.op(10, "real_pedir", d.campanha[reino().ordinal()] + 1, Campanha.CAPITULOS);
                f.op(14, "comprar_planta").op(6, "doar", 10).op(7, "recompensa").op(8, "sobre_sino");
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

    private void falarPersonagem(ServerPlayer j, Dados d, Personagem p) {
        Fala f = new Fala(p.fala("ola." + Math.floorMod(level().getGameTime() / 200 + getId(), 3), j.getDisplayName()));
        int h = Historia.opcao(j, d, p); if (h > 0) f.op(90, h == 1 ? "historia_ouvir" : h == 2 ? "historia_pronto" : "historia_lembrar");
        if (h == 3 && d.missaoHistoria.tipo == Missao.DUELO) f.op(93, "duelo_de_novo");
        if (h == 3 && d.historia == Historia.TOTAL - 1) f.op(94, "final_de_novo");
        if (d.historia >= Historia.TOTAL && d.fim == 0 && p == Personagem.UMBELINO) f.op(91, "final_refazer").op(92, "final_partido");
        if (p.mestre() == d.juramento && d.licoes < Historia.LICOES) f.op(95, d.missaoPessoal != null && d.missaoPessoal.capitulo >= 300 ? "licao_entregar" : "licao_pedir", d.licoes + 1, Historia.LICOES);
        f.op(96, "perguntar"); Conversavel.mostrar(j, this, f.op(0, "sair"));
    }

    private void responderPersonagem(ServerPlayer j, Dados d, Personagem p, int o) {
        switch (o) {
            case 90 -> Historia.conversar(j, d, p, this);
            case 91, 92 -> { if (p == Personagem.UMBELINO) Historia.decidir(j, d, o - 90, this); }
            case 93 -> { Conversavel.fechar(j); if (d.missaoHistoria != null && d.missaoHistoria.tipo == Missao.DUELO && d.missaoHistoria.feito == 0) Historia.duelo(j); }
            case 94 -> { Conversavel.fechar(j); if (d.historia == Historia.TOTAL - 1 && d.missaoHistoria != null && d.missaoHistoria.feito == 0 && level().getEntitiesOfClass(Chefe.class, getBoundingBox().inflate(90)).isEmpty()) Historia.chamarFinal(j); }
            case 95 -> licao(j, d, p);
            case 96 -> Conversavel.mostrar(j, this, new Fala(p.fala("sobre")).op(97, "aud_voltar").op(0, "sair"));
            case 97 -> falarPersonagem(j, d, p);
            default -> Conversavel.fechar(j);
        }
    }

    private void licao(ServerPlayer j, Dados d, Personagem p) {
        if (p.mestre() != d.juramento || d.licoes >= Historia.LICOES) return;
        Missao m = d.missaoPessoal;
        if (m == null || m.capitulo < 300) {
            if (m != null) { dizer(j, "pessoal_ocupado"); return; }
            d.missaoPessoal = Historia.licao(d.licoes); d.sujo = true; Conversavel.mostrar(j, this, new Fala(p.fala("licao." + d.licoes, j.getDisplayName()).copy().append("\n\n").append(Component.translatable("fala.sinopartido.historia_objetivo", d.missaoPessoal.texto()).withStyle(ChatFormatting.GOLD))).op(0, "aceitar")); return;
        }
        if (m.feito < m.total) { dizer(j, "real_falta", m.texto(), m.feito, m.total); return; }
        d.missaoPessoal = null; d.licoes++; int pt = d.licoes == Historia.LICOES ? 2 : 1; d.talentosBonus += pt; d.sujo = true; Carteira.dar(j, m.moedas); Progresso.ganharXp(j, m.xp);
        Conversavel.mostrar(j, this, new Fala(p.fala("licao." + (d.licoes - 1) + ".fim", j.getDisplayName()).copy().append("\n\n").append(Component.translatable("fala.sinopartido.licao_premio", pt, m.moedas).withStyle(ChatFormatting.GOLD))).op(97, "aud_voltar").op(0, "sair"));
    }

    private List<Companheiro> cativos() { return level().getEntitiesOfClass(Companheiro.class, getBoundingBox().inflate(20), Companheiro::cativo); }

    @Override public void responder(ServerPlayer j, int o) {
        Dados d = Progresso.de(j);
        int r = reino().ordinal();
        Oficio of = oficio();
        if (o == 0) { Conversavel.fechar(j); return; }
        if (pers() != null && of == Oficio.CIDADAO) { responderPersonagem(j, d, pers(), o); return; }
        if (o == 1 && vende()) { Conversavel.fechar(j); abrirLoja(j); return; }
        if (o == 2 && of == Oficio.ESTALAJADEIRO && pagar(j, 4)) { j.heal(j.getMaxHealth()); j.getFoodData().eat(20, 1f); d.mana = d.manaMax(); d.vigor = d.vigorMax(); d.rachadura = 0; Progresso.aplicarAtributos(j, d); d.sujo = true; Fx.coluna((ServerLevel) level(), j.position(), 2, 0xFFE27A, 30); dizer(j, "descansou"); return; }
        if (of == Oficio.GUILDA) switch (o) {
            case 3 -> { if (d.missao == null) { d.missao = sortear(j, d); d.sujo = true; Conversavel.mostrar(j, this, new Fala(Component.translatable("fala.sinopartido.guilda.nova", d.missao.texto(), d.missao.moedas, d.missao.xp)).op(0, "aceitar").op(5, "recusar")); } return; }
            case 4 -> { entregar(j, d); return; }
            case 5 -> { d.missao = null; d.sujo = true; dizer(j, "missao_largada"); return; }
            default -> { }
        }
        if (of == Oficio.CIDADAO && o == 33 && pedido >= 0) {
            Object[] q = FAVORES[pedido]; Item i = (Item) q[0]; int n = (int) q[1];
            if (j.getInventory().countItem(i) < n) { dizer(j, "favor_falta"); return; }
            tirar(j, i, n); Carteira.dar(j, (int) q[2]); Progresso.ganharXp(j, 20 + d.nivel * 3); Progresso.reputacao(j, reino(), 2); entityData.set(PEDE, false); pedido = -1; proximoPedido = level().getGameTime() + 24000; dizer(j, "favor_feito", (int) q[2]); return;
        }
        if (of == Oficio.FERREIRO && o >= 30 && o <= 32) { forjar(j, d, o); return; }
        if (of == Oficio.FERREIRO && o == 34) { temperar(j, d); return; }
        if (of == Oficio.ARENA && o >= 35 && o <= 37) { int a = new int[]{10, 30, 80}[o - 35]; if (!br.chede.sinopartido.mundo.Arena.lutando(j) && pagar(j, a)) { Conversavel.fechar(j); br.chede.sinopartido.mundo.Arena.comecar(j, blockPosition(), a); } return; }
        if (of == Oficio.SOMBRA && o >= 40 && o < 45) { List<Companheiro> c = cativos(); if (o - 40 < c.size()) c.get(o - 40).audicao(j); return; }
        if (of == Oficio.REI) switch (o) {
            case 10 -> { real(j, d, r); return; }
            case 11 -> { realEntregar(j, d, r); return; }
            case 12 -> { if (d.missaoReal != null && d.missaoReal.reino == r) { d.missaoReal = null; d.sujo = true; } dizer(j, "real_largada"); return; }
            case 13 -> { Progresso.marcar(j, Missao.MENSAGEIRO, reino().id); dizer(j, "real_recado"); return; }
            case 14 -> { Conversavel.mostrar(j, this, new Fala(Component.translatable("fala.sinopartido.plantas")).op(50, "planta", Component.translatable("item.sinopartido.planta_casa"), 45).op(51, "planta", Component.translatable("item.sinopartido.planta_horta"), 30).op(52, "planta", Component.translatable("item.sinopartido.planta_feira"), 70).op(53, "planta", Component.translatable("item.sinopartido.planta_ferreiro"), 110).op(54, "planta", Component.translatable("item.sinopartido.planta_torre_mago"), 140).op(55, "planta", Component.translatable("item.sinopartido.planta_estalagem"), 130).op(0, "sair")); return; }
            case 50, 51, 52, 53, 54, 55 -> { int k = o - 50; if (pagar(j, new int[]{45, 30, 70, 110, 140, 130}[k])) { j.getInventory().placeItemBackInInventory(new ItemStack(Registros.PLANTAS.get(new String[]{"casa", "horta", "feira", "ferreiro", "torre_mago", "estalagem"}[k]))); dizer(j, "planta_feita"); } return; }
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

    private boolean vende() { return switch (oficio()) { case FERREIRO, MAGO, MERCADOR, ESTALAJADEIRO, GUILDA, ARMEIRO, SOMBRA -> true; default -> false; }; }
    private void dizer(ServerPlayer j, String k, Object... a) { Conversavel.mostrar(j, this, new Fala(Component.translatable("fala.sinopartido." + k, a)).op(0, "sair")); }

    static int contar(ServerPlayer j, String item) { return j.getInventory().countItem(BuiltInRegistries.ITEM.get(net.minecraft.resources.ResourceLocation.parse(item))); }

    static void tirar(ServerPlayer j, Item i, int n) { j.getInventory().clearOrCountMatchingItems(s -> s.is(i), n, j.inventoryMenu.getCraftSlots()); }

    boolean pagar(ServerPlayer j, int n) {
        if (j.hasInfiniteMaterials()) return true;
        if (!Carteira.pagar(j, n)) { dizer(j, "sem_dobroes", n); return false; }
        playSound(SoundEvents.CHAIN_PLACE, 0.8f, 1.6f);
        return true;
    }

    // ---------------------------------------------------------------- forja
    private void forjar(ServerPlayer j, Dados d, int o) {
        ItemStack s = j.getMainHandItem();
        if (!(s.getItem() instanceof br.chede.sinopartido.item.ReliquiaItem)) { dizer(j, "forja_mao"); return; }
        int t = Tempera.de(s), f = Tempera.refino(s);
        if (o == 30) {
            if (t >= Tempera.CADENTE) { dizer(j, "forja_topo"); return; }
            Component mat = Component.empty(); for (ItemStack c : Tempera.custo(t + 1)) mat = mat.copy().append(mat.getString().isEmpty() ? "" : ", ").append(c.getCount() + "× ").append(c.getHoverName());
            Conversavel.mostrar(j, this, new Fala(Component.translatable("fala.sinopartido.forja_custo", Component.translatable("reliquia.sinopartido." + ((br.chede.sinopartido.item.ReliquiaItem) s.getItem()).juramento.id + "." + (t + 1)), mat, Tempera.PRECO[t + 1], Tempera.NIVEL[t + 1])).op(34, "forja_sim").op(0, "sair")); return;
        }
        if (f >= Tempera.REFINO_MAX) { dizer(j, "refino_topo"); return; }
        if (o == 31) { Conversavel.mostrar(j, this, new Fala(Component.translatable("fala.sinopartido.refino_custo", f + 1, Tempera.precoRefino(f), 1 + f / 3, Registros.LINGOTE_SONANTE.getDescription(), Math.round(Tempera.chanceRefino(f) * 100))).op(32, "refino_sim").op(0, "sair")); return; }
        int n = 1 + f / 3;
        if (!j.hasInfiniteMaterials() && j.getInventory().countItem(Registros.LINGOTE_SONANTE) < n) { dizer(j, "forja_falta"); return; }
        if (!pagar(j, Tempera.precoRefino(f))) return;
        if (!j.hasInfiniteMaterials()) tirar(j, Registros.LINGOTE_SONANTE, n);
        boolean ok = random.nextDouble() < Tempera.chanceRefino(f);
        if (ok) Tempera.aplicar(s, t, f + 1);
        playSound(ok ? SoundEvents.SMITHING_TABLE_USE : SoundEvents.ANVIL_LAND, 1f, ok ? 1.2f : 0.6f); Fx.nuvem((ServerLevel) level(), Fx.cor(ok ? 0xF2D35B : 0x6A6A78), j.position().add(0, 1.2, 0), 24, 0.4, 0.1);
        Conversavel.mostrar(j, this, new Fala(Component.translatable(ok ? "fala.sinopartido.refino_ok" : "fala.sinopartido.refino_ruim", ok ? f + 1 : f)).op(31, "refinar").op(0, "sair"));
    }

    private void temperar(ServerPlayer j, Dados d) {
        ItemStack s = j.getMainHandItem();
        if (!(s.getItem() instanceof br.chede.sinopartido.item.ReliquiaItem) || Tempera.de(s) >= Tempera.CADENTE) { dizer(j, "forja_mao"); return; }
        int t = Tempera.de(s) + 1;
        if (d.nivel < Tempera.NIVEL[t]) { dizer(j, "forja_nivel", Tempera.NIVEL[t]); return; }
        if (!j.hasInfiniteMaterials()) for (ItemStack c : Tempera.custo(t)) if (j.getInventory().countItem(c.getItem()) < c.getCount()) { dizer(j, "forja_falta"); return; }
        if (!pagar(j, Tempera.PRECO[t])) return;
        if (!j.hasInfiniteMaterials()) for (ItemStack c : Tempera.custo(t)) tirar(j, c.getItem(), c.getCount());
        Tempera.aplicar(s, t, Tempera.refino(s)); d.sujo = true;
        ServerLevel l = (ServerLevel) level(); playSound(Registros.SOM_BADALADA, 1f, 1.4f); Fx.coluna(l, j.position(), 5, new int[]{0, 0xE0A850, 0x5FF0D0, 0xFFD98A}[t], 90); Fx.onda(l, j.position().add(0, 0.3, 0), 0.4, 0xFFD98A, 60);
        dizer(j, "forja_ok", s.getHoverName());
    }

    // ---------------------------------------------------------------- campanha do soberano
    private void real(ServerPlayer j, Dados d, int r) {
        if (d.missaoReal != null || d.campanha[r] >= Campanha.CAPITULOS) return;
        d.missaoReal = Campanha.capitulo(reino(), d.campanha[r]); d.sujo = true;
        Conversavel.mostrar(j, this, new Fala(Component.translatable("campanha.sinopartido." + reino().id + "." + (d.campanha[r] + 1), j.getDisplayName()).append("\n\n").append(Component.translatable("fala.sinopartido.real_objetivo", d.missaoReal.texto(), d.missaoReal.moedas, d.missaoReal.xp).withStyle(ChatFormatting.GOLD))).op(0, "aceitar").op(12, "recusar"));
    }

    private void realEntregar(ServerPlayer j, Dados d, int r) {
        Missao m = d.missaoReal;
        if (m == null || m.reino != r) return;
        if (m.entrega ? contar(j, m.alvo) < m.total : m.feito < m.total) { dizer(j, "real_falta", m.texto(), m.entrega ? contar(j, m.alvo) : m.feito, m.total); return; }
        if (m.entrega) tirar(j, BuiltInRegistries.ITEM.get(net.minecraft.resources.ResourceLocation.parse(m.alvo)), m.total);
        int i = d.campanha[r]++; d.missaoReal = null; d.sujo = true;
        ItemStack p = Campanha.premio(reino(), i); Component n = p.getHoverName(); int q = p.getCount();
        Carteira.dar(j, m.moedas); j.getInventory().placeItemBackInInventory(p); Progresso.ganharXp(j, m.xp); Progresso.reputacao(j, reino(), 10);
        Conversavel.mostrar(j, this, new Fala(Component.translatable("campanha.sinopartido." + reino().id + "." + (i + 1) + ".fim").append("\n\n").append(Component.translatable("fala.sinopartido.real_premio", m.moedas, m.xp, q, n).withStyle(ChatFormatting.GOLD))).op(d.campanha[r] < Campanha.CAPITULOS ? 10 : 0, d.campanha[r] < Campanha.CAPITULOS ? "real_proxima" : "sair"));
        level().playSound(null, blockPosition(), Registros.SOM_NIVEL, getSoundSource(), 1f, 1f);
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
        m.tipo = m.entrega ? Missao.ENTREGA : Missao.CACA;
        m.moedas = 8 + m.total + f * 4; m.xp = 40 + d.nivel * 14;
        if (d.nivel >= 8 && random.nextInt(4) == 0) { m.entrega = false; m.tipo = Missao.MASMORRA; m.alvo = "-"; m.total = 1; m.moedas = 60 + d.nivel * 2; m.xp = 200 + d.nivel * 30; }
        return m;
    }

    private void entregar(ServerPlayer j, Dados d) {
        Missao m = d.missao;
        if (m == null) return;
        Item item = m.entrega ? BuiltInRegistries.ITEM.get(net.minecraft.resources.ResourceLocation.parse(m.alvo)) : null;
        if (m.entrega ? contar(j, m.alvo) < m.total : m.feito < m.total) { dizer(j, "guilda.falta"); return; }
        if (item != null) tirar(j, item, m.total);
        d.missao = null; d.missoesFeitas++; d.sujo = true;
        int pa = Profissao.patente(d); Carteira.dar(j, m.moedas * (10 + pa) / 10); if (Profissao.patente(d) > 0 && (d.missoesFeitas == 3 || d.missoesFeitas == 8 || d.missoesFeitas == 16 || d.missoesFeitas == 30)) j.sendSystemMessage(Component.translatable("msg.sinopartido.patente", Component.translatable("patente.sinopartido." + pa)).withStyle(ChatFormatting.GOLD));
        Progresso.ganharXp(j, m.xp);
        Progresso.reputacao(j, Reino.de(m.reino), 6);
        dizer(j, "guilda.paga", m.moedas * (10 + pa) / 10, m.xp);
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
        int rep = Math.min(130, Progresso.de(j).reputacao[reino().ordinal()] + Arvore.nivel(Progresso.de(j), Arvore.ALMA, 3) * 12);
        for (MerchantOffer m : o) { m.resetSpecialPriceDiff(); if (m.getBaseCostA().is(Registros.DOBRAO)) m.addToSpecialPriceDiff(-Math.round(m.getBaseCostA().getCount() * rep / 100f * 0.35f)); }
        setTradingPlayer(j);
        openTradingScreen(j, getDisplayName(), 1);
    }

    private static MerchantOffer vende(Item i, int n, int preco) { return vende(new ItemStack(i, n), preco); }
    private static MerchantOffer vende(ItemStack s, int preco) {
        if (preco > 64) return new MerchantOffer(new ItemCost(Registros.DOBRAO, 64), Optional.of(new ItemCost(Registros.DOBRAO, Math.min(64, preco - 64))), s, 4, 0, 0);
        return new MerchantOffer(new ItemCost(Registros.DOBRAO, preco), s, 12, 0, 0);
    }
    private static MerchantOffer coroas(Item i, int n, int c) { return new MerchantOffer(new ItemCost(Registros.COROA, c), new ItemStack(i, n), 6, 0, 0); }
    private static MerchantOffer coroas(Item i, int c, Item mais, int n) { return new MerchantOffer(new ItemCost(Registros.COROA, c), Optional.of(new ItemCost(mais, n)), new ItemStack(i), 2, 0, 0); }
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
                o.add(compra(Registros.ESTILHACO_VEIO, 6, 3)); o.add(compra(Registros.ESSENCIA, 4, 3)); o.add(vende(Registros.POCAO_MANA, 1, 4)); o.add(vende(Registros.ELIXIR_PEDRA, 1, 10)); o.add(vende(Registros.UNGUENTO, 1, 7));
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
            case ARMEIRO -> {
                o.add(new MerchantOffer(new ItemCost(Registros.DOBRAO, Carteira.COROA), new ItemStack(Registros.COROA), 64, 0, 0)); o.add(new MerchantOffer(new ItemCost(Registros.COROA), new ItemStack(Registros.DOBRAO, Carteira.COROA), 64, 0, 0));
                o.add(coroas(Registros.ELMO_VEIO, 1, 3)); o.add(coroas(Registros.PEITORAL_VEIO, 1, 5)); o.add(coroas(Registros.CALCA_VEIO, 1, 4)); o.add(coroas(Registros.BOTAS_VEIO, 1, 3));
                o.add(coroas(Registros.ELMO_CADENTE, 7, Registros.LINGOTE_CADENTE, 2)); o.add(coroas(Registros.PEITORAL_CADENTE, 11, Registros.LINGOTE_CADENTE, 4)); o.add(coroas(Registros.CALCA_CADENTE, 9, Registros.LINGOTE_CADENTE, 3)); o.add(coroas(Registros.BOTAS_CADENTE, 7, Registros.LINGOTE_CADENTE, 2));
                o.add(coroas(Items.DIAMOND_SWORD, 1, 3)); o.add(coroas(Items.TRIDENT, 1, 6)); o.add(coroas(Items.BOW, 1, 1)); o.add(coroas(Items.DIAMOND_CHESTPLATE, 1, 6));
            }
            case SOMBRA -> {
                o.add(coroas(Registros.OVO_ONCA, 1, 5)); o.add(coroas(Registros.CORNETA, 1, 2)); o.add(coroas(Registros.FERRO_CADENTE, 1, 3)); o.add(coroas(Registros.RUNA_PENUMBRA, 1, 4)); o.add(coroas(Registros.CHAVE_AVESSO, 8, Registros.FRAGMENTO, 1));
                o.add(vende(PergaminhoItem.de(Feitico.FOME_DA_SOMBRA), 60)); o.add(vende(PergaminhoItem.de(Feitico.MANTO_DA_NOITE), 45)); o.add(vende(Registros.ELIXIR_FURIA, 2, 12)); o.add(compra(Registros.ESSENCIA, 2, 3)); o.add(compra(Registros.FRAGMENTO, 1, 40));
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
        if (balaoResta > 0 && --balaoResta == 0) entityData.set(BALAO, 0);
        if (oficio() == Oficio.CIDADAO && pers() == null && tickCount % 200 == 0 && !pede() && level().getGameTime() > proximoPedido && random.nextInt(14) == 0 && level().isDay()) { pedido = random.nextInt(FAVORES.length); entityData.set(PEDE, true); }
        if (!hasRestriction()) restrictTo(blockPosition(), oficio() == Oficio.GUARDA || oficio() == Oficio.CIDADAO ? 22 : oficio() == Oficio.CARCEREIRO ? 6 : 4);
    }

    @Override public boolean hurt(DamageSource s, float q) {
        if (pers() != null && !s.is(net.minecraft.tags.DamageTypeTags.BYPASSES_INVULNERABILITY)) return false;
        boolean r = super.hurt(s, q);
        if (r && s.getEntity() instanceof ServerPlayer j && oficio() != Oficio.CARCEREIRO && oficio() != Oficio.SOMBRA) Progresso.reputacao(j, reino(), -5);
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
        t.putInt("oficio", oficio().ordinal()); t.putInt("povo", povo().ordinal()); t.putInt("reino", reino().ordinal()); t.putInt("var", variacao()); t.putBoolean("fixo", fixo); t.putInt("pers", entityData.get(PERS)); t.putInt("pedido", pede() ? pedido : -1); t.putLong("proxPedido", proximoPedido);
        if (hasRestriction()) { t.putIntArray("casa", new int[]{getRestrictCenter().getX(), getRestrictCenter().getY(), getRestrictCenter().getZ()}); t.putFloat("raio", getRestrictRadius()); }
    }
    @Override public void readAdditionalSaveData(CompoundTag t) {
        super.readAdditionalSaveData(t);
        entityData.set(OFICIO, t.getInt("oficio")); entityData.set(POVO, t.getInt("povo")); entityData.set(REINO, t.getInt("reino")); entityData.set(VAR, t.getInt("var")); fixo = t.getBoolean("fixo"); entityData.set(PERS, t.getInt("pers")); proximoPedido = t.getLong("proxPedido"); pedido = t.contains("pedido") ? t.getInt("pedido") : -1; if (pedido >= FAVORES.length) pedido = -1; entityData.set(PEDE, pedido >= 0);
        int[] c = t.getIntArray("casa");
        if (c.length == 3) restrictTo(new net.minecraft.core.BlockPos(c[0], c[1], c[2]), (int) t.getFloat("raio"));
    }
}
