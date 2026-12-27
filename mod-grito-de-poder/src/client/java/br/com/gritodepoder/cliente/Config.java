package br.com.gritodepoder.cliente;

import br.com.gritodepoder.GritoDePoder;
import com.google.gson.Gson;
import com.google.gson.GsonBuilder;
import net.fabricmc.loader.api.FabricLoader;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;

/** Preferências do jogador (config/gritodepoder.json). */
public final class Config {
    private static final Gson GSON = new GsonBuilder().setPrettyPrinting().create();
    private static final Path ARQUIVO = FabricLoader.getInstance().getConfigDir().resolve("gritodepoder.json");
    private static Config atual;

    /** Nome do microfone; vazio = o padrão do sistema. */
    public String microfone = "";
    /** De 0.5 a 2. Maior = precisa gritar menos. */
    public float sensibilidade = 1F;
    public boolean microfoneLigado = true;
    /** Só escuta enquanto a tecla de falar estiver apertada. */
    public boolean segurarParaFalar = false;
    /** Conversa com quem está por perto. */
    public boolean chatDeVoz = true;
    public boolean tremerCamera = true;

    public static Config get() {
        if (atual == null) {
            try {
                if (Files.exists(ARQUIVO)) atual = GSON.fromJson(Files.readString(ARQUIVO), Config.class);
            } catch (Exception e) {
                GritoDePoder.LOG.warn("Configuração inválida em {}, usando o padrão", ARQUIVO, e);
            }
            if (atual == null) atual = new Config();
            atual.sensibilidade = Math.max(0.5F, Math.min(2F, atual.sensibilidade));
            if (atual.microfone == null) atual.microfone = "";
        }
        return atual;
    }

    public void salvar() {
        try {
            Files.writeString(ARQUIVO, GSON.toJson(this));
        } catch (IOException e) {
            GritoDePoder.LOG.warn("Não deu para salvar {}", ARQUIVO, e);
        }
    }
}
