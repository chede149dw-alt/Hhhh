package br.chede.sinopartido.client.modelo;

import br.chede.sinopartido.entidade.*;
import net.minecraft.client.model.HierarchicalModel;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.util.Mth;
import net.minecraft.world.entity.Entity;

import java.util.Map;

/** Um modelo para todas as criaturas; cada uma tem sua animação procedural. */
public class ModeloCriatura<T extends Entity> extends HierarchicalModel<T> {
    private final ModelPart raiz;
    private final Map<String, ModelPart> p;
    private final String nome;

    public ModeloCriatura(String nome, ModelPart raiz) { this.nome = nome; this.raiz = raiz; this.p = Geo.pecas(nome, raiz); }

    @Override public ModelPart root() { return raiz; }
    private ModelPart g(String n) { return p.get(n); }
    private static float s(float x) { return Mth.sin(x); }
    /** 0 a 1 entre a e b, suavizado. */
    private static float e(float t, float a, float b) { float k = Mth.clamp((t - a) / (b - a), 0, 1); return k * k * (3 - 2 * k); }
    /** Sobe até "pico" (preparo), desce rápido no "impacto" e volta até "fim". Devolve {preparo, golpe}. */
    private static float preparo(float t, float impacto) { return e(t, 0, impacto * 0.7f) * (1 - e(t, impacto - 3, impacto)); }
    private static float golpe(float t, float impacto, float fim) { return e(t, impacto - 3, impacto) * (1 - e(t, impacto + 6, fim)); }

    @Override public void setupAnim(T ent, float anda, float forca, float idade, float yaw, float pitch) {
        raiz.getAllParts().forEach(ModelPart::resetPose);
        float parc = idade - ent.tickCount;
        int gol = ent instanceof Criatura c ? c.golpe() : 0;
        float t = ent instanceof Criatura c && gol != 0 ? c.tempoGolpe + parc : 0;
        float cy = yaw * Mth.DEG_TO_RAD, cx = pitch * Mth.DEG_TO_RAD;
        forca = Math.min(1, forca);
        switch (nome) {
            case "rastejo" -> rastejo(anda, forca, idade, cy, cx, t);
            case "estilhaco" -> estilhaco(anda, forca, idade, cy, cx, t);
            case "lamparino" -> lamparino(anda, forca, idade, cy, cx, t);
            case "corneteiro" -> corneteiro(anda, forca, idade, cy, cx, t);
            case "badalo" -> badalo(anda, forca, idade, cy, cx, t);
            case "vorgrun" -> vorgrun(anda, forca, idade, cy, cx, t, gol);
            case "boiuna" -> boiuna(anda, forca, idade, cy, cx, t, gol);
            case "zuarana" -> zuarana(idade, cy, cx, t, gol);
            case "ignaroc" -> ignaroc(idade, cy, cx, t, gol);
            case "fiandeira" -> fiandeira(anda, forca, idade, cy, cx, t);
            case "escudeiro" -> escudeiro(anda, forca, idade, cy, cx, t);
            case "vitralho" -> vitralho(idade, cy, cx, t);
            case "ceifador" -> ceifador(anda, forca, idade, cy, cx, t);
            case "toupeira" -> toupeira(anda, forca, idade, cy, cx, t);
            case "caitetu" -> caitetu(anda, forca, idade, cy, cx, t);
            case "sanguessu" -> sanguessu(anda, forca, idade, t);
            case "pe_virado" -> peVirado(anda, forca, idade, cy, cx, t);
            case "ossado" -> ossado(anda, forca, idade, cy, cx, t, gol);
            case "piranheira" -> piranheira(idade, t, ent.isInWater());
            case "arraia_de_areia" -> arraia(idade, t);
            case "geladico" -> geladico(anda, forca, idade, cy, cx, t);
            case "cogumelargo" -> cogumelargo(anda, forca, idade, cy, cx, t);
            case "morcegal" -> morcegal(idade, cy, cx, t);
            case "espelhado" -> espelhado(anda, forca, idade, cy, cx, t);
            case "sentinela" -> sentinela(anda, forca, idade, cy, cx, t);
            case "harpia_trovao" -> harpia(anda, forca, idade, cy, cx, ent);
            case "boto_lume" -> boto(idade, cy, cx, ent);
            case "cervo_do_veio" -> cervo(anda, forca, idade, cy, cx, ent);
            case "ossamenta" -> ossamenta(anda, forca, idade, cy, cx, t, gol);
            case "oraculo" -> oraculo(idade, cy, cx, t, gol);
            case "fornalha" -> fornalha(anda, forca, idade, cy, cx, t, gol);
            case "cupinzeira" -> cupinzeira(anda, forca, idade, cy, cx, t, gol);
            case "naufraga" -> naufraga(anda, forca, idade, cy, cx, t, gol);
            case "reverso" -> reverso(idade, cy, cx, t, gol);
            case "badalador" -> badalador(idade, cy, cx, t, gol);
            case "mapinguari" -> mapinguari(anda, forca, idade, cy, cx, t, gol);
            case "onca_brasa" -> onca(anda, forca, idade, cy, cx, ent);
            case "tatuacu" -> tatuacu(anda, forca, idade, cy, cx, ent instanceof Tatuacu x && x.rolando());
            default -> { }
        }
    }

    /** Pose de investida usada pelo feitiço do dragão. */
    public void espectro(float i) { raiz.getAllParts().forEach(ModelPart::resetPose); ignaroc(i, 0, 0, 30, 8); }

    private void rastejo(float a, float f, float i, float y, float x, float t) {
        g("cabeca").yRot += y * .6f; g("cabeca").xRot += x * .5f;
        g("corpo").y += s(i * .15f) * .3f; g("meio").yRot += s(a * .9f) * .25f * f + s(i * .1f) * .06f; g("cauda").yRot += s(a * .9f - 1) * .35f * f + s(i * .1f - 1) * .1f;
        for (int k = 0; k < 4; k++) { float q = a * 1.6f + k * 1.4f; g("pata" + k + "d").yRot += s(q) * .55f * f; g("pata" + k + "e").yRot += s(q + 3.1f) * .55f * f; g("pata" + k + "d").zRot += Math.max(0, Mth.cos(q)) * .4f * f; g("pata" + k + "e").zRot -= Math.max(0, Mth.cos(q + 3.1f)) * .4f * f; }
        float m = s(i * .4f) * .12f + preparo(t, 7) * .7f - golpe(t, 7, 14) * .3f;
        g("mandd").yRot += m; g("mande").yRot -= m;
        g("corpo").xRot -= preparo(t, 7) * .55f; g("corpo").z -= golpe(t, 7, 14) * 5; g("ferrao").xRot -= preparo(t, 7) * .9f;
    }

    private void estilhaco(float a, float f, float i, float y, float x, float t) {
        g("cabeca").yRot += y * .7f; g("cabeca").xRot += x * .7f + s(i * .08f) * .04f; g("queixo").xRot += .12f + s(i * .2f) * .05f;
        float q = a * 1.1f;
        g("perna_fd").xRot += s(q) * .9f * f; g("perna_te").xRot += s(q) * .9f * f; g("perna_fe").xRot -= s(q) * .9f * f; g("perna_td").xRot -= s(q) * .9f * f;
        g("corpo").y += Math.abs(s(q)) * -1.2f * f; g("cauda").yRot += s(i * .18f) * .3f; g("cauda2").yRot += s(i * .18f - .8f) * .4f;
        for (int k = 0; k < 6; k++) { g("caco" + k).y += s(i * .09f + k) * .4f; }
        float p = preparo(t, 10), v = golpe(t, 10, 24);
        g("corpo").y += p * 3.5f - v * 1.5f; g("corpo").xRot += p * .18f - v * .25f; g("queixo").xRot += (p + v) * .6f;
        g("perna_td").xRot += p * -.7f + v * 1.1f; g("perna_te").xRot += p * -.7f + v * 1.1f; g("perna_fd").xRot += p * .5f - v * 1.3f; g("perna_fe").xRot += p * .5f - v * 1.3f;
    }

    private void lamparino(float a, float f, float i, float y, float x, float t) {
        float b = s(i * .09f) * 1.4f; g("cabeca").y += b - 2; g("corpo").y += b - 2;
        g("cabeca").yRot += y; g("cabeca").xRot += x * .6f; g("cabeca").zRot += s(i * .07f) * .08f;
        g("chama").xScale = g("chama").zScale = 1 + s(i * .7f) * .07f; g("chama").yScale = 1 + s(i * .9f) * .1f;
        g("corpo").xRot += f * .25f; g("manto").xRot += s(i * .1f - .5f) * .12f + f * .3f; g("manto2").xRot += s(i * .1f - 1.2f) * .18f + f * .3f; g("manto3").xRot += s(i * .1f - 2) * .25f + f * .3f; g("manto2").zRot += s(i * .08f) * .1f;
        g("braco_d").zRot += .15f + s(i * .08f) * .08f; g("braco_e").zRot -= .15f + s(i * .08f) * .08f; g("corrente").zRot += s(i * .11f) * .3f;
        float p = preparo(t, 16), v = golpe(t, 16, 26);
        g("braco_d").xRot -= p * 1.9f + v * .9f; g("braco_e").xRot -= p * 1.9f + v * .9f; g("cabeca").xRot += p * -.35f + v * .4f;
        float c = 1 + p * .5f; g("chama").xScale *= c; g("chama").yScale *= c; g("chama").zScale *= c;
    }

    private void humanoide(float a, float f, float i, float y, float x, float amp) {
        g("cabeca").yRot += y; g("cabeca").xRot += x;
        g("perna_d").xRot += Mth.cos(a * .6662f) * amp * f; g("perna_e").xRot -= Mth.cos(a * .6662f) * amp * f;
        g("braco_d").xRot -= Mth.cos(a * .6662f) * amp * .7f * f; g("braco_e").xRot += Mth.cos(a * .6662f) * amp * .7f * f;
        g("braco_d").zRot += .06f + s(i * .067f) * .04f; g("braco_e").zRot -= .06f + s(i * .067f) * .04f;
    }

    private void corneteiro(float a, float f, float i, float y, float x, float t) {
        humanoide(a, f, i, y, x, 1.2f);
        g("braco_d").xRot -= .5f; g("corneta").xRot += .5f;
        float p = e(t, 0, 12) * (1 - e(t, 28, 34));
        g("braco_d").xRot -= p * 1.35f; g("braco_d").yRot -= p * .45f; g("braco_e").xRot -= p * 1.7f; g("braco_e").yRot += p * .5f; g("corneta").xRot += p * .5f;
        g("cabeca").xRot -= p * .35f; g("corpo").xRot -= p * .3f; float v = p * s(t * 2.2f) * .03f; g("corneta").xScale = g("corneta").yScale = 1 + v * 2;
    }

    private void badalo(float a, float f, float i, float y, float x, float t) {
        humanoide(a, f, i, y * .5f, x * .4f, .9f);
        g("corpo").y += Math.abs(Mth.cos(a * .6662f)) * -.8f * f; g("corpo").zRot += Mth.cos(a * .6662f) * .07f * f; g("corpo").xRot += .12f;
        g("lingua").zRot += s(i * .1f) * .1f + s(a * .66f) * .5f * f; g("cabeca").zRot += s(a * .66f - .5f) * .08f * f;
        float p = preparo(t, 20), v = golpe(t, 20, 36);
        for (String n : new String[]{"braco_d", "braco_e"}) g(n).xRot += -p * 2.7f - v * .55f; g("braco_d").zRot += p * .35f - v * .2f; g("braco_e").zRot -= p * .35f - v * .2f;
        g("corpo").xRot += -p * .35f + v * .65f; g("corpo").y += v * 2; g("lingua").xRot += v * s(t * 1.4f) * .6f;
    }

    private void vorgrun(float a, float f, float i, float y, float x, float t, int gol) {
        humanoide(a, f, i, y * .7f, x * .6f, .8f);
        g("corpo").y += Math.abs(Mth.cos(a * .6662f)) * -.8f * f + s(i * .05f) * .3f; g("corpo").yRot += Mth.cos(a * .6662f) * .1f * f; g("corpo").xRot += .08f;
        g("ante_d").xRot -= .35f; g("ante_e").xRot -= .3f; g("braco_d").xRot -= .15f; g("capa").xRot += .1f + f * .35f + s(i * .06f) * .04f; g("capa2").xRot += f * .2f + s(i * .06f - .8f) * .07f;
        g("perna_d").z += 0; g("braco_d").zRot += .1f; g("braco_e").zRot -= .12f;
        float imp = switch (gol) { case 1 -> 22; case 2 -> 24; case 3 -> 18; case 4 -> 26; case 5 -> 20; default -> 0; };
        if (imp == 0) return;
        float p = preparo(t, imp), v = golpe(t, imp, imp + 18);
        if (gol == 1 || gol == 2) { // martelo com as duas mãos
            g("braco_d").xRot += -p * 2.6f - v * .7f; g("braco_e").xRot += -p * 2.5f - v * .8f; g("braco_e").yRot += (p + v) * .5f; g("braco_d").yRot -= (p + v) * .35f; g("martelo").xRot += p * .5f + v * .45f;
            g("corpo").xRot += -p * .32f + v * .6f; g("corpo").y += v * 2.5f; g("cabeca").xRot -= v * .35f; g("perna_d").xRot += v * .4f; g("perna_e").xRot -= v * .45f;
        } else if (gol == 3) { g("corpo").xRot += p * .5f + e(t, 14, 18) * (1 - e(t, 36, 46)) * .7f; g("braco_e").xRot -= p * 1.1f; g("braco_d").xRot += p * .9f; g("cabeca").xRot -= .3f * p; }
        else { g("braco_e").xRot -= p * 2.7f + v * 1.2f; g("braco_d").xRot -= p * 2.3f + v; g("corpo").xRot -= p * .25f; g("cabeca").xRot -= p * .5f; g("corpo").y -= p; }
    }

    private void boiuna(float a, float f, float i, float y, float x, float t, int gol) {
        float w = i * .09f + a * .25f, amp = .16f + f * .14f;
        for (int k = 0; k < 9; k++) g("cauda" + k).yRot += s(w - k * .75f) * amp * (k == 0 ? .6f : 1.25f);
        g("corpo").yRot += s(w + .6f) * .06f;
        for (int k = 0; k < 4; k++) { g("pescoco" + k).yRot += y * .2f + s(i * .07f - k * .7f) * .07f; g("pescoco" + k).xRot += s(i * .06f - k * .5f) * .05f; }
        g("cabeca").yRot += y * .25f; g("cabeca").xRot += x * .5f; g("queixo").xRot += Math.max(0, s(i * .05f)) * .08f;
        float l = Math.max(0, s(i * .13f)); g("lingua").z -= l > .8f ? s(i * 1.6f) * 2 + 2 : -6;
        for (int k = 0; k < 3; k++) { float c = s(i * .1f - k) * .06f + (gol != 0 ? .35f : 0); g("crista" + k + "d").yRot -= c; g("crista" + k + "e").yRot += c; }
        if (gol == 0) return;
        float imp = switch (gol) { case 6 -> 11; case 3 -> 18; case 7 -> 18; case 8 -> 20; default -> 24; };
        float p = preparo(t, imp), v = golpe(t, imp, imp + (gol == 8 ? 40 : 14));
        g("pescoco0").xRot += -p * .4f + v * .75f; g("pescoco1").xRot += -p * .35f + v * .55f; g("pescoco2").xRot += p * .45f - v * .25f; g("pescoco3").xRot += p * .5f - v * .5f; g("cabeca").xRot += p * .1f - v * .45f;
        g("queixo").xRot += p * .35f + v * .75f; g("lingua").z -= v * 5;
    }

    private void zuarana(float i, float y, float x, float t, int gol) {
        float b = s(i * .12f) * 1.6f; g("corpo").y += b;
        for (int lado = -1; lado <= 1; lado += 2) { String n = lado < 0 ? "d" : "e"; g("asa1_" + n).zRot += s(i * 2.7f) * .55f * lado; g("asa2_" + n).zRot += s(i * 2.7f + .6f) * .45f * lado; g("antena_" + n).zRot += s(i * .13f + lado) * .12f; g("mand_" + n).yRot += lado * (s(i * .3f) * .1f + (gol != 0 ? -.35f : 0));
            for (int k = 0; k < 3; k++) { g("pata" + k + n).zRot += s(i * .1f + k) * .08f * lado; g("pe" + k + n).zRot += s(i * .1f + k + 1) * .12f * lado; } }
        g("cabeca").yRot += y * .7f; g("cabeca").xRot += x * .6f; g("abdome").xRot += s(i * .1f) * .07f; g("abdome2").xRot += s(i * .1f - .7f) * .09f; g("abdome3").xRot += s(i * .1f - 1.4f) * .1f; g("corpo").xRot += .16f;
        if (gol == 0) return;
        float imp = switch (gol) { case 7 -> 18; case 9 -> 24; case 4 -> 26; case 6 -> 11; default -> 20; };
        float p = preparo(t, imp), v = golpe(t, imp, imp + 20);
        if (gol == 7 || gol == 9 || gol == 6) { float c = p * .5f + v; g("corpo").xRot += -c * .55f; g("abdome").xRot -= c * .55f; g("abdome2").xRot -= c * .6f; g("abdome3").xRot -= c * .6f; g("cabeca").xRot += c * .5f; }
        else { g("corpo").xRot -= p * .4f; for (int k = 0; k < 3; k++) { g("pata" + k + "d").zRot += p * .8f; g("pata" + k + "e").zRot -= p * .8f; } }
    }

    private void ignaroc(float i, float y, float x, float t, int gol) {
        float w = i * .16f, bate = s(w), dobra = s(w - 1);
        g("corpo").y += -bate * 2.2f - 4;
        g("asa_e").zRot += -bate * .55f - .12f; g("asa_d").zRot -= -bate * .55f - .12f; g("asab_e").zRot += -dobra * .5f; g("asab_d").zRot -= -dobra * .5f;
        for (int k = 0; k < 4; k++) { g("pescoco" + k).yRot += y * .2f; g("pescoco" + k).xRot += s(i * .07f - k * .6f) * .05f; } g("cabeca").yRot += y * .2f; g("cabeca").xRot += x * .5f;
        for (int k = 0; k < 7; k++) { g("cauda" + k).yRot += s(i * .08f - k * .55f) * .16f; g("cauda" + k).xRot += s(i * .06f - k * .5f) * .05f; }
        for (String n : new String[]{"fd", "fe", "td", "te"}) { g("perna_" + n).xRot += .55f + s(i * .08f) * .05f; g("pe_" + n).xRot += .5f; }
        g("queixo").xRot += s(i * .07f) * .04f;
        for (int k = 0; k < 5; k++) g("cristal" + k).yScale = 1 + s(i * .1f + k) * .05f;
        if (gol == 0) return;
        float imp = switch (gol) { case 8 -> 20; case 9 -> 24; case 6 -> 11; case 7 -> 18; case 4 -> 26; default -> 20; };
        float p = preparo(t, imp), v = golpe(t, imp, imp + (gol == 8 ? 40 : 18));
        g("pescoco0").xRot += -p * .4f + v * .25f; g("pescoco1").xRot += -p * .3f + v * .2f; g("pescoco2").xRot += p * .3f; g("pescoco3").xRot += p * .25f - v * .15f; g("queixo").xRot += p * .2f + v * .7f; g("cabeca").xRot += -v * .15f;
        if (gol == 9) { g("corpo").xRot += -p * .35f + v * .6f; g("asa_e").zRot += p * -.4f + v * .5f; g("asa_d").zRot -= p * -.4f + v * .5f; }
    }

    private void fiandeira(float a, float f, float i, float y, float x, float t) {
        g("cabeca").yRot += y * .6f; g("cabeca").xRot += x * .5f; g("corpo").y += s(i * .1f) * .4f; g("abdome").xRot += s(i * .08f) * .05f;
        for (int k = 0; k < 4; k++) { float q = a * 1.3f + k * 1.57f; g("pata" + k + "d").yRot += s(q) * .4f * f; g("pata" + k + "e").yRot += s(q + 3.1f) * .4f * f; g("pata" + k + "d").zRot += Math.max(0, Mth.cos(q)) * .35f * f; g("pata" + k + "e").zRot -= Math.max(0, Mth.cos(q + 3.1f)) * .35f * f; }
        float p = preparo(t, 14), v = golpe(t, 14, 24); g("corpo").xRot -= p * .5f; g("abdome").xRot += p * .9f - v * .5f; g("pata0d").zRot += p * .7f; g("pata0e").zRot -= p * .7f; g("mandd").zRot += s(i * .3f) * .1f; g("mande").zRot -= s(i * .3f) * .1f;
    }

    private void escudeiro(float a, float f, float i, float y, float x, float t) {
        humanoide(a, f, i, y * .7f, x * .6f, 1f); float b = 1 - Math.min(1, t > 0 ? e(t, 0, 5) * (1 - e(t, 20, 26)) : 0);
        g("braco_e").xRot = -1.25f * b - .35f * (1 - b); g("braco_e").yRot = .62f * b; g("porta").xRot = 1.25f * b + .3f * (1 - b); g("maca").xRot += .5f; g("corpo").xRot += .06f + f * .1f; g("corpo").y += Math.abs(Mth.cos(a * .6662f)) * -.5f * f;
        float p = preparo(t, 14), v = golpe(t, 14, 26); g("braco_d").xRot += -p * 2.5f - v * .7f; g("corpo").yRot += p * .5f - v * .6f; g("corpo").xRot += v * .3f;
    }

    private void vitralho(float i, float y, float x, float t) {
        g("corpo").y += s(i * .35f) * 1.2f; g("cabeca").yRot += y * .5f; float b = s(i * .95f); g("asa1_e").zRot -= .25f + b * .75f; g("asa1_d").zRot += .25f + b * .75f; g("asa2_e").zRot -= .1f + s(i * .95f - .7f) * .6f; g("asa2_d").zRot += .1f + s(i * .95f - .7f) * .6f;
        g("antena_d").xRot += s(i * .2f) * .15f; g("antena_e").xRot += s(i * .2f + 1) * .15f; float v = golpe(t, 9, 20) + preparo(t, 9) * -.6f; g("corpo").xRot += v * .7f;
    }

    private void ceifador(float a, float f, float i, float y, float x, float t) {
        float b = s(i * .08f) * 1.2f; g("corpo").y += b - 1.5f; g("cabeca").yRot += y; g("cabeca").xRot += x * .7f; g("corpo").xRot += .1f + f * .22f; g("manto").xRot += f * .25f + s(i * .09f - .5f) * .08f; g("manto2").xRot += f * .25f + s(i * .09f - 1.1f) * .12f; for (int k = 0; k < 3; k++) g("trapo" + k).xRot += s(i * .12f + k) * .25f + f * .3f;
        g("braco_d").zRot += .1f; g("braco_e").xRot -= .5f; g("braco_e").yRot += .5f; float p = preparo(t, 16), v = golpe(t, 16, 30);
        g("corpo").yRot += p * .95f - v * 1.25f; g("braco_d").xRot -= p * 1.1f + v * .7f; g("braco_d").zRot += p * .6f; g("foice").xRot += p * .3f - v * .5f; g("braco_e").xRot -= p * .5f;
    }

    private void toupeira(float a, float f, float i, float y, float x, float t) {
        g("cabeca").yRot += y * .5f; g("cabeca").xRot += x * .4f; g("broca").zRot = i * (t > 0 ? 1.1f : .12f); g("braco_d").xRot += s(a * .9f) * .6f * f; g("braco_e").xRot -= s(a * .9f) * .6f * f; g("perna_d").xRot -= s(a * .9f) * .5f * f; g("perna_e").xRot += s(a * .9f) * .5f * f; g("cauda").yRot += s(i * .12f) * .3f;
        float d = e(t, 0, 8) * (1 - e(t, 29, 31)), v = golpe(t, 30, 44); g("corpo").y += d * 16; g("corpo").xRot += d * .7f - v * .9f; g("corpo").y -= v * 6; g("braco_d").yRot += d * s(t * 1.6f) * .5f; g("braco_e").yRot -= d * s(t * 1.6f) * .5f;
    }

    private void patas(float a, float f, float vel, float amp) { g("perna_fd").xRot += Mth.cos(a * vel) * amp * f; g("perna_te").xRot += Mth.cos(a * vel + .5f) * amp * f; g("perna_fe").xRot -= Mth.cos(a * vel) * amp * f; g("perna_td").xRot -= Mth.cos(a * vel + .5f) * amp * f; }

    private void caitetu(float a, float f, float i, float y, float x, float t) {
        g("cabeca").yRot += y * .5f; g("cabeca").xRot += x * .5f + s(i * .06f) * .05f; patas(a, f, .9f, .9f); g("corpo").y += Math.abs(s(a * .9f)) * -.7f * f; g("cauda").yRot += s(i * .3f) * .5f;
        for (int k = 0; k < 4; k++) g("placa" + k).xRot += s(i * .08f + k) * .03f + (t > 0 ? .28f * e(t, 0, 10) * (1 - e(t, 30, 36)) : 0);
        if (t > 0 && t < 14) { g("perna_fd").xRot += s(t * 1.1f) * .7f; g("cabeca").xRot += .5f * e(t, 0, 10); g("corpo").xRot += .12f * e(t, 0, 10); } if (t >= 14 && t < 31) { g("cabeca").xRot += .55f; patas(i, 1, 1.5f, 1.1f); }
    }

    private void sanguessu(float a, float f, float i, float t) {
        float w = i * .25f + a * .6f; g("corpo").yScale = 1 + s(w) * .08f; g("cabeca").yRot += s(w * .6f) * .3f; for (int k = 0; k < 4; k++) { g("anel" + k).yRot += s(w * .6f - k * .8f) * .28f; g("anel" + k).xRot += s(w - k * .9f) * (.1f + f * .25f); }
        float p = preparo(t, 8); g("corpo").xRot -= p * .5f; g("cabeca").zScale = 1 - p * .3f; if (t > 17) { g("corpo").xRot += .9f; g("cabeca").zScale = 1 + s(t * .7f) * .2f; }
    }

    private void peVirado(float a, float f, float i, float y, float x, float t) {
        humanoide(a, f, i, y, x, 1.4f); g("corpo").y += Math.abs(s(a * .66f)) * -1.4f * f; for (int k = 0; k < 6; k++) { g("mecha" + k).xRot += s(i * .35f + k) * .12f + f * -.3f; g("mecha" + k).yScale = 1 + s(i * .5f + k * 2) * .12f; g("saia" + k).xRot += s(i * .1f + k) * .1f; }
        g("cabeca").zRot += s(i * .07f) * .16f; g("braco_d").xRot -= .4f; float p = preparo(t, 10) + golpe(t, 10, 18); g("braco_d").xRot -= p * 1.2f; g("braco_d").yRot -= p * .3f; g("braco_e").xRot -= p * 1.3f; g("braco_e").yRot += p * .6f; g("cabeca").xRot -= preparo(t, 10) * .3f;
    }

    private void ossado(float a, float f, float i, float y, float x, float t, int gol) {
        if (gol == Monstro.CAIDO) { // monte de ossos que treme e se remonta
            float d = e(t, 0, 8) * (1 - e(t, 48, 60)), tr = t > 30 ? s(t * 2.6f) * .06f : 0; g("corpo").y += d * 11; g("corpo").xRot += d * 1.45f + tr; g("cabeca").y += d * 2; g("cabeca").zRot += d * .9f + tr * 2; g("cabeca").x += d * 3; g("braco_d").zRot += d * 1.3f; g("braco_e").zRot -= d * 1.5f; g("perna_d").xRot -= d * 1.5f; g("perna_e").xRot -= d * 1.35f; g("perna_d").y += d * 10; g("perna_e").y += d * 10; g("perna_d").yRot += d * .6f; g("perna_e").yRot -= d * .7f; return;
        }
        humanoide(a, f, i, y, x, .9f); g("corpo").zRot += s(i * .06f) * .03f + s(a * .66f) * .07f * f; g("queixo").xRot += .08f + Math.max(0, s(i * .3f)) * .18f; g("trapo").xRot += s(i * .1f) * .08f - f * .3f;
        float p = preparo(t, 12), v = golpe(t, 12, 22); g("braco_d").xRot -= p * 2.3f + v * .6f; g("braco_d").zRot += p * .3f; g("corpo").yRot += p * .5f - v * .6f; g("queixo").xRot += (p + v) * .4f;
    }

    private void piranheira(float i, float t, boolean agua) {
        float w = i * (agua ? .7f : 1.4f); g("cauda").yRot += s(w) * .5f; g("cabeca").yRot -= s(w) * .12f; g("corpo").yRot += s(w - 1) * .1f; if (!agua) { g("corpo").zRot += 1.4f; g("corpo").y += 3; } g("nada_d").zRot += s(i * .4f) * .3f; g("nada_e").zRot -= s(i * .4f) * .3f; float m = s(i * .5f) * .1f + preparo(t, 6) * .8f - golpe(t, 6, 14) * .2f; g("queixo").xRot += m; g("cabeca").xRot -= m * .5f;
    }

    private void arraia(float i, float t) {
        float w = i * .16f, b = s(w), b2 = s(w - .9f); g("corpo").y += -b * .8f; g("asa1_e").zRot += b * .42f; g("asa1_d").zRot -= b * .42f; g("asa2_e").zRot += b2 * .5f; g("asa2_d").zRot -= b2 * .5f; g("cauda").yRot += s(w * .8f) * .25f; g("cauda2").yRot += s(w * .8f - .8f) * .4f; g("cauda").xRot += s(w) * .1f;
        float p = preparo(t, 12), v = golpe(t, 12, 26); g("corpo").xRot += -p * .4f + v * .35f; g("cauda").xRot += p * 1.1f + v * .8f; g("cauda2").xRot += p * .9f - v * .4f;
    }

    private void geladico(float a, float f, float i, float y, float x, float t) {
        humanoide(a, f, i, y, x, .8f); g("corpo").zRot += s(a * .66f) * .08f * f; g("corpo").y += s(i * .06f) * .3f; for (int k = 0; k < 4; k++) g("barba" + k).xRot += s(i * .1f + k) * .06f; float p = preparo(t, 14), v = t >= 13 ? e(t, 11, 15) * (1 - e(t, 31, 37)) : 0;
        g("corpo").xRot += -p * .3f + v * .3f; g("cabeca").xRot += -p * .4f + v * .1f + (v > 0 ? s(t * 1.9f) * .04f : 0); g("braco_d").zRot += (p + v) * .7f; g("braco_e").zRot -= (p + v) * .7f; g("braco_d").xRot += v * .5f; g("braco_e").xRot += v * .5f;
    }

    private void cogumelargo(float a, float f, float i, float y, float x, float t) {
        g("corpo").yRot += y * .25f; g("chapeu").zRot += s(i * .07f) * .04f + s(a * .5f) * .07f * f; g("chapeu").yScale = 1 + s(i * .1f) * .03f; g("corpo").zRot += s(a * .5f) * .1f * f; g("perna_d").xRot += Mth.cos(a * .5f) * .9f * f; g("perna_e").xRot -= Mth.cos(a * .5f) * .9f * f; g("braco_d").xRot -= Mth.cos(a * .5f) * .6f * f; g("braco_e").xRot += Mth.cos(a * .5f) * .6f * f; g("braco_d").zRot += .16f; g("braco_e").zRot -= .16f;
        float p = preparo(t, 18), v = golpe(t, 18, 34); g("braco_d").xRot -= p * 2.7f + v * .8f; g("braco_e").xRot -= p * 2.7f + v * .8f; g("corpo").xRot += -p * .3f + v * .5f; g("chapeu").yScale *= 1 - v * .25f; for (int k = 0; k < 3; k++) g("broto" + k).yScale = 1 + v * .5f + s(i * .15f + k) * .06f;
    }

    private void morcegal(float i, float y, float x, float t) {
        float w = i * .62f, b = s(w), b2 = s(w - .9f); g("corpo").y += -b * 1.3f; g("cabeca").yRot += y; g("cabeca").xRot += x * .7f; g("asa1_e").zRot -= b * .7f; g("asa1_d").zRot += b * .7f; g("asa2_e").zRot -= b2 * .8f; g("asa2_d").zRot += b2 * .8f; g("orelha_d").xRot += s(i * .3f) * .1f; g("orelha_e").xRot += s(i * .3f + 1) * .1f;
        float p = preparo(t, 12), v = golpe(t, 12, 24); g("cabeca").xRot += -p * .7f + v * .3f; g("cabeca").xScale = g("cabeca").yScale = g("cabeca").zScale = 1 + v * .15f; g("orelha_d").zRot -= p * .5f; g("orelha_e").zRot += p * .5f;
    }

    private void espelhado(float a, float f, float i, float y, float x, float t) {
        humanoide(a, f, i, y, x * .6f, 1.1f); g("corpo").y += s(i * .09f) * .4f; for (int k = 0; k < 4; k++) { g("caco" + k).yRot += i * .07f; g("caco" + k).y += s(i * .1f + k * 1.6f) * 1.4f; }
        float p = preparo(t, 10), v = golpe(t, 10, 20); g("braco_d").xRot -= p * 1.9f + v * 1.2f; g("braco_e").xRot -= p * 1.9f + v * 1.2f; g("braco_d").zRot += p * .7f - v * .5f; g("braco_e").zRot -= p * .7f - v * .5f; g("corpo").xRot += v * .35f;
    }

    private void sentinela(float a, float f, float i, float y, float x, float t) {
        g("cabeca").yRot += y; g("cabeca").xRot += x; g("cabeca").y += s(i * .05f) * .5f - 1; g("corpo").zRot += s(a * .5f) * .06f * f; g("perna_d").xRot += Mth.cos(a * .5f) * .5f * f; g("perna_e").xRot -= Mth.cos(a * .5f) * .5f * f; g("braco_d").y += s(i * .05f + 1) * .6f; g("braco_e").y += s(i * .05f + 2) * .6f;
        float p = e(t, 0, 20) * (1 - e(t, 30, 44)); g("braco_d").zRot += p * .55f; g("braco_e").zRot -= p * .55f; g("cabeca").y -= p * 2; if (t > 22 && t < 30) g("cabeca").x += s(t * 3) * .15f; float v = golpe(t, 30, 44); g("cabeca").xRot -= v * .3f; g("corpo").xRot -= v * .1f;
    }

    private void harpia(float a, float f, float i, float y, float x, Entity ent) {
        boolean voo = !ent.onGround() || ent.isVehicle() && ent.getDeltaMovement().lengthSqr() > .02; g("sela").visible = ent instanceof Fera q && q.isTame();
        g("cabeca").yRot += y * .7f; g("cabeca").xRot += x * .5f; for (int k = 0; k < 4; k++) g("crista" + k).xRot += s(i * .1f + k) * .1f - (voo ? .3f : 0);
        if (voo) {
            float v = (float) ent.getDeltaMovement().horizontalDistance(), w = i * (.34f - Math.min(.16f, v * .2f)), b = s(w), b2 = s(w - .9f), amp = .75f - Math.min(.4f, v * .5f); g("corpo").y += -b * 1.6f; g("asa1_e").zRot -= b * amp + .1f; g("asa1_d").zRot += b * amp + .1f; g("asa2_e").zRot -= b2 * amp * .8f - .1f; g("asa2_d").zRot += b2 * amp * .8f - .1f; g("corpo").xRot += Mth.clamp((float) -ent.getDeltaMovement().y * .7f, -.5f, .7f);
            g("perna_d").xRot += 1.1f; g("perna_e").xRot += 1.1f; g("pescoco").xRot += .35f; g("cauda").xRot += s(w) * .08f; return;
        }
        for (String n : new String[]{"d", "e"}) { float l = n.equals("e") ? 1 : -1; g("asa1_" + n).zRot += 1.25f * l; g("asa1_" + n).yRot -= .35f * l; g("asa2_" + n).yRot -= 2.35f * l; g("asa2_" + n).zRot += .1f * l; }
        g("perna_d").xRot += Mth.cos(a * .8f) * .8f * f; g("perna_e").xRot -= Mth.cos(a * .8f) * .8f * f; g("pescoco").xRot += Mth.cos(a * 1.6f) * .15f * f + s(i * .05f) * .04f; if (ent instanceof Fera o && o.isInSittingPose()) { g("corpo").y += 5; g("perna_d").xRot = 1.2f; g("perna_e").xRot = 1.2f; }
    }

    private void boto(float i, float y, float x, Entity ent) {
        boolean ag = ent.isInWater(); g("sela").visible = ent instanceof Fera q && q.isTame(); float v = Math.min(1, (float) ent.getDeltaMovement().length() * 3), w = i * (.16f + v * .2f), k = ag ? .16f + v * .3f : .05f; g("corpo").xRot += (ag ? x * .8f : 0) + s(w) * k * .35f; g("cabeca").yRot += y * .3f; g("cabeca").xRot -= s(w) * k * .4f; g("cauda").xRot += s(w - .7f) * k; g("cauda2").xRot += s(w - 1.4f) * k * 1.2f; g("leme").xRot += s(w - 2.1f) * k * 1.4f; g("nada_d").zRot += s(i * .1f) * .15f; g("nada_e").zRot -= s(i * .1f) * .15f; g("queixo").xRot += .05f + Math.max(0, s(i * .07f)) * .14f;
    }

    private void cervo(float a, float f, float i, float y, float x, Entity ent) {
        g("sela").visible = ent instanceof Fera q && q.isTame(); boolean ar = !ent.onGround() && !ent.isInWater() && Math.abs(ent.getDeltaMovement().y) > .1; g("cabeca").yRot += y * .6f; g("pescoco").xRot += x * .3f + s(a * 1.1f) * .08f * f + s(i * .05f) * .03f; g("cabeca").xRot += x * .4f; g("cauda").xRot += s(i * .2f) * .2f; g("orelha_d").zRot += s(i * .13f) * .15f; g("orelha_e").zRot -= s(i * .17f) * .15f;
        if (ar) { g("perna_fd").xRot -= .9f; g("perna_fe").xRot -= .7f; g("perna_td").xRot += .9f; g("perna_te").xRot += .7f; g("corpo").xRot += Mth.clamp((float) -ent.getDeltaMovement().y * .4f, -.3f, .3f); return; }
        patas(a, f, .7f, .95f); g("corpo").y += Math.abs(s(a * .7f)) * -1.1f * f; g("corpo").xRot += s(a * 1.4f) * .05f * f; if (ent instanceof Fera o && o.isInSittingPose()) { g("corpo").y += 8; for (String n : new String[]{"fd", "fe", "td", "te"}) g("perna_" + n).xRot = n.charAt(0) == 'f' ? -1.4f : 1.4f; }
    }

    private static float impacto(int gol) { return switch (gol) { case 1 -> 22; case 2, 9, 10 -> 24; case 4, 11 -> 26; case 6 -> 11; case 3, 7 -> 18; default -> 20; }; }

    private void ossamenta(float a, float f, float i, float y, float x, float t, int gol) {
        humanoide(a, f, i, y * .7f, x * .6f, .85f); g("corpo").y += Math.abs(Mth.cos(a * .6662f)) * -.9f * f + s(i * .05f) * .4f; g("corpo").xRot += .06f; g("queixo").xRot += .06f + Math.max(0, s(i * .09f)) * .12f; g("capa").xRot += f * .4f + s(i * .06f) * .05f; g("capa2").xRot += f * .25f + s(i * .06f - .8f) * .08f; for (int k = 0; k < 5; k++) g("saia" + k).xRot += s(i * .08f + k) * .06f - f * .2f;
        if (gol == 0) return; float imp = impacto(gol), p = preparo(t, imp), v = golpe(t, imp, imp + 18); g("queixo").xRot += (p + v) * .45f;
        if (gol == 10) { float ar = e(t, 6, 12) * (1 - e(t, imp - 2, imp)); g("perna_d").xRot -= ar * .9f; g("perna_e").xRot += ar * .5f; g("braco_d").xRot -= ar * 2.8f + v * .7f; g("braco_e").xRot -= ar * 2.4f + v * .5f; g("corpo").xRot += v * .6f; g("corpo").y += v * 3 + e(t, 0, 6) * (1 - e(t, 6, 9)) * 4; return; }
        if (gol == 4 || gol == 5) { g("braco_e").xRot -= p * 2.8f + v; g("braco_d").xRot -= p * .8f; g("cabeca").xRot -= p * .4f; return; }
        g("braco_d").xRot -= p * 2.7f + v * .75f; g("braco_d").zRot += p * .35f; g("corpo").yRot += p * .45f - v * .5f; g("corpo").xRot += -p * .25f + v * .55f; g("espadao").xRot += v * .5f; g("braco_e").zRot -= p * .6f;
    }

    private void oraculo(float i, float y, float x, float t, int gol) {
        float b = s(i * .07f); g("corpo").y += b * 1.8f; g("corpo").yRot += y * .4f; g("corpo").xRot += x * .3f; float v0 = gol != 0 ? .12f : .03f; g("anel0").yRot += i * v0; g("anel1").yRot -= i * v0 * .8f; g("anel0").zRot += s(i * .04f) * .3f; g("anel1").xRot += s(i * .05f) * .3f;
        for (int k = 0; k < 6; k++) { g("caco" + k).yRot += i * .05f; g("caco" + k).y += s(i * .09f + k) * 2; } for (int k = 0; k < 5; k++) g("raio" + k).yScale = 1 + s(i * .1f + k) * .05f; g("mao_d").y += s(i * .07f + 1) * 2; g("mao_e").y += s(i * .07f + 2) * 2;
        if (gol == 0) return; float imp = impacto(gol), p = preparo(t, imp), v = golpe(t, imp, imp + (gol == 11 ? 50 : 20)); g("mao_d").z -= v * 8; g("mao_e").z -= v * 8; g("mao_d").y -= p * 9; g("mao_e").y -= p * 9; g("mao_d").zRot -= p * .6f; g("mao_e").zRot += p * .6f; g("corpo").xRot += -p * .3f + v * .25f; for (int k = 0; k < 5; k++) g("raio" + k).yScale += p * .5f + v * .2f; if (gol == 11) g("corpo").yRot += Math.max(0, t - imp) * .026f;
    }

    private void fornalha(float a, float f, float i, float y, float x, float t, int gol) {
        g("cabeca").yRot += y * .7f; g("cabeca").xRot += x * .5f; g("corpo").zRot += s(a * .5f) * .06f * f; g("corpo").y += Math.abs(s(a * .5f)) * -1.2f * f + s(i * .07f) * .3f; g("perna_d").xRot += Mth.cos(a * .5f) * .7f * f; g("perna_e").xRot -= Mth.cos(a * .5f) * .7f * f; g("braco_d").xRot -= Mth.cos(a * .5f) * .5f * f; g("braco_e").xRot += Mth.cos(a * .5f) * .5f * f; g("ante_d").xRot -= .3f; g("ante_e").xRot -= .3f; for (int k = 0; k < 3; k++) g("chamine" + k).yScale = 1 + s(i * .3f + k * 2) * .04f;
        if (gol == 0) return; float imp = impacto(gol), p = preparo(t, imp), v = golpe(t, imp, imp + (gol == 8 ? 40 : gol == 11 ? 50 : 18));
        if (gol == 8 || gol == 11 || gol == 12) { g("corpo").xRot += -p * .3f + v * .2f; g("braco_d").zRot += (p + v) * .6f; g("braco_e").zRot -= (p + v) * .6f; for (int k = 0; k < 3; k++) g("chamine" + k).yScale += p * .3f + v * s(t * 1.4f + k) * .12f; if (gol == 11) g("corpo").yRot += Math.max(0, t - imp) * .026f; return; }
        g("braco_d").xRot -= p * 2.6f + v * .8f; g("braco_e").xRot -= p * 2.6f + v * .8f; g("ante_d").xRot -= p * .5f; g("ante_e").xRot -= p * .5f; g("corpo").xRot += -p * .22f + v * .4f; g("corpo").y += v * 2;
    }

    private void cupinzeira(float a, float f, float i, float y, float x, float t, int gol) {
        g("cabeca").yRot += y * .6f; g("cabeca").xRot += x * .5f; g("corpo").y += s(i * .08f) * .5f; for (int k = 0; k < 5; k++) { g("ventre" + k).yRot += s(i * .07f - k * .7f) * .07f + s(a * .5f - k * .6f) * .08f * f; g("ventre" + k).xScale = g("ventre" + k).yScale = 1 + s(i * .12f - k * .9f) * .025f; }
        for (int k = 0; k < 3; k++) { float q = a * 1.1f + k * 2.09f; g("pata" + k + "d").yRot += s(q) * .4f * f; g("pata" + k + "e").yRot += s(q + 3.1f) * .4f * f; g("pata" + k + "d").zRot += Math.max(0, Mth.cos(q)) * .3f * f; g("pata" + k + "e").zRot -= Math.max(0, Mth.cos(q + 3.1f)) * .3f * f; } g("antena_d").xRot += s(i * .13f) * .15f; g("antena_e").xRot += s(i * .13f + 1) * .15f; float m = s(i * .2f) * .08f; g("mand_d").yRot += m; g("mand_e").yRot -= m;
        if (gol == 0) return; float imp = impacto(gol), p = preparo(t, imp), v = golpe(t, imp, imp + 18); g("mand_d").yRot += p * .7f - v * .3f; g("mand_e").yRot -= p * .7f - v * .3f; g("corpo").xRot += -p * .45f + v * .3f; g("cabeca").xRot += p * .3f; if (gol == 6 || gol == 3) g("corpo").z -= v * 7; else for (int k = 0; k < 5; k++) g("ventre" + k).xRot += p * .16f - v * .1f; g("pata0d").zRot += p * .8f; g("pata0e").zRot -= p * .8f;
    }

    private void naufraga(float a, float f, float i, float y, float x, float t, int gol) {
        g("corpo").y += s(i * .07f) * .6f; g("casco").zRot += s(i * .05f) * .03f + s(a * .6f) * .05f * f; g("casco").xRot += s(i * .04f) * .02f; g("bandeira").yRot += s(i * .15f) * .3f; g("olho_d").zRot += s(i * .09f) * .2f; g("olho_e").zRot += s(i * .09f + 1) * .2f; g("olho_d").yRot += y; g("olho_e").yRot += y;
        for (int k = 0; k < 3; k++) { float q = a * 1.1f + k * 2.09f; g("pata" + k + "d").yRot += s(q) * .4f * f; g("pata" + k + "e").yRot += s(q + 3.1f) * .4f * f; g("pata" + k + "d").zRot += Math.max(0, Mth.cos(q)) * .3f * f; g("pata" + k + "e").zRot -= Math.max(0, Mth.cos(q + 3.1f)) * .3f * f; } float m = Math.max(0, s(i * .1f)) * .15f; g("pinca_d").yRot += m; g("pinca_e").yRot -= m;
        if (gol == 0) return; float imp = impacto(gol), p = preparo(t, imp), v = golpe(t, imp, imp + 18); g("braco_d").xRot -= p * 1.5f - v * .5f; g("braco_e").xRot -= p * 1.5f - v * .5f; g("braco_d").yRot += p * .5f - v * .3f; g("braco_e").yRot -= p * .5f - v * .3f; g("pinca_d").yRot += p * .7f - v * .15f; g("pinca_e").yRot -= p * .7f - v * .15f; g("corpo").xRot += -p * .25f + v * .25f; g("corpo").y += v * 2 - p * 2;
    }

    private void reverso(float i, float y, float x, float t, int gol) {
        g("corpo").y += s(i * .06f) * 2.2f; g("cabeca").yRot -= y; g("cabeca").xRot += x * .6f; g("cabeca").zRot += s(i * .05f) * .1f; for (int k = 0; k < 4; k++) { g("cauda" + k).xRot += s(i * .08f - k * .7f) * .12f + .05f; g("cauda" + k).zRot += s(i * .06f - k * .6f) * .12f; } for (int k = 0; k < 6; k++) { float an = i * .03f + k * 1.0472f; g("caco" + k).x = Mth.cos(an) * 12; g("caco" + k).z = s(an) * 12; g("caco" + k).y += s(i * .08f + k) * 1.5f; }
        for (int q = 0; q < 2; q++) { g("braco" + q + "_d").zRot += s(i * .07f + q) * .12f; g("braco" + q + "_e").zRot -= s(i * .07f + q) * .12f; g("ante" + q + "_d").xRot += s(i * .07f + q + 1) * .15f; g("ante" + q + "_e").xRot += s(i * .07f + q + 2) * .15f; }
        if (gol == 0) return; float imp = impacto(gol), p = preparo(t, imp), v = golpe(t, imp, imp + (gol == 11 ? 50 : 20)); for (int q = 0; q < 2; q++) { g("braco" + q + "_d").zRot += p * (1.5f - q * .5f) + (gol == 11 ? v * 1.1f : 0); g("braco" + q + "_e").zRot -= p * (1.5f - q * .5f) + (gol == 11 ? v * 1.1f : 0); g("braco" + q + "_d").xRot -= v * 1.3f; g("braco" + q + "_e").xRot -= v * 1.3f; } g("corpo").xRot += -p * .3f + v * .35f; if (gol == 11) g("corpo").yRot += Math.max(0, t - imp) * .026f;
    }

    private void badalador(float i, float y, float x, float t, int gol) {
        float b = s(i * .06f); g("sino").y += b * 2 - 6; g("sino").zRot += s(i * .05f) * .08f; g("sino").yRot += y * .3f; g("olho").yRot += y * .3f; g("olho").yScale = (i % 90 < 5) ? .15f : 1; g("lingua").zRot += s(i * .05f - .8f) * .35f; int k = 0;
        for (String n : new String[]{"fd", "fe", "td", "te"}) { g("corr_" + n).xRot += s(i * .07f + k) * .18f; g("corr_" + n).zRot += s(i * .06f + k * 1.3f) * .12f; g("corr2_" + n).xRot += s(i * .07f + k++ - .9f) * .3f; }
        for (k = 0; k < 4; k++) { g("caco" + k).yRot += i * .03f; g("caco" + k).y += s(i * .08f + k) * 2; }
        if (gol == 0) return;
        float imp = switch (gol) { case 2 -> 24; case 9 -> 24; case 4 -> 26; case 7 -> 18; default -> 20; }, p = preparo(t, imp), v = golpe(t, imp, imp + 20);
        g("sino").xRot += -p * .4f + v * .5f; g("lingua").xRot += v * s(t * 1.3f) * 1.1f; for (String n : new String[]{"fd", "fe", "td", "te"}) { float l = n.endsWith("d") ? 1 : -1; g("corr_" + n).zRot += l * (p * .9f - v * .3f); g("corr_" + n).xRot -= p * .9f + v * .3f; }
        if (gol == 9) { g("sino").y -= p * 6; g("sino").xScale = g("sino").zScale = 1 + v * .08f; }
    }

    private void mapinguari(float a, float f, float i, float y, float x, float t, int gol) {
        humanoide(a, f, i, y * .6f, x * .5f, .75f); g("corpo").y += Math.abs(Mth.cos(a * .6662f)) * -1.2f * f + s(i * .05f) * .4f; g("corpo").zRot += Mth.cos(a * .6662f) * .06f * f; g("corpo").xRot += .14f; g("cabeca").xRot -= .1f; g("ante_d").xRot += s(i * .06f) * .05f; g("ante_e").xRot += s(i * .06f + 1) * .05f; for (int k = 0; k < 5; k++) g("tufo" + k).xRot += s(i * .07f + k) * .08f;
        if (gol == 0) return;
        float imp = switch (gol) { case 1 -> 22; case 2 -> 24; case 3 -> 18; case 4 -> 26; case 5, 8 -> 20; default -> 18; }, p = preparo(t, imp), v = golpe(t, imp, imp + (gol == 8 ? 38 : 18));
        if (gol == 8) { g("corpo").xRot -= p * .3f + v * .35f; g("braco_d").zRot += p * .5f + v * 1.0f; g("braco_e").zRot -= p * .5f + v * 1.0f; g("cabeca").xRot += v * .3f; return; }
        g("braco_d").xRot -= p * 2.7f + v * .75f; g("braco_e").xRot -= p * 2.7f + v * .75f; g("ante_d").xRot -= p * .5f; g("ante_e").xRot -= p * .5f; g("corpo").xRot += -p * .35f + v * .65f; g("corpo").y += v * 3; g("cabeca").xRot -= v * .4f;
    }

    private void onca(float a, float f, float i, float y, float x, Entity ent) {
        g("cabeca").yRot += y * .7f; g("cabeca").xRot += x * .7f; g("queixo").xRot += .06f + Math.max(0, s(i * .05f)) * .1f; float q = a * .75f;
        g("perna_fd").xRot += Mth.cos(q) * .95f * f; g("perna_te").xRot += Mth.cos(q + .6f) * .95f * f; g("perna_fe").xRot -= Mth.cos(q) * .95f * f; g("perna_td").xRot -= Mth.cos(q + .6f) * .95f * f; g("corpo").y += Math.abs(s(q)) * -.9f * f; g("corpo").xRot += s(q * 2) * .04f * f;
        g("cauda").yRot += s(i * .09f) * .3f; g("cauda2").yRot += s(i * .09f - .9f) * .45f; for (int k = 0; k < 5; k++) { g("crina" + k).yScale = 1 + s(i * .5f + k * 1.3f) * .18f; g("crina" + k).xRot += s(i * .3f + k) * .1f; }
        if (ent instanceof Onca o && o.isInSittingPose()) { g("corpo").y += 4; g("corpo").xRot -= .35f; g("perna_td").xRot = -1.3f; g("perna_te").xRot = -1.3f; g("perna_fd").xRot = .3f; g("perna_fe").xRot = .3f; }
    }

    private void tatuacu(float a, float f, float i, float y, float x, boolean bola) {
        g("bola").visible = bola; g("corpo").visible = !bola;
        for (String n : new String[]{"perna_fd", "perna_fe", "perna_td", "perna_te"}) g(n).visible = !bola;
        if (bola) { g("bola").xRot = i * .75f; g("bola").y += Math.abs(s(i * .5f)) * -1.5f; return; }
        g("cabeca").yRot += y * .6f; g("cabeca").xRot += x * .5f + s(i * .07f) * .05f; g("corpo").y += Math.abs(s(a * .7f)) * -.6f * f;
        g("perna_fd").xRot += Mth.cos(a * .8f) * .9f * f; g("perna_te").xRot += Mth.cos(a * .8f) * .9f * f; g("perna_fe").xRot -= Mth.cos(a * .8f) * .9f * f; g("perna_td").xRot -= Mth.cos(a * .8f) * .9f * f;
        g("cauda").yRot += s(i * .1f) * .2f; g("cauda2").yRot += s(i * .1f - .8f) * .3f; g("orelha_d").zRot += s(i * .2f) * .05f; g("orelha_e").zRot -= s(i * .2f) * .05f;
    }
}
