package br.com.gritodepoder;

import br.com.gritodepoder.entidade.GolpeSolto;
import br.com.gritodepoder.entidade.Invocado;
import br.com.gritodepoder.entidade.Kurama;
import br.com.gritodepoder.entidade.Mahoraga;
import br.com.gritodepoder.entidade.MestreSapo;
import br.com.gritodepoder.entidade.RaposaBoreal;
import br.com.gritodepoder.entidade.SoldadoSombra;
import br.com.gritodepoder.fala.ChatDeVoz;
import br.com.gritodepoder.poder.Escudos;
import br.com.gritodepoder.poder.Lutadores;
import br.com.gritodepoder.poder.Mundo;
import br.com.gritodepoder.poder.Poder;
import br.com.gritodepoder.rede.EfeitoS2C;
import br.com.gritodepoder.rede.EsperasS2C;
import br.com.gritodepoder.rede.EstadoS2C;
import br.com.gritodepoder.rede.FalaC2S;
import br.com.gritodepoder.rede.FalaS2C;
import br.com.gritodepoder.rede.VozC2S;
import com.mojang.brigadier.arguments.StringArgumentType;
import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.command.v2.CommandRegistrationCallback;
import net.fabricmc.fabric.api.object.builder.v1.entity.FabricDefaultAttributeRegistry;
import net.fabricmc.fabric.api.entity.event.v1.ServerLivingEntityEvents;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerLifecycleEvents;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.fabricmc.fabric.api.event.player.AttackBlockCallback;
import net.fabricmc.fabric.api.event.player.AttackEntityCallback;
import net.fabricmc.fabric.api.gamerule.v1.GameRuleFactory;
import net.fabricmc.fabric.api.gamerule.v1.GameRuleRegistry;
import net.fabricmc.fabric.api.networking.v1.PayloadTypeRegistry;
import net.fabricmc.fabric.api.networking.v1.ServerPlayConnectionEvents;
import net.fabricmc.fabric.api.networking.v1.ServerPlayNetworking;
import net.minecraft.commands.Commands;
import net.minecraft.commands.SharedSuggestionProvider;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.registries.Registries;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.ResourceKey;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.damagesource.DamageType;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.MobCategory;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.phys.Vec3;
import net.minecraft.world.level.GameRules;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

import java.util.Arrays;

public class GritoDePoder implements ModInitializer {
    public static final String ID = "gritodepoder";
    public static final Logger LOG = LoggerFactory.getLogger("Grito de Poder");

    public static final ResourceKey<DamageType> DANO_ENERGIA = ResourceKey.create(Registries.DAMAGE_TYPE, id("energia"));

    /** /gamerule poderesQuebramBlocos false protege as construções. */
    public static final GameRules.Key<GameRules.BooleanValue> QUEBRAM_BLOCOS = GameRuleRegistry.register(
            "poderesQuebramBlocos", GameRules.Category.PLAYER, GameRuleFactory.createBooleanRule(true));

    /** /gamerule chatDeVoz false desliga a conversa por proximidade no servidor inteiro. */
    public static final GameRules.Key<GameRules.BooleanValue> CHAT_DE_VOZ = GameRuleRegistry.register(
            "chatDeVoz", GameRules.Category.CHAT, GameRuleFactory.createBooleanRule(true));

    public static final EntityType<GolpeSolto> GOLPE = Registry.register(
            BuiltInRegistries.ENTITY_TYPE, id("golpe"),
            EntityType.Builder.<GolpeSolto>of(GolpeSolto::new, MobCategory.MISC)
                    .sized(0.5F, 0.5F).clientTrackingRange(16).updateInterval(1).fireImmune().build("golpe"));

    public static final EntityType<Mahoraga> MAHORAGA = invocado("mahoraga", EntityType.Builder.<Mahoraga>of(Mahoraga::new, MobCategory.MISC).sized(1.5F, 4.2F).eyeHeight(3.7F));
    public static final EntityType<MestreSapo> MESTRE_SAPO = invocado("mestre_sapo", EntityType.Builder.<MestreSapo>of(MestreSapo::new, MobCategory.MISC).sized(7F, 10F).eyeHeight(9.4F).passengerAttachments(new Vec3(0, 12, 3.2)));
    public static final EntityType<Kurama> KURAMA = invocado("kurama", EntityType.Builder.<Kurama>of(Kurama::new, MobCategory.MISC).sized(6.5F, 11F).eyeHeight(10.4F).passengerAttachments(new Vec3(0, 16.9, 8.2)));

    public static final EntityType<RaposaBoreal> RAPOSA_BOREAL = invocado("raposa_boreal", EntityType.Builder.<RaposaBoreal>of(RaposaBoreal::new, MobCategory.MISC).sized(4.4F, 10.4F).eyeHeight(10F).passengerAttachments(new Vec3(0, 10.1, -0.4)));
    public static final EntityType<SoldadoSombra> SOLDADO = invocado("soldado_sombra", EntityType.Builder.<SoldadoSombra>of(SoldadoSombra::new, MobCategory.MISC).sized(0.6F, 1.95F).eyeHeight(1.7F));

    private static <T extends Invocado> EntityType<T> invocado(String nome, EntityType.Builder<T> b) {
        return Registry.register(BuiltInRegistries.ENTITY_TYPE, id(nome), b.clientTrackingRange(10).fireImmune().noSave().noSummon().build(nome));
    }

    public static ResourceLocation id(String caminho) {
        return ResourceLocation.fromNamespaceAndPath(ID, caminho);
    }

    @Override
    public void onInitialize() {
        Sons.registrar();
        FabricDefaultAttributeRegistry.register(RAPOSA_BOREAL, Invocado.atributos(320, 0.5, 22).add(Attributes.STEP_HEIGHT, 4));
        FabricDefaultAttributeRegistry.register(SOLDADO, Invocado.atributos(40, 0.34, 9).add(Attributes.STEP_HEIGHT, 1.2));
        FabricDefaultAttributeRegistry.register(MAHORAGA, Invocado.atributos(300, 0.37, 20));
        FabricDefaultAttributeRegistry.register(MESTRE_SAPO, Invocado.atributos(320, 0.4, 24).add(Attributes.STEP_HEIGHT, 4));
        FabricDefaultAttributeRegistry.register(KURAMA, Invocado.atributos(400, 0.46, 30).add(Attributes.STEP_HEIGHT, 4));

        PayloadTypeRegistry.playC2S().register(VozC2S.TYPE, VozC2S.CODEC);
        PayloadTypeRegistry.playC2S().register(FalaC2S.TYPE, FalaC2S.CODEC);
        PayloadTypeRegistry.playS2C().register(FalaS2C.TYPE, FalaS2C.CODEC);
        PayloadTypeRegistry.playS2C().register(EstadoS2C.TYPE, EstadoS2C.CODEC);
        PayloadTypeRegistry.playS2C().register(EsperasS2C.TYPE, EsperasS2C.CODEC);
        PayloadTypeRegistry.playS2C().register(EfeitoS2C.TYPE, EfeitoS2C.CODEC);
        ServerPlayNetworking.registerGlobalReceiver(VozC2S.TYPE, (voz, ctx) -> Lutadores.ouvir(ctx.player(), voz));
        ServerPlayNetworking.registerGlobalReceiver(FalaC2S.TYPE, (fala, ctx) -> ChatDeVoz.falar(ctx.player(), fala));

        ServerLivingEntityEvents.ALLOW_DAMAGE.register((alvo, fonte, dano) -> !Escudos.segurou(alvo, fonte) && (!(alvo instanceof net.minecraft.server.level.ServerPlayer p) || !Lutadores.desviou(p, fonte)));
        ServerTickEvents.END_SERVER_TICK.register(Lutadores::tick);
        ServerPlayConnectionEvents.DISCONNECT.register((h, s) -> {
            Lutadores.sair(h.getPlayer());
            ChatDeVoz.esquecer(h.getPlayer());
        });
        // Antes de salvar e fechar, o que era passageiro (parede, gelo) volta a ser como era.
        ServerLifecycleEvents.SERVER_STOPPING.register(s -> Mundo.desfazerTudo());
        ServerLifecycleEvents.SERVER_STOPPED.register(s -> {
            Lutadores.limpar();
            ChatDeVoz.limpar();
        });

        AttackEntityCallback.EVENT.register((jogador, mundo, mao, alvo, hit) -> {
            if (jogador instanceof ServerPlayer sp && Lutadores.acertarComRasengan(sp, alvo.position().add(0, alvo.getBbHeight() * 0.5, 0)))
                return InteractionResult.SUCCESS;
            return InteractionResult.PASS;
        });
        AttackBlockCallback.EVENT.register((jogador, mundo, mao, pos, lado) -> {
            if (jogador instanceof ServerPlayer sp && Lutadores.acertarComRasengan(sp, pos.getCenter()))
                return InteractionResult.SUCCESS;
            return InteractionResult.PASS;
        });

        registrarComandos();
    }

    /** Comandos de trapaça/teste (precisam de permissão de operador). */
    private static void registrarComandos() {
        CommandRegistrationCallback.EVENT.register((d, reg, amb) -> d.register(Commands.literal("grito")
                .requires(s -> s.hasPermission(2))
                .then(Commands.literal("ki").executes(c -> {
                    Lutadores.encherKi(c.getSource().getPlayerOrException());
                    c.getSource().sendSuccess(() -> Component.translatable("gritodepoder.comando.ki"), false);
                    return 1;
                }))
                .then(Commands.literal("soltar").then(Commands.argument("poder", StringArgumentType.word())
                        .suggests((c, b) -> SharedSuggestionProvider.suggest(Arrays.stream(Poder.TODOS).map(p -> p.id), b))
                        .executes(c -> {
                            Poder p = Poder.porId(StringArgumentType.getString(c, "poder"));
                            if (p == null) {
                                c.getSource().sendFailure(Component.translatable("gritodepoder.comando.desconhecido"));
                                return 0;
                            }
                            Lutadores.liberar(c.getSource().getPlayerOrException());
                            Lutadores.ouvir(c.getSource().getPlayerOrException(),
                                    new VozC2S((byte) p.ordinal(), VozC2S.SOLTAR, 0.8F));
                            return 1;
                        })))));
    }
}
