package br.com.gritodepoder.cliente.render;

import br.com.gritodepoder.cliente.VisaoLutador;
import br.com.gritodepoder.cliente.Visoes;
import br.com.gritodepoder.cliente.render.Brilho.Camada;
import br.com.gritodepoder.entidade.GolpeSolto;
import br.com.gritodepoder.poder.Fase;
import br.com.gritodepoder.poder.Lutadores;
import br.com.gritodepoder.poder.Poder;
import com.mojang.blaze3d.systems.RenderSystem;
import com.mojang.blaze3d.vertex.VertexSorting;
import net.fabricmc.fabric.api.client.rendering.v1.WorldRenderContext;
import net.minecraft.client.Minecraft;
import net.minecraft.client.multiplayer.ClientLevel;
import net.minecraft.util.Mth;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.phys.Vec3;
import org.joml.Matrix4f;

/** Desenha os golpes de todos os lutadores que estão por perto. */
public final class DesenhoPoderes {
    private static final Vec3 X = new Vec3(1, 0, 0), Z = new Vec3(0, 0, 1);
    private static final int BRANCO = 0xFFFFFF;

    /** Cores de um feixe, de fora para dentro. */
    record Paleta(int halo, int fora, int meio, int miolo, int anel, int cor) {
    }

    static final Paleta AZUL = new Paleta(0x1560FF, 0x1478FF, 0x4FC0FF, 0xF2FCFF, 0x6FCBFF, Poder.KAMEHAMEHA.cor),
            AMARELO = new Paleta(0xFF8A10, 0xFFA814, 0xFFDC4A, 0xFFFFF0, 0xFFE27A, Poder.FINAL_FLASH.cor),
            DOURADO = new Paleta(0xFFB000, 0xFFC820, 0xFFEE80, 0xFFFFF4, 0xFFF0A0, Poder.MASENKO.cor),
            VERMELHO = new Paleta(0xD00018, 0xF01028, 0xFF6A5A, 0xFFF0E8, 0xFF8A80, Poder.GRAN_REY_CERO.cor);

    private static Paleta paleta(Poder p) {
        return p == Poder.FINAL_FLASH ? AMARELO : p == Poder.MASENKO ? DOURADO : p == Poder.GRAN_REY_CERO ? VERMELHO : AZUL;
    }

    private static final Matrix4f vista = new Matrix4f(), projecao = new Matrix4f();
    private static Brilho guardado;

    private DesenhoPoderes() {
    }

    /** Partes que usam textura do jogo (o santuário e o braço de borracha). */
    public static void blocos(WorldRenderContext ctx) {
        Efeitos.blocos(ctx);
        BracoElastico.desenhar(ctx);
    }

    public static void desenhar(WorldRenderContext ctx) {
        Minecraft mc = Minecraft.getInstance();
        ClientLevel mundo = mc.level;
        if (mundo == null) return;
        float pt = ctx.tickCounter().getGameTimeDeltaPartialTick(false);
        Brilho b = new Brilho(ctx.camera(), (mundo.getGameTime() % 240000 + pt) / 20.0);

        Efeitos.fundo(b, pt);
        for (VisaoLutador v : Visoes.todas()) {
            if (!(mundo.getEntity(v.entidade) instanceof Player p) || p.isInvisible()) continue;
            boolean primeira = p == ctx.camera().getEntity() && !ctx.camera().isDetached();
            lutador(b, v, p, pt, primeira);
        }
        for (Entity e : mundo.entitiesForRendering()) {
            if (e instanceof br.com.gritodepoder.entidade.RaposaBoreal r) DesenhoGigante.aurora(b, r, pt);
            if (e instanceof br.com.gritodepoder.entidade.Kurama k) DesenhoGigante.energia(b, k, pt);
            if (e instanceof GolpeSolto g) DesenhoSoltos.desenhar(b, g, Efeitos.parado(g) ? 1 : pt);
        }
        Efeitos.desenhar(b, pt);
        if (Sombreador.ligado()) {
            // O pacote de shader trataria a energia como um bloco iluminado, e ela perderia a cor.
            guardado = b;
            vista.set(RenderSystem.getModelViewMatrix());
            projecao.set(RenderSystem.getProjectionMatrix());
        } else b.desenhar();
    }

    public static void depoisDoShader() {
        if (guardado == null) return;
        Brilho b = guardado;
        guardado = null;
        Minecraft.getInstance().getMainRenderTarget().bindWrite(true);
        Matrix4f antes = new Matrix4f(RenderSystem.getProjectionMatrix());
        VertexSorting ordem = RenderSystem.getVertexSorting();
        RenderSystem.getModelViewStack().pushMatrix().set(vista);
        RenderSystem.applyModelViewMatrix();
        RenderSystem.setProjectionMatrix(projecao, ordem);
        b.desenhar();
        RenderSystem.setProjectionMatrix(antes, ordem);
        RenderSystem.getModelViewStack().popMatrix();
        RenderSystem.applyModelViewMatrix();
    }

    private static void lutador(Brilho b, VisaoLutador v, Player p, float pt, boolean primeira) {
        Vec3 pes = p.getPosition(pt).subtract(b.camera);
        Vec3 olho = p.getEyePosition(pt).subtract(b.camera);
        Vec3 olhar = p.getViewVector(pt);
        float carga = v.carga(pt);

        float aura = v.aura(pt);
        if (v.transformacao != null && v.transformacao.armadura()) CenasEstrelas.vestindo(b, v, p, pes, pt, primeira);
        boolean armado = v.corAura.armadura();
        if (aura > 0.02F && !primeira && (!armado || v.vestindo > br.com.gritodepoder.poder.Constelacao.VESTIR && v.transformacao != null)) {
            if (armado) aura *= 0.35F;
            if (v.corAura == Poder.BANKAI) b.chamasEscuras(pes, p.getBbHeight() * 1.4, 0.62, 0x0A0008, Poder.BANKAI.cor, aura, v.entidade);
            else b.aura(pes, p.getBbHeight() * 1.45, 0.62, v.corAura.cor, aura, v.entidade);
            b.orbe(Camada.LUZ, pes.add(0, 1, 0), 2.6 * aura, v.corAura == Poder.SUPER_SAIYAJIN ? 0xFFB020 : v.corAura.cor, v.corAura == Poder.BANKAI ? 0.08 : 0.22, 0);
        }

        if (aura > 0.02F && !armado) CenasNovas.aura(b, v, p, pes, aura, primeira);

        if (v.apagando > 0) {
            float f = (v.apagando - pt) / VisaoLutador.TICKS_APAGANDO;
            if (f > 0) feixe(b, maosNaFrente(pes, olho, olhar, primeira), olho.add(olhar.scale(v.alcanceApagando)), v.cargaApagando, f, 1, primeira, paleta(v.feixeApagando));
        }
        if (v.poder == null) return;

        switch (v.poder) {
            case KAMEHAMEHA -> {
                if (v.fase == Fase.CARREGANDO) {
                    cargaKamehameha(b, maosNoQuadril(p, pes, olho, olhar, pt, primeira), pes, carga, v.volume, primeira);
                } else {
                    double entrada = Math.min(1, (v.ticksFase + pt) / 4.0);
                    feixe(b, maosNaFrente(pes, olho, olhar, primeira), olho.add(olhar.scale(v.alcance(pt))), carga, entrada, 1 + 0.25 * v.volume, primeira, AZUL);
                }
            }
            case GENKI_DAMA -> {
                Vec3 c = Lutadores.centroGenkiDama(pes, p.getBbHeight(), carga);
                genkiDama(b, c, Lutadores.raioGenkiDama(carga), Math.min(1, (v.ticksFase + pt) / 10.0));
                b.sucao(c, 9 + 9 * carga, 46, Poder.GENKI_DAMA.cor, 0.85, 0.55, 0.09);
            }
            case RASENGAN -> rasengan(b, maoDireita(p, pes, olho, olhar, pt, primeira), 0.27 * carga * (primeira ? 0.8 : 1));
            case CHIDORI -> chidori(b, v, maoDireita(p, pes, olho, olhar, pt, primeira), pes, carga, primeira);
            case SHINRA_TENSEI -> {
            }
            case MASENKO, GRAN_REY_CERO -> {
                if (v.fase == Fase.CARREGANDO) CenasNovas.carga(b, v, p, pes, olho, olhar, pt, carga, primeira);
                else feixe(b, maosNaFrente(pes, olho, olhar, primeira), olho.add(olhar.scale(v.alcance(pt))), carga, Math.min(1, (v.ticksFase + pt) / 4.0), 1.1, primeira, paleta(v.poder));
            }
            default -> Cargas.desenhar(b, v, p, pes, olho, olhar, pt, carga, primeira);
        }
    }

    // ---------------------------------------------------------------- posição das mãos

    static Vec3 noCorpo(Player p, Vec3 pes, float pt, double dir, double altura, double frente) {
        double g = Math.toRadians(Mth.rotLerp(pt, p.yBodyRotO, p.yBodyRot));
        Vec3 f = new Vec3(-Math.sin(g), 0, Math.cos(g)), d = new Vec3(-Math.cos(g), 0, -Math.sin(g));
        return pes.add(d.scale(dir)).add(f.scale(frente)).add(0, altura, 0);
    }

    private static Vec3 maosNoQuadril(Player p, Vec3 pes, Vec3 olho, Vec3 olhar, float pt, boolean primeira) {
        if (primeira) return olho.add(olhar.scale(1.1)).add(olhar.cross(new Vec3(0, 1, 0)).normalize().scale(0.55)).add(0, -0.42, 0);
        return noCorpo(p, pes, pt, 0.5, 0.92, 0.12);
    }

    static Vec3 maosNaFrente(Vec3 pes, Vec3 olho, Vec3 olhar, boolean primeira) {
        return primeira ? olho.add(olhar.scale(0.9)).add(0, -0.5, 0) : olho.add(0, -0.32, 0).add(olhar.scale(0.95));
    }

    static Vec3 maoDireita(Player p, Vec3 pes, Vec3 olho, Vec3 olhar, float pt, boolean primeira) {
        if (primeira) return olho.add(olhar.scale(1.0)).add(olhar.cross(new Vec3(0, 1, 0)).normalize().scale(0.55)).add(0, -0.32, 0);
        return noCorpo(p, pes, pt, 0.36, 1.12, 0.92);
    }

    // ---------------------------------------------------------------- golpes

    private static void cargaKamehameha(Brilho b, Vec3 c, Vec3 pes, float carga, float volume, boolean primeira) {
        int cor = Poder.KAMEHAMEHA.cor;
        double pulso = 1 + 0.10 * Math.sin(b.t * 26) + 0.25 * volume;
        double r = (0.10 + 0.30 * carga) * (primeira ? 0.62 : 1);
        b.orbe(Camada.LUZ, c, r * 5.5 * pulso, cor, 0.35 + 0.3 * carga, 0);
        b.orbe(Camada.COR, c, r * 1.5 * pulso, cor, 0.95, 0.55);
        b.orbe(Camada.COR, c, r * pulso, 0xD8F4FF, 1, 0.6);
        b.pontas(c, r * 5 * pulso, 9 + (int) (12 * carga), Brilho.clarear(cor, 0.45), 0.35 + 0.35 * carga, b.t * 0.8, 11);
        b.sucao(c, primeira ? 1.3 : 2.4 + carga, 22 + (int) (20 * carga), Brilho.clarear(cor, 0.35), 0.9, 1.7, primeira ? 0.012 : 0.035);
        if (!primeira) {
            double f = (b.t * 1.5) % 1;
            b.anel(Camada.LUZ, pes.add(0, 0.08, 0), X, Z, 0.4 + 2.4 * carga * f + 0.6 * f, 0.6, cor, 0.6 * carga * (1 - f));
        }
        if (carga > 0.45) for (int i = 0; i < 3; i++) {
            double g = i * 2.1 + b.t * 5;
            Vec3 d = b.direita.scale(Math.cos(g)).add(b.cima.scale(Math.sin(g)));
            b.descarga(c, c.add(d.scale(r * 4.5)), r * 2.4, primeira ? 0.006 : 0.016, cor, carga, i);
        }
    }

    static void feixe(Brilho b, Vec3 a, Vec3 fim, float carga, double abertura, double pulso, boolean primeira, Paleta c) {
        double comp = a.distanceTo(fim);
        if (comp < 0.1) return;
        double raio = Lutadores.raioFeixe(carga) * abertura * pulso * (1 + 0.05 * Math.sin(b.t * 40));
        // Mais pontos perto das mãos, onde o feixe abre.
        final int n = 22;
        Vec3[] p = new Vec3[n];
        double[] larg = new double[n], cheio = new double[n];
        for (int i = 0; i < n; i++) {
            double f = Math.pow((double) i / (n - 1), 1.7), d = f * comp;
            p[i] = a.lerp(fim, f);
            double boca = primeira ? Mth.clamp(0.12 + d / 9, 0, 1) : Mth.clamp(0.45 + d / 3, 0, 1);
            larg[i] = raio * boca * (1 + 0.07 * Math.sin(d * 1.9 - b.t * 34));
            cheio[i] = 1;
        }
        b.fita(Camada.LUZ, p, Brilho.vezes(larg, 3.0), c.halo, Brilho.vezes(cheio, 0.40 * abertura), 0);
        b.fita(Camada.COR, p, Brilho.vezes(larg, 1.35), c.fora, Brilho.vezes(cheio, 0.95), 0.7);
        b.fita(Camada.COR, p, Brilho.vezes(larg, 0.98), c.meio, Brilho.vezes(cheio, 0.95), 0.5);
        b.fita(Camada.COR, p, Brilho.vezes(larg, 0.62), c.miolo, cheio, 0.45);

        espirais(b, a, fim, comp, raio, c.anel, abertura, primeira);

        // Anéis de pressão correndo ao longo do feixe.
        Vec3 dir = fim.subtract(a).scale(1 / comp);
        Vec3 ex = (Math.abs(dir.y) > 0.95 ? X : dir.cross(new Vec3(0, 1, 0))).normalize(), ey = dir.cross(ex);
        for (int i = 0; i < 7; i++) {
            double d = (b.t * 34 + i * 10) % 70;
            if (d < (primeira ? 6 : 1.5) || d > comp) continue;
            b.anel(Camada.LUZ, a.add(dir.scale(d)), ex, ey, raio * 1.9, raio * 0.5, c.anel, 0.55 * abertura);
        }

        // Estouro nas mãos e no ponto de impacto.
        double boca = primeira ? 0.16 : 1;
        b.orbe(Camada.LUZ, a, raio * 3.0 * boca, c.halo, 0.55 * abertura, 0);
        b.orbe(Camada.COR, a, raio * 1.25 * boca, c.meio, 0.95, 0.45);
        b.orbe(Camada.COR, a, raio * 0.85 * boca, c.miolo, 0.95, 0.4);
        if (!primeira) b.pontas(a, raio * 3.6, 16, c.anel, 0.4 * abertura, b.t * 1.5, 5);
        b.orbe(Camada.LUZ, fim, raio * 5, c.cor, 0.6 * abertura, 0);
        b.orbe(Camada.COR, fim, raio * 1.7, Brilho.clarear(c.meio, 0.4), 0.9, 0.5);
        b.orbe(Camada.COR, fim, raio * 1.25, BRANCO, 1, 0.6);
        b.pontas(fim, raio * 6, 20, c.anel, 0.45 * abertura, b.t * 2, 6);
    }

    private static void espirais(Brilho b, Vec3 a, Vec3 fim, double comp, double raio, int cor, double alfa, boolean primeira) {
        Vec3 dir = fim.subtract(a).scale(1 / comp);
        Vec3 ex = (Math.abs(dir.y) > 0.95 ? X : dir.cross(new Vec3(0, 1, 0))).normalize(), ey = dir.cross(ex);
        final int n = 60;
        double ate = Math.min(comp, 40);
        for (int s = 0; s < 3; s++) {
            Vec3[] p = new Vec3[n];
            double[] larg = new double[n], al = new double[n];
            for (int i = 0; i < n; i++) {
                double f = (double) i / (n - 1), d = f * ate, g = d * 0.9 - b.t * 24 + s * 2.094;
                double r = raio * 1.35 * (primeira ? Mth.clamp(0.12 + d / 9, 0, 1) : Mth.clamp(0.4 + d / 3, 0, 1));
                p[i] = a.add(dir.scale(d)).add(ex.scale(Math.cos(g) * r)).add(ey.scale(Math.sin(g) * r));
                larg[i] = raio * 0.16;
                al[i] = 0.5 * alfa * (1 - f * 0.7) * (primeira ? Mth.clamp((d - 1) / 5, 0, 1) : 1);
            }
            b.fita(Camada.LUZ, p, larg, cor, al, 0.3);
        }
    }

    static void genkiDama(Brilho b, Vec3 c, double raio, double alfa) {
        int cor = Poder.GENKI_DAMA.cor;
        double pulso = 1 + 0.03 * Math.sin(b.t * 9);
        b.orbe(Camada.LUZ, c, raio * 2.6 * pulso, cor, 0.5 * alfa, 0);
        b.orbe(Camada.COR, c, raio * pulso, 0x4FB8FF, 0.92 * alfa, 0.88);
        b.orbe(Camada.COR, c.add(b.cima.scale(raio * 0.12)), raio * 0.84, 0xA8E8FF, 0.9 * alfa, 0.35);
        b.orbe(Camada.COR, c.add(b.cima.scale(raio * 0.2)), raio * 0.55, BRANCO, 0.95 * alfa, 0.25);
        b.casca(Camada.LUZ, c, raio * 1.02, 0xC8F4FF, alfa, 2.2);
        // Correntes de energia deslizando por cima da superfície.
        for (int i = 0; i < 7; i++) orbita(b, c, raio * 1.03, i * 0.9, i * 1.7, b.t * (0.8 + 0.25 * i), raio * 0.05, 0xE8FBFF, 0.7 * alfa);
        b.pontas(c, raio * 2.5, 16, cor, 0.28 * alfa, b.t * 0.2, 21);
    }

    /** Arco luminoso girando em volta de uma esfera, com cabeça acesa e cauda sumindo. */
    static void orbita(Brilho b, Vec3 c, double raio, double incl, double giro, double fase, double grossura, int cor, double alfa) {
        Vec3 ex = new Vec3(Math.cos(giro), 0, Math.sin(giro));
        Vec3 ey = new Vec3(-Math.sin(giro) * Math.cos(incl), Math.sin(incl), Math.cos(giro) * Math.cos(incl));
        final int n = 16;
        Vec3[] p = new Vec3[n];
        double[] larg = new double[n], al = new double[n];
        for (int i = 0; i < n; i++) {
            double f = (double) i / (n - 1), g = fase * 4 + f * 3.6;
            p[i] = c.add(ex.scale(Math.cos(g) * raio)).add(ey.scale(Math.sin(g) * raio));
            larg[i] = grossura * (0.3 + f);
            // O trecho atrás da esfera não aparece.
            al[i] = alfa * f * (p[i].lengthSqr() < c.lengthSqr() ? 1 : 0.12);
        }
        b.fita(Camada.LUZ, p, larg, cor, al, 0.35);
    }

    private static void rasengan(Brilho b, Vec3 c, double raio) {
        if (raio < 0.01) return;
        int cor = Poder.RASENGAN.cor;
        double pulso = 1 + 0.05 * Math.sin(b.t * 45);
        b.orbe(Camada.LUZ, c, raio * 4 * pulso, cor, 0.5, 0);
        b.orbe(Camada.COR, c, raio * 1.05 * pulso, 0x2E7DE8, 0.85, 0.8);
        b.orbe(Camada.COR, c, raio * 0.55, 0xEAF7FF, 0.95, 0.2);
        b.casca(Camada.LUZ, c, raio * 1.05, 0x9FD4FF, 1, 1.8);
        for (int i = 0; i < 9; i++) orbita(b, c, raio * (0.72 + 0.045 * i), i * 0.7, i * 2.4, b.t * (3.2 + 0.5 * i), raio * 0.085, 0xDDF2FF, 0.95);
        // Vento girando em volta.
        for (int i = 0; i < 3; i++) orbita(b, c, raio * (1.5 + 0.25 * i), 0.25 + 0.2 * i, b.t * 2, b.t * (2.6 + i), raio * 0.06, 0xBFE2FF, 0.6);
    }

    private static void chidori(Brilho b, VisaoLutador v, Vec3 c, Vec3 pes, float carga, boolean primeira) {
        int cor = Poder.CHIDORI.cor;
        double esc = primeira ? 0.45 : 1;
        double pisca = 0.75 + 0.25 * Math.sin(b.t * 90);
        b.orbe(Camada.LUZ, c, 2.3 * esc * carga, 0x5C8CFF, 0.5 * pisca, 0);
        b.orbe(Camada.COR, c, 0.24 * esc * carga, 0xF2F7FF, 1, 0.45);
        for (int i = 0; i < 11; i++) {
            double g = i * 2.399, h = Math.sin(i * 1.7 + Math.floor(b.t * 11));
            Vec3 d = new Vec3(Math.cos(g + Math.floor(b.t * 9)), h, Math.sin(g + Math.floor(b.t * 9))).normalize();
            b.descarga(c, c.add(d.scale((0.7 + 0.6 * ((i * 37) % 10) / 10.0) * esc * carga)), 0.6 * esc, 0.02 * esc, cor, 0.95, i * 17L);
        }
        if (!primeira) for (int i = 0; i < 4; i++) {
            double g = i * 1.571 + b.t * 7;
            b.descarga(c, pes.add(Math.cos(g) * 1.5, 0.05, Math.sin(g) * 1.5), 0.8, 0.018, cor, 0.7 * carga, 100L + i);
        }
        if (!primeira && v.rastro.size() > 2) {
            Vec3[] p = v.rastro.stream().map(q -> q.subtract(b.camera)).toArray(Vec3[]::new);
            double[] larg = new double[p.length], al = new double[p.length];
            for (int i = 0; i < p.length; i++) {
                larg[i] = 0.55 * (i + 1) / p.length;
                al[i] = 0.8 * i / p.length;
            }
            b.fita(Camada.LUZ, p, larg, 0x6F9BFF, al, 0);
            b.fita(Camada.LUZ, p, Brilho.vezes(larg, 0.3), BRANCO, al, 0.3);
        }
    }
}
