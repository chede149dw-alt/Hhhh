package br.com.gritodepoder.cliente.voz;

import br.com.gritodepoder.GritoDePoder;
import br.com.gritodepoder.cliente.Config;
import br.com.gritodepoder.cliente.fala.Transmissor;
import br.com.gritodepoder.poder.Poder;
import net.fabricmc.loader.api.FabricLoader;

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
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.Queue;
import java.util.concurrent.ConcurrentLinkedQueue;
import java.util.function.Consumer;

/**
 * Escuta o microfone numa thread própria e reconhece os golpes no próprio computador, sem internet.
 * O mesmo áudio alimenta o chat de voz quando ele está ligado.
 * O jogo só lê {@link #volume}, {@link #estado} e a fila de eventos.
 */
public final class MotorVoz {
    public enum Estado {PREPARANDO, OUVINDO, PAUSADO, SEM_MICROFONE, ERRO}

    /** Taxas tentadas, em ordem: nem todo microfone aceita 16 kHz direto. */
    private static final int[][] FORMATOS = {{16000, 1}, {48000, 1}, {44100, 1}, {48000, 2}, {44100, 2}};

    public final Queue<Decisor.Evento> eventos = new ConcurrentLinkedQueue<>();
    /** O último golpe que quase valeu. */
    public final java.util.concurrent.atomic.AtomicReference<Decisor.Quase> quase = new java.util.concurrent.atomic.AtomicReference<>();
    /** O jeito deste jogador falar, gravado na tela "Ensinar minha voz". */
    public final Ensinado ensinado = new Ensinado();
    /** O golpe que está sendo ensinado agora: enquanto isso nada é reconhecido, só gravado. */
    private volatile Poder ensinando;
    /** Conta as repetições recusadas por saírem muito diferentes das outras. */
    public volatile int recusadas;
    public volatile Estado estado = Estado.PREPARANDO;
    public volatile float volume;

    private volatile boolean ativo = true;
    private volatile boolean trocarMicrofone;
    private volatile Poder carregando;
    private volatile boolean transmitindo;
    /** A voz do jogador está indo para quem está perto. */
    public volatile boolean noAr;
    private final Consumer<byte[]> enviarFala;

    /** @param enviarFala recebe a voz já comprimida; é chamado na thread do microfone */
    public MotorVoz(Consumer<byte[]> enviarFala) {
        this.enviarFala = enviarFala;
        Thread t = new Thread(this::rodar, "grito-voz");
        t.setDaemon(true);
        t.start();
    }

    public void ativar(boolean sim) {
        ativo = sim;
    }

    /** Liga ou desliga o envio da voz para o chat por proximidade. */
    public void transmitir(boolean sim) {
        transmitindo = sim;
    }

    public void trocarMicrofone() {
        trocarMicrofone = true;
    }

    /** Avisa qual golpe está carregando, para o "HAAA!" e o "VAI!" saberem o que soltar. */
    public void carregando(Poder p) {
        carregando = p;
    }

    /** A rede não entendeu esta fala: vê se é um golpe do jeito que o jogador ensinou. */
    private void soltarEnsinado(Ensinado.Fala fala) {
        Poder p = ensinado.reconhecer(fala), c = carregando;
        Decisor.Tipo tipo = p == Poder.GENKI_DAMA || p == Poder.EXPANSAO_DE_DOMINIO ? Decisor.Tipo.INICIO : Decisor.Tipo.DISPARO;
        // Quem precisou ensinar estes dois também solta com qualquer grito: o "VAI" e o "Santuário" dele podem não ser entendidos.
        if (p == null && (c == Poder.GENKI_DAMA || c == Poder.EXPANSAO_DE_DOMINIO) && ensinado.ensinado(c)) p = c;
        if (p == null) return;
        eventos.add(new Decisor.Evento(tipo, p));
        GritoDePoder.LOG.info("Ouvi {} (ensinado, {})", p.nome, tipo);
    }

    public void ensinar(Poder p) {
        ensinando = p;
    }

    private static Path arquivoEnsinado() {
        return FabricLoader.getInstance().getConfigDir().resolve("gritodepoder_voz.bin");
    }

    private void lerEnsinado() {
        if (!Files.exists(arquivoEnsinado())) return;
        try (InputStream in = new java.io.BufferedInputStream(Files.newInputStream(arquivoEnsinado()))) {
            ensinado.ler(in);
        } catch (IOException e) {
            GritoDePoder.LOG.warn("Não deu para ler a voz ensinada", e);
        }
    }

    public void salvarEnsinado() {
        try (java.io.OutputStream o = new java.io.BufferedOutputStream(Files.newOutputStream(arquivoEnsinado()))) {
            ensinado.salvar(o);
        } catch (IOException e) {
            GritoDePoder.LOG.warn("Não deu para salvar a voz ensinada", e);
        }
    }

    public static List<String> microfones() {
        List<String> nomes = new ArrayList<>();
        for (Mixer.Info m : dispositivos()) if (escolherFormato(m) != null) nomes.add(m.getName());
        return nomes;
    }

    /** Vazio onde o Java não tem áudio próprio, como nos aplicativos que rodam o jogo no celular. */
    private static Mixer.Info[] dispositivos() {
        try {
            return AudioSystem.getMixerInfo();
        } catch (LinkageError | RuntimeException e) {
            GritoDePoder.LOG.debug("Java sem áudio próprio", e);
            return new Mixer.Info[0];
        }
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
            lerEnsinado();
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
            Transmissor transmissor = new Transmissor();
            // De 20 em 20 ms, para a conversa não atrasar; o volume continua medido em pedaços de 50 ms.
            byte[] bytes = new byte[(int) fonte.formato.getSampleRate() / 50 * fonte.formato.getFrameSize()];
            short[] trecho = new short[Reamostrador.TAXA / 20];
            int noTrecho = 0;
            short[] pcm = new short[Reamostrador.TAXA / 10];
            Decisor decisor = new Decisor();
            rec.zerar();
            Ensinado recorte = new Ensinado();
            // A fala que a rede já entendeu não vale de novo quando o recorte dela terminar.
            boolean[] jaValeu = {false};
            boolean ouvia = false;

            while (!trocarMicrofone) {
                int n = fonte.ler(bytes);
                if (n < 0) throw new LineUnavailableException("o microfone foi desconectado");
                int amostras = ream.converter(bytes, n, pcm);
                if (!ativo) {
                    if (ouvia) {
                        rec.zerar();
                        recorte.zerar();
                    }
                    ouvia = false;
                    volume = 0;
                    noAr = false;
                    transmissor.calar();
                    estado = Estado.PAUSADO;
                    continue;
                }
                ouvia = true;
                estado = Estado.OUVINDO;
                for (int i = 0; i < amostras; i++) {
                    trecho[noTrecho++] = pcm[i];
                    if (noTrecho < trecho.length) continue;
                    volume = medidor.medir(trecho, noTrecho, Config.get().sensibilidade);
                    noTrecho = 0;
                }
                if (transmitindo) transmissor.ouvir(pcm, amostras, volume, enviarFala);
                else transmissor.calar();
                noAr = transmissor.noAr();

                rec.ouvir(pcm, amostras, chances -> {
                    Ensinado.Fala fala = recorte.quadro(rec.espectro());
                    if (recorte.comecou()) jaValeu[0] = false;
                    Poder aula = ensinando;
                    if (aula != null) {
                        if (fala != null && !ensinado.gravar(aula, fala)) recusadas++;
                        jaValeu[0] = true;
                        return;
                    }
                    decisor.quadro(chances, carregando, e -> {
                        eventos.add(e);
                        jaValeu[0] = true;
                        // Só o nome do golpe vai para o registro do jogo, nunca o som.
                        GritoDePoder.LOG.info("Ouvi {} ({})", e.poder().nome, e.tipo());
                    });
                    Decisor.Quase q = decisor.quase(chances);
                    if (q != null) {
                        quase.set(q);
                        GritoDePoder.LOG.info("Quase ouvi {} ({}%)", q.poder().nome, q.chance());
                    }
                    if (recorte.terminou() && fala != null && !jaValeu[0]) soltarEnsinado(fala);
                });
            }
        } catch (LineUnavailableException | IOException | RuntimeException e) {
            if (estado != Estado.SEM_MICROFONE) GritoDePoder.LOG.warn("Microfone indisponível: {}", e.toString());
            estado = Estado.SEM_MICROFONE;
            volume = 0;
            noAr = false;
            // Tenta de novo sozinho: o jogador pode plugar o microfone com o jogo aberto.
            for (int i = 0; i < 30 && !trocarMicrofone; i++) Thread.sleep(100);
        }
    }

    // ---------------------------------------------------------------- de onde vem o áudio

    private static final class Fonte implements AutoCloseable {
        final AudioFormat formato;
        private final TargetDataLine linha;
        private final AudioInputStream arquivo;
        private final MicrofoneOpenAL openal;
        private long hora = System.nanoTime();

        Fonte(AudioFormat formato, TargetDataLine linha, AudioInputStream arquivo, MicrofoneOpenAL openal) {
            this.formato = formato;
            this.linha = linha;
            this.arquivo = arquivo;
            this.openal = openal;
        }

        int ler(byte[] b) throws IOException, InterruptedException {
            if (linha != null) {
                int n = linha.read(b, 0, b.length);
                return n == 0 && !linha.isOpen() ? -1 : n;
            }
            if (openal != null) return openal.ler(b);
            // Arquivo de teste: toca em tempo real e depois fica em silêncio.
            hora = Math.max(hora + 20_000_000, System.nanoTime() - 200_000_000);
            Thread.sleep(Math.max(0, (hora - System.nanoTime()) / 1_000_000));
            int n = arquivo.readNBytes(b, 0, b.length);
            java.util.Arrays.fill(b, n, b.length, (byte) 0);
            return b.length;
        }

        @Override
        public void close() {
            if (linha != null) linha.close();
            if (openal != null) openal.close();
        }
    }

    private static Fonte abrirFonte() throws LineUnavailableException, IOException {
        // Para testar sem microfone: -Dgritodepoder.wav=caminho.wav (PCM 16 bits)
        String wav = System.getProperty("gritodepoder.wav");
        if (wav != null) {
            try {
                AudioInputStream a = AudioSystem.getAudioInputStream(new File(wav));
                return new Fonte(a.getFormat(), null, a, null);
            } catch (javax.sound.sampled.UnsupportedAudioFileException e) {
                throw new IOException(e);
            }
        }
        String escolhido = Config.get().microfone;
        Mixer.Info info = null;
        AudioFormat formato = null;
        for (Mixer.Info m : dispositivos()) {
            AudioFormat f = escolherFormato(m);
            if (f == null) continue;
            if (info == null || m.getName().equals(escolhido)) {
                info = m;
                formato = f;
            }
            if (m.getName().equals(escolhido)) break;
        }
        if (info == null) {
            MicrofoneOpenAL mic = MicrofoneOpenAL.abrir();
            if (mic == null) throw new LineUnavailableException("nenhum microfone encontrado");
            GritoDePoder.LOG.info("Ouvindo o microfone pelo OpenAL");
            return new Fonte(new AudioFormat(MicrofoneOpenAL.TAXA, 16, 1, true, false), null, null, mic);
        }
        TargetDataLine linha = AudioSystem.getTargetDataLine(formato, info);
        linha.open(formato);
        linha.start();
        GritoDePoder.LOG.info("Ouvindo o microfone \"{}\" ({})", info.getName(), formato);
        return new Fonte(formato, linha, null, null);
    }

    private static InputStream pesos() throws IOException {
        InputStream in = MotorVoz.class.getResourceAsStream("/assets/gritodepoder/voz.bin");
        if (in == null) throw new IOException("Arquivo de voz ausente no mod");
        return in;
    }
}
