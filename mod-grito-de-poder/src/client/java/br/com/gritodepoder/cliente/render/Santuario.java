package br.com.gritodepoder.cliente.render;

import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.math.Axis;
import net.minecraft.client.Minecraft;
import net.minecraft.client.renderer.LightTexture;
import net.minecraft.client.renderer.MultiBufferSource;
import net.minecraft.client.renderer.block.BlockRenderDispatcher;
import net.minecraft.client.renderer.texture.OverlayTexture;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.util.RandomSource;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.PointedDripstoneBlock;
import net.minecraft.world.level.block.RotatedPillarBlock;
import net.minecraft.world.level.block.SlabBlock;
import net.minecraft.world.level.block.StairBlock;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.properties.DripstoneThickness;
import net.minecraft.world.level.block.state.properties.SlabType;
import net.minecraft.world.phys.Vec3;

import java.util.LinkedHashMap;
import java.util.Map;

/** O santuário da Expansão de Domínio. São blocos só desenhados: nada é construído no mundo. */
final class Santuario {
    static final double ATRAS = 9.5, ALTURA = 21;
    private static final Map<BlockPos, BlockState> BLOCOS = new LinkedHashMap<>();

    static {
        montar();
    }

    private Santuario() {
    }

    private static void por(int x, int y, int z, BlockState b) {
        BLOCOS.put(new BlockPos(x, y, z), b);
    }

    private static void por(int x, int y, int z, Block b) {
        por(x, y, z, b.defaultBlockState());
    }

    /** x para a direita, y para cima, z negativo é a frente. */
    private static void montar() {
        RandomSource r = RandomSource.create(7);
        BlockState osso = Blocks.BONE_BLOCK.defaultBlockState();
        // Monte de ossos em volta da base.
        for (int x = -9; x <= 9; x++) for (int z = -8; z <= 8; z++) {
            double d = Math.sqrt(x * x / 81.0 + z * z / 64.0);
            if (d > 1 || Math.abs(x) <= 5 && Math.abs(z) <= 4) continue;
            int h = (int) Math.round((1 - d) * 4.2 + r.nextDouble() * 1.2);
            for (int y = 0; y < h; y++) por(x, y, z, osso.setValue(RotatedPillarBlock.AXIS, Direction.Axis.values()[r.nextInt(3)]));
            if (h > 0 && r.nextInt(3) == 0) por(x, h, z, Blocks.SKELETON_SKULL.defaultBlockState().setValue(net.minecraft.world.level.block.SkullBlock.ROTATION, r.nextInt(16)));
        }
        // Base e escada da frente.
        for (int x = -6; x <= 6; x++) for (int z = -5; z <= 5; z++) for (int y = 0; y <= 2; y++) por(x, y, z, y == 2 ? Blocks.POLISHED_BLACKSTONE : Blocks.BLACKSTONE);
        for (int x = -2; x <= 2; x++) for (int k = 0; k < 3; k++) {
            por(x, k, -8 + k, Blocks.POLISHED_BLACKSTONE_STAIRS.defaultBlockState().setValue(StairBlock.FACING, Direction.SOUTH));
            for (int y = 0; y < k; y++) por(x, y, -8 + k, Blocks.BLACKSTONE);
        }
        // Paredes vermelhas e pilares.
        for (int y = 3; y <= 8; y++) {
            for (int x = -5; x <= 5; x++) for (int z = -4; z <= 4; z++) {
                boolean borda = Math.abs(x) == 5 || Math.abs(z) == 4;
                if (!borda) continue;
                boolean pilar = Math.abs(x) == 5 && (Math.abs(z) == 4 || z == 0) || Math.abs(z) == 4 && Math.abs(x) == 5;
                por(x, y, z, pilar ? Blocks.STRIPPED_CRIMSON_STEM : y == 8 ? Blocks.POLISHED_BLACKSTONE_BRICKS : Blocks.RED_NETHER_BRICKS);
            }
        }
        // A boca: abertura na frente, garganta escura, dentes e língua.
        for (int x = -3; x <= 3; x++) for (int y = 3; y <= 7; y++) {
            if (Math.abs(x) == 3 && (y == 3 || y == 7)) {
                por(x, y, -4, Blocks.NETHER_WART_BLOCK);
                continue;
            }
            BLOCOS.remove(new BlockPos(x, y, -4));
            por(x, y, -1, Blocks.BLACK_CONCRETE);
            if (Math.abs(x) == 3) for (int z = -3; z < -1; z++) por(x, y, z, Blocks.CRIMSON_HYPHAE);
        }
        BlockState dente = Blocks.POINTED_DRIPSTONE.defaultBlockState();
        for (int x = -4; x <= 4; x++) {
            por(x, 8, -5, Blocks.NETHER_WART_BLOCK);
            por(x, 2, -5, Blocks.NETHER_WART_BLOCK);
            if (Math.abs(x) == 4) continue;
            boolean presa = Math.abs(x) == 2;
            por(x, 7, -5, dente.setValue(PointedDripstoneBlock.TIP_DIRECTION, Direction.DOWN).setValue(PointedDripstoneBlock.THICKNESS, presa ? DripstoneThickness.FRUSTUM : DripstoneThickness.TIP));
            if (presa) por(x, 6, -5, dente.setValue(PointedDripstoneBlock.TIP_DIRECTION, Direction.DOWN).setValue(PointedDripstoneBlock.THICKNESS, DripstoneThickness.TIP));
            por(x, 3, -5, dente.setValue(PointedDripstoneBlock.TIP_DIRECTION, Direction.UP).setValue(PointedDripstoneBlock.THICKNESS, presa ? DripstoneThickness.FRUSTUM : DripstoneThickness.TIP));
            if (presa) por(x, 4, -5, dente.setValue(PointedDripstoneBlock.TIP_DIRECTION, Direction.UP).setValue(PointedDripstoneBlock.THICKNESS, DripstoneThickness.TIP));
        }
        for (int x = -1; x <= 1; x++) for (int z = -4; z <= -2; z++) por(x, 3, z, Blocks.RED_CONCRETE);
        // Lanternas nos cantos da frente.
        for (int s = -1; s <= 1; s += 2) {
            por(s * 6, 8, -6, Blocks.CRIMSON_FENCE);
            por(s * 6, 7, -6, Blocks.SHROOMLIGHT);
            por(s * 6, 6, -6, Blocks.CRIMSON_FENCE);
        }
        telhado(9, 8, 7, 4);
        for (int y = 13; y <= 14; y++) for (int x = -3; x <= 3; x++) for (int z = -2; z <= 2; z++)
            if (Math.abs(x) == 3 || Math.abs(z) == 2) por(x, y, z, Math.abs(x) == 3 && Math.abs(z) == 2 ? Blocks.STRIPPED_CRIMSON_STEM : (x + 9) % 2 == 0 ? Blocks.BLACK_CONCRETE : Blocks.RED_NETHER_BRICKS);
        telhado(15, 6, 5, 4);
        // Cumeeira e chifres.
        for (int y = 19; y <= 20; y++) por(0, y, 0, y == 20 ? Blocks.GOLD_BLOCK : Blocks.POLISHED_BLACKSTONE);
        for (int s = -1; s <= 1; s += 2) {
            por(s, 19, 0, osso.setValue(RotatedPillarBlock.AXIS, Direction.Axis.X));
            por(s * 2, 19, 0, osso.setValue(RotatedPillarBlock.AXIS, Direction.Axis.X));
            por(s * 3, 20, 0, osso);
            por(s * 3, 21, 0, dente.setValue(PointedDripstoneBlock.THICKNESS, DripstoneThickness.TIP));
        }
    }

    /** Telhado de templo: camadas que vão fechando, com as pontas dos cantos viradas para cima. */
    private static void telhado(int y0, int mx, int mz, int camadas) {
        BlockState escada = Blocks.DEEPSLATE_TILE_STAIRS.defaultBlockState();
        for (int k = 0; k < camadas; k++) {
            // Embaixo o caimento é suave (dois blocos por degrau); no alto, mais íngreme.
            int ax = mx - k * 2 + Math.max(0, k - 2), az = mz - k * 2 + Math.max(0, k - 2), y = y0 + k;
            if (ax < 0 || az < 0) break;
            for (int x = -ax; x <= ax; x++) for (int z = -az; z <= az; z++) {
                boolean bx = Math.abs(x) == ax, bz = Math.abs(z) == az;
                if (Math.abs(x) < ax - 2 && Math.abs(z) < az - 2) continue;
                if (bx && bz) por(x, y, z, Blocks.DEEPSLATE_TILES);
                else if (bz) por(x, y, z, escada.setValue(StairBlock.FACING, z < 0 ? Direction.SOUTH : Direction.NORTH));
                else if (bx) por(x, y, z, escada.setValue(StairBlock.FACING, x < 0 ? Direction.EAST : Direction.WEST));
                else por(x, y, z, Blocks.DEEPSLATE_TILES);
            }
            if (k > 0) continue;
            for (int sx = -1; sx <= 1; sx += 2) for (int sz = -1; sz <= 1; sz += 2) {
                por(sx * ax, y + 1, sz * az, Blocks.DEEPSLATE_TILE_SLAB.defaultBlockState().setValue(SlabBlock.TYPE, SlabType.BOTTOM));
                por(sx * (ax + 1), y + 1, sz * (az + 1), Blocks.GOLD_BLOCK);
                por(sx * (ax + 1), y + 2, sz * (az + 1), Blocks.POINTED_DRIPSTONE.defaultBlockState().setValue(PointedDripstoneBlock.THICKNESS, DripstoneThickness.TIP));
            }
        }
    }

    /** @param pe posição do centro da base em relação à câmera; frente = para onde a boca olha */
    static void desenhar(PoseStack pose, MultiBufferSource buffers, Vec3 pe, Vec3 frente, double subiu) {
        BlockRenderDispatcher d = Minecraft.getInstance().getBlockRenderer();
        pose.pushPose();
        pose.translate(pe.x, pe.y - (1 - subiu) * (ALTURA + 1), pe.z);
        // A frente do modelo é -z.
        pose.mulPose(Axis.YP.rotation((float) Math.atan2(-frente.x, -frente.z)));
        pose.translate(-0.5, 0, -0.5);
        for (Map.Entry<BlockPos, BlockState> e : BLOCOS.entrySet()) {
            BlockPos p = e.getKey();
            if (tapado(p)) continue;
            pose.pushPose();
            pose.translate(p.getX(), p.getY(), p.getZ());
            boolean aceso = e.getValue().is(Blocks.SHROOMLIGHT) || e.getValue().is(Blocks.RED_CONCRETE);
            d.renderSingleBlock(e.getValue(), pose, buffers, aceso ? LightTexture.FULL_BRIGHT : LightTexture.pack(11, 5), OverlayTexture.NO_OVERLAY);
            pose.popPose();
        }
        pose.popPose();
    }

    private static boolean tapado(BlockPos p) {
        for (Direction d : Direction.values()) {
            BlockState b = BLOCOS.get(p.relative(d));
            if (b == null || !b.canOcclude() || b.getBlock() instanceof StairBlock || b.getBlock() instanceof SlabBlock) return false;
        }
        return true;
    }
}
