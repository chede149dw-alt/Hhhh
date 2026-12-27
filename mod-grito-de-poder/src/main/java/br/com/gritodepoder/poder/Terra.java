package br.com.gritodepoder.poder;

import br.com.gritodepoder.Sons;
import br.com.gritodepoder.entidade.GolpeSolto;
import br.com.gritodepoder.rede.EfeitoS2C;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.tags.BlockTags;
import net.minecraft.util.Mth;
import net.minecraft.util.RandomSource;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.PointedDripstoneBlock;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.properties.DripstoneThickness;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;

import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

/** Controle do elemento terra. */
final class Terra {
    private Terra() {
    }

    // ---------------------------------------------------------------- Muralha de Terra

    private record Coluna(BlockPos chao, BlockState solo, int altura) {
    }

    static void muralha(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        RandomSource r = mundo.random;
        // Quanto mais alto o grito, maior a parede.
        int meia = 3 + Math.round(4 * l.volume), alta = 4 + Math.round(3 * l.volume);
        Vec3 dir = Mira.frentePlana(p), lado = new Vec3(-dir.z, 0, dir.x);
        Vec3 meio = p.position().add(dir.scale(3.6));

        double onda = r.nextDouble() * 6;
        Map<Long, Coluna> colunas = new LinkedHashMap<>();
        for (double i = -meia; i <= meia; i += 0.5) {
            for (double fundo = 0; fundo <= 1; fundo += 0.5) {
                Vec3 c = meio.add(lado.scale(i)).add(dir.scale(fundo));
                BlockPos chao = Mundo.chao(mundo, c.x, p.getY(), c.z, 3, 6);
                if (chao == null) continue;
                // Mais alta no meio, com o topo ondulado como um pedaço de morro.
                double beira = Math.abs(i) / (meia + 1), topo = alta * (1 - 0.5 * beira * beira) + 0.9 * Math.sin(i * 1.3 + onda) + 0.5 * r.nextDouble();
                int h = Math.max(2, (int) Math.round(topo - (fundo > 0.7 ? 0.7 : 0)));
                colunas.putIfAbsent(BlockPos.asLong(chao.getX(), 0, chao.getZ()), new Coluna(chao, mundo.getBlockState(chao), h));
            }
        }
        Lutadores.tocar(p, Sons.TERRA, 2.5F, 1F);
        Lutadores.efeito(mundo, EfeitoS2C.POEIRA, meio, meia + 1F, Poder.MURALHA_DE_TERRA.cor);

        int[] passo = {0};
        Mundo.cena(() -> {
            int k = ++passo[0];
            boolean falta = false;
            for (Coluna c : colunas.values()) {
                if (k > c.altura) continue;
                falta = true;
                BlockPos topo = c.chao.above(k);
                AABB espaco = new AABB(topo).expandTowards(0, 0.5, 0);
                for (Entity e : mundo.getEntitiesOfClass(Entity.class, espaco)) {
                    if (e instanceof GolpeSolto) continue;
                    // Quem está em cima sobe junto com a parede.
                    e.teleportTo(e.getX(), topo.getY() + 1.05, e.getZ());
                    e.setDeltaMovement(e.getDeltaMovement().x, 0.55, e.getDeltaMovement().z);
                    e.hurtMarked = true;
                    if (e != p && e instanceof LivingEntity vivo && l.jaAcertados.add(e.getId())) Lutadores.ferir(p, vivo, 4F * l.forca());
                }
                int vida = 20 * 25 + (c.altura - k) * 3 + r.nextInt(12);
                // A camada de grama vai sempre no topo; embaixo dela, terra e pedra.
                Mundo.por(p, topo, Mundo.terraDaqui(c.solo, r, true), vida);
                if (k > 1) Mundo.repintar(mundo, topo.below(), miolo(c, k - 1, r));
                if (r.nextInt(3) == 0) Mundo.poeira(mundo, Vec3.atCenterOf(c.chao).add(0, 0.7, 0), c.solo, 7, 0.4);
            }
            return falta;
        });
    }

    /** Mais pedra perto do pé da parede. */
    private static BlockState miolo(Coluna c, int camada, RandomSource r) {
        BlockState b = Mundo.terraDaqui(c.solo, r, false);
        if (!b.is(BlockTags.DIRT) || r.nextDouble() > 0.6 * (1 - (double) camada / c.altura)) return b;
        int n = r.nextInt(3);
        return (n == 0 ? Blocks.STONE : n == 1 ? Blocks.COBBLESTONE : Blocks.ANDESITE).defaultBlockState();
    }

    // ---------------------------------------------------------------- Estacas de Pedra

    static void estacas(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        Vec3 dir = Mira.frentePlana(p), lado = new Vec3(-dir.z, 0, dir.x), pes = p.position();
        double longe = 14 + 8 * l.volume;
        Lutadores.tocar(p, Sons.TERRA, 2F, 1.25F);
        double[] d = {1.6};
        double[] y = {pes.y};
        Mundo.cena(() -> {
            for (int n = 0; n < 2; n++) {
                d[0] += 0.8;
                double f = d[0] / longe;
                Vec3 c = pes.add(dir.scale(d[0]));
                BlockPos chao = Mundo.chao(mundo, c.x, y[0], c.z, 3, 4);
                if (chao == null) return false;
                y[0] = chao.getY() + 1;
                if ((int) (d[0] / 0.8) % 2 == 0) espeto(p, chao, 2 + (int) Math.round(3 * f), 100);
                for (int s = -1; s <= 1; s += 2) {
                    double abre = s * (1.2 + mundo.random.nextDouble() * (0.8 + 1.4 * f));
                    BlockPos b = Mundo.chao(mundo, c.x + lado.x * abre, y[0], c.z + lado.z * abre, 3, 4);
                    if (b != null && mundo.random.nextInt(5) > 1) espeto(p, b, 1 + mundo.random.nextInt(2 + (int) (2 * f)), 90);
                }
                Vec3 base = new Vec3(c.x, y[0], c.z);
                Mundo.poeira(mundo, base.add(0, 0.3, 0), mundo.getBlockState(chao), 14, 0.8);
                for (LivingEntity e : mundo.getEntitiesOfClass(LivingEntity.class, AABB.ofSize(base.add(0, 1.5, 0), 4.2, 4.5, 4.2))) {
                    if (e == p || !e.isAlive() || !l.jaAcertados.add(e.getId())) continue;
                    Lutadores.ferir(p, e, 10F * l.forca());
                    e.setDeltaMovement(dir.x * 0.35, 0.95, dir.z * 0.35);
                    e.hurtMarked = true;
                }
            }
            return d[0] < longe;
        });
    }

    /** Uma ponta de pedra saindo do chão, da base larga até a ponta. */
    private static void espeto(ServerPlayer p, BlockPos chao, int altura, int vida) {
        ServerLevel mundo = p.serverLevel();
        BlockState ponta = Blocks.POINTED_DRIPSTONE.defaultBlockState().setValue(PointedDripstoneBlock.TIP_DIRECTION, Direction.UP);
        int tronco = Math.max(0, altura - 3), pontas = altura - tronco;
        for (int i = 1; i <= altura; i++) {
            BlockState b;
            if (i <= tronco) b = Blocks.DRIPSTONE_BLOCK.defaultBlockState();
            else {
                int resta = altura - i;
                b = ponta.setValue(PointedDripstoneBlock.THICKNESS, resta == 0 ? DripstoneThickness.TIP : resta == 1 ? DripstoneThickness.FRUSTUM
                        : pontas > 3 ? DripstoneThickness.MIDDLE : DripstoneThickness.BASE);
            }
            if (!Mundo.por(p, chao.above(i), b, vida + mundo.random.nextInt(15) + (altura - i) * 2)) return;
        }
    }

    // ---------------------------------------------------------------- Terremoto

    static void terremoto(ServerPlayer p, Lutador l) {
        l.alcance = 7 + 7 * l.volume;
        Lutadores.tocar(p, Sons.TERREMOTO, 4F, 1F);
        Lutadores.efeito(p.serverLevel(), EfeitoS2C.POEIRA, p.position(), Vec3.ZERO, l.alcance, Poder.TERREMOTO.cor, 50, -1);
        Mundo.arrancar(p, p.position().add(Mira.frentePlana(p).scale(3)), 1.4, 5, 0.9);
    }

    static void tremer(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        double raio = l.alcance * Math.min(1, l.ticks / 12.0);
        // O miolo em volta de quem usou fica de pé.
        for (int i = 0; i < 3; i++) {
            double g = mundo.random.nextDouble() * Mth.TWO_PI, d = 2.5 + (raio - 2.5) * Math.sqrt(mundo.random.nextDouble());
            Mundo.arrancar(p, p.position().add(Math.cos(g) * d, 0, Math.sin(g) * d), 0.8, 1, 0.8);
        }
        if (l.ticks % 10 != 1) return;
        for (LivingEntity e : mundo.getEntitiesOfClass(LivingEntity.class, AABB.ofSize(p.position(), raio * 2, 8, raio * 2))) {
            if (e == p || !e.isAlive() || !e.onGround() || e.distanceTo(p) > raio) continue;
            Lutadores.ferir(p, e, 4F * l.forca());
            e.setDeltaMovement(mundo.random.nextGaussian() * 0.12, 0.42, mundo.random.nextGaussian() * 0.12);
            e.hurtMarked = true;
            Lutadores.lento(e, 3, 30);
        }
    }

    // ---------------------------------------------------------------- Prisão de Terra

    static String alvoDaPrisao(ServerPlayer p, Lutador l) {
        LivingEntity e = Mira.alguem(p, 28);
        return e == null ? "gritodepoder.sem_alvo" : e.getBbWidth() > 4 || e.getBbHeight() > 5 ? "gritodepoder.grande_demais" : null;
    }

    static void prisao(ServerPlayer p, Lutador l) {
        LivingEntity alvo = Mira.alguem(p, 32);
        if (alvo == null || alvo.getBbWidth() > 4 || alvo.getBbHeight() > 5) return;
        ServerLevel mundo = p.serverLevel();
        float forca = l.forca();
        BlockPos chao = Mundo.chao(mundo, alvo.getX(), alvo.getY(), alvo.getZ(), 1, 10);
        BlockPos pes = chao == null ? alvo.blockPosition() : chao.above();
        BlockState solo = chao == null ? Blocks.STONE.defaultBlockState() : mundo.getBlockState(chao);
        alvo.stopRiding();
        alvo.teleportTo(pes.getX() + 0.5, pes.getY(), pes.getZ() + 0.5);
        Parados.congelar(alvo, 74);

        // Uma pedra redonda, mais larga na barriga, com alguém dentro. O miolo fica vazio para não sufocar.
        int dentro = Mth.ceil((alvo.getBbWidth() - 1) / 2), altura = Mth.ceil(alvo.getBbHeight());
        double raio = dentro + 2.45, meia = altura / 2.0 + 1.75;
        int a = Mth.ceil(raio), h = (int) Math.ceil(altura / 2.0 + meia);
        List<BlockPos> casca = new ArrayList<>();
        for (int y = 0; y <= h; y++) for (int x = -a; x <= a; x++) for (int z = -a; z <= a; z++) {
            if (y < altura && Math.abs(x) <= dentro && Math.abs(z) <= dentro) continue;
            double v = (y + 0.5 - altura / 2.0) / meia, d = (x * x + z * z) / (raio * raio) + v * v;
            if (d <= 0.92 + 0.14 * mundo.random.nextDouble()) casca.add(pes.offset(x, y, z));
        }
        // Lascas que subiram junto, encostadas no pé.
        for (Direction d : Direction.Plane.HORIZONTAL)
            if (mundo.random.nextInt(3) > 0) casca.add(pes.relative(d, a).relative(d.getClockWise(), mundo.random.nextInt(3) - 1));
        Lutadores.tocarEm(mundo, alvo.position(), Sons.TERRA, 2F, 1.15F);

        int[] t = {0};
        Mundo.cena(() -> {
            int k = t[0]++;
            if (k <= h) {
                for (BlockPos b : casca) {
                    if (b.getY() - pes.getY() != k) continue;
                    BlockState feito = Mundo.terraDaqui(solo, mundo.random, false);
                    // Terra socada, com pedra aparecendo em manchas e mais embaixo.
                    if (feito.is(BlockTags.DIRT)) {
                        double veio = Math.sin(b.getX() * 1.3 + b.getY() * 0.9) + Math.cos(b.getZ() * 1.1 - b.getY() * 0.7) - 0.25 * k;
                        if (veio > 0.35) feito = (mundo.random.nextInt(3) == 0 ? Blocks.STONE : Blocks.COBBLESTONE).defaultBlockState();
                        else if (mundo.random.nextInt(4) == 0) feito = Blocks.PACKED_MUD.defaultBlockState();
                    }
                    Mundo.por(p, b, feito, 72 - k);
                    Mundo.poeira(mundo, Vec3.atCenterOf(b), solo, 3, 0.3);
                }
            }
            if (k < 60) return alvo.isAlive();
            // Fecha a mão: a prisão esmaga e estoura.
            Vec3 meio = alvo.getBoundingBox().getCenter();
            for (BlockPos b : casca) Mundo.desfazer(mundo, b);
            Parados.soltar(alvo);
            Lutadores.ferir(p, alvo, 15F * forca);
            for (int i = 0; i < 40; i++) Mundo.poeira(mundo, meio.add(mundo.random.nextGaussian(), mundo.random.nextGaussian(), mundo.random.nextGaussian()), Mundo.terraDaqui(solo, mundo.random, false), 4, 0.5);
            Lutadores.efeito(mundo, EfeitoS2C.POEIRA, pes.getBottomCenter(), 4F, Poder.PRISAO_DE_TERRA.cor);
            Lutadores.tocarEm(mundo, meio, Sons.PEDRA_QUEBRA, 2.5F, 0.9F);
            return false;
        });
    }

    // ---------------------------------------------------------------- Meteoro

    static void meteoro(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        Vec3 alvo = Mira.ponto(p, 60), tras = Mira.frentePlana(p).scale(-26);
        Vec3 origem = alvo.add(tras).add(0, 62, 0);
        GolpeSolto m = new GolpeSolto(mundo, p, GolpeSolto.Tipo.METEORO, origem, alvo.subtract(origem).normalize().scale(1.6), 2.2F + 1.4F * l.volume, l.forca());
        mundo.addFreshEntity(m);
        Lutadores.tocarEm(mundo, alvo.add(0, 12, 0), Sons.FOGO, 4F, 0.5F);
    }
}
