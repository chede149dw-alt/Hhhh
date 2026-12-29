package br.chede.sinopartido.mundo;

import br.chede.sinopartido.core.Reino;
import com.mojang.serialization.Codec;
import com.mojang.serialization.MapCodec;
import com.mojang.serialization.codecs.RecordCodecBuilder;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.world.level.levelgen.Heightmap;
import net.minecraft.world.level.levelgen.structure.Structure;
import net.minecraft.world.level.levelgen.structure.StructureType;
import net.minecraft.world.level.levelgen.structure.pieces.StructurePiecesBuilder;

import java.util.Arrays;
import java.util.Optional;

/** Estrutura montada por código: cidade de um reino, caravana de grilhões ou santuário do veio. */
public class LugarStructure extends Structure {
    public static final MapCodec<LugarStructure> CODEC = RecordCodecBuilder.mapCodec(i -> i.group(settingsCodec(i),
            Codec.STRING.fieldOf("lugar").forGetter(s -> s.lugar), Reino.CODEC.optionalFieldOf("reino", Reino.VALMORIA).forGetter(s -> s.reino), Codec.INT.optionalFieldOf("tema", 0).forGetter(s -> s.tema)).apply(i, LugarStructure::new));
    private final String lugar;
    private final Reino reino; private final int tema;

    public LugarStructure(StructureSettings s, String lugar, Reino reino, int tema) { super(s); this.lugar = lugar; this.reino = reino; this.tema = tema; }

    @Override protected Optional<GenerationStub> findGenerationPoint(GenerationContext c) {
        int x = c.chunkPos().getMiddleBlockX(), z = c.chunkPos().getMiddleBlockZ();
        if (lugar.equals("porto")) { // só em água funda o bastante, com a plataforma logo acima do mar
            int mar = c.chunkGenerator().getSeaLevel(), min = 999, max = -999; for (int a = -20; a <= 20; a += 10) for (int b = -20; b <= 20; b += 10) { int h = c.chunkGenerator().getFirstOccupiedHeight(x + a, z + b, Heightmap.Types.OCEAN_FLOOR_WG, c.heightAccessor(), c.randomState()); min = Math.min(min, h); max = Math.max(max, h); }
            if (max > mar - 3 || min < mar - 30) return Optional.empty(); return Optional.of(new GenerationStub(new BlockPos(x, mar + 1, z), p -> pecas(p, x, mar + 1, z)));
        }
        int raio = lugar.equals("cidade") ? Peca.R : lugar.equals("aldeia") ? 21 : 9, passo = Math.max(4, raio / 3);
        int n = 0; int[] h = new int[81];
        for (int a = -raio; a <= raio && n < 81; a += passo) for (int b = -raio; b <= raio && n < 81; b += passo)
            h[n++] = c.chunkGenerator().getFirstOccupiedHeight(x + a, z + b, Heightmap.Types.OCEAN_FLOOR_WG, c.heightAccessor(), c.randomState());
        h = Arrays.copyOf(h, n); Arrays.sort(h);
        int mar = c.chunkGenerator().getSeaLevel(), y = h[n * 6 / 10];
        if (y < mar || h[n / 5] < mar - 2 || h[n * 9 / 10] - h[n / 10] > (raio > 30 ? 17 : raio > 20 ? 9 : 6)) return Optional.empty();
        if (lugar.equals("masmorra")) return y - Masmorra.FUNDO < c.heightAccessor().getMinBuildHeight() + 12 ? Optional.empty() : Optional.of(new GenerationStub(new BlockPos(x, y, z), p -> Masmorra.planta(c.random(), tema, x, y, z).forEach(p::addPiece)));
        return Optional.of(new GenerationStub(new BlockPos(x, y, z), p -> pecas(p, x, y, z)));
    }

    private void pecas(StructurePiecesBuilder p, int x, int y, int z) {
        switch (lugar) {
            case "cidade" -> {
                p.addPiece(new Peca(Peca.Tipo.CHAO, reino, x, y, z, Direction.SOUTH, 0));
                p.addPiece(new Peca(Peca.Tipo.MURO, reino, x, y, z, Direction.SOUTH, 0));
                p.addPiece(new Peca(Peca.Tipo.PRACA, reino, x, y, z + 2, Direction.SOUTH, 0));
                p.addPiece(new Peca(Peca.Tipo.CASTELO, reino, x, y, z - 23, Direction.SOUTH, 0));
                Peca.Tipo[] oeste = {Peca.Tipo.TORRE_MAGO, Peca.Tipo.FERREIRO, Peca.Tipo.CASA, Peca.Tipo.CASA, Peca.Tipo.CASA, Peca.Tipo.CASA};
                Peca.Tipo[] leste = {Peca.Tipo.GUILDA, Peca.Tipo.ESTALAGEM, Peca.Tipo.FEIRA, Peca.Tipo.CASA, Peca.Tipo.FEIRA, Peca.Tipo.CASA};
                int[][] lote = {{15, -5}, {15, 9}, {15, 24}, {28, -5}, {28, 9}, {28, 24}};
                for (int i = 0; i < 6; i++) {
                    p.addPiece(new Peca(oeste[i], reino, x - lote[i][0], y, z + lote[i][1], Direction.EAST, i));
                    p.addPiece(new Peca(leste[i], reino, x + lote[i][0], y, z + lote[i][1], Direction.WEST, i + 6));
                }
                p.addPiece(new Peca(Peca.Tipo.HORTA, reino, x - 25, y, z - 23, Direction.EAST, 0));
                p.addPiece(new Peca(Peca.Tipo.ARSENAL, reino, x + 25, y, z - 23, Direction.WEST, 1));
            }
            case "aldeia" -> {
                p.addPiece(new Peca(Peca.Tipo.ALDEIA, reino, x, y, z, Direction.SOUTH, tema)); int[][] c = {{-16, -6}, {-16, 9}, {16, -6}, {16, 9}, {0, -17}}; Direction[] f = {Direction.EAST, Direction.EAST, Direction.WEST, Direction.WEST, Direction.SOUTH};
                for (int i = 0; i < 5; i++) p.addPiece(new Peca(i == 4 ? Peca.Tipo.ESTALAGEM : Peca.Tipo.CASA, reino, x + c[i][0], y, z + c[i][1], f[i], 100 + i + tema * 8)); p.addPiece(new Peca(Peca.Tipo.HORTA, reino, x, y, z + 18, Direction.SOUTH, 0));
            }
            case "porto" -> { p.addPiece(new Peca(Peca.Tipo.PORTO, Reino.IGARAUNA, x, y, z, Direction.SOUTH, 0)); int k = 0; for (Direction d : new Direction[]{Direction.WEST, Direction.EAST, Direction.NORTH}) p.addPiece(new Peca(Peca.Tipo.PALAFITA, Reino.IGARAUNA, x + d.getStepX() * 20, y, z + d.getStepZ() * 20, d.getOpposite(), k++)); }
            case "caravana" -> p.addPiece(new Peca(Peca.Tipo.CARAVANA, reino, x, y, z, Direction.SOUTH, 0));
            case "mercado" -> p.addPiece(new Peca(Peca.Tipo.MERCADO, reino, x, y, z, Direction.SOUTH, 0));
            default -> p.addPiece(new Peca(Peca.Tipo.SANTUARIO, reino, x, y, z, Direction.SOUTH, 0));
        }
    }

    @Override public StructureType<?> type() { return ModMundo.LUGAR; }
}
