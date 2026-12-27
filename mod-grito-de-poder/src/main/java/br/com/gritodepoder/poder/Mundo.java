package br.com.gritodepoder.poder;

import br.com.gritodepoder.GritoDePoder;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.core.GlobalPos;
import net.minecraft.core.particles.BlockParticleOption;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.tags.BlockTags;
import net.minecraft.util.RandomSource;
import net.minecraft.world.entity.item.FallingBlockEntity;
import net.minecraft.world.level.block.BaseFireBlock;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.Vec3;

import java.util.ArrayList;
import java.util.Iterator;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

/** Tudo o que os golpes mudam no cenário: blocos que somem sozinhos, pedaços voando e cenas que continuam depois do golpe. */
public final class Mundo {
    /** Algo que segue acontecendo sozinho (tornado, chamas, domínio). Devolve false quando acabou. */
    interface Cena {
        boolean tick();
    }

    private record Passageiro(ServerLevel mundo, BlockState antes, BlockState posto, int ate) {
    }

    private static final Map<GlobalPos, Passageiro> PASSAGEIROS = new LinkedHashMap<>();
    private static final List<Cena> CENAS = new ArrayList<>(), NOVAS = new ArrayList<>();
    private static int agora;

    private Mundo() {
    }

    static void cena(Cena c) {
        NOVAS.add(c);
    }

    static void tick() {
        agora++;
        CENAS.addAll(NOVAS);
        NOVAS.clear();
        CENAS.removeIf(c -> !c.tick());

        List<Map.Entry<GlobalPos, Passageiro>> vencidos = new ArrayList<>();
        for (Iterator<Map.Entry<GlobalPos, Passageiro>> it = PASSAGEIROS.entrySet().iterator(); it.hasNext(); ) {
            var e = it.next();
            Passageiro b = e.getValue();
            if (agora < b.ate) continue;
            vencidos.add(Map.entry(e.getKey(), b));
            it.remove();
        }
        for (var e : vencidos) {
            BlockPos pos = e.getKey().pos();
            Passageiro b = e.getValue();
            if (desfazer(pos, b) && b.mundo.random.nextInt(3) == 0) poeira(b.mundo, Vec3.atCenterOf(pos), b.posto, 6, 0.3);
        }
    }

    /** Se alguém quebrou ou trocou o bloco nesse meio tempo, fica como a pessoa deixou. */
    private static boolean desfazer(BlockPos pos, Passageiro b) {
        if (!b.mundo.getBlockState(pos).is(b.posto.getBlock())) return false;
        b.mundo.setBlock(pos, b.antes, Block.UPDATE_CLIENTS | Block.UPDATE_KNOWN_SHAPE);
        // Avisa só os vizinhos de verdade (água volta a correr, tocha cai). Avisar os outros blocos
        // passageiros faria as estacas despencarem uma por uma antes da hora.
        for (Direction d : Direction.values()) {
            BlockPos n = pos.relative(d);
            BlockState v = b.mundo.getBlockState(n);
            if (v.isAir() || PASSAGEIROS.containsKey(GlobalPos.of(b.mundo.dimension(), n))) continue;
            Block.updateOrDestroy(v, v.updateShape(d.getOpposite(), b.antes, b.mundo, n, pos), b.mundo, n, Block.UPDATE_ALL);
            b.mundo.neighborChanged(n, b.posto.getBlock(), pos);
        }
        return true;
    }

    /** Tira antes da hora um bloco passageiro. */
    static void desfazer(ServerLevel mundo, BlockPos pos) {
        Passageiro b = PASSAGEIROS.remove(GlobalPos.of(mundo.dimension(), pos));
        if (b != null) desfazer(pos, b);
    }

    /** Muda o material de um bloco passageiro que ainda está lá. */
    static void repintar(ServerLevel mundo, BlockPos pos, BlockState novo) {
        GlobalPos chave = GlobalPos.of(mundo.dimension(), pos);
        Passageiro b = PASSAGEIROS.get(chave);
        if (b == null || !mundo.getBlockState(pos).is(b.posto.getBlock())) return;
        PASSAGEIROS.put(chave, new Passageiro(mundo, b.antes, novo, b.ate));
        mundo.setBlock(pos, novo, Block.UPDATE_CLIENTS | Block.UPDATE_KNOWN_SHAPE);
    }

    public static void desfazerTudo() {
        PASSAGEIROS.forEach((p, b) -> desfazer(p.pos(), b));
        PASSAGEIROS.clear();
        CENAS.clear();
        NOVAS.clear();
    }

    static boolean podeQuebrar(ServerPlayer autor) {
        return autor.mayBuild() && autor.level().getGameRules().getBoolean(GritoDePoder.QUEBRAM_BLOCOS);
    }

    /** Obsidiana, rocha matriz, líquidos e áreas protegidas ficam de pé. */
    static boolean quebravel(ServerPlayer autor, ServerLevel mundo, BlockPos pos, BlockState b) {
        return !b.isAir() && b.getDestroySpeed(mundo, pos) >= 0 && b.getBlock().getExplosionResistance() < 600
                && b.getFluidState().isEmpty() && mundo.mayInteract(autor, pos);
    }

    /** Põe um bloco que some depois de um tempo. Só ocupa espaço vazio (ar, mato, água rasa). */
    static boolean por(ServerPlayer autor, BlockPos pos, BlockState novo, int ticks) {
        ServerLevel mundo = autor.serverLevel();
        return mundo.getBlockState(pos).canBeReplaced() && trocar(autor, mundo, pos.immutable(), novo, ticks);
    }

    /** Troca por um tempo um bloco cheio do chão (terra que vira gelo). */
    static boolean cobrir(ServerPlayer autor, BlockPos pos, BlockState novo, int ticks) {
        ServerLevel mundo = autor.serverLevel();
        BlockState b = mundo.getBlockState(pos);
        boolean agua = b.getFluidState().isSource() && b.is(Blocks.WATER);
        if (!agua && (!podeQuebrar(autor) || !quebravel(autor, mundo, pos, b) || b.hasBlockEntity() || !b.isCollisionShapeFullBlock(mundo, pos))) return false;
        return trocar(autor, mundo, pos.immutable(), novo, ticks);
    }

    private static boolean trocar(ServerPlayer autor, ServerLevel mundo, BlockPos pos, BlockState novo, int ticks) {
        if (!autor.mayBuild() || !mundo.isInWorldBounds(pos) || !mundo.mayInteract(autor, pos)) return false;
        GlobalPos chave = GlobalPos.of(mundo.dimension(), pos);
        BlockState atual = mundo.getBlockState(pos);
        Passageiro velho = PASSAGEIROS.remove(chave);
        // Em cima de outro bloco passageiro, o que volta no fim é o original.
        BlockState antes = velho != null && atual.is(velho.posto.getBlock()) ? velho.antes : atual;
        PASSAGEIROS.put(chave, new Passageiro(mundo, antes, novo, agora + ticks));
        mundo.setBlock(pos, novo, Block.UPDATE_CLIENTS | Block.UPDATE_KNOWN_SHAPE);
        return true;
    }

    /** Primeiro bloco firme de cima para baixo em volta de uma altura, ou null se não há chão. */
    static BlockPos chao(ServerLevel mundo, double x, double y, double z, int acima, int abaixo) {
        BlockPos.MutableBlockPos p = new BlockPos.MutableBlockPos();
        int y0 = (int) Math.floor(y);
        for (int k = y0 + acima; k >= y0 - abaixo; k--) {
            p.set(Math.floor(x), k, Math.floor(z));
            BlockState b = mundo.getBlockState(p);
            if (!b.getCollisionShape(mundo, p).isEmpty() && !b.is(BlockTags.LEAVES)) {
                BlockState cima = mundo.getBlockState(p.above());
                if (cima.getCollisionShape(mundo, p.above()).isEmpty()) return p.immutable();
            }
        }
        return null;
    }

    /** Terra parecida com a do lugar. Nunca copia minério nem construção: senão daria para fabricar diamante. */
    static BlockState terraDaqui(BlockState chao, RandomSource r, boolean topo) {
        if (chao.is(Blocks.GRASS_BLOCK) || chao.is(Blocks.PODZOL) || chao.is(Blocks.MYCELIUM)) {
            if (topo) return chao;
            int n = r.nextInt(10);
            return (n < 6 ? Blocks.DIRT : n < 8 ? Blocks.COARSE_DIRT : Blocks.ROOTED_DIRT).defaultBlockState();
        }
        if (chao.is(BlockTags.DIRT)) return (r.nextInt(3) == 0 ? Blocks.COARSE_DIRT : Blocks.DIRT).defaultBlockState();
        if (chao.is(Blocks.RED_SAND) || chao.is(Blocks.RED_SANDSTONE)) return Blocks.RED_SANDSTONE.defaultBlockState();
        if (chao.is(BlockTags.SAND) || chao.is(Blocks.SANDSTONE)) return Blocks.SANDSTONE.defaultBlockState();
        if (chao.is(BlockTags.BASE_STONE_OVERWORLD) || chao.is(BlockTags.BASE_STONE_NETHER) || chao.is(BlockTags.TERRACOTTA)) return chao;
        return (r.nextInt(3) == 0 ? Blocks.COBBLESTONE : Blocks.STONE).defaultBlockState();
    }

    static void poeira(ServerLevel mundo, Vec3 onde, BlockState b, int quantas, double espalha) {
        if (!b.isAir()) mundo.sendParticles(new BlockParticleOption(ParticleTypes.BLOCK, b), onde.x, onde.y, onde.z, quantas, espalha, espalha, espalha, 0.15);
    }

    /** Arranca blocos do chão e joga para cima. Com a regra desligada voam só cópias e o chão fica inteiro. */
    static void arrancar(ServerPlayer autor, Vec3 centro, double raio, int quantos, double forca) {
        ServerLevel mundo = autor.serverLevel();
        RandomSource r = mundo.random;
        for (int i = 0; i < quantos; i++) {
            double g = r.nextDouble() * Math.PI * 2, d = raio * Math.sqrt(r.nextDouble());
            BlockPos pos = chao(mundo, centro.x + Math.cos(g) * d, centro.y, centro.z + Math.sin(g) * d, 4, 6);
            if (pos == null) continue;
            BlockState b = mundo.getBlockState(pos);
            if (!quebravel(autor, mundo, pos, b) || b.hasBlockEntity() || !b.isCollisionShapeFullBlock(mundo, pos)) continue;
            boolean copia = !podeQuebrar(autor);
            // A grama solta volta como terra, para não ficar tufo de grama torto.
            FallingBlockEntity f = FallingBlockEntity.fall(mundo, pos, b.is(Blocks.GRASS_BLOCK) && !copia ? Blocks.DIRT.defaultBlockState() : b);
            if (copia) {
                mundo.setBlock(pos, b, Block.UPDATE_ALL);
                f.setPos(f.getX(), f.getY() + 1, f.getZ());
                f.disableDrop();
            }
            // Sem lugar para pousar, o pedaço some em vez de virar item espalhado.
            f.dropItem = false;
            Vec3 fora = new Vec3(Math.cos(g), 0, Math.sin(g)).scale(0.12 * forca);
            f.setDeltaMovement(fora.x, forca * (0.35 + 0.35 * r.nextDouble()), fora.z);
            f.hurtMarked = true;
        }
    }

    static void incendiar(ServerPlayer autor, Vec3 onde, double raio, int quantos) {
        if (!podeQuebrar(autor)) return;
        ServerLevel mundo = autor.serverLevel();
        for (int i = 0; i < quantos; i++) {
            RandomSource r = mundo.random;
            double g = r.nextDouble() * Math.PI * 2, d = raio * Math.sqrt(r.nextDouble());
            BlockPos chao = chao(mundo, onde.x + Math.cos(g) * d, onde.y, onde.z + Math.sin(g) * d, 4, 8);
            if (chao == null || !mundo.getBlockState(chao.above()).isAir() || !mundo.mayInteract(autor, chao.above())) continue;
            mundo.setBlock(chao.above(), BaseFireBlock.getState(mundo, chao.above()), Block.UPDATE_ALL);
        }
    }
}
