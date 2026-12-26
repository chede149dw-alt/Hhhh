package br.com.gritodepoder.cliente.render;

import com.mojang.blaze3d.platform.GlStateManager;
import com.mojang.blaze3d.systems.RenderSystem;
import com.mojang.blaze3d.vertex.BufferBuilder;
import com.mojang.blaze3d.vertex.BufferUploader;
import com.mojang.blaze3d.vertex.ByteBufferBuilder;
import com.mojang.blaze3d.vertex.DefaultVertexFormat;
import com.mojang.blaze3d.vertex.MeshData;
import com.mojang.blaze3d.vertex.VertexFormat;
import net.minecraft.client.Camera;
import net.minecraft.client.renderer.GameRenderer;
import net.minecraft.util.Mth;
import net.minecraft.util.RandomSource;
import net.minecraft.world.phys.Vec3;

/**
 * Desenha energia: formas com bordas em degradê, sem textura.
 *
 * Há duas camadas. A COR cobre o que está atrás (o golpe continua azul contra o céu claro do dia) e a LUZ
 * soma por cima (é o que dá o brilho estourado). Todas as posições são relativas à câmera.
 */
public final class Brilho {
    public enum Camada {COR, LUZ}

    private static final ByteBufferBuilder MEM_COR = new ByteBufferBuilder(1 << 19), MEM_LUZ = new ByteBufferBuilder(1 << 20);
    private static final double[] CORTES = {-1, -0.6, -0.25, 0, 0.25, 0.6, 1};

    private final BufferBuilder cor = new BufferBuilder(MEM_COR, VertexFormat.Mode.QUADS, DefaultVertexFormat.POSITION_COLOR);
    private final BufferBuilder luz = new BufferBuilder(MEM_LUZ, VertexFormat.Mode.QUADS, DefaultVertexFormat.POSITION_COLOR);
    public final Vec3 direita, cima, camera;
    /** Tempo em segundos, contínuo entre ticks. */
    public final double t;

    public Brilho(Camera c, double t) {
        camera = c.getPosition();
        direita = new Vec3(c.getLeftVector()).scale(-1);
        cima = new Vec3(c.getUpVector());
        this.t = t;
    }

    public void desenhar() {
        RenderSystem.setShader(GameRenderer::getPositionColorShader);
        RenderSystem.enableBlend();
        RenderSystem.enableDepthTest();
        RenderSystem.depthMask(false);
        RenderSystem.disableCull();
        enviar(cor, GlStateManager.DestFactor.ONE_MINUS_SRC_ALPHA);
        enviar(luz, GlStateManager.DestFactor.ONE);
        RenderSystem.enableCull();
        RenderSystem.depthMask(true);
        RenderSystem.defaultBlendFunc();
        RenderSystem.disableBlend();
    }

    private static void enviar(BufferBuilder b, GlStateManager.DestFactor destino) {
        MeshData malha = b.build();
        if (malha == null) return;
        RenderSystem.blendFunc(GlStateManager.SourceFactor.SRC_ALPHA, destino);
        BufferUploader.drawWithShader(malha);
    }

    private void v(Camada c, Vec3 p, int rgb, double a) {
        (c == Camada.COR ? cor : luz).addVertex((float) p.x, (float) p.y, (float) p.z)
                .setColor(rgb >> 16 & 255, rgb >> 8 & 255, rgb & 255, (int) (Mth.clamp(a, 0, 1) * 255));
    }

    private void quad(Camada c, Vec3 p1, double a1, Vec3 p2, double a2, Vec3 p3, double a3, Vec3 p4, double a4, int rgb) {
        v(c, p1, rgb, a1);
        v(c, p2, rgb, a2);
        v(c, p3, rgb, a3);
        v(c, p4, rgb, a4);
    }

    /** Ponto a partir do centro, no plano da tela. */
    private Vec3 naTela(Vec3 c, double ang, double r) {
        double x = Math.cos(ang) * r, y = Math.sin(ang) * r;
        return new Vec3(c.x + direita.x * x + cima.x * y, c.y + direita.y * x + cima.y * y, c.z + direita.z * x + cima.z * y);
    }

    /**
     * Fita que sempre encara a câmera, com o meio aceso e as bordas sumindo.
     *
     * @param miolo de 0 (degradê suave) a 1 (quase sólida, com borda fina)
     */
    public void fita(Camada c, Vec3[] pts, double[] larg, int rgb, double[] alfa, double miolo) {
        Vec3[] lado = new Vec3[pts.length];
        for (int i = 0; i < pts.length; i++) {
            Vec3 dir = pts[Math.min(i + 1, pts.length - 1)].subtract(pts[Math.max(i - 1, 0)]);
            Vec3 l = dir.cross(pts[i]);
            // Olhando exatamente ao longo da fita não há lado definido; usa a direita da câmera.
            lado[i] = l.lengthSqr() < 1e-9 ? direita : l.normalize();
        }
        for (int i = 0; i + 1 < pts.length; i++) {
            for (int k = 0; k + 1 < CORTES.length; k++) {
                double k1 = CORTES[k], k2 = CORTES[k + 1];
                double f1 = perfil(Math.abs(k1), miolo), f2 = perfil(Math.abs(k2), miolo);
                quad(c, pts[i].add(lado[i].scale(k1 * larg[i])), f1 * alfa[i],
                        pts[i].add(lado[i].scale(k2 * larg[i])), f2 * alfa[i],
                        pts[i + 1].add(lado[i + 1].scale(k2 * larg[i + 1])), f2 * alfa[i + 1],
                        pts[i + 1].add(lado[i + 1].scale(k1 * larg[i + 1])), f1 * alfa[i + 1], rgb);
            }
        }
    }

    private static double perfil(double d, double miolo) {
        if (d >= 1) return 0;
        double suave = (1 - d) * (1 - d);
        return Mth.lerp(miolo, suave, 1);
    }

    /** Bola de luz: disco virado para a câmera. miolo = até onde fica sólida (0 a 1). */
    public void orbe(Camada c, Vec3 centro, double raio, int rgb, double alfa, double miolo) {
        final int fatias = 28, aneis = 6;
        for (int i = 0; i < aneis; i++) {
            double r1 = (double) i / aneis, r2 = (double) (i + 1) / aneis;
            double a1 = alfa * queda(r1, miolo), a2 = alfa * queda(r2, miolo);
            for (int k = 0; k < fatias; k++) {
                double g1 = k * Mth.TWO_PI / fatias, g2 = (k + 1) * Mth.TWO_PI / fatias;
                quad(c, naTela(centro, g1, r1 * raio), a1, naTela(centro, g2, r1 * raio), a1,
                        naTela(centro, g2, r2 * raio), a2, naTela(centro, g1, r2 * raio), a2, rgb);
            }
        }
    }

    private static double queda(double r, double miolo) {
        if (r <= miolo) return 1;
        double x = 1 - (r - miolo) / (1 - miolo);
        return x * x;
    }

    /** Casca de esfera de verdade: transparente no meio e acesa no contorno. */
    public void casca(Camada c, Vec3 centro, double raio, int rgb, double alfa, double forcaBorda) {
        // Com a câmera dentro (ou quase) da casca o contorno não existe: some aos poucos em vez de cortar.
        alfa *= Mth.clamp((centro.length() / Math.max(raio, 0.01) - 1) / 0.35, 0, 1);
        if (alfa <= 0.004) return;
        final int lat = 24, lon = 56;
        for (int i = 0; i < lat; i++) {
            double p1 = Math.PI * i / lat - Math.PI / 2, p2 = Math.PI * (i + 1) / lat - Math.PI / 2;
            for (int k = 0; k < lon; k++) {
                double g1 = Mth.TWO_PI * k / lon, g2 = Mth.TWO_PI * (k + 1) / lon;
                Vec3 a = esf(p1, g1), b = esf(p1, g2), d = esf(p2, g2), e = esf(p2, g1);
                quad(c, centro.add(a.scale(raio)), alfa * borda(a, centro, raio, forcaBorda),
                        centro.add(b.scale(raio)), alfa * borda(b, centro, raio, forcaBorda),
                        centro.add(d.scale(raio)), alfa * borda(d, centro, raio, forcaBorda),
                        centro.add(e.scale(raio)), alfa * borda(e, centro, raio, forcaBorda), rgb);
            }
        }
    }

    private static Vec3 esf(double fi, double g) {
        return new Vec3(Math.cos(fi) * Math.cos(g), Math.sin(fi), Math.cos(fi) * Math.sin(g));
    }

    private static double borda(Vec3 n, Vec3 centro, double raio, double forca) {
        Vec3 olhar = centro.add(n.scale(raio)).normalize();
        return Math.pow(1 - Math.abs(n.dot(olhar)), forca) + 0.06;
    }

    /** Anel no chão (ou em qualquer plano dado por dois eixos). */
    public void anel(Camada c, Vec3 centro, Vec3 ex, Vec3 ey, double raio, double espessura, int rgb, double alfa) {
        final int fatias = 40;
        double dentro = Math.max(0, raio - espessura), fora = raio + espessura * 0.35;
        for (int k = 0; k < fatias; k++) {
            double g1 = Mth.TWO_PI * k / fatias, g2 = Mth.TWO_PI * (k + 1) / fatias;
            Vec3 d1 = ex.scale(Math.cos(g1)).add(ey.scale(Math.sin(g1))), d2 = ex.scale(Math.cos(g2)).add(ey.scale(Math.sin(g2)));
            quad(c, centro.add(d1.scale(dentro)), 0, centro.add(d2.scale(dentro)), 0, centro.add(d2.scale(raio)), alfa, centro.add(d1.scale(raio)), alfa, rgb);
            quad(c, centro.add(d1.scale(raio)), alfa, centro.add(d2.scale(raio)), alfa, centro.add(d2.scale(fora)), 0, centro.add(d1.scale(fora)), 0, rgb);
        }
    }

    /** Pontas de luz girando em volta de um centro. */
    public void pontas(Vec3 centro, double raio, int quantas, int rgb, double alfa, double giro, long semente) {
        RandomSource r = RandomSource.create(semente);
        for (int i = 0; i < quantas; i++) {
            double ang = r.nextDouble() * Mth.TWO_PI + giro * (r.nextBoolean() ? 1 : -1);
            double tam = raio * (0.45 + 0.55 * Math.abs(Math.sin(t * (3 + 5 * r.nextDouble()) + i)));
            double abre = 0.015 + 0.03 * r.nextDouble();
            quad(Camada.LUZ, centro, alfa, naTela(centro, ang - abre, tam), 0, naTela(centro, ang, tam * 1.05), 0, naTela(centro, ang + abre, tam), 0, rgb);
        }
    }

    /** Riscos de energia sendo sugados para um ponto. */
    public void sucao(Vec3 centro, double raio, int quantos, int rgb, double alfa, double velocidade, double grossura) {
        for (int i = 0; i < quantos; i++) {
            RandomSource r = RandomSource.create(i * 7919L + 13);
            double vida = t * velocidade * (0.7 + 0.6 * r.nextDouble()) + r.nextDouble();
            // Cada volta do risco nasce numa direção diferente.
            r = RandomSource.create(i * 104729L + (long) Math.floor(vida) * 31L);
            double f = vida - Math.floor(vida);
            Vec3 d = esf(Math.asin(r.nextDouble() * 2 - 1), r.nextDouble() * Mth.TWO_PI);
            double longe = raio * (1 - f * f), perto = raio * (1 - Math.min(1, (f + 0.13)) * Math.min(1, (f + 0.13)));
            double a = alfa * Math.sin(Math.PI * f);
            fita(Camada.LUZ, new Vec3[]{centro.add(d.scale(longe)), centro.add(d.scale(perto))},
                    new double[]{grossura * 0.2, grossura}, rgb, new double[]{0, a}, 0.3);
        }
    }

    /** Descarga elétrica em zigue-zague, que muda de forma várias vezes por segundo. */
    public void descarga(Vec3 a, Vec3 b, double tremor, double grossura, int rgb, double alfa, long semente) {
        RandomSource r = RandomSource.create(semente * 31 + (long) (t * 22));
        final int n = 8;
        Vec3[] p = new Vec3[n + 1];
        double[] larg = new double[n + 1], al = new double[n + 1];
        for (int i = 0; i <= n; i++) {
            double f = (double) i / n, s = tremor * Math.sin(Math.PI * f);
            p[i] = a.lerp(b, f).add((r.nextDouble() - 0.5) * s, (r.nextDouble() - 0.5) * s, (r.nextDouble() - 0.5) * s);
            larg[i] = grossura * (1 - 0.6 * f);
            al[i] = alfa;
        }
        fita(Camada.LUZ, p, vezes(larg, 5), rgb, vezes(al, 0.4), 0);
        fita(Camada.COR, p, larg, clarear(rgb, 0.7), al, 0.7);
    }

    /** Chamas de aura subindo em volta de um corpo. */
    public void aura(Vec3 pes, double altura, double largura, int rgb, double forca, long semente) {
        final int linguas = 18, n = 7;
        for (int i = 0; i < linguas; i++) {
            RandomSource r = RandomSource.create(semente * 131 + i);
            double fase = r.nextDouble(), vel = 1.3 + r.nextDouble();
            double f = (t * vel + fase) % 1.0;
            double ang = Mth.TWO_PI * (i + 0.6 * Math.sin(t * 1.7 + i)) / linguas;
            double topo = altura * (0.75 + 0.65 * r.nextDouble()) * forca;
            Vec3[] p = new Vec3[n];
            double[] larg = new double[n], a = new double[n];
            for (int k = 0; k < n; k++) {
                double h = (double) k / (n - 1);
                // Abre na altura da cintura e fecha em cima, formando a gota clássica.
                double raio = largura * (0.55 + 0.75 * Math.sin(Math.PI * Math.min(1, h * 0.8 + 0.12))) * (1 - 0.55 * h * h);
                double onda = 0.09 * Math.sin(t * 13 + i * 2.1 + h * 7) * h;
                double g = ang + onda * 2;
                p[k] = pes.add(Math.cos(g) * raio, h * topo + f * 0.35 * h, Math.sin(g) * raio);
                larg[k] = largura * 0.42 * (1 - h) * (0.7 + 0.5 * Math.sin(Math.PI * (h + 0.15))) + 0.015;
                a[k] = Math.sin(Math.PI * f) * (1 - h * 0.75) * (h == 0 ? 0.2 : 1);
            }
            fita(Camada.COR, p, larg, rgb, vezes(a, 0.20 * Math.min(1, forca)), 0.1);
            fita(Camada.LUZ, p, vezes(larg, 0.8), rgb, vezes(a, 0.42 * Math.min(1.2, forca)), 0);
        }
    }

    public static double[] vezes(double[] a, double f) {
        double[] r = a.clone();
        for (int i = 0; i < r.length; i++) r[i] *= f;
        return r;
    }

    public static int clarear(int rgb, double f) {
        int r = rgb >> 16 & 255, g = rgb >> 8 & 255, b = rgb & 255;
        return (int) (r + (255 - r) * f) << 16 | (int) (g + (255 - g) * f) << 8 | (int) (b + (255 - b) * f);
    }

    public static int escurecer(int rgb, double f) {
        return (int) ((rgb >> 16 & 255) * f) << 16 | (int) ((rgb >> 8 & 255) * f) << 8 | (int) ((rgb & 255) * f);
    }
}
