package br.chede.sinopartido.client.modelo;

import br.chede.sinopartido.SinoPartido;
import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import net.minecraft.client.model.geom.ModelLayerLocation;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.*;

import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.HashMap;
import java.util.LinkedHashMap;
import java.util.Map;

/** Lê as geometrias geradas por ferramentas/gerar_modelos.py. */
public final class Geo {
    private Geo() {}
    private static final Map<String, JsonObject> CACHE = new HashMap<>();

    public static ModelLayerLocation camada(String n) { return new ModelLayerLocation(SinoPartido.id(n), "main"); }

    private static JsonObject ler(String n) {
        return CACHE.computeIfAbsent(n, k -> {
            try (var in = Geo.class.getResourceAsStream("/assets/sinopartido/geo/" + k + ".json")) {
                return JsonParser.parseReader(new InputStreamReader(in, StandardCharsets.UTF_8)).getAsJsonObject();
            } catch (Exception e) { throw new IllegalStateException("Geometria ausente: " + k, e); }
        });
    }

    private static float f(JsonArray a, int i) { return a.get(i).getAsFloat(); }

    public static LayerDefinition definir(String n) {
        JsonObject g = ler(n);
        MeshDefinition m = new MeshDefinition();
        Map<String, PartDefinition> feitas = new HashMap<>();
        for (JsonElement e : g.getAsJsonArray("partes")) {
            JsonObject p = e.getAsJsonObject();
            CubeListBuilder b = CubeListBuilder.create();
            for (JsonElement q : p.getAsJsonArray("cubos")) {
                JsonObject c = q.getAsJsonObject(); JsonArray o = c.getAsJsonArray("o"), t = c.getAsJsonArray("t"), uv = c.getAsJsonArray("uv");
                b.texOffs(uv.get(0).getAsInt(), uv.get(1).getAsInt()).addBox(f(o, 0), f(o, 1), f(o, 2), f(t, 0), f(t, 1), f(t, 2), new CubeDeformation(c.get("inf").getAsFloat()));
            }
            JsonArray v = p.getAsJsonArray("piv"), r = p.getAsJsonArray("rot");
            PartDefinition pai = p.get("pai").isJsonNull() ? m.getRoot() : feitas.get(p.get("pai").getAsString());
            feitas.put(p.get("nome").getAsString(), pai.addOrReplaceChild(p.get("nome").getAsString(), b, PartPose.offsetAndRotation(f(v, 0), f(v, 1), f(v, 2), f(r, 0), f(r, 1), f(r, 2))));
        }
        int t = g.get("tam").getAsInt();
        return LayerDefinition.create(m, t, t);
    }

    /** Todas as peças por nome, já montadas. */
    public static Map<String, ModelPart> pecas(String n, ModelPart raiz) {
        Map<String, ModelPart> r = new LinkedHashMap<>();
        for (JsonElement e : ler(n).getAsJsonArray("partes")) {
            JsonObject p = e.getAsJsonObject();
            ModelPart pai = p.get("pai").isJsonNull() ? raiz : r.get(p.get("pai").getAsString());
            r.put(p.get("nome").getAsString(), pai.getChild(p.get("nome").getAsString()));
        }
        return r;
    }
}
