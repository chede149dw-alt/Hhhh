package br.chede.sinopartido;

import br.chede.sinopartido.bloco.*;
import br.chede.sinopartido.core.Juramento;
import br.chede.sinopartido.entidade.*;
import br.chede.sinopartido.item.*;
import br.chede.sinopartido.magia.Feitico;
import com.mojang.serialization.Codec;
import net.fabricmc.fabric.api.itemgroup.v1.FabricItemGroup;
import net.fabricmc.fabric.api.object.builder.v1.entity.FabricDefaultAttributeRegistry;
import net.fabricmc.fabric.api.particle.v1.FabricParticleTypes;
import net.minecraft.core.Holder;
import net.minecraft.core.Registry;
import net.minecraft.core.component.DataComponentType;
import net.minecraft.core.particles.ColorParticleOption;
import net.minecraft.core.particles.ParticleType;
import net.minecraft.core.particles.SimpleParticleType;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.network.chat.Component;
import net.minecraft.network.codec.ByteBufCodecs;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.util.valueproviders.UniformInt;
import net.minecraft.world.effect.MobEffect;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.MobCategory;
import net.minecraft.world.item.*;
import net.minecraft.world.item.crafting.Ingredient;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.DropExperienceBlock;
import net.minecraft.world.level.block.SoundType;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.material.MapColor;

import java.util.EnumMap;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.function.Function;

/** Todos os registros do mod num lugar só. */
public final class Registros {
    private Registros() {}

    // ---------------------------------------------------------------- componentes de item
    public static final DataComponentType<Integer> RUNA = Registry.register(BuiltInRegistries.DATA_COMPONENT_TYPE, SinoPartido.id("runa"),
            DataComponentType.<Integer>builder().persistent(Codec.INT).networkSynchronized(ByteBufCodecs.VAR_INT).build());
    public static final DataComponentType<Integer> QUALIDADE = Registry.register(BuiltInRegistries.DATA_COMPONENT_TYPE, SinoPartido.id("qualidade"),
            DataComponentType.<Integer>builder().persistent(Codec.INT).networkSynchronized(ByteBufCodecs.VAR_INT).build());
    public static final DataComponentType<Integer> TEMPERA = Registry.register(BuiltInRegistries.DATA_COMPONENT_TYPE, SinoPartido.id("tempera"), DataComponentType.<Integer>builder().persistent(Codec.INT).networkSynchronized(ByteBufCodecs.VAR_INT).build());
    public static final DataComponentType<Integer> FORMA = Registry.register(BuiltInRegistries.DATA_COMPONENT_TYPE, SinoPartido.id("forma"), DataComponentType.<Integer>builder().persistent(Codec.INT).networkSynchronized(ByteBufCodecs.VAR_INT).build());
    public static final DataComponentType<Integer> REFINO = Registry.register(BuiltInRegistries.DATA_COMPONENT_TYPE, SinoPartido.id("refino"), DataComponentType.<Integer>builder().persistent(Codec.INT).networkSynchronized(ByteBufCodecs.VAR_INT).build());
    public static final DataComponentType<Integer> FEITICO = Registry.register(BuiltInRegistries.DATA_COMPONENT_TYPE, SinoPartido.id("feitico"),
            DataComponentType.<Integer>builder().persistent(Codec.INT).networkSynchronized(ByteBufCodecs.VAR_INT).build());

    // ---------------------------------------------------------------- partículas
    public static final ParticleType<ColorParticleOption> BRILHO = Registry.register(BuiltInRegistries.PARTICLE_TYPE, SinoPartido.id("brilho"),
            FabricParticleTypes.complex(true, ColorParticleOption::codec, ColorParticleOption::streamCodec));
    public static final SimpleParticleType NOTA = Registry.register(BuiltInRegistries.PARTICLE_TYPE, SinoPartido.id("runa"), FabricParticleTypes.simple(true));

    // ---------------------------------------------------------------- sons
    public static final SoundEvent SOM_BADALADA = som("badalada");
    public static final SoundEvent SOM_APARO = som("aparo");
    public static final SoundEvent SOM_CONJURA = som("conjura");
    public static final SoundEvent SOM_FENDA = som("fenda");
    public static final SoundEvent SOM_RUGIDO = som("rugido");
    public static final SoundEvent SOM_ESQUIVA = som("esquiva");
    public static final SoundEvent SOM_NIVEL = som("nivel");
    public static final SoundEvent SOM_CORRENTE = som("corrente");
    public static final SoundEvent MUSICA_CIDADE = som("musica_cidade"), MUSICA_BADALADA = som("musica_badalada"), MUSICA_CHEFE = som("musica_chefe");

    private static SoundEvent som(String n) {
        return Registry.register(BuiltInRegistries.SOUND_EVENT, SinoPartido.id(n), SoundEvent.createVariableRangeEvent(SinoPartido.id(n)));
    }

    // ---------------------------------------------------------------- efeitos
    public static final Holder<MobEffect> ATORDOADO = Registry.registerForHolder(BuiltInRegistries.MOB_EFFECT, SinoPartido.id("atordoado"), Efeitos.atordoado());
    public static final Holder<MobEffect> ENRAIZADO = Registry.registerForHolder(BuiltInRegistries.MOB_EFFECT, SinoPartido.id("enraizado"), Efeitos.enraizado());
    public static final Holder<MobEffect> FURIA = Registry.registerForHolder(BuiltInRegistries.MOB_EFFECT, SinoPartido.id("furia"), Efeitos.furia());

    // ---------------------------------------------------------------- blocos
    public static final Map<String, Block> BLOCOS = new LinkedHashMap<>();
    public static final Block MINERIO_SONANTE = bloco("minerio_sonante", new DropExperienceBlock(UniformInt.of(2, 5), BlockBehaviour.Properties.of().mapColor(MapColor.STONE).strength(3f, 3f).requiresCorrectToolForDrops()));
    public static final Block MINERIO_SONANTE_ARDOSIA = bloco("minerio_sonante_ardosia", new DropExperienceBlock(UniformInt.of(2, 5), BlockBehaviour.Properties.of().mapColor(MapColor.DEEPSLATE).sound(SoundType.DEEPSLATE).strength(4.5f, 3f).requiresCorrectToolForDrops()));
    public static final Block BLOCO_SONANTE = bloco("bloco_sonante", new Block(BlockBehaviour.Properties.of().mapColor(MapColor.GOLD).sound(SoundType.COPPER).strength(5f, 6f).requiresCorrectToolForDrops()));
    public static final Block ROCHA_VEIO = bloco("rocha_veio", new Block(BlockBehaviour.Properties.of().mapColor(MapColor.COLOR_CYAN).strength(2.5f, 6f).lightLevel(s -> 7).requiresCorrectToolForDrops()));
    public static final Block CRISTAL_VEIO = bloco("cristal_veio", new CristalVeio(BlockBehaviour.Properties.of().mapColor(MapColor.COLOR_CYAN).sound(SoundType.AMETHYST_CLUSTER).strength(0.8f).lightLevel(s -> 11).noOcclusion().noCollission()));
    public static final Block OLHO_VEIO = bloco("olho_veio", new OlhoVeio(BlockBehaviour.Properties.of().mapColor(MapColor.COLOR_CYAN).sound(SoundType.AMETHYST).strength(-1f, 3600000f).lightLevel(s -> 15)));
    public static final Block ALTAR_SINO = bloco("altar_sino", new AltarSino(BlockBehaviour.Properties.of().mapColor(MapColor.COLOR_BLACK).sound(SoundType.NETHERITE_BLOCK).strength(-1f, 3600000f).lightLevel(s -> 6).noOcclusion()));
    public static final Block TIJOLO_REINO = bloco("tijolo_entalhado", new Block(BlockBehaviour.Properties.of().mapColor(MapColor.SAND).strength(2f, 6f).requiresCorrectToolForDrops()));

    public static final Block SELO = bloco("selo", new Selo(BlockBehaviour.Properties.of().mapColor(MapColor.COLOR_PURPLE).sound(SoundType.NETHERITE_BLOCK).strength(-1f, 3600000f).lightLevel(s -> 10)));
    public static final Block SINETA = bloco("sineta", new Sineta(BlockBehaviour.Properties.of().mapColor(MapColor.GOLD).sound(SoundType.COPPER).strength(-1f, 3600000f).lightLevel(s -> 8).noOcclusion()));
    public static final Block PORTA_TRANCADA = bloco("porta_trancada", new PortaTrancada(BlockBehaviour.Properties.of().mapColor(MapColor.COLOR_BLACK).sound(SoundType.NETHERITE_BLOCK).strength(-1f, 3600000f).lightLevel(s -> 5)));
    public static final Block BARREIRA = bloco("barreira_de_eco", new net.minecraft.world.level.block.TransparentBlock(BlockBehaviour.Properties.of().mapColor(MapColor.COLOR_PURPLE).sound(SoundType.AMETHYST).strength(-1f, 3600000f).lightLevel(s -> 9).noOcclusion().noLootTable()));
    public static final Block AMPULHETA = bloco("ampulheta", new Ampulheta(BlockBehaviour.Properties.of().mapColor(MapColor.GOLD).sound(SoundType.COPPER).strength(2f, 6f).lightLevel(s -> 7).noOcclusion()));
    public static final net.minecraft.world.level.block.entity.BlockEntityType<SeloEntidade> SELO_ENTIDADE = Registry.register(BuiltInRegistries.BLOCK_ENTITY_TYPE, SinoPartido.id("selo"), net.minecraft.world.level.block.entity.BlockEntityType.Builder.of(SeloEntidade::new, SELO).build(null));
    public static final Block FOGAREIRO = bloco("fogareiro", new Fogareiro(BlockBehaviour.Properties.of().mapColor(MapColor.METAL).sound(SoundType.LANTERN).strength(1.5f, 4f).lightLevel(x -> 9).noOcclusion()));
    public static final net.minecraft.world.level.block.entity.BlockEntityType<FogareiroEntidade> FOGAREIRO_ENTIDADE = Registry.register(BuiltInRegistries.BLOCK_ENTITY_TYPE, SinoPartido.id("fogareiro"), net.minecraft.world.level.block.entity.BlockEntityType.Builder.of(FogareiroEntidade::new, FOGAREIRO).build(null));
    public static final Block ROCHA_CADENTE = bloco("rocha_cadente", new Block(BlockBehaviour.Properties.of().mapColor(MapColor.COLOR_BLUE).strength(3f, 8f).lightLevel(s -> 3).requiresCorrectToolForDrops()));
    public static final Block NUCLEO_CADENTE = bloco("nucleo_cadente", new DropExperienceBlock(UniformInt.of(6, 12), BlockBehaviour.Properties.of().mapColor(MapColor.COLOR_BLUE).sound(SoundType.AMETHYST).strength(5f, 8f).lightLevel(s -> 14).requiresCorrectToolForDrops()));

    private static <T extends Block> T bloco(String n, T b) {
        Registry.register(BuiltInRegistries.BLOCK, SinoPartido.id(n), b);
        Registry.register(BuiltInRegistries.ITEM, SinoPartido.id(n), new BlockItem(b, new Item.Properties()));
        BLOCOS.put(n, b);
        return b;
    }

    // ---------------------------------------------------------------- itens
    public static final Map<String, Item> ITENS = new LinkedHashMap<>();
    public static final Map<Juramento, Item> RELIQUIAS = new EnumMap<>(Juramento.class);
    public static final Item LAMINA = reliquia("lamina_juramentada", Juramento.GUERREIRO, new ReliquiaItem(Juramento.GUERREIRO, 7, -2.4f, 0));
    public static final Item ARCO = reliquia("arco_juramentado", Juramento.ARQUEIRO, new ReliquiaArco());
    public static final Item LANCA = reliquia("lanca_juramentada", Juramento.LANCEIRO, new ReliquiaItem(Juramento.LANCEIRO, 6, -2.6f, 1.75));
    public static final Item BALUARTE = reliquia("baluarte_juramentado", Juramento.GUARDIAO, new ReliquiaItem(Juramento.GUARDIAO, 5, -2.5f, 0));

    public static final Item DOBRAO = item("dobrao", new Item(new Item.Properties().stacksTo(64)));
    public static final Item SONANTE_BRUTO = item("sonante_bruto", new Item(new Item.Properties()));
    public static final Item LINGOTE_SONANTE = item("lingote_sonante", new Item(new Item.Properties()));
    public static final Item ESTILHACO_VEIO = item("estilhaco_veio", new Item(new Item.Properties()));
    public static final Item ESSENCIA = item("essencia_da_fenda", new Item(new Item.Properties()));
    public static final Item FRAGMENTO = item("fragmento_do_sino", new Item(new Item.Properties().rarity(Rarity.EPIC).stacksTo(16)));
    public static final Item PERGAMINHO = item("pergaminho", new PergaminhoItem(new Item.Properties().stacksTo(1).rarity(Rarity.UNCOMMON)));
    public static final Item RUNA_BRASA = item("runa_brasa", new RunaItem(1));
    public static final Item RUNA_MARE = item("runa_mare", new RunaItem(2));
    public static final Item RUNA_PENUMBRA = item("runa_penumbra", new RunaItem(3));
    public static final Item RUNA_VEIO = item("runa_veio", new RunaItem(4));
    public static final Item POCAO_VIDA = item("elixir_vida", new ElixirItem(0));
    public static final Item POCAO_MANA = item("elixir_mana", new ElixirItem(1));
    public static final Item BUSSOLA = item("bussola_dos_reinos", new BussolaItem(new Item.Properties().stacksTo(1)));
    public static final Item COROA = item("coroa", new Item(new Item.Properties().rarity(Rarity.UNCOMMON)));
    public static final Item FERRO_CADENTE = item("ferro_cadente", new Item(new Item.Properties().rarity(Rarity.RARE).fireResistant()));
    public static final Item LINGOTE_CADENTE = item("lingote_cadente", new Item(new Item.Properties().rarity(Rarity.RARE).fireResistant()));
    public static final Item ELIXIR_FURIA = item("elixir_furia", new ElixirItem(2));
    public static final Item ELIXIR_PEDRA = item("elixir_pedra", new ElixirItem(3));
    public static final Item UNGUENTO = item("unguento", new ElixirItem(4));
    public static final Item CORNETA = item("corneta_da_fenda", new CornetaItem());
    public static final Item CHAVE_AVESSO = item("chave_do_avesso", new ChaveItem());
    public static final Item OVO_ONCA = item("ovo_de_onca_brasa", new OvoOncaItem());
    public static final Map<String, Item> PLANTAS = new LinkedHashMap<>();
    static { for (String n : new String[]{"casa", "ferreiro", "torre_mago", "feira", "horta", "estalagem"}) PLANTAS.put(n, item("planta_" + n, new PlantaItem(n))); }
    /** Caça, piranha, raiz, esporo, asa e gelo, nesta ordem. */
    public static final java.util.List<Item> INGREDIENTES = java.util.stream.Stream.of("carne_de_caca", "file_de_piranha", "raiz_brava", "chapeu_de_esporo", "asa_de_morcegal", "gelo_doce").map(n -> (Item) item(n, new Item(new Item.Properties().food(new net.minecraft.world.food.FoodProperties.Builder().nutrition(2).saturationModifier(0.2f).build())))).toList();
    public static final java.util.List<Item> PRATOS = java.util.Arrays.stream(br.chede.sinopartido.core.Receita.values()).map(r -> (Item) item(r.id(), new PratoItem(r))).toList();
    public static final Item GOROROBA = item("gororoba", new Item(new Item.Properties().food(new net.minecraft.world.food.FoodProperties.Builder().nutrition(4).saturationModifier(0.2f).effect(new net.minecraft.world.effect.MobEffectInstance(net.minecraft.world.effect.MobEffects.CONFUSION, 160), 0.5f).build())));
    public static final Item CHAVE_PARTIDA = item("chave_partida", new Item(new Item.Properties().rarity(Rarity.UNCOMMON).stacksTo(8)));
    /** Um por chefe de masmorra, na ordem dos temas, e o do Reverso. Funcionam na outra mão. */
    public static final java.util.List<Item> TALISMAS = java.util.List.of(
            talisma("talisma_costela", net.minecraft.world.entity.ai.attributes.Attributes.MAX_HEALTH, 6, false, net.minecraft.world.entity.ai.attributes.Attributes.ARMOR, 3, false),
            talisma("talisma_olho", net.minecraft.world.entity.ai.attributes.Attributes.ENTITY_INTERACTION_RANGE, 0.6, false, net.minecraft.world.entity.ai.attributes.Attributes.ATTACK_SPEED, 0.12, true),
            talisma("talisma_brasa", net.minecraft.world.entity.ai.attributes.Attributes.ATTACK_DAMAGE, 0.15, true, net.minecraft.world.entity.ai.attributes.Attributes.BURNING_TIME, -0.8, true),
            talisma("talisma_ambar", net.minecraft.world.entity.ai.attributes.Attributes.MOVEMENT_SPEED, 0.12, true, net.minecraft.world.entity.ai.attributes.Attributes.SAFE_FALL_DISTANCE, 5, false),
            talisma("talisma_reflexo", net.minecraft.world.entity.ai.attributes.Attributes.ATTACK_DAMAGE, 0.12, true, net.minecraft.world.entity.ai.attributes.Attributes.MAX_HEALTH, 8, false),
            talisma("talisma_concha", net.minecraft.world.entity.ai.attributes.Attributes.OXYGEN_BONUS, 8, false, net.minecraft.world.entity.ai.attributes.Attributes.ARMOR, 4, false));
    private static Item talisma(String n, net.minecraft.core.Holder<net.minecraft.world.entity.ai.attributes.Attribute> a, double x, boolean px, net.minecraft.core.Holder<net.minecraft.world.entity.ai.attributes.Attribute> b, double y, boolean py) {
        var g = net.minecraft.world.entity.EquipmentSlotGroup.OFFHAND; var m = net.minecraft.world.item.component.ItemAttributeModifiers.builder().add(a, mod(n + "_a", x, px), g).add(b, mod(n + "_b", y, py), g).build();
        return item(n, new Item(new Item.Properties().stacksTo(1).rarity(Rarity.EPIC).attributes(m)));
    }
    private static net.minecraft.world.entity.ai.attributes.AttributeModifier mod(String n, double v, boolean p) { return new net.minecraft.world.entity.ai.attributes.AttributeModifier(SinoPartido.id(n), v, p ? net.minecraft.world.entity.ai.attributes.AttributeModifier.Operation.ADD_MULTIPLIED_BASE : net.minecraft.world.entity.ai.attributes.AttributeModifier.Operation.ADD_VALUE); }
    public static final Item APITO_OSSO = item("apito_de_osso", new ApitoOssoItem());
    public static final Item APITO = item("apito_tatuacu", new ApitoItem(new Item.Properties().stacksTo(1).rarity(Rarity.RARE)));

    public static final Holder<ArmorMaterial> MAT_SONANTE = Registry.registerForHolder(BuiltInRegistries.ARMOR_MATERIAL, SinoPartido.id("sonante"), new ArmorMaterial(
            Map.of(ArmorItem.Type.HELMET, 3, ArmorItem.Type.CHESTPLATE, 8, ArmorItem.Type.LEGGINGS, 6, ArmorItem.Type.BOOTS, 3, ArmorItem.Type.BODY, 9),
            16, net.minecraft.sounds.SoundEvents.ARMOR_EQUIP_GOLD, () -> Ingredient.of(LINGOTE_SONANTE),
            List.of(new ArmorMaterial.Layer(SinoPartido.id("sonante"))), 1.5f, 0.05f));
    public static final Item ELMO = item("elmo_sonante", new ArmorItem(MAT_SONANTE, ArmorItem.Type.HELMET, new Item.Properties().durability(ArmorItem.Type.HELMET.getDurability(28))));
    public static final Item PEITORAL = item("peitoral_sonante", new ArmorItem(MAT_SONANTE, ArmorItem.Type.CHESTPLATE, new Item.Properties().durability(ArmorItem.Type.CHESTPLATE.getDurability(28))));
    public static final Item CALCA = item("calca_sonante", new ArmorItem(MAT_SONANTE, ArmorItem.Type.LEGGINGS, new Item.Properties().durability(ArmorItem.Type.LEGGINGS.getDurability(28))));
    public static final Item BOTAS = item("botas_sonante", new ArmorItem(MAT_SONANTE, ArmorItem.Type.BOOTS, new Item.Properties().durability(ArmorItem.Type.BOOTS.getDurability(28))));

    private static Holder<ArmorMaterial> material(String n, int c, int p, int l, int b, float dureza, float firme, java.util.function.Supplier<Item> reparo) {
        return Registry.registerForHolder(BuiltInRegistries.ARMOR_MATERIAL, SinoPartido.id(n), new ArmorMaterial(Map.of(ArmorItem.Type.HELMET, c, ArmorItem.Type.CHESTPLATE, p, ArmorItem.Type.LEGGINGS, l, ArmorItem.Type.BOOTS, b, ArmorItem.Type.BODY, 11),
                18, net.minecraft.sounds.SoundEvents.ARMOR_EQUIP_NETHERITE, () -> Ingredient.of(reparo.get()), List.of(new ArmorMaterial.Layer(SinoPartido.id(n))), dureza, firme));
    }
    private static Item peca(Holder<ArmorMaterial> m, String n, ArmorItem.Type t, int d) { return item(n, new ArmorItem(m, t, new Item.Properties().rarity(m == MAT_CADENTE ? Rarity.EPIC : Rarity.RARE).durability(t.getDurability(d)))); }
    public static final Holder<ArmorMaterial> MAT_VEIO = material("veio", 3, 8, 6, 3, 2.5f, 0.05f, () -> ESTILHACO_VEIO);
    public static final Holder<ArmorMaterial> MAT_CADENTE = material("cadente", 4, 9, 7, 4, 3.5f, 0.1f, () -> LINGOTE_CADENTE);
    public static final Item ELMO_VEIO = peca(MAT_VEIO, "elmo_veio", ArmorItem.Type.HELMET, 34), PEITORAL_VEIO = peca(MAT_VEIO, "peitoral_veio", ArmorItem.Type.CHESTPLATE, 34), CALCA_VEIO = peca(MAT_VEIO, "calca_veio", ArmorItem.Type.LEGGINGS, 34), BOTAS_VEIO = peca(MAT_VEIO, "botas_veio", ArmorItem.Type.BOOTS, 34);
    public static final Item ELMO_CADENTE = peca(MAT_CADENTE, "elmo_cadente", ArmorItem.Type.HELMET, 42), PEITORAL_CADENTE = peca(MAT_CADENTE, "peitoral_cadente", ArmorItem.Type.CHESTPLATE, 42), CALCA_CADENTE = peca(MAT_CADENTE, "calca_cadente", ArmorItem.Type.LEGGINGS, 42), BOTAS_CADENTE = peca(MAT_CADENTE, "botas_cadente", ArmorItem.Type.BOOTS, 42);

    private static <T extends Item> T item(String n, T i) {
        Registry.register(BuiltInRegistries.ITEM, SinoPartido.id(n), i);
        ITENS.put(n, i);
        return i;
    }

    private static Item reliquia(String n, Juramento j, Item i) { RELIQUIAS.put(j, i); return item(n, i); }

    // ---------------------------------------------------------------- entidades
    public static final Map<TipoMonstro, EntityType<Monstro>> MONSTROS = new EnumMap<>(TipoMonstro.class);
    public static final Map<TipoChefe, EntityType<Chefe>> CHEFES = new EnumMap<>(TipoChefe.class);
    static {
        for (TipoMonstro t : TipoMonstro.values()) {
            EntityType<Monstro> e = entidade(t.id, EntityType.Builder.<Monstro>of((tipo, l) -> new Monstro(tipo, l, t), MobCategory.MONSTER).sized(t.largura, t.altura).clientTrackingRange(10));
            MONSTROS.put(t, e);
            FabricDefaultAttributeRegistry.register(e, Monstro.atributos(t));
        }
        for (TipoChefe t : TipoChefe.values()) {
            EntityType<Chefe> e = entidade(t.id, EntityType.Builder.<Chefe>of((tipo, l) -> new Chefe(tipo, l, t), MobCategory.MONSTER).sized(t.largura, t.altura).fireImmune().clientTrackingRange(16));
            CHEFES.put(t, e);
            FabricDefaultAttributeRegistry.register(e, Chefe.atributos(t));
        }
    }
    public static final Map<TipoFera, EntityType<Fera>> FERAS = new EnumMap<>(TipoFera.class);
    static { for (TipoFera t : TipoFera.values()) { EntityType<Fera> e = entidade(t.id, EntityType.Builder.<Fera>of((tipo, l) -> new Fera(tipo, l, t), t == TipoFera.BOTO ? MobCategory.WATER_CREATURE : MobCategory.CREATURE).sized(t.largura, t.altura).passengerAttachments(t.sela).clientTrackingRange(10)); FERAS.put(t, e); FabricDefaultAttributeRegistry.register(e, Fera.atributos(t)); } }
    public static final EntityType<Morador> MORADOR = entidade("morador", EntityType.Builder.<Morador>of(Morador::new, MobCategory.MISC).sized(0.6f, 1.9f).clientTrackingRange(10));
    public static final EntityType<Companheiro> COMPANHEIRO = entidade("companheiro", EntityType.Builder.<Companheiro>of(Companheiro::new, MobCategory.MISC).sized(0.6f, 1.9f).clientTrackingRange(10));
    public static final EntityType<Tatuacu> TATUACU = entidade("tatuacu", EntityType.Builder.<Tatuacu>of(Tatuacu::new, MobCategory.MISC).sized(1.5f, 1.4f).passengerAttachments(1.35f).clientTrackingRange(10));
    public static final EntityType<Rival> RIVAL = entidade("rival", EntityType.Builder.<Rival>of(Rival::new, MobCategory.MONSTER).sized(0.6f, 1.9f).fireImmune().clientTrackingRange(12));
    public static final EntityType<Onca> ONCA = entidade("onca_brasa", EntityType.Builder.<Onca>of(Onca::new, MobCategory.MISC).sized(1.2f, 1.3f).passengerAttachments(1.2f).fireImmune().clientTrackingRange(10));
    public static final net.minecraft.world.inventory.MenuType<MenuRelicario> MENU_RELICARIO = Registry.register(BuiltInRegistries.MENU, SinoPartido.id("relicario"), new net.minecraft.world.inventory.MenuType<>(MenuRelicario::new, net.minecraft.world.flag.FeatureFlags.VANILLA_SET));
    public static final net.minecraft.world.inventory.MenuType<MenuCompanheiro> MENU_COMPANHEIRO = Registry.register(BuiltInRegistries.MENU, SinoPartido.id("companheiro"), new net.fabricmc.fabric.api.screenhandler.v1.ExtendedScreenHandlerType<>(MenuCompanheiro::new, ByteBufCodecs.VAR_INT));
    public static final EntityType<Projetil> PROJETIL = entidade("projetil", EntityType.Builder.<Projetil>of(Projetil::new, MobCategory.MISC).sized(0.5f, 0.5f).clientTrackingRange(8).updateInterval(2));
    public static final EntityType<Fenda> FENDA = entidade("fenda", EntityType.Builder.<Fenda>of(Fenda::new, MobCategory.MISC).sized(1.6f, 3.2f).fireImmune().clientTrackingRange(12));

    private static <T extends Entity> EntityType<T> entidade(String n, EntityType.Builder<T> b) {
        return Registry.register(BuiltInRegistries.ENTITY_TYPE, SinoPartido.id(n), b.build(n));
    }

    public static void iniciar() {
        FabricDefaultAttributeRegistry.register(MORADOR, Morador.atributos());
        FabricDefaultAttributeRegistry.register(COMPANHEIRO, Companheiro.atributos());
        FabricDefaultAttributeRegistry.register(RIVAL, Rival.atributos());
        FabricDefaultAttributeRegistry.register(ONCA, Onca.atributos());
        FabricDefaultAttributeRegistry.register(TATUACU, Tatuacu.atributos());
        TipoMonstro[] tm = TipoMonstro.values();
        for (TipoMonstro t : tm) item("ovo_" + t.id, new SpawnEggItem(MONSTROS.get(t), t.cor1, t.cor2, new Item.Properties()));
        for (TipoFera t : TipoFera.values()) item("ovo_" + t.id, new SpawnEggItem(FERAS.get(t), t.cor1, t.cor2, new Item.Properties()));
        for (TipoChefe t : TipoChefe.values()) item("ovo_" + t.id, new SpawnEggItem(CHEFES.get(t), t.cor1, t.cor2, new Item.Properties()));

        Registry.register(BuiltInRegistries.CREATIVE_MODE_TAB, SinoPartido.id("geral"), FabricItemGroup.builder()
                .icon(() -> new ItemStack(FRAGMENTO)).title(Component.translatable("itemGroup.sinopartido"))
                .displayItems((p, o) -> {
                    for (Item r : RELIQUIAS.values()) for (int t = 1; t < 4; t++) { ItemStack s = new ItemStack(r); br.chede.sinopartido.core.Tempera.aplicar(s, t, 0); o.accept(s); }
                    ITENS.forEach((n, i) -> { if (i != PERGAMINHO) o.accept(i); });
                    for (Feitico f : Feitico.values()) o.accept(PergaminhoItem.de(f));
                    BLOCOS.values().forEach(o::accept);
                }).build());
    }
}
