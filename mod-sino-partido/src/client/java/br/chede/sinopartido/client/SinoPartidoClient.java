package br.chede.sinopartido.client;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.SinoPartido;
import br.chede.sinopartido.client.tela.*;
import br.chede.sinopartido.client.voz.Voz;
import br.chede.sinopartido.core.Dados;
import br.chede.sinopartido.core.Especie;
import br.chede.sinopartido.core.Juramento;
import br.chede.sinopartido.magia.Feitico;
import br.chede.sinopartido.rede.Rede;
import com.mojang.blaze3d.platform.InputConstants;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.blockrenderlayer.v1.BlockRenderLayerMap;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.fabricmc.fabric.api.client.keybinding.v1.KeyBindingHelper;
import net.fabricmc.fabric.api.client.networking.v1.ClientPlayConnectionEvents;
import net.fabricmc.fabric.api.client.networking.v1.ClientPlayNetworking;
import net.fabricmc.fabric.api.client.particle.v1.ParticleFactoryRegistry;
import net.fabricmc.fabric.api.client.rendering.v1.HudRenderCallback;
import net.minecraft.client.KeyMapping;
import net.minecraft.client.Minecraft;
import net.minecraft.client.player.LocalPlayer;
import net.minecraft.client.renderer.RenderType;
import net.minecraft.client.renderer.item.ItemProperties;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.world.item.Item;
import org.lwjgl.glfw.GLFW;

public class SinoPartidoClient implements ClientModInitializer {
    private static final String CAT = "key.categories.sinopartido";
    public static final KeyMapping FALAR = tecla("falar", GLFW.GLFW_KEY_V), RODA = tecla("roda", GLFW.GLFW_KEY_B), LANCAR = tecla("lancar", GLFW.GLFW_KEY_C), ESQUIVA = tecla("esquiva", GLFW.GLFW_KEY_LEFT_ALT),
            HAB1 = tecla("hab1", GLFW.GLFW_KEY_R), HAB2 = tecla("hab2", GLFW.GLFW_KEY_G), HAB3 = tecla("hab3", GLFW.GLFW_KEY_H), LIVRO = tecla("livro", GLFW.GLFW_KEY_K), SUPREMA = tecla("suprema", GLFW.GLFW_KEY_J), DUPLA = tecla("dupla", GLFW.GLFW_KEY_U), ECO = tecla("eco", GLFW.GLFW_KEY_N), RELICARIO = tecla("relicario", GLFW.GLFW_KEY_O), ARVORE = tecla("arvore", GLFW.GLFW_KEY_Y), DOM = tecla("dom", GLFW.GLFW_KEY_Z);
    public static final KeyMapping[] HABS = {HAB1, HAB2, HAB3};

    private static KeyMapping tecla(String n, int k) { return KeyBindingHelper.registerKeyBinding(new KeyMapping("key.sinopartido." + n, InputConstants.Type.KEYSYM, k, CAT)); }

    public static void enviar(int tipo, int a, int b, float f) { if (ClientPlayNetworking.canSend(Rede.Acao.TIPO)) ClientPlayNetworking.send(new Rede.Acao(tipo, a, b, f)); }

    @Override public void onInitializeClient() {
        Renderizadores.iniciar();
        CeuDoSino.iniciar(); Musica.iniciar(); br.chede.sinopartido.core.Conquista.NO_CLIENTE = u -> Estado.TITULO.getOrDefault(u, -1);
        BlockRenderLayerMap.INSTANCE.putBlock(Registros.CRISTAL_VEIO, RenderType.cutout());
        BlockRenderLayerMap.INSTANCE.putBlock(Registros.BARREIRA, RenderType.translucent()); BlockRenderLayerMap.INSTANCE.putBlock(Registros.AMPULHETA, RenderType.translucent()); BlockRenderLayerMap.INSTANCE.putBlock(Registros.SINETA, RenderType.cutout());
        ParticleFactoryRegistry.getInstance().register(Registros.BRILHO, Particulas.Brilho::new);
        ParticleFactoryRegistry.getInstance().register(Registros.NOTA, Particulas.Runa::new);
        ItemProperties.register(Registros.ARCO, SinoPartido.id("puxando"), (s, l, e, i) -> e != null && e.isUsingItem() && e.getUseItem() == s ? 1 : 0);
        ItemProperties.register(Registros.ARCO, SinoPartido.id("puxada"), (s, l, e, i) -> e == null || e.getUseItem() != s ? 0 : (s.getUseDuration(e) - e.getUseItemRemainingTicks()) / 20f);
        net.minecraft.client.gui.screens.MenuScreens.register(Registros.MENU_RELICARIO, TelaRelicario::new);
        for (Item r : Registros.RELIQUIAS.values()) ItemProperties.register(r, SinoPartido.id("forma"), (s, l, e, i) -> s.getOrDefault(Registros.FORMA, 0) / 20f);
        net.minecraft.client.gui.screens.MenuScreens.register(Registros.MENU_COMPANHEIRO, TelaCompanheiro::new);
        for (Item r : Registros.RELIQUIAS.values()) ItemProperties.register(r, SinoPartido.id("tempera"), (s, l, e, i) -> br.chede.sinopartido.core.Tempera.de(s) / 3f);
        for (Item r : Registros.RELIQUIAS.values()) ItemProperties.register(r, SinoPartido.id("guarda"), (s, l, e, i) -> e != null && e.isUsingItem() && e.getUseItem() == s ? 1 : 0);
        HudRenderCallback.EVENT.register(Hud::desenhar);
        ClientPlayNetworking.registerGlobalReceiver(Rede.Estado.TIPO, (p, c) -> receber(c.client(), p.canal(), p.dados()));
        ClientPlayConnectionEvents.DISCONNECT.register((h, c) -> { Estado.limpar(); Voz.parar(); });
        ClientTickEvents.END_CLIENT_TICK.register(this::tick);
    }

    private static void receber(Minecraft mc, String canal, CompoundTag t) {
        switch (canal) {
            case "dados" -> { Estado.dados = Dados.doServidor(t); Estado.dadosEm = System.currentTimeMillis(); }
            case "aparencia" -> { Estado.ESPECIES.put(t.getUUID("quem"), Especie.de(t.getInt("especie"))); Estado.JURAMENTOS.put(t.getUUID("quem"), Juramento.de(t.getInt("juramento"))); Estado.DOM.put(t.getUUID("quem"), t.getInt("dom")); Estado.TITULO.put(t.getUUID("quem"), t.getInt("titulo")); }
            case "escolha" -> { if (!(mc.screen instanceof TelaEscolha)) mc.setScreen(new TelaEscolha()); }
            case "dialogo" -> { if (t.contains("quem")) mc.setScreen(new TelaDialogo(t)); else if (mc.screen instanceof TelaDialogo) mc.setScreen(null); }
            case "horda" -> { Estado.faltam = t.getInt("faltam"); Estado.badalada = t.getInt("numero"); Estado.hordaAtiva = t.getBoolean("ativa"); Estado.onda = t.getInt("onda"); Estado.ondas = t.getInt("ondas"); Estado.restam = t.getInt("restam"); }
            case "grupo" -> Estado.grupo = t.getList("g", net.minecraft.nbt.Tag.TAG_COMPOUND);
            case "titulo" -> { Estado.tituloA = t.getString("a"); Estado.tituloB = t.getString("b"); Estado.tituloCor = t.getInt("cor"); Estado.tituloN = t.getInt("n"); Estado.tituloEm = System.currentTimeMillis(); }
            case "fx" -> { switch (t.getString("tipo")) {
                case "tremor" -> Estado.tremor = Math.min(1.4f, Math.max(Estado.tremor, t.getFloat("f")));
                case "rolar" -> { if (mc.level != null) Estado.ROLANDO.put(t.getInt("quem"), new float[]{mc.level.getGameTime(), t.getFloat("ang")}); }
                case "dragao" -> CeuDoSino.dragao(t);
                default -> { } } }
            default -> { }
        }
    }

    private boolean falando; private boolean[] antes = new boolean[1];

    private void tick(Minecraft mc) {
        LocalPlayer j = mc.player;
        Estado.tremor *= .82f;
        if (j == null) { while (HAB1.consumeClick()) { } return; }
        Dados d = Estado.dados;
        for (int i = 0; i < 3; i++) { if (d.recargaHab[i] > 0) d.recargaHab[i]--; while (HABS[i].consumeClick()) enviar(Rede.HABILIDADE, i, 0, 0); }
        for (int i = 0; i < 32; i++) if (d.recargaFeitico[i] > 0) d.recargaFeitico[i]--;
        if (d.recargaSuprema > 0) d.recargaSuprema--; if (d.recargaDupla > 0) d.recargaDupla--;
        while (SUPREMA.consumeClick()) enviar(Rede.SUPREMA, 0, 0, 0);
        while (DUPLA.consumeClick()) enviar(Rede.DUPLA, Estado.feiticoAtual, 0, 0);
        while (RELICARIO.consumeClick()) enviar(Rede.RELICARIO, 0, 0, 0);
        while (ARVORE.consumeClick()) if (d.temJuramento()) mc.setScreen(new TelaArvore());
        while (DOM.consumeClick()) enviar(Rede.DOM, 0, 0, 0);
        if (d.recargaDom > 0) d.recargaDom--;
        while (ECO.consumeClick()) enviar(Rede.ECO, 0, 0, 0);
        while (LANCAR.consumeClick()) enviar(Rede.FEITICO, Estado.feiticoAtual, 0, 0);
        while (LIVRO.consumeClick()) if (d.temJuramento()) mc.setScreen(new TelaLivro());
        while (RODA.consumeClick()) if (d.temJuramento() && mc.screen == null) mc.setScreen(new TelaRoda());
        while (ESQUIVA.consumeClick()) {
            float x = 0, z = 0;
            if (mc.options.keyUp.isDown()) z++; if (mc.options.keyDown.isDown()) z--; if (mc.options.keyLeft.isDown()) x--; if (mc.options.keyRight.isDown()) x++;
            float ang = x == 0 && z == 0 ? 180 : (float) Math.toDegrees(Math.atan2(x, z));
            enviar(Rede.ESQUIVA, 0, 0, j.getYRot() + ang);
        }
        boolean quer = FALAR.isDown() && mc.screen == null && d.temJuramento();
        if (quer && !falando) Voz.comecar(); else if (!quer && falando) Voz.soltar();
        falando = quer;
        String fala;
        while ((fala = Voz.FALAS.poll()) != null) {
            if (Feitico.limpar(fala).contains("vem comigo") || Feitico.limpar(fala).equals("comigo")) { Estado.ouvindo = fala; Estado.vozEm = System.currentTimeMillis(); enviar(Rede.DUPLA, Estado.feiticoAtual, 1, 0); continue; }
            Feitico f = Feitico.ouvir(fala);
            Estado.ouvindo = fala; Estado.vozEm = System.currentTimeMillis();
            if (f != null) { Estado.feiticoAtual = f.ordinal(); enviar(Rede.FEITICO, f.ordinal(), 1, 0); }
        }
    }
}
