package br.chede.sinopartido.client.voz;

import br.chede.sinopartido.SinoPartido;
import br.chede.sinopartido.client.Estado;
import br.chede.sinopartido.core.Config;
import br.chede.sinopartido.magia.Feitico;
import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import net.fabricmc.loader.api.FabricLoader;
import net.minecraft.client.Minecraft;
import net.minecraft.network.chat.Component;
import org.lwjgl.BufferUtils;
import org.lwjgl.openal.AL10;
import org.lwjgl.openal.ALC10;
import org.lwjgl.openal.ALC11;
import org.vosk.LibVosk;
import org.vosk.LogLevel;
import org.vosk.Model;
import org.vosk.Recognizer;

import java.io.IOException;
import java.io.InputStream;
import java.net.URI;
import java.nio.ByteBuffer;
import java.nio.ShortBuffer;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardCopyOption;
import java.security.DigestInputStream;
import java.security.MessageDigest;
import java.util.HexFormat;
import java.util.Queue;
import java.util.concurrent.ConcurrentLinkedQueue;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.zip.ZipEntry;
import java.util.zip.ZipInputStream;

/**
 * Conjuração por voz. O microfone só abre enquanto a tecla está apertada e o áudio é
 * reconhecido neste computador: nada é gravado nem enviado pela internet.
 */
public final class Voz {
    private Voz() {}
    private static final int TAXA = 16000;
    private static final String URL_MODELO = "https://alphacephei.com/vosk/models/vosk-model-small-pt-0.3.zip";
    private static final String SHA = "6e1ce909032e1afa7a88e68a3d628ecafff302bdf195befab308826c395e93b7";
    /** Frases reconhecidas, consumidas pelo tick do cliente. */
    public static final Queue<String> FALAS = new ConcurrentLinkedQueue<>();
    private static final ExecutorService FIO = Executors.newSingleThreadExecutor(r -> { Thread t = new Thread(r, "Sino-Voz"); t.setDaemon(true); return t; });
    private static volatile boolean apertado, falhou;
    private static Model modelo;

    public static void comecar() {
        if (!Config.ATUAL.vozLigada) { avisar("voz.sinopartido.desligada"); return; }
        if (falhou) { avisar("voz.sinopartido.falhou"); return; }
        apertado = true; Estado.ouvindo = "";
        FIO.execute(Voz::ouvir);
    }
    public static void soltar() { apertado = false; }
    public static void parar() { apertado = false; Estado.microfone = false; }

    private static void avisar(String k, Object... a) { Minecraft mc = Minecraft.getInstance(); mc.execute(() -> { if (mc.player != null) mc.player.displayClientMessage(Component.translatable(k, a), true); }); }

    private static void ouvir() {
        if (!apertado) return;
        try {
            if (modelo == null) { avisar("voz.sinopartido.preparando"); modelo = carregar(); avisar("voz.sinopartido.pronta"); }
        } catch (Throwable e) { falhou = true; SinoPartido.LOG.error("Reconhecimento de voz indisponível", e); avisar("voz.sinopartido.falhou"); return; }
        if (!apertado) return;
        long mic = ALC11.alcCaptureOpenDevice((ByteBuffer) null, TAXA, AL10.AL_FORMAT_MONO16, TAXA);
        if (mic == 0) { avisar("voz.sinopartido.sem_microfone"); return; }
        try (Recognizer r = new Recognizer(modelo, TAXA, gramatica())) {
            r.setWords(true);
            ALC11.alcCaptureStart(mic); Estado.microfone = true;
            ShortBuffer buf = BufferUtils.createShortBuffer(TAXA);
            StringBuilder tudo = new StringBuilder(); short[] mudo = new short[TAXA / 2]; r.acceptWaveForm(mudo, mudo.length);
            long fim = Long.MAX_VALUE, limite = System.currentTimeMillis() + 12000;
            while (System.currentTimeMillis() < Math.min(fim, limite)) {
                if (!apertado && fim == Long.MAX_VALUE) fim = System.currentTimeMillis() + 260; // pega o finzinho da palavra
                int n = Math.min(ALC10.alcGetInteger(mic, ALC11.ALC_CAPTURE_SAMPLES), buf.capacity());
                if (n < 800) { Thread.sleep(15); continue; }
                buf.clear(); ALC11.alcCaptureSamples(mic, buf, n);
                short[] s = new short[n]; double e = 0; for (int i = 0; i < n; i++) { s[i] = buf.get(i); e += s[i] * (double) s[i]; }
                Estado.volume = (float) (Math.sqrt(e / n) / 6000);
                if (r.acceptWaveForm(s, n)) { String t = entender(r.getResult()); if (!t.isEmpty()) { FALAS.add(t); tudo.append(t); } }
                else { String p = JsonParser.parseString(r.getPartialResult()).getAsJsonObject().get("partial").getAsString().replace("[unk]", "").trim(); if (!p.isEmpty()) Estado.ouvindo = p; }
            }
            r.acceptWaveForm(mudo, mudo.length);
            String t = entender(r.getFinalResult());
            if (!t.isEmpty()) FALAS.add(t); else if (tudo.isEmpty()) { Estado.ouvindo = Component.translatable("voz.sinopartido.nao_entendi").getString(); Estado.vozEm = System.currentTimeMillis(); }
        } catch (Throwable e) { SinoPartido.LOG.warn("Falha ao ouvir", e); }
        finally { ALC11.alcCaptureStop(mic); ALC11.alcCaptureCloseDevice(mic); Estado.microfone = false; }
    }

    public static String gramatica() {
        JsonArray a = new JsonArray(); for (Feitico f : Feitico.values()) a.add(f.palavras); a.add("vem comigo"); a.add("[unk]"); return a.toString();
    }

    /** Descarta palavras com confiança baixa. */
    public static String entender(String json) {
        JsonObject o = JsonParser.parseString(json).getAsJsonObject();
        if (!o.has("result")) return o.has("text") ? o.get("text").getAsString().replace("[unk]", "").trim() : "";
        // a frase completa de um feitiço já é prova forte, mesmo com confiança menor
        String inteira = o.get("text").getAsString().replace("[unk]", "").trim();
        for (Feitico f : Feitico.values()) if (inteira.equals(f.palavras)) return inteira;
        if (inteira.equals("vem comigo")) return inteira;
        StringBuilder b = new StringBuilder();
        for (JsonElement e : o.getAsJsonArray("result")) { JsonObject p = e.getAsJsonObject(); if (p.get("conf").getAsDouble() >= Config.ATUAL.confiancaMinimaDaVoz && !p.get("word").getAsString().equals("[unk]")) b.append(p.get("word").getAsString()).append(' '); }
        return b.toString().trim();
    }

    // ---------------------------------------------------------------- modelo
    public static synchronized Model carregar() throws Exception {
        System.setProperty("jna.encoding", "UTF-8"); // acentos nas palavras, inclusive no Windows
        Path base = pasta(), dir = base.resolve("vosk-model-small-pt-0.3");
        if (!Files.exists(dir.resolve("pronto"))) {
            Files.createDirectories(base);
            InputStream dentro = Voz.class.getResourceAsStream("/assets/sinopartido/voz/modelo-pt.zip");
            if (dentro == null) { avisar("voz.sinopartido.baixando"); dentro = URI.create(URL_MODELO).toURL().openStream(); }
            Path zip = base.resolve("modelo.zip"); MessageDigest md = MessageDigest.getInstance("SHA-256");
            try (InputStream in = new DigestInputStream(dentro, md)) { Files.copy(in, zip, StandardCopyOption.REPLACE_EXISTING); }
            if (!HexFormat.of().formatHex(md.digest()).equals(SHA)) { Files.delete(zip); throw new IOException("Modelo de voz corrompido"); }
            extrair(zip, base); Files.delete(zip); Files.writeString(dir.resolve("pronto"), "ok");
        }
        LibVosk.setLogLevel(LogLevel.WARNINGS);
        return new Model(dir.toAbsolutePath().toString());
    }

    /** O Vosk não abre caminhos com acento no Windows; nesse caso usa uma pasta neutra. */
    private static Path pasta() {
        Path p = FabricLoader.getInstance().getGameDir().toAbsolutePath().normalize().resolve("sinopartido").resolve("voz");
        if (StandardCharsets.US_ASCII.newEncoder().canEncode(p.toString())) return p;
        String pd = System.getenv("ProgramData");
        return pd != null ? Path.of(pd, "SinoPartido", "voz") : p;
    }

    private static void extrair(Path zip, Path para) throws IOException {
        try (ZipInputStream z = new ZipInputStream(Files.newInputStream(zip))) {
            for (ZipEntry e; (e = z.getNextEntry()) != null; ) {
                Path d = para.resolve(e.getName()).normalize();
                if (!d.startsWith(para)) throw new IOException("Entrada inválida: " + e.getName());
                if (e.isDirectory()) Files.createDirectories(d); else { Files.createDirectories(d.getParent()); Files.copy(z, d, StandardCopyOption.REPLACE_EXISTING); }
            }
        }
    }
}
