package br.com.gritodepoder.cliente.voz;

import br.com.gritodepoder.GritoDePoder;
import br.com.gritodepoder.cliente.Config;
import br.com.gritodepoder.poder.Poder;

import javax.sound.sampled.AudioFormat;
import javax.sound.sampled.AudioInputStream;
import javax.sound.sampled.AudioSystem;
import javax.sound.sampled.DataLine;
import javax.sound.sampled.LineUnavailableException;
import javax.sound.sampled.Mixer;
import javax.sound.sampled.TargetDataLine;
import java.io.File;
import java.io.IOException;
import java.io.InputStream;
import java.util.ArrayList;
import java.util.List;
import java.util.Queue;
import java.util.concurrent.ConcurrentLinkedQueue;

/**
 * Escuta o microfone numa thread própria e reconhece os golpes no próprio computador, sem internet.
 * O jogo só lê {@link #volume}, {@link #estado} e a fila de eventos.
 */
public final class MotorVoz {
    public enum Estado {PREPARANDO, OUVINDO, PAUSADO, SEM_MICROFONE, ERRO}

    /** Taxas tentadas, em ordem: nem todo microfone aceita 16 kHz direto. */
    private static final int[][] FORMATOS = {{16000, 1}, {48000, 1}, {44100, 1}, {48000, 2}, {44100, 2}};

    public final Queue<Decisor.Evento> eventos = new ConcurrentLinkedQueue<>();
    public volatile Estado estado = Estado.PREPARANDO;
    public volatile float volume;

    private volatile boolean ativo = true;
    private volatile boolean trocarMicrofone;
    private volatile Poder carregando;

    public MotorVoz() {
        Thread t = new Thread(this::rodar, "grito-voz");
        t.setDaemon(true);
        t.start();
    }

    public void ativar(boolean sim) {
        ativo = sim;
    }

    public void trocarMicrofone() {
        trocarMicrofone = true;
    }

    /** Avisa qual golpe está carregando, para o "HAAA!" e o "VAI!" saberem o que soltar. */
    public void carregando(Poder p) {
        carregando = p;
    }

    public static List<String> microfones() {
        List<String> nomes = new ArrayList<>();
        for (Mixer.Info m : AudioSystem.getMixerInfo()) if (escolherFormato(m) != null) nomes.add(m.getName());
        return nomes;
    }

    private static AudioFormat escolherFormato(Mixer.Info m) {
        try {
            Mixer mixer = AudioSystem.getMixer(m);
            for (int[] f : FORMATOS) {
                AudioFormat af = new AudioFormat(f[0], 16, f[1], true, false);
                if (mixer.isLineSupported(new DataLine.Info(TargetDataLine.class, af))) return af;
            }
        } catch (RuntimeException e) {
            // Dispositivo com driver quebrado ou bloqueado: trata como se não existisse.
            GritoDePoder.LOG.debug("Dispositivo de áudio ignorado: {}", m.getName(), e);
        }
        return null;
    }

    // ---------------------------------------------------------------- thread

    private void rodar() {
        try {
            Reconhecedor rec = new Reconhecedor(pesos());
            GritoDePoder.LOG.info("Reconhecimento de voz pronto");
            while (true) escutar(rec);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        } catch (Throwable e) {
            // Sem voz, o resto do jogo segue normal.
            GritoDePoder.LOG.error("O reconhecimento de voz parou", e);
            estado = Estado.ERRO;
            volume = 0;
        }
    }

    private void escutar(Reconhecedor rec) throws InterruptedException {
        trocarMicrofone = false;
        try (Fonte fonte = abrirFonte()) {
            Reamostrador ream = new Reamostrador((int) fonte.formato.getSampleRate(), fonte.formato.getChannels());
            Medidor medidor = new Medidor();
            byte[] bytes = new byte[(int) fonte.formato.getSampleRate() / 20 * fonte.formato.getFrameSize()];
            short[] pcm = new short[Reamostrador.TAXA / 10];
            Decisor decisor = new Decisor();
            rec.zerar();
            boolean ouvia = false;

            while (!trocarMicrofone) {
                int n = fonte.ler(bytes);
                if (n < 0) throw new LineUnavailableException("o microfone foi desconectado");
                int amostras = ream.converter(bytes, n, pcm);
                if (!ativo) {
                    if (ouvia) rec.zerar();
                    ouvia = false;
                    volume = 0;
                    estado = Estado.PAUSADO;
                    continue;
                }
                ouvia = true;
                estado = Estado.OUVINDO;
                volume = medidor.medir(pcm, amostras, Config.get().sensibilidade);

                rec.ouvir(pcm, amostras, chances -> decisor.quadro(chances, carregando, eventos::add));
            }
        } catch (LineUnavailableException | IOException | RuntimeException e) {
            if (estado != Estado.SEM_MICROFONE) GritoDePoder.LOG.warn("Microfone indisponível: {}", e.toString());
            estado = Estado.SEM_MICROFONE;
            volume = 0;
            // Tenta de novo sozinho: o jogador pode plugar o microfone com o jogo aberto.
            for (int i = 0; i < 30 && !trocarMicrofone; i++) Thread.sleep(100);
        }
    }

    // ---------------------------------------------------------------- de onde vem o áudio

    private static final class Fonte implements AutoCloseable {
        final AudioFormat formato;
        private final TargetDataLine linha;
        private final AudioInputStream arquivo;

        Fonte(AudioFormat formato, TargetDataLine linha, AudioInputStream arquivo) {
            this.formato = formato;
            this.linha = linha;
            this.arquivo = arquivo;
        }

        int ler(byte[] b) throws IOException, InterruptedException {
            if (linha != null) {
                int n = linha.read(b, 0, b.length);
                return n == 0 && !linha.isOpen() ? -1 : n;
            }
            // Arquivo de teste: toca em tempo real e depois fica em silêncio.
            Thread.sleep(50);
            int n = arquivo.readNBytes(b, 0, b.length);
            java.util.Arrays.fill(b, n, b.length, (byte) 0);
            return b.length;
        }

        @Override
        public void close() {
            if (linha != null) linha.close();
        }
    }

    private static Fonte abrirFonte() throws LineUnavailableException, IOException {
        // Para testar sem microfone: -Dgritodepoder.wav=caminho.wav (PCM 16 bits)
        String wav = System.getProperty("gritodepoder.wav");
        if (wav != null) {
            try {
                AudioInputStream a = AudioSystem.getAudioInputStream(new File(wav));
                return new Fonte(a.getFormat(), null, a);
            } catch (javax.sound.sampled.UnsupportedAudioFileException e) {
                throw new IOException(e);
            }
        }
        String escolhido = Config.get().microfone;
        Mixer.Info info = null;
        AudioFormat formato = null;
        for (Mixer.Info m : AudioSystem.getMixerInfo()) {
            AudioFormat f = escolherFormato(m);
            if (f == null) continue;
            if (info == null || m.getName().equals(escolhido)) {
                info = m;
                formato = f;
            }
            if (m.getName().equals(escolhido)) break;
        }
        if (info == null) throw new LineUnavailableException("nenhum microfone encontrado");
        TargetDataLine linha = AudioSystem.getTargetDataLine(formato, info);
        linha.open(formato);
        linha.start();
        GritoDePoder.LOG.info("Ouvindo o microfone \"{}\" ({})", info.getName(), formato);
        return new Fonte(formato, linha, null);
    }

    private static InputStream pesos() throws IOException {
        InputStream in = MotorVoz.class.getResourceAsStream("/assets/gritodepoder/voz.bin");
        if (in == null) throw new IOException("Arquivo de voz ausente no mod");
        return in;
    }
}
