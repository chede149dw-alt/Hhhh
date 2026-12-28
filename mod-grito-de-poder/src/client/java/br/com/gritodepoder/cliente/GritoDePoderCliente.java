package br.com.gritodepoder.cliente;

import br.com.gritodepoder.GritoDePoder;
import br.com.gritodepoder.Sons;
import br.com.gritodepoder.cliente.fala.VozesPorPerto;
import br.com.gritodepoder.cliente.render.CabeloSaiyajin;
import br.com.gritodepoder.cliente.render.CamadaArmadura;
import br.com.gritodepoder.cliente.render.CorpoVermelho;
import br.com.gritodepoder.cliente.render.DesenhoSoldado;
import br.com.gritodepoder.cliente.render.DesenhoGigante;
import br.com.gritodepoder.cliente.render.DesenhoMahoraga;
import br.com.gritodepoder.cliente.render.DesenhoPoderes;
import br.com.gritodepoder.cliente.render.Efeitos;
import br.com.gritodepoder.cliente.render.Tremor;
import br.com.gritodepoder.entidade.GolpeSolto;
import br.com.gritodepoder.poder.Fase;
import br.com.gritodepoder.poder.Poder;
import br.com.gritodepoder.rede.EfeitoS2C;
import br.com.gritodepoder.rede.EsperasS2C;
import br.com.gritodepoder.rede.EstadoS2C;
import br.com.gritodepoder.rede.FalaS2C;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.fabricmc.fabric.api.client.keybinding.v1.KeyBindingHelper;
import net.fabricmc.fabric.api.client.networking.v1.ClientPlayConnectionEvents;
import net.fabricmc.fabric.api.client.networking.v1.ClientPlayNetworking;
import net.fabricmc.fabric.api.client.rendering.v1.EntityModelLayerRegistry;
import net.fabricmc.fabric.api.client.rendering.v1.EntityRendererRegistry;
import net.fabricmc.fabric.api.client.rendering.v1.HudRenderCallback;
import net.fabricmc.fabric.api.client.rendering.v1.LivingEntityFeatureRendererRegistrationCallback;
import net.fabricmc.fabric.api.client.rendering.v1.WorldRenderEvents;
import net.minecraft.client.KeyMapping;
import net.minecraft.client.Minecraft;
import net.minecraft.client.renderer.entity.NoopRenderer;
import net.minecraft.client.renderer.entity.player.PlayerRenderer;
import net.minecraft.core.BlockPos;
import net.minecraft.core.particles.BlockParticleOption;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.network.chat.Component;
import net.minecraft.util.Mth;
import net.minecraft.util.RandomSource;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.level.block.state.BlockState;
import org.lwjgl.glfw.GLFW;

public class GritoDePoderCliente implements ClientModInitializer {
    private static ControleVoz voz;
    private static KeyMapping teclaMicrofone, teclaTela, teclaFalar;

    public static ControleVoz voz() {
        return voz;
    }

    @Override
    public void onInitializeClient() {
        voz = new ControleVoz();
        teclaMicrofone = tecla("microfone", GLFW.GLFW_KEY_H);
        teclaTela = tecla("tela", GLFW.GLFW_KEY_J);
        teclaFalar = tecla("falar", GLFW.GLFW_KEY_R);

        ClientPlayNetworking.registerGlobalReceiver(EstadoS2C.TYPE, (e, ctx) -> receberEstado(ctx.client(), e));
        ClientPlayNetworking.registerGlobalReceiver(EfeitoS2C.TYPE, (e, ctx) -> Efeitos.receber(e));
        ClientPlayNetworking.registerGlobalReceiver(EsperasS2C.TYPE, (e, ctx) -> Esperas.receber(e));
        ClientPlayNetworking.registerGlobalReceiver(FalaS2C.TYPE, (f, ctx) -> VozesPorPerto.receber(ctx.client(), f));
        ClientPlayConnectionEvents.DISCONNECT.register((h, mc) -> mc.execute(() -> {
            Visoes.limpar();
            Efeitos.limpar();
            Esperas.limpar();
            VozesPorPerto.limpar();
        }));
        ClientTickEvents.END_CLIENT_TICK.register(GritoDePoderCliente::tick);

        WorldRenderEvents.AFTER_TRANSLUCENT.register(DesenhoPoderes::desenhar);
        WorldRenderEvents.AFTER_ENTITIES.register(DesenhoPoderes::blocos);
        HudRenderCallback.EVENT.register(Hud::desenhar);
        EntityRendererRegistry.register(GritoDePoder.GOLPE, NoopRenderer::new);
        EntityModelLayerRegistry.registerModelLayer(DesenhoMahoraga.CAMADA, DesenhoMahoraga::criar);
        EntityRendererRegistry.register(GritoDePoder.RAPOSA_BOREAL, DesenhoGigante.Cristalina::new);
        EntityRendererRegistry.register(GritoDePoder.SOLDADO, DesenhoSoldado::new);
        EntityRendererRegistry.register(GritoDePoder.MAHORAGA, DesenhoMahoraga::new);
        EntityRendererRegistry.register(GritoDePoder.MESTRE_SAPO, DesenhoGigante.Sapao::new);
        EntityRendererRegistry.register(GritoDePoder.KURAMA, DesenhoGigante.Raposona::new);
        LivingEntityFeatureRendererRegistrationCallback.EVENT.register((tipo, renderer, registro, ctx) -> {
            if (renderer instanceof PlayerRenderer pr) {
                registro.register(new CabeloSaiyajin(pr));
                registro.register(new CorpoVermelho(pr));
                registro.register(new CamadaArmadura(pr));
            }
        });
    }

    private static KeyMapping tecla(String nome, int codigo) {
        return KeyBindingHelper.registerKeyBinding(new KeyMapping("key.gritodepoder." + nome, codigo, "key.categories.gritodepoder"));
    }

    /** Câmera que estava antes de a armadura chegar, ou null. */
    private static net.minecraft.client.CameraType cameraAntes;

    public static boolean assistindo() {
        return cameraAntes != null;
    }

    /** Em primeira pessoa não daria para ver a armadura vestindo: a câmera vai para a frente e depois volta. */
    private static void assistir(Minecraft mc) {
        VisaoLutador v = Visoes.de(mc.player.getId());
        boolean chamando = v != null && v.poder != null && (v.poder.armadura() || v.poder == Poder.ULTIMA_ESTRELA && v.fase == Fase.SOLTANDO), vestindo = v != null && v.transformacao != null && v.transformacao.armadura() && v.vestindo < br.com.gritodepoder.poder.Constelacao.VESTIR + 22;
        if ((chamando || vestindo) && cameraAntes == null && mc.options.getCameraType().isFirstPerson()) {
            cameraAntes = mc.options.getCameraType();
            mc.options.setCameraType(net.minecraft.client.CameraType.THIRD_PERSON_FRONT);
        } else if (!chamando && !vestindo && cameraAntes != null) {
            // Se a pessoa mexeu na câmera no meio, fica como ela deixou.
            if (mc.options.getCameraType() == net.minecraft.client.CameraType.THIRD_PERSON_FRONT) mc.options.setCameraType(cameraAntes);
            cameraAntes = null;
        }
    }

    private static void tick(Minecraft mc) {
        while (teclaMicrofone.consumeClick()) {
            Config c = Config.get();
            c.microfoneLigado = !c.microfoneLigado;
            c.salvar();
            if (mc.player != null) mc.player.displayClientMessage(
                    Component.translatable(c.microfoneLigado ? "gritodepoder.microfone.ligado" : "gritodepoder.microfone.desligado"), true);
        }
        while (teclaTela.consumeClick()) if (mc.screen == null) mc.setScreen(new TelaVoz());
        voz.tick(mc, teclaFalar.isDown());

        if (mc.level == null || mc.player == null || mc.isPaused()) return;
        Visoes.tick(mc.player.getId());
        Efeitos.tick();
        Esperas.tick();
        assistir(mc);
        Tremor.tick();
        for (VisaoLutador v : Visoes.todas()) {
            Entity e = mc.level.getEntity(v.entidade);
            if (e != null) ambiente(mc, v, e);
        }
        for (Entity e : mc.level.entitiesForRendering()) if (e instanceof GolpeSolto g && !Efeitos.parado(g)) rastro(mc, g);
    }

    private static void receberEstado(Minecraft mc, EstadoS2C pacote) {
        VisaoLutador antes = Visoes.de(pacote.entidade());
        Poder poderAntes = antes == null ? null : antes.poder;
        Fase faseAntes = antes == null ? null : antes.fase;
        boolean auraAntes = antes != null && antes.transformacao != null;
        VisaoLutador v = Visoes.receber(pacote);
        Entity e = mc.level == null ? null : mc.level.getEntity(v.entidade);
        if (e == null) return;

        if (v.poder != null && (v.poder != poderAntes || v.fase != faseAntes)) {
            Poder p = v.poder;
            Fase f = v.fase;
            switch (p) {
                case KAMEHAMEHA -> {
                    if (f == Fase.CARREGANDO) repetir(mc, e, Sons.CARGA, 1F, () -> v.em(p, f), () -> 0.7 + 0.8 * v.carga(1F));
                    else repetir(mc, e, Sons.FEIXE, 1.6F, () -> v.em(p, f), () -> 1.05 - 0.2 * v.carga(1F));
                }
                case GENKI_DAMA -> repetir(mc, e, Sons.CARGA, 1.2F, () -> v.em(p, f), () -> 0.5 + 0.45 * v.carga(1F));
                case RASENGAN -> repetir(mc, e, Sons.RASENGAN, 0.8F, () -> v.em(p, f), () -> 0.8 + 0.25 * v.carga(1F));
                case CHIDORI -> {
                    if (poderAntes != p) repetir(mc, e, Sons.RAIO, 1.2F, () -> v.poder == p, () -> 0.9 + 0.3 * v.carga(1F));
                }
                case TROVAO, ABISMO -> {
                    if (f == Fase.CARREGANDO) repetir(mc, e, p == Poder.TROVAO ? Sons.RAIO : Sons.CARGA, 1.1F, () -> v.em(p, Fase.CARREGANDO), () -> 0.5 + 0.6 * v.carga(1F));
                }
                case FINAL_FLASH, MASENKO, GRAN_REY_CERO -> {
                    if (f == Fase.CARREGANDO) repetir(mc, e, Sons.CARGA, 1F, () -> v.em(p, f), () -> 0.9 + 0.7 * v.carga(1F));
                    else repetir(mc, e, Sons.FEIXE, 1.6F, () -> v.em(p, f), () -> 1.15);
                }
                case MAKANKOSAPPO, VAZIO_ROXO -> {
                    if (f == Fase.CARREGANDO) repetir(mc, e, Sons.CARGA, 0.9F, () -> v.em(p, f), () -> (p == Poder.VAZIO_ROXO ? 0.6 : 1.1) + 0.6 * v.carga(1F));
                }
                default -> {
                }
            }
        }
        if (v.transformacao != null && !auraAntes) repetir(mc, e, Sons.AURA, 0.35F, () -> v.transformacao != null && v.semNoticias < 50, () -> v.com(Poder.BANKAI) ? 0.75 : 1);
    }

    private static void repetir(Minecraft mc, Entity e, net.minecraft.sounds.SoundEvent som, float volume,
                                java.util.function.BooleanSupplier enquanto, java.util.function.DoubleSupplier tom) {
        mc.getSoundManager().play(new SomSeguindo(e, som, volume, enquanto, tom));
    }

    /** Pedrinhas levantando do chão, rastro e tremor enquanto o golpe está ativo. */
    private static void ambiente(Minecraft mc, VisaoLutador v, Entity e) {
        double dist = e.distanceTo(mc.player);
        if (v.poder == null) {
            if (v.transformacao != null && mc.level.random.nextInt(4) == 0) pedrinhas(mc, e, 1, 1.0);
            return;
        }
        float perto = (float) Math.max(0, 1 - dist / 30);
        float carga = v.carga(1F);
        switch (v.poder) {
            case KAMEHAMEHA -> {
                if (v.fase == Fase.SOLTANDO) {
                    Tremor.manter((0.5F + 0.9F * carga) * perto);
                    pedrinhas(mc, e, 4, 2.0);
                } else {
                    Tremor.manter(0.28F * carga * perto);
                    pedrinhas(mc, e, (int) (1 + 4 * carga), 1.2 + 1.8 * carga);
                }
            }
            case GENKI_DAMA -> {
                Tremor.manter(0.35F * carga * perto);
                pedrinhas(mc, e, (int) (1 + 4 * carga), 2 + 3 * carga);
            }
            case SUPER_SAIYAJIN, KAIOKEN, BANKAI, INSTINTO_SUPERIOR, SUSANOO, QUINTA_MARCHA, OITAVO_PORTAO -> {
                Tremor.manter((0.2F + 0.8F * carga) * perto);
                pedrinhas(mc, e, 5, 2.4);
            }
            case CHIDORI -> {
                v.rastro.addLast(e.position().add(0, 1, 0));
                while (v.rastro.size() > 10) v.rastro.removeFirst();
                RandomSource r = mc.level.random;
                for (int i = 0; i < 3; i++) mc.level.addParticle(ParticleTypes.ELECTRIC_SPARK,
                        e.getX() + r.nextGaussian() * 0.5, e.getY() + 0.8 + r.nextGaussian() * 0.4, e.getZ() + r.nextGaussian() * 0.5,
                        r.nextGaussian() * 0.6, r.nextGaussian() * 0.6, r.nextGaussian() * 0.6);
            }
            case FINAL_FLASH, VAZIO_ROXO, MAKANKOSAPPO -> {
                Tremor.manter((v.fase == Fase.SOLTANDO ? 1.1F : 0.4F * carga) * perto);
                pedrinhas(mc, e, (int) (1 + 3 * carga), 1.2 + 1.8 * carga);
            }
            case MURALHA_DE_TERRA, ESTACAS_DE_PEDRA, TERREMOTO, METEORO, EXPANSAO_DE_DOMINIO -> {
                Tremor.manter(0.35F * carga * perto);
                pedrinhas(mc, e, 3, 2.2);
            }
            default -> {
            }
        }
    }

    /** Fumaça, faíscas e gotas que os golpes soltos vão deixando para trás. */
    private static void rastro(Minecraft mc, GolpeSolto g) {
        RandomSource r = mc.level.random;
        double raio = g.raio();
        for (int i = 0; i < 6; i++) {
            double x = g.getX() + r.nextGaussian() * raio * 0.5, y = g.getY() + r.nextGaussian() * raio * 0.5, z = g.getZ() + r.nextGaussian() * raio * 0.5;
            var tipo = switch (g.tipo()) {
                case METEORO -> i < 4 ? ParticleTypes.LARGE_SMOKE : i == 4 ? ParticleTypes.LAVA : ParticleTypes.FLAME;
                case FOGO -> i < 3 ? ParticleTypes.FLAME : i == 3 ? ParticleTypes.LARGE_SMOKE : null;
                case DRAGAO -> i < 5 ? ParticleTypes.FALLING_WATER : ParticleTypes.SPLASH;
                case VAZIO -> ParticleTypes.REVERSE_PORTAL;
                case GETSUGA, GETSUGA_PRETO -> i == 0 ? ParticleTypes.SWEEP_ATTACK : null;
                default -> null;
            };
            if (tipo != null) mc.level.addParticle(tipo, true, x, y, z, r.nextGaussian() * 0.04, r.nextGaussian() * 0.04, r.nextGaussian() * 0.04);
        }
        if (g.tipo() == GolpeSolto.Tipo.TORNADO) {
            for (int i = 0; i < 5; i++) {
                double a = r.nextDouble() * Mth.TWO_PI, d = raio * (0.3 + 0.8 * r.nextDouble());
                double x = g.getX() + Math.cos(a) * d, z = g.getZ() + Math.sin(a) * d;
                BlockState chao = mc.level.getBlockState(BlockPos.containing(x, g.getY() - 0.4, z));
                if (!chao.isAir()) mc.level.addParticle(new BlockParticleOption(ParticleTypes.BLOCK, chao), true, x, g.getY() + 0.2, z, -Math.sin(a) * 0.5, 0.5 + r.nextDouble(), Math.cos(a) * 0.5);
            }
            Tremor.manter((float) (0.5 * Math.max(0, 1 - g.distanceTo(mc.player) / 24)));
        }
        if (g.tickCount == 2) {
            if (g.tipo() == GolpeSolto.Tipo.TORNADO) repetir(mc, g, Sons.VENTO, 2.5F, () -> !g.isRemoved(), () -> 1);
            if (g.tipo() == GolpeSolto.Tipo.METEORO) repetir(mc, g, Sons.FEIXE, 2F, () -> !g.isRemoved(), () -> 0.6);
            if (g.tipo() == GolpeSolto.Tipo.VAZIO) repetir(mc, g, Sons.CARGA, 1.6F, () -> !g.isRemoved(), () -> 0.5);
        }
    }

    private static void pedrinhas(Minecraft mc, Entity e, int quantas, double raio) {
        RandomSource r = mc.level.random;
        for (int i = 0; i < quantas; i++) {
            double g = r.nextDouble() * Mth.TWO_PI, d = 0.4 + r.nextDouble() * raio;
            double x = e.getX() + Math.cos(g) * d, z = e.getZ() + Math.sin(g) * d;
            BlockState chao = mc.level.getBlockState(BlockPos.containing(x, e.getY() - 0.3, z));
            if (chao.isAir()) continue;
            mc.level.addParticle(new BlockParticleOption(ParticleTypes.BLOCK, chao), x, e.getY() + 0.1, z, 0, 0.25 + r.nextDouble() * 0.3, 0);
        }
    }
}
