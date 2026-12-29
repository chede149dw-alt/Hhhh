package br.chede.sinopartido.client;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.core.Config;
import br.chede.sinopartido.entidade.Chefe;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.minecraft.client.Minecraft;
import net.minecraft.client.resources.sounds.AbstractTickableSoundInstance;
import net.minecraft.client.resources.sounds.SoundInstance;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.sounds.SoundSource;
import net.minecraft.util.RandomSource;

/** Trilha que muda com a situação: chefe por perto, badalada ou cidade. Entra e sai aos poucos, no volume de Música,
 * e quase some enquanto a tecla de falar está apertada, para o microfone não ouvir a trilha em vez da pessoa. */
public final class Musica {
    private Musica() {}
    private static Faixa atual;

    static void iniciar() {
        ClientTickEvents.END_CLIENT_TICK.register(mc -> {
            if (mc.player == null || mc.level == null) { atual = null; return; }
            if (mc.player.tickCount % 20 != 0) return;
            SoundEvent quer = escolher(mc); if (atual != null && atual.acabou()) atual = null;
            if (quer != null) mc.getMusicManager().stopPlaying(); // a trilha do jogo base espera a nossa acabar
            if (atual != null && atual.som == quer) { atual.saindo = false; return; }
            if (atual != null) atual.saindo = true;
            if (quer != null) { atual = new Faixa(quer); mc.getSoundManager().play(atual); }
        });
    }
    private static SoundEvent escolher(Minecraft mc) {
        if (!Config.ATUAL.musica || !Estado.dados.temJuramento()) return null;
        for (var e : mc.level.entitiesForRendering()) if (e instanceof Chefe c && c.isAlive() && !c.isNoAi() && c.distanceToSqr(mc.player) < 48 * 48) return Registros.MUSICA_CHEFE;
        return Estado.hordaAtiva && mc.level.dimension() == net.minecraft.world.level.Level.OVERWORLD ? Registros.MUSICA_BADALADA : Estado.dados.emCidade ? Registros.MUSICA_CIDADE : null;
    }

    private static class Faixa extends AbstractTickableSoundInstance {
        final SoundEvent som; boolean saindo; private float forca, fala = 1;
        Faixa(SoundEvent s) { super(s, SoundSource.MUSIC, RandomSource.create()); som = s; looping = true; delay = 0; volume = 0.01f; relative = true; attenuation = SoundInstance.Attenuation.NONE; }
        boolean acabou() { return isStopped(); }
        @Override public boolean canStartSilent() { return true; }
        @Override public void tick() { forca = Math.clamp(forca + (saindo ? -0.02f : 0.015f), 0, 1); fala = Math.clamp(fala + (SinoPartidoClient.FALAR.isDown() ? -0.2f : 0.04f), 0.08f, 1); volume = Math.max(0.01f, fala * forca * (som == Registros.MUSICA_CIDADE ? 0.45f : 0.6f)); if (saindo && forca <= 0) stop(); }
    }
}
