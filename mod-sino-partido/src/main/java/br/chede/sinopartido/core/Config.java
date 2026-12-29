package br.chede.sinopartido.core;

import br.chede.sinopartido.SinoPartido;
import com.google.gson.Gson;
import com.google.gson.GsonBuilder;
import net.fabricmc.loader.api.FabricLoader;

import java.nio.file.Files;
import java.nio.file.Path;

/** config/sinopartido.json */
public class Config {
    public double diasEntreBadaladas = 2.0;
    public double dificuldadeDasHordas = 1.0;
    public double multiplicadorDeXp = 1.0;
    public int maximoDeCompanheiros = 3;
    public int maximoDeMonstrosPorOnda = 24;
    public boolean estrelasCadentes = true;
    public boolean fendasErrantes = true;
    public double minutosEntreFendasErrantes = 12;
    public boolean sinoNoCeu = true;
    public boolean vozLigada = true;
    public boolean musica = true;
    public boolean aurasPorNivel = true;
    public double confiancaMinimaDaVoz = 0.55;

    public static Config ATUAL = new Config();

    public static void carregar() {
        Gson g = new GsonBuilder().setPrettyPrinting().create();
        Path p = FabricLoader.getInstance().getConfigDir().resolve("sinopartido.json");
        try {
            if (Files.exists(p)) {
                Config lido = g.fromJson(Files.readString(p), Config.class);
                if (lido != null) ATUAL = lido;
            }
            Files.createDirectories(p.getParent());
            Files.writeString(p, g.toJson(ATUAL));
        } catch (Exception e) {
            SinoPartido.LOG.warn("Config inválida, usando a padrão: {}", e.toString());
        }
    }
}
