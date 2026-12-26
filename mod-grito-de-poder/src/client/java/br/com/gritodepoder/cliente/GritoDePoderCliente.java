package br.com.gritodepoder.cliente;

import br.com.gritodepoder.GritoDePoder;
import br.com.gritodepoder.Sons;
import br.com.gritodepoder.cliente.render.CabeloSaiyajin;
import br.com.gritodepoder.cliente.render.DesenhoPoderes;
import br.com.gritodepoder.cliente.render.Efeitos;
import br.com.gritodepoder.cliente.render.Tremor;
import br.com.gritodepoder.poder.Fase;
import br.com.gritodepoder.poder.Poder;
import br.com.gritodepoder.rede.EfeitoS2C;
import br.com.gritodepoder.rede.EstadoS2C;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.fabricmc.fabric.api.client.keybinding.v1.KeyBindingHelper;
import net.fabricmc.fabric.api.client.networking.v1.ClientPlayConnectionEvents;
import net.fabricmc.fabric.api.client.networking.v1.ClientPlayNetworking;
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
        ClientPlayConnectionEvents.DISCONNECT.register((h, mc) -> mc.execute(() -> {
            Visoes.limpar();
            Efeitos.limpar();
        }));
        ClientTickEvents.END_CLIENT_TICK.register(GritoDePoderCliente::tick);

        WorldRenderEvents.AFTER_TRANSLUCENT.register(DesenhoPoderes::desenhar);
        HudRenderCallback.EVENT.register(Hud::desenhar);
        EntityRendererRegistry.register(GritoDePoder.ESFERA, NoopRenderer::new);
        LivingEntityFeatureRendererRegistrationCallback.EVENT.register((tipo, renderer, registro, ctx) -> {
            if (renderer instanceof PlayerRenderer pr) registro.register(new CabeloSaiyajin(pr));
        });
    }

    private static KeyMapping tecla(String nome, int codigo) {
        return KeyBindingHelper.registerKeyBinding(new KeyMapping("key.gritodepoder." + nome, codigo, "key.categories.gritodepoder"));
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
        Tremor.tick();
        for (VisaoLutador v : Visoes.todas()) {
            Entity e = mc.level.getEntity(v.entidade);
            if (e != null) ambiente(mc, v, e);
        }
    }

    private static void receberEstado(Minecraft mc, EstadoS2C pacote) {
        VisaoLutador antes = Visoes.de(pacote.entidade());
        Poder poderAntes = antes == null ? null : antes.poder;
        Fase faseAntes = antes == null ? null : antes.fase;
        boolean auraAntes = antes != null && antes.transformado;
        VisaoLutador v = Visoes.receber(pacote);
        Entity e = mc.level == null ? null : mc.level.getEntity(v.entidade);
        if (e == null) return;

        if (v.poder != null && (v.poder != poderAntes || v.fase != faseAntes)) {
            Poder p = v.poder;
            Fase f = v.fase;
            switch (p) {
                case KAMEHAMEHA -> {
                    if (f == Fase.CARREGANDO) repetir(mc, e, v, Sons.CARGA, 1F, () -> v.em(p, f), () -> 0.7 + 0.8 * v.carga(1F));
                    else repetir(mc, e, v, Sons.FEIXE, 1.6F, () -> v.em(p, f), () -> 1.05 - 0.2 * v.carga(1F));
                }
                case GENKI_DAMA -> repetir(mc, e, v, Sons.CARGA, 1.2F, () -> v.em(p, f), () -> 0.5 + 0.45 * v.carga(1F));
                case RASENGAN -> repetir(mc, e, v, Sons.RASENGAN, 0.8F, () -> v.em(p, f), () -> 0.8 + 0.25 * v.carga(1F));
                case CHIDORI -> {
                    if (poderAntes != p) repetir(mc, e, v, Sons.RAIO, 1.2F, () -> v.poder == p, () -> 0.9 + 0.3 * v.carga(1F));
                }
                default -> {
                }
            }
        }
        if (v.transformado && !auraAntes) repetir(mc, e, v, Sons.AURA, 0.35F, () -> v.transformado && v.semNoticias < 50, () -> 1);
    }

    private static void repetir(Minecraft mc, Entity e, VisaoLutador v, net.minecraft.sounds.SoundEvent som, float volume,
                                java.util.function.BooleanSupplier enquanto, java.util.function.DoubleSupplier tom) {
        mc.getSoundManager().play(new SomSeguindo(e, som, volume, enquanto, tom));
    }

    /** Pedrinhas levantando do chão, rastro e tremor enquanto o golpe está ativo. */
    private static void ambiente(Minecraft mc, VisaoLutador v, Entity e) {
        double dist = e.distanceTo(mc.player);
        if (v.poder == null) {
            if (v.transformado && mc.level.random.nextInt(4) == 0) pedrinhas(mc, e, 1, 1.0);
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
            case SUPER_SAIYAJIN -> {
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
            default -> {
            }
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
