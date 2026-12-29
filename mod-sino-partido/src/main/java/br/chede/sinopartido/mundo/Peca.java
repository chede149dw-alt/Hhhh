package br.chede.sinopartido.mundo;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.SinoPartido;
import br.chede.sinopartido.core.Especie;
import br.chede.sinopartido.core.Reino;
import br.chede.sinopartido.entidade.Companheiro;
import br.chede.sinopartido.entidade.Morador;
import br.chede.sinopartido.entidade.Morador.Oficio;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.core.registries.Registries;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.resources.ResourceKey;
import net.minecraft.util.RandomSource;
import net.minecraft.world.entity.Mob;
import net.minecraft.world.level.ChunkPos;
import net.minecraft.world.level.StructureManager;
import net.minecraft.world.level.WorldGenLevel;
import net.minecraft.world.level.block.*;
import net.minecraft.world.level.block.entity.RandomizableContainerBlockEntity;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.properties.*;
import net.minecraft.world.level.chunk.ChunkGenerator;
import net.minecraft.world.level.levelgen.structure.BoundingBox;
import net.minecraft.world.level.levelgen.structure.StructurePiece;
import net.minecraft.world.level.storage.loot.LootTable;

import java.util.function.Supplier;

/**
 * Cada edifício do mundo, desenhado em coordenadas locais: x = direita, y = altura acima do chão
 * (0 = nível do piso), z = para a frente do edifício. A peça gira tudo conforme a direção.
 */
public class Peca extends StructurePiece {
    public static final int R = 37;
    public enum Tipo {
        CHAO(R, R, 0, 26), MURO(R, R, 0, 16), PRACA(9, 9, 0, 14), CASTELO(15, 11, 0, 30), CASA(6, 6, 0, 15), FERREIRO(6, 6, 0, 14), TORRE_MAGO(6, 6, 0, 26),
        GUILDA(6, 6, 0, 17), ESTALAGEM(6, 6, 0, 17), FEIRA(6, 6, 0, 8), HORTA(6, 8, 0, 8), CARAVANA(10, 10, 0, 9), SANTUARIO(10, 10, 0, 14), ARSENAL(6, 8, 0, 14), MERCADO(10, 10, 0, 8), M_ENTRADA(8, 8, -2, 34), M_SALA(8, 8, -2, 8), M_SALAO(14, 14, -2, 14), ALDEIA(10, 10, 0, 12), PORTO(16, 16, -32, 24), PALAFITA(6, 6, -32, 12);
        // o piso da caixa fica em y0 = 0 porque o terreno é moldado a partir dele
        final int lx, lz, y0, y1;
        Tipo(int lx, int lz, int y0, int y1) { this.lx = lx; this.lz = lz; this.y0 = y0; this.y1 = y1; }
    }

    private final Tipo tipo; private final Reino reino; private final Direction frente; private final int cx, cy, cz, var;
    // válidos só durante a construção
    private WorldGenLevel l; private BoundingBox area; private Paleta p; private RandomSource r;

    public Peca(Tipo t, Reino reino, int x, int y, int z, Direction f, int var) {
        super(ModMundo.PECA, 0, caixa(t, x, y, z, f));
        tipo = t; this.reino = reino; frente = f; cx = x; cy = y; cz = z; this.var = var;
    }

    public Peca(CompoundTag t) {
        super(ModMundo.PECA, t);
        tipo = Tipo.valueOf(t.getString("tipo")); reino = Reino.de(t.getInt("reino")); frente = Direction.from2DDataValue(t.getInt("frente"));
        cx = t.getInt("cx"); cy = t.getInt("cy"); cz = t.getInt("cz"); var = t.getInt("var");
    }

    private static BoundingBox caixa(Tipo t, int x, int y, int z, Direction f) {
        int a = f.getAxis() == Direction.Axis.Z ? t.lx : t.lz, b = f.getAxis() == Direction.Axis.Z ? t.lz : t.lx;
        return new BoundingBox(x - a, y + t.y0, z - b, x + a, y + t.y1, z + b);
    }

    @Override protected void addAdditionalSaveData(net.minecraft.world.level.levelgen.structure.pieces.StructurePieceSerializationContext c, CompoundTag t) {
        t.putString("tipo", tipo.name()); t.putInt("reino", reino.ordinal()); t.putInt("frente", frente.get2DDataValue());
        t.putInt("cx", cx); t.putInt("cy", cy); t.putInt("cz", cz); t.putInt("var", var);
    }

    @Override public void postProcess(WorldGenLevel l, StructureManager m, ChunkGenerator g, RandomSource rr, BoundingBox area, ChunkPos cp, BlockPos bp) {
        this.l = l; this.area = area; this.p = Paleta.de(reino);
        this.r = RandomSource.create(cx * 341873128712L + cz * 132897987541L + var * 31L + tipo.ordinal()); // igual em todos os chunks
        switch (tipo) {
            case CHAO -> chao(); case MURO -> muro(); case PRACA -> praca(); case CASTELO -> castelo(); case CASA -> casa(); case FERREIRO -> ferreiro();
            case TORRE_MAGO -> torre(); case GUILDA -> salao(true); case ESTALAGEM -> salao(false); case FEIRA -> feira(); case HORTA -> horta(); case CARAVANA -> caravana(); case SANTUARIO -> santuario(); case ARSENAL -> arsenal(); case MERCADO -> mercado(); case M_ENTRADA -> { sala(); entrada(); } case M_SALA -> sala(); case M_SALAO -> salaoDoChefe(); case ALDEIA -> aldeia(); case PORTO -> porto(); case PALAFITA -> palafita();
        }
        this.l = null;
    }

    // ================================================================ ferramentas
    private BlockPos pos(int x, int y, int z) {
        return switch (frente) { case EAST -> new BlockPos(cx + z, cy + y, cz - x); case WEST -> new BlockPos(cx - z, cy + y, cz + x); case NORTH -> new BlockPos(cx - x, cy + y, cz - z); default -> new BlockPos(cx + x, cy + y, cz + z); };
    }
    private Rotation giro() { return switch (frente) { case EAST -> Rotation.COUNTERCLOCKWISE_90; case WEST -> Rotation.CLOCKWISE_90; case NORTH -> Rotation.CLOCKWISE_180; default -> Rotation.NONE; }; }

    private void b(int x, int y, int z, BlockState s) {
        BlockPos q = pos(x, y, z);
        if (!area.isInside(q)) return;
        s = s.rotate(giro());
        l.setBlock(q, s, 2);
        Block k = s.getBlock();
        if (k instanceof FenceBlock || k instanceof WallBlock || k instanceof IronBarsBlock || k instanceof StairBlock || k instanceof FenceGateBlock) l.getChunk(q).markPosForPostprocessing(q);
        if (!s.getFluidState().isEmpty()) l.scheduleTick(q, s.getFluidState().getType(), 0);
    }
    private void b(int x, int y, int z, Block k) { b(x, y, z, k.defaultBlockState()); }
    private void cheio(int x0, int y0, int z0, int x1, int y1, int z1, BlockState s) { for (int y = y0; y <= y1; y++) for (int x = x0; x <= x1; x++) for (int z = z0; z <= z1; z++) b(x, y, z, s); }
    private void cheio(int x0, int y0, int z0, int x1, int y1, int z1, Block k) { cheio(x0, y0, z0, x1, y1, z1, k.defaultBlockState()); }
    private void ar(int x0, int y0, int z0, int x1, int y1, int z1) { cheio(x0, y0, z0, x1, y1, z1, Blocks.AIR); }
    private void paredes(int x0, int y0, int z0, int x1, int y1, int z1, Block k) { for (int y = y0; y <= y1; y++) for (int x = x0; x <= x1; x++) for (int z = z0; z <= z1; z++) if (x == x0 || x == x1 || z == z0 || z == z1) b(x, y, z, k); }
    private static BlockState escada(Block k, Direction d) { return k.defaultBlockState().setValue(StairBlock.FACING, d); }
    private static BlockState escadaInv(Block k, Direction d) { return escada(k, d).setValue(StairBlock.HALF, Half.TOP); }
    private static BlockState laje(Block k, boolean topo) { return k.defaultBlockState().setValue(SlabBlock.TYPE, topo ? SlabType.TOP : SlabType.BOTTOM); }
    private static BlockState eixo(Block k, Direction.Axis a) { BlockState s = k.defaultBlockState(); return s.hasProperty(BlockStateProperties.AXIS) ? s.setValue(BlockStateProperties.AXIS, a) : s; }
    private static BlockState vira(Block k, Direction d) { BlockState s = k.defaultBlockState(); return s.hasProperty(BlockStateProperties.HORIZONTAL_FACING) ? s.setValue(BlockStateProperties.HORIZONTAL_FACING, d) : s; }
    private void porta(int x, int y, int z, Direction d) {
        BlockState s = p.porta().defaultBlockState().setValue(DoorBlock.FACING, d);
        b(x, y, z, s); b(x, y + 1, z, s.setValue(DoorBlock.HALF, DoubleBlockHalf.UPPER));
    }
    private void cama(int x, int y, int z, Direction d) {
        BlockState s = p.cama().defaultBlockState().setValue(BedBlock.FACING, d);
        b(x, y, z, s); b(x + d.getStepX(), y, z + d.getStepZ(), s.setValue(BedBlock.PART, BedPart.HEAD));
    }
    private void luz(int x, int y, int z, boolean pendurada) { b(x, y, z, p.luz().defaultBlockState().setValue(LanternBlock.HANGING, pendurada)); }
    private void bau(int x, int y, int z, Direction d, String mesa) {
        b(x, y, z, vira(Blocks.CHEST, d));
        BlockPos q = pos(x, y, z);
        if (area.isInside(q) && l.getBlockEntity(q) instanceof RandomizableContainerBlockEntity e) e.setLootTable(ResourceKey.create(Registries.LOOT_TABLE, SinoPartido.id(mesa)), q.asLong());
    }
    private void gente(int x, int y, int z, Supplier<? extends Mob> f) {
        BlockPos q = pos(x, y, z);
        if (!area.isInside(q)) return;
        Mob m = f.get();
        if (m == null) return;
        m.moveTo(q.getX() + 0.5, q.getY(), q.getZ() + 0.5, frente.toYRot(), 0); m.yHeadRot = m.yBodyRot = frente.toYRot();
        if (m instanceof Morador) m.restrictTo(q, 6);
        l.addFreshEntityWithPassengers(m);
    }
    private void morador(int x, int y, int z, Oficio o) {
        Especie e = r.nextInt(3) == 0 ? Especie.de(r.nextInt(Especie.values().length)) : reino.povo; int v = r.nextInt(2);
        gente(x, y, z, () -> { Morador m = Registros.MORADOR.create(l.getLevel()); return m == null ? null : m.configurar(o, e, reino, v); });
    }

    /** Telhado de duas águas com a cumeeira no eixo z. */
    private void telhado(int x, int z0, int z1, int y) {
        for (int k = 0; k <= x; k++) for (int z = z0; z <= z1; z++) {
            b(-x + k, y + k, z, escada(p.telha(), Direction.EAST)); b(x - k, y + k, z, escada(p.telha(), Direction.WEST));
            if (k == x) b(0, y + k, z, laje(p.telhaLaje(), false).setValue(SlabBlock.TYPE, SlabType.BOTTOM));
            if (z == z0 + 1 || z == z1 - 1) for (int q = -x + k + 1; q <= x - k - 1; q++) if (k < x) b(q, y + k, z, k == 0 ? p.viga().defaultBlockState() : p.parede().defaultBlockState());
        }
        for (int z : new int[]{z0, z1}) for (int k = 0; k < x; k++) { b(-x + k + 1, y + k, z, escadaInv(p.telha(), Direction.WEST)); b(x - k - 1, y + k, z, escadaInv(p.telha(), Direction.EAST)); }
    }

    // ================================================================ cidade
    private void chao() {
        BoundingBox v = area;
        for (int wx = Math.max(v.minX(), cx - R); wx <= Math.min(v.maxX(), cx + R); wx++) for (int wz = Math.max(v.minZ(), cz - R); wz <= Math.min(v.maxZ(), cz + R); wz++) {
            int x = wx - cx, z = wz - cz;
            boolean rua = Math.abs(x) <= 3 && z > -13 || Math.abs(z - 2) <= 2 && Math.abs(x) < 33 || Math.abs(z - 17) <= 1 && Math.abs(x) < 33 || Math.abs(Math.abs(x) - 21) <= 1 && z > -12 && z < 32;
            long h = wx * 73428767L ^ wz * 912931L; int s = (int) Math.floorMod(h ^ (h >> 9), 10);
            b(x, -1, z, rua ? (s < 7 ? p.caminho() : p.caminho2()) : p.chao());
            for (int y = 0; y <= 24; y++) { BlockPos q = new BlockPos(wx, cy + y, wz); if (!l.getBlockState(q).isAir()) l.setBlock(q, Blocks.AIR.defaultBlockState(), 2); }
            BlockPos.MutableBlockPos q = new BlockPos.MutableBlockPos(wx, cy - 2, wz);
            for (int y = 0; y < 26 && q.getY() > l.getMinBuildHeight() + 1; y++, q.move(Direction.DOWN)) { BlockState o = l.getBlockState(q); if (y > 3 && o.isSolidRender(l, q)) break; l.setBlock(q, (y < 4 ? p.subsolo() : p.pedra()).defaultBlockState(), 2); }
            if (!rua && s == 9 && Math.abs(x) < 34 && Math.abs(z) < 34 && p.chao() == Blocks.GRASS_BLOCK) b(x, 0, z, (h & 64) == 0 ? Blocks.SHORT_GRASS : (h & 128) == 0 ? Blocks.AZURE_BLUET : Blocks.POPPY);
        }
        for (int[] c : new int[][]{{-5, -9}, {5, -9}, {-5, 14}, {5, 14}, {-5, 29}, {5, 29}, {-21, 6}, {21, 6}, {-21, 21}, {21, 21}}) poste(c[0], c[1]);
        for (int[] c : new int[][]{{-33, 3}, {33, 3}, {-33, 31}, {33, 31}, {-10, 32}, {10, 32}}) arvore(c[0], c[1]);
        morador(0, 0, 20, Oficio.CIDADAO); morador(-20, 0, 12, Oficio.CIDADAO); morador(20, 0, 3, Oficio.CIDADAO); morador(7, 0, 17, Oficio.CIDADAO); morador(-9, 0, 2, Oficio.CIDADAO); morador(2, 0, -9, Oficio.CIDADAO);
        morador(-2, 0, 33, Oficio.GUARDA); morador(2, 0, 33, Oficio.GUARDA); morador(-9, 0, 17, Oficio.GUARDA);
    }

    private void poste(int x, int z) { b(x, 0, z, p.pedraMureta()); cheio(x, 1, z, x, 3, z, p.cerca()); b(x, 4, z, laje(p.telhaLaje(), false)); int d = x < 0 ? 1 : -1; b(x + d, 3, z, p.cerca()); luz(x + d, 2, z, true); }
    private void arvore(int x, int z) {
        cheio(x, 0, z, x, 3, z, p.viga());
        BlockState f = p.folha().defaultBlockState().setValue(LeavesBlock.PERSISTENT, true);
        for (int a = -2; a <= 2; a++) for (int c = -2; c <= 2; c++) for (int y = 3; y <= 6; y++) { double d = a * a + c * c + (y - 4.4) * (y - 4.4) * 1.4; if (d < 5.2 && !(a == 0 && c == 0 && y == 3)) b(x + a, y, z + c, f); }
    }

    private void muro() {
        int w = 35;
        for (int i = -w; i <= w; i++) for (int lado = 0; lado < 4; lado++) {
            boolean portao = lado == 0 && Math.abs(i) <= 3;
            for (int e = 0; e < 2; e++) {
                int x = lado == 0 ? i : lado == 1 ? -i : lado == 2 ? w - e : -w + e, z = lado == 0 ? w - e : lado == 1 ? -w + e : i;
                for (int y = -6; y <= 6; y++) if (!portao || y > 4 || y < 0) b(x, y, z, y == 0 ? p.subsolo() == Blocks.SANDSTONE ? Blocks.SANDSTONE : p.pedra() : y == 6 ? p.viga() : p.pedra());
                if (e == 0) { b(x, 7, z, p.pedraMureta()); if (Math.floorMod(i, 3) == 0) b(x, 8, z, laje(p.telhaLaje(), false)); }
            }
            if (Math.floorMod(i, 7) == 0 && !portao) { // contrafortes e estandartes
                int e = w + 1; Direction d = lado == 0 ? Direction.SOUTH : lado == 1 ? Direction.NORTH : lado == 2 ? Direction.EAST : Direction.WEST;
                int x = lado == 0 ? i : lado == 1 ? -i : lado == 2 ? e : -e, z = lado == 0 ? e : lado == 1 ? -e : i;
                if (Math.floorMod(i, 14) == 0) { for (int y = -6; y <= 3; y++) b(x, y, z, p.pedra()); b(x, 4, z, escada(p.pedraEscada(), d.getOpposite())); }
                else b(x, 5, z, vira(p.estandarte(), d));
            }
        }
        for (int sx = -1; sx <= 1; sx += 2) for (int sz = -1; sz <= 1; sz += 2) torreMuro(sx * 34, sz * 34, 3, 10);
        torreMuro(-6, 34, 2, 9); torreMuro(6, 34, 2, 9);
        for (int x = -3; x <= 3; x++) { b(x, 5, 35, p.pedra()); b(x, 5, 34, p.pedra()); }
        for (int s = -1; s <= 1; s += 2) { b(3 * s, 4, 35, escadaInv(p.pedraEscada(), s > 0 ? Direction.EAST : Direction.WEST)); b(3 * s, 4, 34, escadaInv(p.pedraEscada(), s > 0 ? Direction.EAST : Direction.WEST)); b(2 * s, 4, 36, vira(p.estandarte(), Direction.SOUTH)); }
        for (int x = -3; x <= 3; x += 2) b(x, 4, 34, Blocks.IRON_BARS);
        luz(0, 4, 35, true);
    }

    private void torreMuro(int x, int z, int e, int alt) {
        for (int a = -e; a <= e; a++) for (int c = -e; c <= e; c++) {
            if (e > 2 && Math.abs(a) == e && Math.abs(c) == e) continue;
            boolean borda = Math.abs(a) == e || Math.abs(c) == e || e > 2 && Math.abs(a) + Math.abs(c) == 2 * e - 1;
            for (int y = -6; y <= alt; y++) if (borda || y < 0 || y == alt) b(x + a, y, z + c, y == alt - 1 ? p.viga() : p.pedra());
            if (borda) { b(x + a, alt + 1, z + c, p.pedraMureta()); }
            int d = Math.max(Math.abs(a), Math.abs(c));
            b(x + a, alt + 5 + (e - d), z + c, d == 0 ? p.telhaBloco().defaultBlockState() : laje(p.telhaLaje(), false));
            if (d < e) b(x + a, alt + 4 + (e - d), z + c, p.telhaBloco());
        }
        for (int a = -1; a <= 1; a += 2) for (int c = -1; c <= 1; c += 2) for (int y = alt + 1; y <= alt + 5; y++) b(x + a * (e - 1), y, z + c * (e - 1), p.viga());
        luz(x, alt + 3 + e, z, true);
    }

    /** Praça com o sino rachado, o monumento comum aos quatro reinos. */
    private void praca() {
        for (int x = -8; x <= 8; x++) for (int z = -8; z <= 8; z++) if (x * x + z * z < 73) b(x, 0, z, Blocks.AIR);
        for (int x = -8; x <= 8; x++) for (int z = -8; z <= 8; z++) { double d = Math.sqrt(x * x + z * z); if (d < 8.5) b(x, -1, z, d > 7.4 ? p.pedra() : (x + z & 1) == 0 ? p.caminho() : Registros.TIJOLO_REINO); if (d < 4.6 && d >= 3.4) { b(x, -1, z, Blocks.WATER); b(x, -2, z, Blocks.SEA_LANTERN); } else if (d >= 4.6 && d < 5.6) b(x, 0, z, laje(p.telhaLaje(), false)); else if (d < 3.4) { b(x, 0, z, p.pedra()); if (d < 2.3) b(x, 1, z, Registros.TIJOLO_REINO); } }
        double[] raio = {3.4, 3.1, 2.8, 2.7, 2.5, 2.1, 1.3};
        for (int y = 0; y < raio.length; y++) for (int x = -4; x <= 4; x++) for (int z = -4; z <= 4; z++) {
            double d = Math.sqrt(x * x + z * z);
            boolean rachadura = x + (y % 2) == 1 && z > 0 || x > 1 && z > 0 && y < 2;
            if (d <= raio[y] && (d > raio[y] - 1.1 || y == raio.length - 1) && !rachadura) b(x, y + 4, z, (x * 3 + y + z * 5) % 7 == 0 ? Blocks.WAXED_EXPOSED_COPPER : Registros.BLOCO_SONANTE);
        }
        b(5, 0, 5, Registros.TIJOLO_REINO); b(5, 1, 5, Registros.AMPULHETA);
        cheio(0, 2, 0, 0, 3, 0, p.pedraMureta()); b(0, 11, 0, Registros.BLOCO_SONANTE); b(2, 2, 3, Registros.BLOCO_SONANTE); b(3, 1, 2, Blocks.WAXED_EXPOSED_COPPER);
        for (int s = -1; s <= 1; s += 2) { cheio(4 * s, 0, 0, 4 * s, 11, 0, p.viga()); b(3 * s, 11, 0, eixo(p.viga(), Direction.Axis.X)); b(2 * s, 11, 0, eixo(p.viga(), Direction.Axis.X)); b(s, 11, 0, eixo(p.viga(), Direction.Axis.X)); luz(3 * s, 10, 0, true); }
        cheio(-1, 2, -1, 1, 2, 1, Blocks.AIR); b(0, 2, 0, Registros.CRISTAL_VEIO); b(0, 3, 0, Blocks.AIR);
        for (int[] c : new int[][]{{-7, -4, 0}, {7, -4, 1}, {-7, 4, 0}, {7, 4, 1}}) b(c[0], 0, c[1], escada(p.pedraEscada(), c[2] == 0 ? Direction.WEST : Direction.EAST));
    }

    private void castelo() {
        cheio(-13, -2, -9, 13, -1, 8, p.pedra()); cheio(-10, -1, -7, 10, -1, 7, p.tabua());
        paredes(-11, 0, -8, 11, 11, 7, p.pedra()); ar(-10, 0, -7, 10, 10, 6);
        for (int x = -11; x <= 11; x++) { b(x, 5, 7, eixo(p.viga(), Direction.Axis.X)); b(x, 11, 7, eixo(p.viga(), Direction.Axis.X)); }
        cheio(-10, 11, -7, 10, 11, 6, p.tabua());
        for (int x = -11; x <= 11; x++) for (int z = -8; z <= 7; z++) if (Math.abs(x) == 11 || z == -8 || z == 7) { b(x, 12, z, p.pedra()); if ((x + z & 1) == 0) b(x, 13, z, p.pedraMureta()); }
        // telhado central
        for (int k = 0; k <= 6; k++) for (int x = -9 + (k > 5 ? 1 : 0); x <= 9 - (k > 5 ? 1 : 0); x++) { b(x, 12 + k, -7 + k, escada(p.telha(), Direction.SOUTH)); b(x, 12 + k, 6 - k, escada(p.telha(), Direction.NORTH)); if (Math.abs(x) == 8) for (int z = -6 + k; z <= 5 - k; z++) b(x, 12 + k, z, p.parede()); }
        cheio(-9, 19, 0, 9, 19, 0, laje(p.telhaLaje(), false)); cheio(-9, 19, -1, 9, 19, -1, laje(p.telhaLaje(), false));
        for (int sx = -1; sx <= 1; sx += 2) for (int sz = -1; sz <= 1; sz += 2) torreCastelo(sx * 12, sz > 0 ? 7 : -8, sz > 0 ? 17 : 20);
        // portal
        ar(-2, 0, 7, 2, 3, 7); ar(-1, 4, 7, 1, 4, 7); b(-2, 4, 7, escadaInv(p.pedraEscada(), Direction.WEST)); b(2, 4, 7, escadaInv(p.pedraEscada(), Direction.EAST));
        for (int s = -1; s <= 1; s += 2) { cheio(3 * s, 0, 8, 3 * s, 5, 8, p.viga()); luz(3 * s, 6, 8, false); b(5 * s, 4, 8, vira(p.estandarte(), Direction.SOUTH)); b(7 * s, 4, 8, vira(p.estandarte(), Direction.SOUTH)); for (int y = 7; y <= 9; y++) { b(5 * s, y, 7, p.vidro()); b(s, y, 7, p.vidro()); b(8 * s, y, 7, p.vidro()); } b(0, 8, 7, p.vidro()); }
        for (int z = -5; z <= 4; z += 3) for (int s = -1; s <= 1; s += 2) for (int y = 5; y <= 8; y++) b(11 * s, y, z, p.vidro());
        for (int x = -3; x <= 3; x++) b(x, -1, 8, p.caminho());
        // salão
        for (int z = -4; z <= 6; z++) for (int x = -1; x <= 1; x++) b(x, 0, z, p.tapete());
        for (int z = -4; z <= 4; z += 4) for (int s = -1; s <= 1; s += 2) { cheio(6 * s, 0, z, 6 * s, 10, z, p.viga()); b(6 * s, 0, z, p.pedra()); b(5 * s, 7, z, p.cerca()); luz(5 * s, 6, z, true); b(6 * s, 4, z + 1, vira(p.estandarte(), Direction.SOUTH)); }
        cheio(-4, 0, -7, 4, 0, -5, p.pedra()); for (int x = -4; x <= 4; x++) b(x, 0, -4, escada(p.pedraEscada(), Direction.NORTH));
        for (int x = -1; x <= 1; x++) { b(x, 1, -5, p.tapete()); b(x, 0, -4, escada(p.pedraEscada(), Direction.NORTH)); }
        b(0, 1, -6, escada(p.telha(), Direction.NORTH)); for (int s = -1; s <= 1; s += 2) { b(s, 1, -6, p.telhaBloco()); cheio(s, 2, -7, s, 4, -7, p.telhaBloco()); b(3 * s, 1, -6, p.pedraMureta()); luz(3 * s, 2, -6, false); }
        for (int s = -1; s <= 1; s += 2) { luz(2 * s, 1, -7, false); for (int z = -5; z <= 4; z += 3) luz(3 * s, 10, z, true); luz(9 * s, 10, 0, true); }
        cheio(0, 1, -7, 0, 4, -7, p.la()); b(0, 5, -7, Registros.BLOCO_SONANTE);
        for (int s = -1; s <= 1; s += 2) { b(9 * s, 0, -6, Blocks.BOOKSHELF); b(9 * s, 1, -6, Blocks.BOOKSHELF); b(8 * s, 0, 5, Blocks.BARREL); b(9 * s, 0, 5, Blocks.BARREL); }
        bau(-9, 0, -4, Direction.EAST, "tesouro_real"); bau(9, 0, -4, Direction.WEST, "tesouro_real");
        morador(0, 1, -5, Oficio.REI); morador(-3, 1, -5, Oficio.GUARDA); morador(3, 1, -5, Oficio.GUARDA); morador(-4, 0, 9, Oficio.GUARDA); morador(4, 0, 9, Oficio.GUARDA);
    }

    private void torreCastelo(int x, int z, int alt) {
        for (int a = -2; a <= 2; a++) for (int c = -2; c <= 2; c++) {
            if (Math.abs(a) == 2 && Math.abs(c) == 2) continue;
            boolean borda = Math.abs(a) == 2 || Math.abs(c) == 2;
            for (int y = -2; y <= alt; y++) b(x + a, y, z + c, y == alt || y == alt - 5 ? p.viga() : p.pedra());
            if (borda) b(x + a, alt + 1, z + c, p.pedraMureta());
        }
        double[] rr = {3.2, 2.7, 2.3, 1.8, 1.5, 1.0, 0.6, 0.2};
        for (int k = 0; k < rr.length; k++) for (int a = -3; a <= 3; a++) for (int c = -3; c <= 3; c++) if (Math.sqrt(a * a + c * c) <= rr[k]) b(x + a, alt + 2 + k, z + c, p.telhaBloco());
        b(x, alt + 10, z, Blocks.LIGHTNING_ROD);
        for (int y = 6; y < alt - 6; y += 5) { b(x, y, z + 2, p.vidro()); b(x + (x > 0 ? 2 : -2), y, z, p.vidro()); }
    }

    private void caixaCasa(int x, int z0, int z1, int alt) {
        cheio(-x, -1, z0, x, -1, z1, p.tabua()); paredes(-x, 0, z0, x, 0, z1, p.pedra()); paredes(-x, 1, z0, x, alt, z1, p.parede()); ar(-x + 1, 0, z0 + 1, x - 1, alt + 3, z1 - 1);
        for (int a : new int[]{-x, x}) for (int c : new int[]{z0, z1}) cheio(a, 0, c, a, alt, c, p.viga());
    }

    private void casa() {
        ar(-4, 0, 4, 4, 1, 5);
        int x = 4, alt = 3 + (var & 1);
        caixaCasa(x, -4, 3, alt); telhado(x + 1, -5, 4, alt + 1);
        porta(0, 0, 3, Direction.NORTH); b(0, -1, 4, p.caminho()); b(0, -1, 5, p.caminho());
        for (int s = -1; s <= 1; s += 2) { b(2 * s, 1, 3, p.vidro()); b(2 * s, 2, 3, p.vidro()); b(2 * s, 0, 4, p.folha().defaultBlockState().setValue(LeavesBlock.PERSISTENT, true)); for (int z = -2; z <= 1; z += 3) { b(x * s, 1, z, p.vidro()); b(x * s, 2, z, p.vidro()); } }
        b(0, 3, 4, p.cerca()); luz(0, 2, 4, true);
        cheio(3, 0, -5, 3, alt + 6, -5, p.pedra()); b(3, alt + 7, -5, Blocks.CAMPFIRE);
        cama(-3, 0, -2, Direction.NORTH); b(-2, 0, -3, Blocks.BARREL); b(3, 0, -3, vira(Blocks.FURNACE, Direction.SOUTH)); b(2, 0, -3, Blocks.CRAFTING_TABLE); b(3, 0, 0, p.cerca()); b(3, 1, 0, p.tapete()); b(3, 0, 1, escada(p.telha(), Direction.SOUTH));
        cheio(-1, 0, -1, 1, 0, 1, p.tapete()); luz(0, alt, 0, true);
        if ((var & 1) == 1) bau(3, 0, 2, Direction.WEST, "casa");
        else morador(0, 0, 0, Oficio.CIDADAO);
    }

    private void ferreiro() {
        ar(-6, 0, -5, 6, 3, 5);
        cheio(-5, -1, -5, 5, -1, 4, p.caminho()); paredes(-5, 0, -5, 5, 4, -1, p.pedra()); ar(-4, 0, -4, 4, 4, -2); ar(-1, 0, -1, 1, 2, -1);
        for (int s = -1; s <= 1; s += 2) { cheio(5 * s, 0, 4, 5 * s, 4, 4, p.viga()); b(3 * s, 1, -1, p.vidro()); b(3 * s, 2, -1, p.vidro()); }
        telhado(6, -6, 5, 5);
        cheio(-4, 0, 0, -2, 0, 2, Blocks.BRICKS); b(-3, 0, 1, Blocks.LAVA); b(-3, 0, 2, vira(Blocks.BLAST_FURNACE, Direction.SOUTH)); cheio(-4, 1, 1, -4, 9, 1, Blocks.BRICKS); b(-4, 10, 1, Blocks.CAMPFIRE);
        b(1, 0, 2, vira(Blocks.ANVIL, Direction.EAST)); b(3, 0, 1, Blocks.SMITHING_TABLE); b(4, 0, 2, vira(Blocks.GRINDSTONE, Direction.SOUTH).setValue(GrindstoneBlock.FACE, AttachFace.FLOOR)); b(4, 0, 0, Blocks.WATER_CAULDRON.defaultBlockState().setValue(LayeredCauldronBlock.LEVEL, 3));
        luz(0, 4, 2, true); luz(0, 4, -3, true); bau(-4, 0, -4, Direction.SOUTH, "forja"); b(4, 0, -4, Blocks.BARREL); b(4, 1, -4, Blocks.BARREL); b(0, 3, 0, vira(p.estandarte(), Direction.SOUTH));
        morador(0, 0, 1, Oficio.FERREIRO);
    }

    private void torre() {
        ar(-5, 0, -5, 5, 2, 5);
        for (int y = -1; y <= 16; y++) for (int x = -5; x <= 5; x++) for (int z = -5; z <= 5; z++) {
            double d = Math.sqrt(x * x + z * z), rr = y > 13 ? 5.2 : 4.4;
            if (d > rr) continue;
            boolean casca = d > rr - 1.05;
            if (y == -1 || y == 5 || y == 11 || y == 16) { if (!casca && x == 2 && z == -2 && y > 0) continue; b(x, y, z, casca ? p.viga() : p.tabua()); }
            else b(x, y, z, casca ? (y < 5 ? p.pedra() : p.parede()).defaultBlockState() : Blocks.AIR.defaultBlockState());
        }
        double[] cone = {5.6, 5.0, 4.4, 3.7, 3.0, 2.3, 1.6, 0.9};
        for (int k = 0; k < cone.length; k++) for (int x = -5; x <= 5; x++) for (int z = -5; z <= 5; z++) { double d = Math.sqrt(x * x + z * z); if (d <= cone[k] && d > cone[k] - 1.8) b(x, 17 + k, z, p.telhaBloco()); }
        b(0, 25, 0, Registros.CRISTAL_VEIO); b(0, 24, 0, Registros.ROCHA_VEIO);
        porta(0, 0, 4, Direction.NORTH); b(0, 2, 4, p.viga()); b(0, -1, 5, p.caminho());
        for (int y : new int[]{2, 8, 13}) { b(-4, y, 0, p.vidro()); b(4, y, 0, p.vidro()); if (y > 2) { b(0, y, 4, p.vidro()); b(0, y, -4, p.vidro()); } }
        for (int y = 0; y <= 11; y++) b(2, y, -2, vira(Blocks.LADDER, Direction.SOUTH)); for (int y = 0; y <= 11; y++) b(2, y, -3, p.pedra());
        for (int x = -2; x <= 0; x++) for (int y = 0; y <= 2; y++) { b(x, y, -3, Blocks.BOOKSHELF); b(x, y + 6, -3, Blocks.BOOKSHELF); }
        b(-2, 0, 1, vira(Blocks.LECTERN, Direction.EAST)); b(2, 0, 1, Blocks.BREWING_STAND); b(0, 6, 0, Blocks.ENCHANTING_TABLE); luz(0, 4, 0, true); luz(0, 10, 0, true); bau(-2, 6, 2, Direction.EAST, "torre");
        b(0, 12, 0, Registros.ROCHA_VEIO); b(0, 13, 0, Registros.CRISTAL_VEIO);
        morador(0, 0, 1, Oficio.MAGO);
    }

    private void salao(boolean guilda) {
        ar(-5, 0, 5, 5, 1, 6);
        caixaCasa(5, -5, 4, 8); cheio(-4, 4, -4, 4, 4, 3, p.tabua()); telhado(6, -6, 5, 9);
        for (int x = -5; x <= 5; x++) { b(x, 4, 4, eixo(p.viga(), Direction.Axis.X)); b(x, 4, -5, eixo(p.viga(), Direction.Axis.X)); }
        porta(0, 0, 4, Direction.NORTH); b(0, -1, 5, p.caminho());
        for (int s = -1; s <= 1; s += 2) { for (int y : new int[]{1, 2, 6, 7}) { b(3 * s, y, 4, p.vidro()); b(5 * s, y, -2, p.vidro()); b(5 * s, y, 1, p.vidro()); } b(2 * s, 3, 5, vira(p.estandarte(), Direction.SOUTH)); luz(s, 3, 3, true); }
        for (int y = 0; y <= 4; y++) b(4, y, -4, vira(Blocks.LADDER, Direction.SOUTH)); b(4, 5, -4, Blocks.AIR);
        luz(0, 8, 0, true);
        if (guilda) {
            for (int x = -3; x <= 1; x++) b(x, 0, -2, x == 1 ? p.viga() : p.telhaBloco()); for (int x = -4; x <= 2; x++) { b(x, 1, -4, Blocks.CHISELED_BOOKSHELF); b(x, 2, -4, Blocks.BOOKSHELF); }
            b(-4, 0, 2, vira(Blocks.LECTERN, Direction.EAST)); b(3, 0, 1, Blocks.CARTOGRAPHY_TABLE); b(3, 0, 2, Blocks.FLETCHING_TABLE); bau(-4, 5, -4, Direction.SOUTH, "forja"); cheio(-2, 5, -1, 2, 5, 1, p.tapete());
            morador(-1, 0, -3, Oficio.GUILDA); morador(2, 0, 0, Oficio.CIDADAO);
        } else {
            for (int x = -3; x <= 1; x++) b(x, 0, -2, Blocks.BARREL); b(-4, 0, -4, vira(Blocks.SMOKER, Direction.SOUTH)); b(-3, 0, -4, Blocks.BARREL); b(-2, 0, -4, Blocks.BARREL); b(-3, 1, -4, Blocks.BARREL);
            for (int s = -1; s <= 1; s += 2) { b(3 * s, 0, 1, p.cerca()); b(3 * s, 1, 1, p.tapete()); b(3 * s, 0, 2, escada(p.telha(), Direction.SOUTH)); b(3 * s, 0, 0, escada(p.telha(), Direction.NORTH)); }
            for (int x = -4; x <= 2; x += 2) cama(x, 5, -3, Direction.NORTH); bau(3, 5, 2, Direction.WEST, "casa");
            morador(-1, 0, -3, Oficio.ESTALAJADEIRO); morador(1, 0, 1, Oficio.CIDADAO);
        }
    }

    private void feira() {
        ar(-5, 0, -5, 5, 2, 5);
        cheio(-5, -1, -5, 5, -1, 5, p.caminho2());
        int[][] b = {{-3, -3}, {3, -3}, {-3, 3}, {3, 3}};
        Block[] frutas = {Blocks.MELON, Blocks.PUMPKIN, Blocks.HAY_BLOCK, Blocks.BARREL};
        for (int i = 0; i < 4; i++) {
            int x = b[i][0], z = b[i][1];
            for (int sx = -1; sx <= 1; sx += 2) for (int sz = -1; sz <= 1; sz += 2) cheio(x + sx * 2, 0, z + sz, x + sx * 2, 2, z + sz, p.cerca());
            for (int a = -2; a <= 2; a++) for (int c = -1; c <= 1; c++) b(x + a, 3, z + c, (a & 1) == 0 ? p.la() : Blocks.WHITE_WOOL);
            for (int a = -1; a <= 1; a++) b(x + a, 0, z + 1, a == 0 ? frutas[(i + var) % 4] : p.tabua()); b(x, 0, z - 1, frutas[(i + var + 1) % 4]); luz(x, 2, z, true);
        }
        morador(-3, 0, -3, Oficio.MERCADOR); if (var % 2 == 0) morador(3, 0, 3, Oficio.MERCADOR); morador(0, 0, 0, Oficio.CIDADAO);
    }

    private void horta() {
        for (int x = -5; x <= 5; x++) for (int z = -7; z <= 7; z++) {
            boolean borda = Math.abs(x) == 5 || Math.abs(z) == 7;
            if (borda) { if (!(x == 0 && z == 7)) b(x, 0, z, p.cerca()); continue; }
            if (x == 0) { b(x, -1, z, Blocks.WATER); b(x, -2, z, p.subsolo()); continue; }
            b(x, -1, z, Blocks.FARMLAND.defaultBlockState().setValue(FarmBlock.MOISTURE, 7));
            Block k = z < -2 ? Blocks.WHEAT : z < 3 ? Blocks.CARROTS : Blocks.POTATOES;
            b(x, 0, z, k.defaultBlockState().setValue(CropBlock.AGE, 4 + Math.floorMod(x * 3 + z * 7, 4)));
        }
        b(0, -1, 7, p.caminho()); cheio(4, 0, -6, 4, 2, -6, p.cerca()); b(4, 3, -6, Blocks.CARVED_PUMPKIN);
    }

    private void manequim(int x, int y, int z, net.minecraft.world.item.Item... pecas) {
        BlockPos q = pos(x, y, z); if (!area.isInside(q)) return;
        var a = net.minecraft.world.entity.EntityType.ARMOR_STAND.create(l.getLevel()); if (a == null) return;
        a.moveTo(q.getX() + 0.5, q.getY(), q.getZ() + 0.5, frente.toYRot(), 0);
        net.minecraft.world.entity.EquipmentSlot[] v = {net.minecraft.world.entity.EquipmentSlot.HEAD, net.minecraft.world.entity.EquipmentSlot.CHEST, net.minecraft.world.entity.EquipmentSlot.LEGS, net.minecraft.world.entity.EquipmentSlot.FEET};
        for (int i = 0; i < 4; i++) a.setItemSlot(v[i], new net.minecraft.world.item.ItemStack(pecas[i])); a.setInvulnerable(true); l.addFreshEntityWithPassengers(a);
    }

    private void arsenal() {
        ar(-6, 0, -8, 6, 3, 8); caixaCasa(5, -6, 5, 5); telhado(6, -7, 6, 6); ar(-2, 0, 5, 2, 2, 5); b(0, -1, 6, p.caminho()); b(0, -1, 7, p.caminho());
        for (int s = -1; s <= 1; s += 2) { b(4 * s, 1, 5, p.vidro()); b(4 * s, 2, 5, p.vidro()); b(3 * s, 3, 6, vira(p.estandarte(), Direction.SOUTH)); for (int z = -4; z <= 3; z += 3) b(5 * s, 2, z, p.vidro()); luz(2 * s, 5, 0, true); }
        cheio(-1, 0, -5, 1, 0, 4, p.tapete()); cheio(-3, 0, -2, 1, 0, -2, p.telhaBloco()); b(3, 0, -4, vira(Blocks.ANVIL, Direction.EAST)); b(-4, 0, -5, Blocks.SMITHING_TABLE); b(-3, 0, -5, vira(Blocks.GRINDSTONE, Direction.SOUTH).setValue(GrindstoneBlock.FACE, AttachFace.FLOOR));
        manequim(-3, 0, 2, Registros.ELMO, Registros.PEITORAL, Registros.CALCA, Registros.BOTAS); manequim(3, 0, 2, Registros.ELMO_VEIO, Registros.PEITORAL_VEIO, Registros.CALCA_VEIO, Registros.BOTAS_VEIO);
        morador(-1, 0, -3, Oficio.ARMEIRO); morador(3, 0, 6, Oficio.GUARDA);
    }

    // ================================================================ lugares soltos
    /** Bazar clandestino no subsolo de uma casa em ruínas. */
    private void mercado() {
        alicerce(10, null); Block d = Blocks.DEEPSLATE_BRICKS;
        cheio(-10, -10, -10, 10, -2, 10, d); ar(-9, -8, -9, 9, -3, 9); cheio(-9, -9, -9, 9, -9, 9, Blocks.POLISHED_DEEPSLATE);
        for (int x = -10; x <= 10; x++) for (int z = -10; z <= 10; z++) b(x, -1, z, (x * 7 + z * 11) % 5 == 0 ? Blocks.COARSE_DIRT : Blocks.GRASS_BLOCK);
        // ruína na superfície
        for (int x = -4; x <= 4; x++) for (int z = 1; z <= 9; z++) { if (Math.abs(x) < 4 && z > 1 && z < 9) { b(x, -1, z, (x + z) % 3 == 0 ? Blocks.MOSSY_COBBLESTONE : Blocks.COBBLESTONE); continue; } int h = Math.floorMod(x * 13 + z * 7, 4) + (Math.abs(x) == 4 && (z == 1 || z == 9) ? 2 : 0); for (int y = 0; y < h; y++) b(x, y, z, (x + y + z) % 3 == 0 ? Blocks.MOSSY_STONE_BRICKS : Blocks.CRACKED_STONE_BRICKS); }
        ar(-1, 0, 9, 1, 2, 9); b(-3, 0, 2, Blocks.BARREL); b(3, 0, 3, Blocks.COBWEB); b(2, 0, 8, Blocks.SOUL_LANTERN);
        // escada para baixo
        for (int k = 0; k < 8; k++) for (int x = -1; x <= 1; x++) { b(x, -1 - k, 7 - k, escada(Blocks.DEEPSLATE_BRICK_STAIRS, Direction.SOUTH)); for (int y = -k; y <= Math.min(-k + 3, 0); y++) b(x, y, 7 - k, Blocks.AIR); for (int y = -9; y < -1 - k; y++) b(x, y, 7 - k, d); }
        for (int k = 0; k < 6; k++) for (int x = -1; x <= 1; x++) if (-k + 3 < 0) b(x, -k + 3, 7 - k, Blocks.AIR);
        // salão: colunas, tapetes e bancas
        for (int sx = -1; sx <= 1; sx += 2) for (int z = -6; z <= 6; z += 6) { cheio(5 * sx, -8, z, 5 * sx, -3, z, Blocks.POLISHED_BASALT); b(5 * sx - sx, -4, z, Blocks.DARK_OAK_FENCE); b(5 * sx - sx, -5, z, Blocks.SOUL_LANTERN.defaultBlockState().setValue(LanternBlock.HANGING, true)); }
        for (int x = -3; x <= 3; x++) for (int z = -5; z <= -1; z++) if (Math.abs(x) < 3) b(x, -8, z, (x + z & 1) == 0 ? Blocks.PURPLE_CARPET : Blocks.BLACK_CARPET);
        for (int x : new int[]{-8, -3, 3, 8}) for (int z : new int[]{-5, 2}) { b(x, -3, z, Blocks.CHAIN); b(x, -4, z, Blocks.LANTERN.defaultBlockState().setValue(LanternBlock.HANGING, true)); }
        // palco da audição, com cinco lugares
        cheio(-8, -8, -9, 8, -8, -7, Blocks.POLISHED_BLACKSTONE); for (int x = -8; x <= 8; x++) b(x, -8, -6, escada(Blocks.POLISHED_BLACKSTONE_STAIRS, Direction.NORTH));
        for (int i = 0; i < 5; i++) {
            int x = -6 + i * 3; b(x, -3, -9, Blocks.CHAIN); b(x, -4, -9, Blocks.CHAIN); b(x + 1, -7, -9, Blocks.SOUL_LANTERN);
            Especie e = Especie.de(r.nextInt(Especie.values().length)); Companheiro.Papel q = Companheiro.Papel.values()[(i + r.nextInt(2)) % 4]; int nv = 1 + r.nextInt(4) + (i == 4 ? 6 : 0);
            gente(x, -7, -8, () -> { Companheiro c = Registros.COMPANHEIRO.create(l.getLevel()); return c == null ? null : c.configurar(e, q, nv, true); });
        }
        cheio(-9, -8, 1, -7, -8, 1, Blocks.BARREL); b(-8, -7, 1, Blocks.CANDLE.defaultBlockState().setValue(CandleBlock.LIT, true).setValue(CandleBlock.CANDLES, 3)); cheio(7, -8, 1, 9, -8, 1, Blocks.DARK_OAK_PLANKS); b(8, -7, 1, Registros.CRISTAL_VEIO); b(-9, -8, 8, Blocks.BREWING_STAND); b(9, -8, 8, Blocks.ENDER_CHEST);
        bau(-9, -8, 5, Direction.EAST, "mercado"); bau(9, -8, 5, Direction.WEST, "mercado");
        morador(-8, -8, 3, Oficio.SOMBRA); morador(4, -8, -4, Oficio.CARCEREIRO); morador(-4, -8, -4, Oficio.CARCEREIRO);
    }

    private void alicerce(int raio, BlockState topo) {
        for (int x = -raio; x <= raio; x++) for (int z = -raio; z <= raio; z++) {
            if (x * x + z * z > raio * raio + 2) continue;
            BlockPos q = pos(x, 0, z);
            if (!area.isInside(q)) continue;
            for (int y = 0; y < 8; y++) if (!l.getBlockState(q.above(y)).isAir()) l.setBlock(q.above(y), Blocks.AIR.defaultBlockState(), 2);
            if (topo != null) l.setBlock(q.below(), topo, 2);
            for (int y = 1; y < 8; y++) { BlockPos w = q.below(y); if (!l.getBlockState(w).isSolidRender(l, w)) l.setBlock(w, (y == 1 && topo == null ? Blocks.COARSE_DIRT : Blocks.DIRT).defaultBlockState(), 2); else if (y > 1) break; }
        }
    }

    private void caravana() {
        alicerce(10, null);
        for (int i = 0; i < 24; i++) { int x = r.nextInt(15) - 7, z = r.nextInt(15) - 7; b(x, -1, z, Blocks.COARSE_DIRT); }
        b(0, -1, 0, Blocks.COBBLESTONE); b(0, 0, 0, Blocks.CAMPFIRE); for (int[] c : new int[][]{{-2, 0, 0}, {2, 0, 1}}) b(c[0], 0, c[1], eixo(Blocks.STRIPPED_SPRUCE_LOG, Direction.Axis.Z));
        int[][] car = {{-6, -5}, {0, -7}, {6, -5}};
        for (int i = 0; i < 3; i++) {
            int x = car[i][0], z = car[i][1];
            for (int s = -1; s <= 1; s += 2) for (int c = -1; c <= 1; c += 2) b(x + s * 2, 0, z + c, Blocks.SPRUCE_TRAPDOOR.defaultBlockState().setValue(TrapDoorBlock.OPEN, true).setValue(TrapDoorBlock.FACING, s > 0 ? Direction.EAST : Direction.WEST));
            cheio(x - 1, 0, z - 1, x + 1, 0, z + 1, Blocks.SPRUCE_PLANKS); paredes(x - 1, 1, z - 1, x + 1, 2, z + 1, Blocks.IRON_BARS); b(x, 1, z, Blocks.AIR); b(x, 2, z, Blocks.AIR);
            for (int s = -1; s <= 1; s += 2) for (int c = -1; c <= 1; c += 2) cheio(x + s, 1, z + c, x + s, 2, z + c, Blocks.SPRUCE_FENCE);
            cheio(x - 1, 3, z - 1, x + 1, 3, z + 1, laje(Blocks.SPRUCE_SLAB, false)); b(x, 0, z + 2, Blocks.SPRUCE_FENCE); b(x, 0, z + 3, eixo(Blocks.STRIPPED_SPRUCE_LOG, Direction.Axis.Z)); b(x + 1, 3, z + 1, Blocks.BROWN_WOOL);
            Especie e = Especie.de(r.nextInt(Especie.values().length)); Companheiro.Papel q = Companheiro.Papel.values()[(i + r.nextInt(4)) % 4]; int nv = 1 + r.nextInt(5);
            gente(x, 1, z, () -> { Companheiro c = Registros.COMPANHEIRO.create(l.getLevel()); return c == null ? null : c.configurar(e, q, nv, true); });
        }
        // barraca do carcereiro
        for (int k = 0; k <= 2; k++) for (int z = 4; z <= 8; z++) { b(-7 + k, k, z, Blocks.BROWN_WOOL); b(-3 - k, k, z, Blocks.BROWN_WOOL); } cheio(-5, 3, 4, -5, 3, 8, Blocks.GRAY_WOOL); bau(-5, 0, 8, Direction.NORTH, "caravana");
        cheio(5, 0, 6, 6, 0, 7, Blocks.BARREL); b(5, 1, 6, Blocks.BARREL); b(6, 1, 7, Blocks.LANTERN); b(4, 0, 7, Blocks.HAY_BLOCK);
        morador(0, 0, 3, Oficio.CARCEREIRO); morador(3, 0, 5, Oficio.CARCEREIRO);
    }

    private void santuario() {
        alicerce(10, null);
        for (int x = -9; x <= 9; x++) for (int z = -9; z <= 9; z++) { double d = Math.sqrt(x * x + z * z); if (d < 9.3) b(x, -1, z, d > 8.2 || Math.abs(d - 5) < 0.6 ? Registros.TIJOLO_REINO : (x * 7 + z * 13) % 5 == 0 ? Registros.ROCHA_VEIO : Blocks.POLISHED_DEEPSLATE); }
        for (int k = 0; k < 8; k++) {
            int x = (int) Math.round(Math.cos(k * Math.PI / 4 + 0.39) * 8), z = (int) Math.round(Math.sin(k * Math.PI / 4 + 0.39) * 8), h = k % 3 == 1 ? 3 : 6;
            b(x, 0, z, Blocks.CHISELED_DEEPSLATE); for (int y = 1; y < h; y++) b(x, y, z, eixo(Blocks.POLISHED_BASALT, Direction.Axis.Y)); b(x, h, z, h == 6 ? Registros.TIJOLO_REINO : Blocks.CRACKED_DEEPSLATE_BRICKS); if (h == 6) b(x, 7, z, Registros.CRISTAL_VEIO);
        }
        b(0, 0, -3, Registros.OLHO_VEIO); for (int s = -1; s <= 1; s += 2) { b(s, 0, -3, laje(Blocks.POLISHED_DEEPSLATE_SLAB, false)); b(0, 0, -3 + s, laje(Blocks.POLISHED_DEEPSLATE_SLAB, false)); }
        b(0, 0, 3, Registros.ALTAR_SINO); bau(7, 0, 0, Direction.WEST, "santuario");
    }

    // ================================================================ masmorras
    //                                       parede               rachada                     piso                    detalhe                pilar               luz
    private static final Block[][] TEMAS = {
            {Blocks.STONE_BRICKS, Blocks.CRACKED_STONE_BRICKS, Blocks.POLISHED_ANDESITE, Blocks.CHISELED_STONE_BRICKS, Blocks.BONE_BLOCK, Blocks.SOUL_LANTERN},
            {Blocks.DEEPSLATE_TILES, Blocks.CRACKED_DEEPSLATE_TILES, Blocks.POLISHED_DEEPSLATE, Blocks.CHISELED_DEEPSLATE, Blocks.QUARTZ_PILLAR, Blocks.SEA_LANTERN},
            {Blocks.POLISHED_BLACKSTONE_BRICKS, Blocks.CRACKED_POLISHED_BLACKSTONE_BRICKS, Blocks.SMOOTH_BASALT, Blocks.GILDED_BLACKSTONE, Blocks.POLISHED_BASALT, Blocks.SHROOMLIGHT},
            {Blocks.PACKED_MUD, Blocks.MUD_BRICKS, Blocks.ROOTED_DIRT, Blocks.MOSS_BLOCK, Blocks.MANGROVE_ROOTS, Blocks.OCHRE_FROGLIGHT}};
    public int var() { return var; }
    private int mTema() { return var >> 7 & 3; } private int mTipo() { return var & 7; } private int mPortas() { return var >> 3 & 15; }
    private BlockState mParede(int x, int y, int z) { Block[] m = TEMAS[mTema()]; int h = Math.floorMod(x * 734287 ^ y * 912271 ^ z * 438289 ^ var, 100); return (h < 16 ? m[1] : h < 19 ? m[3] : m[0]).defaultBlockState(); }

    /** Caixa oca de meia largura m, com portas de 3 por 3 e um trecho de corredor em cada uma. */
    private void casca(int m, int alt, int corredor) {
        Block[] t = TEMAS[mTema()];
        for (int x = -m; x <= m; x++) for (int z = -m; z <= m; z++) for (int y = -1; y <= alt; y++) {
            boolean parede = Math.abs(x) == m || Math.abs(z) == m || y == alt;
            b(x, y, z, y == -1 ? (Math.abs(x) + Math.abs(z)) % 5 == 0 || Math.max(Math.abs(x), Math.abs(z)) == m - 2 ? t[3].defaultBlockState() : t[2].defaultBlockState() : parede ? mParede(x, y, z) : Blocks.AIR.defaultBlockState());
        }
        for (int k = 0; k < 4; k++) if ((mPortas() >> k & 1) == 1) for (int d = m; d <= corredor; d++) for (int a = -2; a <= 2; a++) for (int y = -1; y <= 3; y++) {
            int x = k == 1 ? d : k == 3 ? -d : a, z = k == 2 ? d : k == 0 ? -d : a; boolean borda = Math.abs(a) == 2 || y == 3;
            if (d == m && borda) { b(x, y, z, t[3]); continue; }
            b(x, y, z, y == -1 ? t[2].defaultBlockState() : borda ? mParede(x, y, z) : Blocks.AIR.defaultBlockState());
        }
    }
    private void selo(int tipo, boolean chave, BlockPos saida) { b(0, -1, 0, Registros.SELO); BlockPos q = pos(0, -1, 0); if (area.isInside(q) && l.getBlockEntity(q) instanceof br.chede.sinopartido.bloco.SeloEntidade e) e.configurar(tipo, mTema(), mPortas(), chave, saida); }

    private void sala() {
        Block[] t = TEMAS[mTema()]; int tipo = mTipo(); casca(6, 6, 8);
        for (int sx = -1; sx <= 1; sx += 2) for (int sz = -1; sz <= 1; sz += 2) { for (int y = 0; y < 6; y++) b(4 * sx, y, 4 * sz, eixo(t[4], Direction.Axis.Y)); b(5 * sx, 4, 5 * sz, t[5] instanceof LanternBlock ? t[3] : t[5]); if (t[5] instanceof LanternBlock) b(5 * sx, 3, 5 * sz, t[5].defaultBlockState().setValue(LanternBlock.HANGING, true)); }
        enfeites(5); for (int sx = -1; sx <= 1; sx += 2) for (int sz = -1; sz <= 1; sz += 2) b(2 * sx, 3, 2 * sz, penumbra(9));
        switch (tipo) {
            case Masmorra.COMBATE -> { selo(tipo, (var >> 9 & 1) == 1, null); if ((var >> 9 & 1) == 1) for (int s = -1; s <= 1; s += 2) { b(3 * s, -1, 0, Blocks.GOLD_BLOCK); b(0, -1, 3 * s, Blocks.GOLD_BLOCK); } }
            case Masmorra.ESPINHOS -> { selo(tipo, false, null); for (int x = -5; x <= 5; x++) for (int z = -5; z <= 5; z++) if (x != 0 || z != 0) if ((x + z & 1) == 0 && Math.max(Math.abs(x), Math.abs(z)) < 4) b(x, -1, z, Blocks.CHISELED_TUFF); }
            case Masmorra.ENIGMA -> { selo(tipo, false, null); int[][] c = {{-3, 0}, {0, -3}, {3, 0}, {0, 3}}; for (int k = 0; k < 4; k++) { b(c[k][0], 0, c[k][1], t[3]); b(c[k][0], 1, c[k][1], Registros.SINETA.defaultBlockState().setValue(br.chede.sinopartido.bloco.Sineta.NOTA, k)); } }
            case Masmorra.TESOURO, Masmorra.SEGREDO -> {
                bau(-1, 0, 0, Direction.SOUTH, "masmorra"); bau(1, 0, 0, Direction.SOUTH, "masmorra"); b(0, 0, 0, t[3]); b(0, 1, 0, t[5] instanceof LanternBlock ? t[5].defaultBlockState() : t[5].defaultBlockState()); for (int s = -1; s <= 1; s += 2) { b(2 * s, 0, -1, vira(Blocks.DECORATED_POT, Direction.SOUTH)); b(2 * s, 0, 1, vira(Blocks.DECORATED_POT, Direction.SOUTH)); }
                int sec = var >> 10 & 15; // passagem secreta: o vão fica tapado por tijolo rachado
                for (int k = 0; k < 4; k++) if ((sec >> k & 1) == 1) for (int a = -1; a <= 1; a++) for (int y = 0; y < 3; y++) b(k == 1 ? 6 : k == 3 ? -6 : a, y, k == 2 ? 6 : k == 0 ? -6 : a, t[1]);
            }
            default -> { }
        }
    }

    /** Luz sem fonte visível, para a sala ter clima sem ficar no breu. */
    private static BlockState penumbra(int n) { return Blocks.LIGHT.defaultBlockState().setValue(LightBlock.LEVEL, n); }

    private void enfeites(int m) {
        for (int k = 0; k < 9; k++) {
            int lado = r.nextInt(4), a = r.nextInt(m * 2 - 1) - m + 1, x = lado == 0 ? -m : lado == 1 ? m : a, z = lado == 2 ? -m : lado == 3 ? m : a; if (Math.abs(a) < 2 || Math.abs(x) > m - 2 && Math.abs(z) > m - 2) continue;
            switch (mTema()) {
                case 0 -> { if (k % 3 == 0) { b(x, 0, z, Blocks.CANDLE.defaultBlockState().setValue(CandleBlock.CANDLES, 1 + r.nextInt(4)).setValue(CandleBlock.LIT, true)); } else if (k % 3 == 1) b(x, 0, z, Blocks.SKELETON_SKULL.defaultBlockState().setValue(SkullBlock.ROTATION, r.nextInt(16))); else b(x, 5, z, Blocks.COBWEB); }
                case 1 -> { if (k % 2 == 0) b(x, 0, z, Registros.CRISTAL_VEIO); else b(x, -1, z, Registros.ROCHA_VEIO); }
                case 2 -> { if (k % 3 == 0) b(x, -1, z, Blocks.MAGMA_BLOCK); else if (k % 3 == 1) for (int y = 3; y < 6; y++) b(x, y, z, Blocks.CHAIN); else b(x, 0, z, k < 5 ? Blocks.BLAST_FURNACE : Blocks.CAULDRON); }
                default -> { if (k % 3 == 0) b(x, 0, z, Blocks.MOSS_CARPET); else if (k % 3 == 1) { b(x, 5, z, Blocks.HANGING_ROOTS); b(x, 0, z, Blocks.RED_MUSHROOM); } else b(x, 0, z, Blocks.AZALEA); }
            }
        }
    }

    /** Escada em caracol da superfície até a primeira sala e, em cima, um arco em ruínas. */
    private void entrada() {
        Block[] t = TEMAS[mTema()]; int topo = Masmorra.FUNDO;
        for (int y = 6; y <= topo - 1; y++) for (int x = -4; x <= 4; x++) for (int z = -4; z <= 4; z++) { boolean borda = Math.abs(x) == 4 || Math.abs(z) == 4; if (borda) b(x, y, z, mParede(x, y, z)); else b(x, y, z, Blocks.AIR); }
        for (int y = 0; y <= topo - 1; y++) b(0, y, 0, y % 6 == 3 ? t[5] instanceof LanternBlock ? t[3] : t[5] : t[4]);
        int[][] volta = {{0, -2}, {1, -2}, {2, -2}, {2, -1}, {2, 0}, {2, 1}, {2, 2}, {1, 2}, {0, 2}, {-1, 2}, {-2, 2}, {-2, 1}, {-2, 0}, {-2, -1}, {-2, -2}, {-1, -2}};
        for (int k = 0; k <= topo * 2 - 1; k++) { int[] c = volta[k % 16]; int y = k / 2; boolean alto = k % 2 == 1; b(c[0], y, c[1], laje(mTema() == 0 ? Blocks.STONE_BRICK_SLAB : mTema() == 1 ? Blocks.DEEPSLATE_TILE_SLAB : mTema() == 2 ? Blocks.POLISHED_BLACKSTONE_BRICK_SLAB : Blocks.MUD_BRICK_SLAB, alto)); int dx = Integer.signum(c[0]), dz = Integer.signum(c[1]); BlockState d = laje(mTema() == 0 ? Blocks.STONE_BRICK_SLAB : mTema() == 1 ? Blocks.DEEPSLATE_TILE_SLAB : mTema() == 2 ? Blocks.POLISHED_BLACKSTONE_BRICK_SLAB : Blocks.MUD_BRICK_SLAB, alto);
            if (Math.abs(c[0]) == 2 && Math.abs(c[1]) < 2) { b(c[0] - dx, y, c[1], d); b(c[0] + dx, y, c[1], d); } else if (Math.abs(c[1]) == 2 && Math.abs(c[0]) < 2) { b(c[0], y, c[1] - dz, d); b(c[0], y, c[1] + dz, d); } else { b(c[0] + dx, y, c[1], d); b(c[0], y, c[1] + dz, d); b(c[0] + dx, y, c[1] + dz, d); } }
        for (int y = 4; y < topo; y += 5) b(3, y, 3, penumbra(9));
        // ruína na superfície
        for (int x = -6; x <= 6; x++) for (int z = -6; z <= 6; z++) { double d = Math.sqrt(x * x + z * z); if (Math.max(Math.abs(x), Math.abs(z)) <= 3) { for (int y = topo; y < topo + 6; y++) b(x, y, z, Blocks.AIR); continue; } if (d > 7.4) continue; for (int y = topo; y < topo + 7; y++) b(x, y, z, Blocks.AIR); b(x, topo - 1, z, mParede(x, topo, z)); b(x, topo - 2, z, mParede(x, topo - 1, z)); }
        for (int s1 = -1; s1 <= 1; s1 += 2) for (int s2 = -1; s2 <= 1; s2 += 2) { int h = s1 > 0 && s2 > 0 ? 2 : 5; for (int y = 0; y < h; y++) b(4 * s1, topo + y, 4 * s2, eixo(t[4], Direction.Axis.Y)); if (h == 5) { b(4 * s1, topo + 5, 4 * s2, t[3]); b(5 * s1, topo, 5 * s2, t[1]); } }
        for (int x = -3; x <= 3; x++) if (x != 2) { b(x, topo + 5, -4, mParede(x, 9, -4)); if (x < 0) b(-4, topo + 5, x, mParede(x, 9, 4)); } b(0, topo + 6, -4, t[5] instanceof LanternBlock ? t[3] : t[5]);
        // vão de saída para o sul da ruína, com um degrau
        for (int z = 4; z <= 6; z++) for (int x = -1; x <= 1; x++) b(x, topo, z, Blocks.AIR);
    }

    private void salaoDoChefe() {
        Block[] t = TEMAS[mTema()]; casca(13, 12, 14); BlockPos sai = pos(0, Masmorra.FUNDO, -Masmorra.SALAO_Z + 6); selo(Masmorra.CHEFE, false, sai);
        for (int x = -1; x <= 1; x++) for (int y = 0; y < 3; y++) b(x, y, -14, Registros.PORTA_TRANCADA);
        for (int k = 0; k < 8; k++) { double a = k * Math.PI / 4 + Math.PI / 8; int x = (int) Math.round(Math.cos(a) * 10), z = (int) Math.round(Math.sin(a) * 10); for (int y = 0; y < 12; y++) { b(x, y, z, eixo(t[4], Direction.Axis.Y)); if (y == 0 || y == 11) for (int[] d : new int[][]{{1, 0}, {-1, 0}, {0, 1}, {0, -1}}) b(x + d[0], y, z + d[1], t[3]); } int lx = x - Integer.signum(x), lz = z - Integer.signum(z); b(lx, 6, lz, t[3]); b(lx, 5, lz, t[5] instanceof LanternBlock ? t[5].defaultBlockState().setValue(LanternBlock.HANGING, true) : t[5].defaultBlockState()); }
        for (int x = -12; x <= 12; x++) for (int z = -12; z <= 12; z++) { double d = Math.sqrt(x * x + z * z); if (Math.abs(d - 7) < 0.5 || Math.abs(d - 3) < 0.45) b(x, -1, z, mTema() == 1 ? Registros.ROCHA_VEIO : t[3]); }
        for (int x = -9; x <= 9; x += 6) for (int z = -9; z <= 9; z += 6) b(x, 4, z, penumbra(11));
        // trono e tesouro no fundo
        cheio(-3, 0, 10, 3, 0, 12, t[2]); cheio(-1, 1, 11, 1, 1, 12, t[3]); cheio(-1, 2, 12, 1, 5, 12, t[0]); b(0, 6, 12, t[5] instanceof LanternBlock ? t[3] : t[5]); bau(-3, 1, 11, Direction.NORTH, "masmorra"); bau(3, 1, 11, Direction.NORTH, "masmorra"); enfeites(12);
    }

    // ================================================================ aldeias dos povos e porto no mar
    private void morador(int x, int y, int z, Oficio o, Especie e, int v) { gente(x, y, z, () -> { Morador m = Registros.MORADOR.create(l.getLevel()); return m == null ? null : m.configurar(o, e, reino, v); }); }

    /** Terreiro de uma aldeia: totem do povo, fogo, mesa comprida e gente da mesma espécie. */
    private void aldeia() {
        Especie e = Especie.de(var); alicerce(10, p.chao().defaultBlockState());
        for (int x = -9; x <= 9; x++) for (int z = -9; z <= 9; z++) { double d = Math.sqrt(x * x + z * z); if (d < 9.2 && (d > 7.6 || Math.abs(x) < 2 || Math.abs(z) < 2 || (x * 7 + z * 13) % 5 == 0)) b(x, -1, z, p.caminho()); }
        Block claro = e == Especie.CAPIVAR ? Blocks.ORANGE_TERRACOTTA : e == Especie.CORUJAL ? Blocks.WHITE_TERRACOTTA : Blocks.GRAY_TERRACOTTA; // totem
        cheio(-1, 0, -5, 1, 0, -3, p.pedra()); for (int y = 1; y < 7; y++) b(0, y, -4, y % 3 == 0 ? claro : p.viga()); for (int s = -1; s <= 1; s += 2) { b(s, 3, -4, eixo(p.viga(), Direction.Axis.X)); b(s, 6, -4, claro); b(2 * s, 6, -4, eixo(p.viga(), Direction.Axis.X)); luz(2 * s, 5, -4, true); } b(0, 7, -4, Registros.CRISTAL_VEIO);
        b(0, 0, 3, Blocks.CAMPFIRE); for (int[] c : new int[][]{{-2, 3, 0}, {2, 3, 1}, {0, 5, 2}}) b(c[0], 0, c[1], escada(p.pedraEscada(), c[2] == 0 ? Direction.WEST : c[2] == 1 ? Direction.EAST : Direction.SOUTH));
        b(-5, 0, 2, Registros.FOGAREIRO); b(-5, 0, 3, Blocks.BARREL); bau(-5, 0, 1, Direction.EAST, "aldeia"); for (int z = 1; z <= 4; z++) b(5, 0, z, laje(p.telhaLaje(), true));
        Oficio[] o = {Oficio.MERCADOR, Oficio.MAGO, Oficio.CIDADAO, Oficio.CIDADAO, Oficio.CIDADAO, Oficio.CIDADAO, Oficio.CIDADAO, Oficio.GUARDA}; for (int k = 0; k < o.length; k++) { double a = k * Math.PI / 4 + 0.3; morador((int) Math.round(Math.cos(a) * 6), 0, (int) Math.round(Math.sin(a) * 6), o[k], e, k & 1); }
    }

    /** Estaca que desce até o fundo do mar. */
    private void estaca(int x, int z) { for (int y = -2; y >= -32; y--) { BlockPos q = pos(x, y, z); if (!area.isInside(q)) return; BlockState s = l.getBlockState(q); if (s.getFluidState().isEmpty() && !s.canBeReplaced()) return; b(x, y, z, p.viga()); } }

    /** Porto sobre estacas, com farol e o altar que chama o que dorme no fundo. */
    private void porto() {
        for (int x = -10; x <= 10; x++) for (int z = -10; z <= 10; z++) if (x * x + z * z < 112) { b(x, -1, z, x * x + z * z > 90 ? p.viga() : (x + z) % 7 == 0 ? Blocks.STRIPPED_JUNGLE_WOOD : p.tabua()); for (int y = 0; y < 6; y++) b(x, y, z, Blocks.AIR); }
        for (int k = 0; k < 12; k++) { int x = (int) Math.round(Math.cos(k * Math.PI / 6) * 9), z = (int) Math.round(Math.sin(k * Math.PI / 6) * 9); estaca(x, z); if (k % 3 != 0) { b(x, 0, z, p.cerca()); if (k % 3 == 1) luz(x, 1, z, false); } }
        for (int d = 10; d <= 15; d++) for (int a = -1; a <= 1; a++) { b(-d, -1, a, p.tabua()); b(d, -1, a, p.tabua()); b(a, -1, -d, p.tabua()); if (d < 14) b(a, -1, d, p.tabua()); if (a == 0 && d == 13) { estaca(-d, 0); estaca(d, 0); estaca(0, -d); estaca(0, d); } }
        // farol
        for (int y = 0; y < 14; y++) for (int x = -2; x <= 2; x++) for (int z = -2; z <= 2; z++) { if (Math.abs(x) == 2 && Math.abs(z) == 2) continue; boolean c = Math.abs(x) == 2 || Math.abs(z) == 2; b(x - 5, y, z - 5, c ? (y / 3 % 2 == 0 ? Blocks.WHITE_TERRACOTTA : Blocks.RED_TERRACOTTA) : Blocks.AIR); }
        for (int y = 0; y < 14; y++) b(-5, y, -6, Blocks.LADDER.defaultBlockState().setValue(LadderBlock.FACING, Direction.SOUTH)); for (int y = 0; y < 2; y++) b(-5, y, -3, Blocks.AIR); for (int x = -3; x <= 3; x++) for (int z = -3; z <= 3; z++) { if (x != 0 || z != -1) b(x - 5, 14, z - 5, p.tabua()); b(x - 5, 18, z - 5, p.telhaBloco()); if (Math.abs(x) == 3 || Math.abs(z) == 3) b(x - 5, 15, z - 5, p.cerca()); }
        for (int s = -1; s <= 1; s += 2) for (int t = -1; t <= 1; t += 2) for (int y = 15; y < 18; y++) b(-5 + 2 * s, y, -5 + 2 * t, p.viga()); b(-5, 15, -4, Blocks.SEA_LANTERN); b(-5, 16, -4, Blocks.SEA_LANTERN);
        b(4, 0, 4, Registros.ALTAR_SINO); b(5, 0, -5, Registros.FOGAREIRO); bau(6, 0, -4, Direction.WEST, "porto"); b(-7, 0, 4, Blocks.BARREL); b(-7, 1, 4, Blocks.BARREL); b(-6, 0, 5, Blocks.BARREL);
        Oficio[] o = {Oficio.MERCADOR, Oficio.ESTALAJADEIRO, Oficio.CIDADAO, Oficio.CIDADAO, Oficio.CIDADAO, Oficio.GUARDA}; for (int k = 0; k < o.length; k++) morador(k % 3 * 2 - 1, 0, k / 3 * 3 + 1, o[k], k % 2 == 0 ? Especie.JACARIN : Especie.ARARI, k & 1);
    }
    private void palafita() {
        for (int x = -5; x <= 5; x++) for (int z = -5; z <= 5; z++) { b(x, -1, z, p.tabua()); for (int y = 0; y < 5; y++) { boolean parede = (Math.abs(x) == 4 && Math.abs(z) <= 4 || Math.abs(z) == 4 && Math.abs(x) <= 4) && y < 4; b(x, y, z, parede ? (Math.abs(x) == 4 && Math.abs(z) == 4 ? p.viga() : p.parede()) : Blocks.AIR); } }
        for (int sx = -1; sx <= 1; sx += 2) for (int sz = -1; sz <= 1; sz += 2) estaca(5 * sx, 5 * sz);
        for (int k = 0; k <= 5; k++) for (int z = -5; z <= 5; z++) { b(-5 + k, 4 + k, z, k == 5 ? laje(p.telhaLaje(), false) : escada(p.telha(), Direction.EAST)); b(5 - k, 4 + k, z, k == 5 ? laje(p.telhaLaje(), false) : escada(p.telha(), Direction.WEST)); if (Math.abs(z) == 4) for (int y = 4; y < 4 + k; y++) { b(-5 + k, y, z, p.parede()); b(5 - k, y, z, p.parede()); } }
        for (int y = 0; y < 2; y++) b(0, y, 4, Blocks.AIR); porta(0, 0, 4, Direction.NORTH); for (int s = -1; s <= 1; s += 2) { b(4 * s, 1, 0, p.vidro()); b(2 * s, 1, 4, p.vidro()); } cama(-3, 0, -2, Direction.NORTH); b(3, 0, -3, Blocks.CRAFTING_TABLE); b(3, 0, -2, Blocks.BARREL); luz(0, 3, 0, false); b(0, 4, 0, p.viga()); luz(0, 3, 0, true);
        if (var == 0) bau(2, 0, -3, Direction.SOUTH, "porto");
    }
}
