package br.com.gritodepoder.cliente.fala;

import br.com.gritodepoder.GritoDePoder;
import br.com.gritodepoder.cliente.voz.Reamostrador;
import br.com.gritodepoder.rede.FalaS2C;
import io.github.jaredmdobson.concentus.OpusDecoder;
import io.github.jaredmdobson.concentus.OpusException;
import net.minecraft.client.Minecraft;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.phys.Vec3;
import org.lwjgl.openal.AL;
import org.lwjgl.openal.AL10;
import org.lwjgl.openal.EXTSourceRadius;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.Iterator;
import java.util.List;
import java.util.Map;
import java.util.Queue;
import java.util.concurrent.ConcurrentLinkedQueue;

/**
 * Toca a voz de quem está por perto, vinda do lugar onde a pessoa está. Usa a mesma saída de som do jogo, com fontes
 * próprias: o tocador de sons do Minecraft trabalha com pedaços de 1 segundo, e aí a conversa chegaria atrasada.
 */
public final class VozesPorPerto {
    /** Pedaços (de 40 ms) guardados antes de começar a tocar, para a internet instável não picotar a fala. */
    private static final int PREPARO = 3, PREPARO_MAX = 8;
    /** Se acumular mais do que isto a conversa fica atrasada: pula para o mais novo. */
    private static final int ATRASO_MAX = 12;
    private static final int MS = 1_000_000;

    private static final class Canal {
        final OpusDecoder opus;
        final Distancia distancia = new Distancia();
        final ArrayDeque<short[]> fila = new ArrayDeque<>();
        int fonte, naFonte;
        /** Cresce um pouco cada vez que a fala picota: internet ou jogo travando pedem mais folga. */
        int preparo = PREPARO;
        long secou;
        boolean tocando;
        volatile Vec3 onde;
        volatile float blocos;
        volatile long ultimo = System.nanoTime();

        Canal(Vec3 onde, float blocos) throws OpusException {
            opus = new OpusDecoder(Reamostrador.TAXA, 1);
            this.onde = onde;
            this.blocos = blocos;
        }
    }

    private record Chegada(Canal canal, byte[] opus) {
    }

    /** Tudo que mexe nas fontes de som passa por aqui: o jogo pode desligar e religar o som a qualquer momento. */
    private static final Object TRANCA = new Object();
    private static final Map<Integer, Canal> CANAIS = new HashMap<>();
    private static final Queue<Chegada> CHEGANDO = new ConcurrentLinkedQueue<>();
    private static volatile float volume = 1;
    private static boolean somLigado;
    private static Thread thread;

    private VozesPorPerto() {
    }

    // ---------------------------------------------------------------- lado do jogo

    public static void receber(Minecraft mc, FalaS2C fala) {
        Entity e = mc.level == null || mc.player == null ? null : mc.level.getEntity(fala.entidade());
        if (e == null || mc.getPlayerSocialManager().shouldHideMessageFrom(e.getUUID())) return;
        Canal c;
        synchronized (TRANCA) {
            c = CANAIS.get(e.getId());
            if (c == null) {
                try {
                    c = new Canal(e.getEyePosition(), e.distanceTo(mc.player));
                } catch (OpusException erro) {
                    throw new IllegalStateException(erro);
                }
                CANAIS.put(e.getId(), c);
            }
            if (thread == null) {
                thread = new Thread(VozesPorPerto::rodar, "grito-ouvir");
                thread.setDaemon(true);
                thread.start();
            }
        }
        c.ultimo = System.nanoTime();
        CHEGANDO.add(new Chegada(c, fala.opus()));
    }

    public static void tick(Minecraft mc) {
        volume = mc.options.getSoundSourceVolume(SoundSource.VOICE);
        if (mc.level == null || mc.player == null) return;
        synchronized (TRANCA) {
            CANAIS.forEach((id, c) -> {
                Entity e = mc.level.getEntity(id);
                if (e == null) return;
                c.onde = e.getEyePosition();
                c.blocos = e.distanceTo(mc.player);
            });
        }
    }

    /** Quem está falando agora, do mais perto para o mais longe. */
    public static List<Entity> falando(Minecraft mc) {
        List<Entity> quem = new ArrayList<>();
        long agora = System.nanoTime();
        synchronized (TRANCA) {
            CANAIS.forEach((id, c) -> {
                Entity e = agora - c.ultimo < 400L * MS ? mc.level.getEntity(id) : null;
                if (e != null) quem.add(e);
            });
        }
        quem.sort(java.util.Comparator.comparingDouble(mc.player::distanceToSqr));
        return quem;
    }

    public static void limpar() {
        synchronized (TRANCA) {
            if (somLigado) CANAIS.values().forEach(VozesPorPerto::apagar);
            CANAIS.clear();
            CHEGANDO.clear();
        }
    }

    public static void somLigou(boolean sim) {
        synchronized (TRANCA) {
            somLigado = sim;
        }
    }

    /** O jogo vai fechar a saída de som (trocou de fone, F3+T, saiu): as fontes morrem junto. */
    public static void somVaiDesligar() {
        synchronized (TRANCA) {
            if (somLigado) CANAIS.values().forEach(VozesPorPerto::apagar);
            somLigado = false;
        }
    }

    // ---------------------------------------------------------------- thread do som

    private static void rodar() {
        while (true) {
            try {
                Thread.sleep(8);
                synchronized (TRANCA) {
                    Chegada p;
                    while ((p = CHEGANDO.poll()) != null) abrir(p);
                    long agora = System.nanoTime();
                    for (Iterator<Canal> i = CANAIS.values().iterator(); i.hasNext(); ) {
                        Canal c = i.next();
                        if (agora - c.ultimo > 10_000L * MS) {
                            if (somLigado) apagar(c);
                            i.remove();
                        } else if (somLigado) {
                            tocar(c, agora);
                        } else {
                            c.fila.clear();
                        }
                    }
                }
            } catch (InterruptedException e) {
                return;
            } catch (RuntimeException e) {
                GritoDePoder.LOG.error("O chat de voz tropeçou", e);
                limpar();
            }
        }
    }

    private static void abrir(Chegada p) {
        // Faltou som e logo em seguida chegou mais: foi um corte no meio da fala, não uma pausa.
        if (p.canal.secou != 0 && System.nanoTime() - p.canal.secou < 150L * MS) p.canal.preparo = Math.min(PREPARO_MAX, p.canal.preparo + 1);
        p.canal.secou = 0;
        short[] pcm = new short[Transmissor.QUADRO];
        try {
            int n = p.canal.opus.decode(p.opus, 0, p.opus.length, pcm, 0, pcm.length, false);
            if (n == pcm.length) p.canal.fila.add(pcm);
        } catch (OpusException | RuntimeException e) {
            // Pacote estragado: some um pedacinho da fala e a conversa segue.
            GritoDePoder.LOG.debug("Pedaço de voz ignorado", e);
        }
        while (p.canal.fila.size() > ATRASO_MAX) p.canal.fila.poll();
    }

    private static void tocar(Canal c, long agora) {
        if (c.fonte == 0) {
            if (c.fila.isEmpty()) return;
            AL10.alGetError();
            c.fonte = AL10.alGenSources();
            if (AL10.alGetError() != AL10.AL_NO_ERROR) {
                c.fonte = 0;
                return;
            }
            // A distância é conta nossa (Distancia); a saída de som só cuida de que lado a voz vem.
            AL10.alSourcef(c.fonte, AL10.AL_ROLLOFF_FACTOR, 0);
        }
        int prontos = AL10.alGetSourcei(c.fonte, AL10.AL_BUFFERS_PROCESSED);
        for (; prontos > 0; prontos--) {
            AL10.alDeleteBuffers(AL10.alSourceUnqueueBuffers(c.fonte));
            c.naFonte--;
        }
        if (c.naFonte == 0 && c.tocando) {
            c.tocando = false;
            c.secou = agora;
        }

        boolean fimDaFala = agora - c.ultimo > 100L * MS;
        if (!c.tocando && c.fila.size() < c.preparo && !(fimDaFala && !c.fila.isEmpty())) return;

        // Deixa só o preparo dentro da fonte: o resto espera fora, para acompanhar a pessoa andando.
        while (!c.fila.isEmpty() && c.naFonte < c.preparo + 1) {
            short[] pcm = c.fila.poll();
            c.distancia.aplicar(pcm, c.blocos);
            int buffer = AL10.alGenBuffers();
            AL10.alBufferData(buffer, AL10.AL_FORMAT_MONO16, pcm, Reamostrador.TAXA);
            AL10.alSourceQueueBuffers(c.fonte, buffer);
            c.naFonte++;
        }
        Vec3 onde = c.onde;
        AL10.alSource3f(c.fonte, AL10.AL_POSITION, (float) onde.x, (float) onde.y, (float) onde.z);
        AL10.alSourcef(c.fonte, AL10.AL_GAIN, volume);
        // Voz só num ouvido cansa: espalha um pouco, sem perder o lado de onde ela vem.
        if (AL.getCapabilities().AL_EXT_SOURCE_RADIUS) AL10.alSourcef(c.fonte, EXTSourceRadius.AL_SOURCE_RADIUS, c.blocos * 0.85F);
        if (c.naFonte > 0 && AL10.alGetSourcei(c.fonte, AL10.AL_SOURCE_STATE) != AL10.AL_PLAYING) AL10.alSourcePlay(c.fonte);
        c.tocando = c.naFonte > 0;
    }

    private static void apagar(Canal c) {
        if (c.fonte == 0) return;
        AL10.alSourceStop(c.fonte);
        for (int n = AL10.alGetSourcei(c.fonte, AL10.AL_BUFFERS_QUEUED); n > 0; n--) AL10.alDeleteBuffers(AL10.alSourceUnqueueBuffers(c.fonte));
        AL10.alDeleteSources(c.fonte);
        c.fonte = c.naFonte = 0;
        c.tocando = false;
    }
}
