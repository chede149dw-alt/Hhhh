package br.com.povminecraft;

import com.mojang.blaze3d.platform.NativeImage;
import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.math.Axis;
import net.minecraft.client.Minecraft;
import net.minecraft.client.model.HumanoidModel;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.CubeDeformation;
import net.minecraft.client.model.geom.builders.CubeListBuilder;
import net.minecraft.client.model.geom.builders.LayerDefinition;
import net.minecraft.client.model.geom.builders.MeshDefinition;
import net.minecraft.client.model.geom.builders.PartDefinition;
import net.minecraft.client.renderer.MultiBufferSource;
import net.minecraft.client.renderer.RenderType;
import net.minecraft.client.renderer.entity.EntityRendererProvider;
import net.minecraft.client.renderer.entity.HumanoidMobRenderer;
import net.minecraft.client.renderer.entity.RenderLayerParent;
import net.minecraft.client.renderer.entity.layers.RenderLayer;
import net.minecraft.client.renderer.texture.DynamicTexture;
import net.minecraft.client.renderer.texture.OverlayTexture;
import net.minecraft.core.BlockPos;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.entity.monster.Zombie;
import net.minecraft.world.item.ItemDisplayContext;
import net.minecraft.world.item.ItemStack;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

/** Personagem próprio: corpo de jogador com textura nossa e peças extras (boca, sobrancelha, focinho, chapéu...) vindas do roteiro. */
public class Boneco extends HumanoidMobRenderer<Zombie, Boneco.Modelo> {
    public static class Visual {
        String textura, brilho;
        float tamanho = 1;
        /** Gigantes têm luz própria: a do bloco onde estão os pés não serve. -1 = luz do lugar. */
        int luz = -1;
        /** Em vez de um corpo, mostra este item do jogo; cada peça "g..." do roteiro é uma cópia dele. */
        String item;
        /** O item brilha sozinho (diamante); sem isto, recebe a luz do lugar. */
        boolean apagado;
        /** Skin de braço fino (3 pixels), como a do modelo Alex. */
        boolean fino;
        List<Peca> pecas;
        /** Desenhos em alta resolução colados numa parte do corpo (corado, gota). */
        List<Adesivo> adesivos;
    }

    /** Folha plana na frente de uma parte; x, y, larg, alt em pixels do modelo, z = distância. No roteiro, a escala x da peça de mesmo nome é a opacidade. */
    public static class Adesivo {
        String nome, arquivo, pai;
        float x, y, z, larg, alt;
        transient ResourceLocation id;
    }

    /** Caixa presa a uma parte do corpo. uv aponta para uma cor chapada da textura. */
    public static class Peca {
        String nome, pai;
        int[] uv;
        float[] eixo, de, tam;
        float infla;
        float[] giro;
    }

    private final ResourceLocation textura, brilho;
    private final Visual v;

    public Boneco(EntityRendererProvider.Context ctx, Path pasta, String nome, Visual v) {
        super(ctx, new Modelo(montar(v), v), v.tamanho > 4 ? 0 : 0.45F * v.tamanho);
        this.v = v;
        textura = carregar(pasta.resolve(v.textura), nome);
        brilho = v.brilho == null ? null : carregar(pasta.resolve(v.brilho), nome + "_brilho");
        addLayer(new Luz(this));
        if (v.item != null) addLayer(new Itens(this));
        if (v.adesivos != null) {
            for (Adesivo a : v.adesivos) a.id = carregar(pasta.resolve(a.arquivo), nome + "_" + a.nome);
            addLayer(new Colados(this));
        }
    }

    public static ResourceLocation carregar(Path arq, String nome) {
        try (var in = Files.newInputStream(arq)) {
            var id = ResourceLocation.fromNamespaceAndPath("pov", nome);
            Minecraft.getInstance().getTextureManager().register(id, new DynamicTexture(NativeImage.read(in)));
            return id;
        } catch (IOException e) {
            throw new IllegalStateException(arq.toString(), e);
        }
    }

    private static ModelPart montar(Visual v) {
        MeshDefinition m = HumanoidModel.createMesh(CubeDeformation.NONE, 0);
        PartDefinition r = m.getRoot();
        var fora = new CubeDeformation(0.25F);
        PartDefinition cabeca = r.getChild("head"), corpo = r.getChild("body"), dir = r.getChild("right_arm"), pdir = r.getChild("right_leg");
        PartDefinition esq = r.addOrReplaceChild("left_arm", CubeListBuilder.create().texOffs(32, 48).addBox(-1, -2, -2, 4, 12, 4), PartPose.offset(5, 2, 0));
        if (v.fino) {
            dir = r.addOrReplaceChild("right_arm", CubeListBuilder.create().texOffs(40, 16).addBox(-2, -2, -2, 3, 12, 4), PartPose.offset(-5, 2, 0));
            esq = r.addOrReplaceChild("left_arm", CubeListBuilder.create().texOffs(32, 48).addBox(-1, -2, -2, 3, 12, 4), PartPose.offset(5, 2, 0));
        }
        PartDefinition pesq = r.addOrReplaceChild("left_leg", CubeListBuilder.create().texOffs(16, 48).addBox(-2, 0, -2, 4, 12, 4), PartPose.offset(1.9F, 12, 0));
        corpo.addOrReplaceChild("casaco", CubeListBuilder.create().texOffs(16, 32).addBox(-4, 0, -2, 8, 12, 4, fora), PartPose.ZERO);
        dir.addOrReplaceChild("manga", CubeListBuilder.create().texOffs(40, 32).addBox(v.fino ? -2 : -3, -2, -2, v.fino ? 3 : 4, 12, 4, fora), PartPose.ZERO);
        esq.addOrReplaceChild("manga", CubeListBuilder.create().texOffs(48, 48).addBox(-1, -2, -2, v.fino ? 3 : 4, 12, 4, fora), PartPose.ZERO);
        pdir.addOrReplaceChild("calca", CubeListBuilder.create().texOffs(0, 32).addBox(-2, 0, -2, 4, 12, 4, fora), PartPose.ZERO);
        pesq.addOrReplaceChild("calca", CubeListBuilder.create().texOffs(0, 48).addBox(-2, 0, -2, 4, 12, 4, fora), PartPose.ZERO);
        dobravel(dir, "", 40, 16, 32, v.fino ? -2 : -3, v.fino ? 3 : 4, -2);
        dobravel(esq, "", 32, 48, -1, -1, v.fino ? 3 : 4, -2);
        dobravel(pdir, "", 0, 16, 32, -2, 4, 0);
        dobravel(pesq, "", 16, 48, -2, -2, 4, 0);
        Map<String, PartDefinition> pais = new HashMap<>(Map.of("cabeca", cabeca, "corpo", corpo, "direito", dir, "esquerdo", esq, "pdireita", pdir, "pesquerda", pesq));
        if (v.pecas != null) for (Peca p : v.pecas) {
            float[] g = p.giro == null ? new float[3] : p.giro;
            pais.put(p.nome, pais.get(p.pai).addOrReplaceChild(p.nome, CubeListBuilder.create().texOffs(p.uv[0], p.uv[1])
                            .addBox(p.de[0], p.de[1], p.de[2], p.tam[0], p.tam[1], p.tam[2], new CubeDeformation(p.infla)),
                    PartPose.offsetAndRotation(p.eixo[0], p.eixo[1], p.eixo[2], rad(g[0]), rad(g[1]), rad(g[2]))));
        }
        return LayerDefinition.create(m, 128, 256).bakeRoot();
    }

    /** Quantas fatias de 1 pixel dobram no meio do braço ou da perna, e onde a dobra começa (a partir do ombro). */
    static final int FATIAS = 4, DOBRA = 4;

    /** Braço (ou perna) feito de pedaços, um preso no outro: em cima reto, no meio fatias de 1 pixel que giram um pouco cada, embaixo reto. Dobra em curva, sem quina. */
    private static void dobravel(PartDefinition pai, String nome, int u, int v, int v2, int x, int larg, int topo) {
        int u2 = u, vv = v2 > 0 ? v2 : 48;
        if (v2 == -1) u2 = 48;
        if (v2 == -2) u2 = 0;
        PartDefinition p = pai.addOrReplaceChild("d0", pedaco(u, v, u2, vv, x, larg, topo, 0, DOBRA, 0), PartPose.ZERO);
        for (int i = 0; i < FATIAS; i++)
            p = p.addOrReplaceChild("d" + (i + 1), pedaco(u, v, u2, vv, x, larg, 0, DOBRA + i, 1, .004F * (i + 1)), PartPose.offset(0, i == 0 ? topo + DOBRA : 1, 0));
        int resto = 12 - DOBRA - FATIAS;
        PartDefinition mao = p.addOrReplaceChild("d" + (FATIAS + 1), pedaco(u, v, u2, vv, x, larg, 0, DOBRA + FATIAS, resto, .002F), PartPose.offset(0, 1, 0));
        // a palma (ou a sola), que nas fatias pegaria a cor errada
        mao.addOrReplaceChild("fim", CubeListBuilder.create().texOffs(u, v).addBox(x, resto - .02F, -2, larg, .03F, 4).texOffs(u2, vv).addBox(x, resto + .02F, -2, larg, .02F, 4, new CubeDeformation(.25F, .22F, .25F)), PartPose.ZERO);
    }

    private static CubeListBuilder pedaco(int u, int v, int u2, int v2, int x, int larg, int y, int linha, int alto, float folga) {
        float sobra = alto == 1 ? .30F : 0;
        return CubeListBuilder.create().texOffs(u, v + linha).addBox(x, y, -2, larg, alto, 4, new CubeDeformation(folga, sobra, folga))
                .texOffs(u2, v2 + linha).addBox(x, y, -2, larg, alto, 4, new CubeDeformation(.25F + folga, sobra, .25F + folga));
    }

    static float rad(float g) {
        return (float) Math.toRadians(g);
    }

    @Override
    public ResourceLocation getTextureLocation(Zombie z) {
        return textura;
    }

    @Override
    protected int getBlockLightLevel(Zombie z, BlockPos p) {
        return v.luz < 0 ? super.getBlockLightLevel(z, p) : v.luz;
    }

    @Override
    protected int getSkyLightLevel(Zombie z, BlockPos p) {
        return v.luz < 0 ? super.getSkyLightLevel(z, p) : 15;
    }

    @Override
    protected void scale(Zombie z, PoseStack p, float pt) {
        p.scale(v.tamanho, v.tamanho, v.tamanho);
    }

    @Override
    protected void setupRotations(Zombie z, PoseStack p, float bob, float giro, float pt, float escala) {
        super.setupRotations(z, p, bob, giro, pt, escala);
        var m = Gravador.marca(z);
        if (m != null && m.tomba != null) {
            p.translate(m.tomba[3], m.tomba[4], m.tomba[5]);
            p.mulPose(Axis.XP.rotationDegrees(m.tomba[0]));
            p.mulPose(Axis.YP.rotationDegrees(m.tomba[1]));
            p.mulPose(Axis.ZP.rotationDegrees(m.tomba[2]));
        }
    }

    public static class Modelo extends HumanoidModel<Zombie> {
        private final Map<String, ModelPart> nomes = new HashMap<>();

        Modelo(ModelPart raiz, Visual v) {
            super(raiz);
            hat.visible = true;
            for (var e : Map.of("cabeca", head, "corpo", body, "direito", rightArm, "esquerdo", leftArm, "pdireita", rightLeg, "pesquerda", leftLeg).entrySet()) nomes.put(e.getKey(), e.getValue());
            if (v.pecas != null) for (Peca p : v.pecas) nomes.put(p.nome, nomes.get(p.pai).getChild(p.nome));
        }

        @Override
        public void setupAnim(Zombie z, float a, float b, float c, float d, float e) {
            var m = Gravador.marca(z);
            if (m == null) return;
            girar(head, m.cabeca);
            girar(rightArm, m.direito);
            girar(leftArm, m.esquerdo);
            rightLeg.xRot = rad(m.pernas[0]);
            leftLeg.xRot = rad(m.pernas[1]);
            dobrar(rightArm, m.dobra, 0, 1);
            dobrar(leftArm, m.dobra, 2, 1);
            dobrar(rightLeg, m.joelho, 0, 0);
            dobrar(leftLeg, m.joelho, 1, 0);
            float r = m.respira;
            head.y = body.y = -0.55F * r;
            rightArm.y = leftArm.y = 2 - 0.55F * r;
            rightArm.x = -5 - 0.18F * r;
            leftArm.x = 5 + 0.18F * r;
            body.yScale = 1 + 0.55F * r / 12;
            body.xScale = 1 + 0.035F * r;
            body.zScale = 1 + 0.10F * r;
            hat.copyFrom(head);
            if (m.pecas != null) m.pecas.forEach((nome, v) -> {
                ModelPart p = nomes.get(nome);
                if (p == null) return;
                p.resetPose();
                p.xRot += rad(v[0]); p.yRot += rad(v[1]); p.zRot += rad(v[2]);
                p.x += v[3]; p.y += v[4]; p.z += v[5];
                p.xScale = v[6]; p.yScale = v[7]; p.zScale = v[8];
                p.visible = v[7] > 0.01F;
            });
        }

        /** g[i] = quanto dobra para a frente; g[i + 1] = para o lado (só no braço) */
        private static void dobrar(ModelPart p, float[] g, int i, int lado) {
            ModelPart d = p.getChild("d0");
            float a = g == null ? 0 : g[i], b = g == null || lado == 0 ? 0 : g[i + 1];
            boolean dobra = Math.abs(a) + Math.abs(b) > .8F;
            p.skipDraw = dobra;
            for (String n : new String[]{"manga", "calca"}) if (p.hasChild(n)) p.getChild(n).visible = !dobra;
            d.visible = dobra;
            if (!dobra) return;
            for (int k = 1; k <= FATIAS + 1; k++) {
                d = d.getChild("d" + k);
                d.xRot = rad(a) / (FATIAS + 1);
                d.zRot = rad(b) / (FATIAS + 1);
            }
        }

        private static void girar(ModelPart p, float[] g) {
            p.setRotation(rad(g[0]), rad(g[1]), rad(g[2]));
        }
    }

    private static class Itens extends RenderLayer<Zombie, Modelo> {
        private final ItemStack item;
        private final Boneco b;

        Itens(Boneco b) {
            super(b);
            this.b = b;
            item = new ItemStack(BuiltInRegistries.ITEM.get(ResourceLocation.parse(b.v.item)));
        }

        @Override
        public void render(PoseStack p, MultiBufferSource buf, int luz, Zombie z, float a, float s, float pt, float i, float y, float x) {
            var m = Gravador.marca(z);
            if (m == null || m.pecas == null) return;
            m.pecas.forEach((nome, v) -> {
                if (v[6] < 0.01F) return;
                p.pushPose();
                p.translate(v[3] / 16, v[4] / 16, v[5] / 16);
                p.mulPose(Axis.ZP.rotationDegrees(180));
                p.mulPose(Axis.YP.rotationDegrees(v[1]));
                p.mulPose(Axis.XP.rotationDegrees(v[0]));
                p.mulPose(Axis.ZP.rotationDegrees(v[2]));
                p.scale(v[6], v[7], v[8]);
                Minecraft.getInstance().getItemRenderer().renderStatic(item, ItemDisplayContext.FIXED, b.v.apagado ? 0xF000B0 : 0xF00000, OverlayTexture.NO_OVERLAY, p, buf, z.level(), 0);
                if (b.v.apagado) { p.popPose(); return; }
                // brilho próprio: com shader, a luz das tochas deixava o diamante verde
                var atlas = RenderType.eyes(net.minecraft.world.inventory.InventoryMenu.BLOCK_ATLAS);
                Minecraft.getInstance().getItemRenderer().renderStatic(item, ItemDisplayContext.FIXED, 0xF000F0, OverlayTexture.NO_OVERLAY, p, r -> buf.getBuffer(atlas), z.level(), 0);
                p.popPose();
            });
        }
    }

    private static class Colados extends RenderLayer<Zombie, Modelo> {
        private final Boneco b;

        Colados(Boneco b) {
            super(b);
            this.b = b;
        }

        @Override
        public void render(PoseStack p, MultiBufferSource buf, int luz, Zombie z, float a, float s, float pt, float i, float y, float x) {
            var m = Gravador.marca(z);
            if (m == null || m.pecas == null) return;
            for (Adesivo d : b.v.adesivos) {
                float[] v = m.pecas.get(d.nome);
                if (v == null || v[6] < 0.01F) continue;
                p.pushPose();
                getParentModel().nomes.get(d.pai).translateAndRotate(p);
                p.translate(v[3] / 16, v[4] / 16, v[5] / 16);
                var vc = buf.getBuffer(RenderType.entityTranslucent(d.id));
                var e = p.last();
                int cor = Math.min(255, Math.round(255 * v[6])) << 24 | 0xFFFFFF;
                float x0 = d.x / 16, x1 = (d.x + d.larg) / 16, y0 = d.y / 16, y1 = (d.y + d.alt) / 16, zz = d.z / 16;
                float[][] q = {{x0, y1, 0, 1}, {x1, y1, 1, 1}, {x1, y0, 1, 0}, {x0, y0, 0, 0}};
                for (float[] c : q) vc.addVertex(e, c[0], c[1], zz).setColor(cor).setUv(c[2], c[3]).setOverlay(OverlayTexture.NO_OVERLAY).setLight(luz).setNormal(e, 0, 0, -1);
                p.popPose();
            }
        }
    }

    private static class Luz extends RenderLayer<Zombie, Modelo> {
        private final Boneco b;

        Luz(RenderLayerParent<Zombie, Modelo> pai) {
            super(pai);
            b = (Boneco) pai;
        }

        @Override
        public void render(PoseStack p, MultiBufferSource buf, int luz, Zombie z, float a, float s, float pt, float i, float y, float x) {
            var m = Gravador.marca(z);
            if (b.brilho == null || m == null || m.brilho <= 0) return;
            int c = Math.min(255, Math.round(255 * m.brilho));
            getParentModel().renderToBuffer(p, buf.getBuffer(RenderType.eyes(b.brilho)), 15728640, OverlayTexture.NO_OVERLAY, 0xFF000000 | c << 16 | c << 8 | c);
        }
    }
}
