package br.chede.sinopartido.mundo;

import br.chede.sinopartido.core.Reino;
import br.chede.sinopartido.entidade.TipoChefe;
import br.chede.sinopartido.entidade.TipoMonstro;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.util.RandomSource;
import net.minecraft.world.level.ChunkPos;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

/**
 * Planta de uma masmorra: entrada na superfície, nove salas numa malha de 3 por 3 ligadas por um labirinto
 * sorteado e, no fim, o salão do chefe. A sala da chave nunca é a primeira nem a última do caminho.
 */
public final class Masmorra {
    private Masmorra() {}
    public static final int CELULA = 16, FUNDO = 22, SALAO_Z = 54;
    public static final int DESCANSO = 0, COMBATE = 1, TESOURO = 2, ESPINHOS = 3, ENIGMA = 4, SEGREDO = 5, CHEFE = 6;
    public static final int N = 1, L = 2, S = 4, O = 8; // portas, em coordenadas locais: norte = -z, leste = +x

    public enum Tema {
        CRIPTA(TipoChefe.OSSAMENTA, TipoMonstro.OSSADO, TipoMonstro.OSSADO, TipoMonstro.CEIFADOR, TipoMonstro.MORCEGAL, TipoMonstro.RASTEJO),
        TEMPLO(TipoChefe.ORACULO, TipoMonstro.ESPELHADO, TipoMonstro.ESTILHACO, TipoMonstro.SENTINELA, TipoMonstro.VITRALHO, TipoMonstro.ESTILHACO),
        FORJA(TipoChefe.FORNALHA, TipoMonstro.ESCUDEIRO, TipoMonstro.LAMPARINO, TipoMonstro.BADALO, TipoMonstro.SENTINELA, TipoMonstro.ESCUDEIRO),
        RAIZ(TipoChefe.CUPINZEIRA, TipoMonstro.COGUMELARGO, TipoMonstro.SANGUESSU, TipoMonstro.TOUPEIRA, TipoMonstro.FIANDEIRA, TipoMonstro.PE_VIRADO);
        public final TipoChefe chefe; public final TipoMonstro[] bichos;
        Tema(TipoChefe c, TipoMonstro... b) { chefe = c; bichos = b; }
        public static Tema de(int i) { return values()[Math.floorMod(i, 4)]; }
    }

    /** Descrição de uma sala, compactada no campo "var" da peça. */
    public static int var(int tipo, int portas, int tema, boolean chave, int secreta, int semente) { return tipo | portas << 3 | tema << 7 | (chave ? 1 << 9 : 0) | secreta << 10 | (semente & 0xFFF) << 14; }

    public static List<Peca> planta(RandomSource r, int tema, int x, int y, int z) {
        int[] portas = new int[9], tipos = new int[9], dist = new int[9], pai = new int[9], secreta = new int[9]; boolean[] visto = new boolean[9]; Arrays.fill(pai, -1);
        int[][] dir = {{0, -1, N, S}, {1, 0, L, O}, {0, 1, S, N}, {-1, 0, O, L}}; List<Integer> pilha = new ArrayList<>(List.of(1)); visto[1] = true; // célula 1 = (1,0), a entrada
        while (!pilha.isEmpty()) {
            int c = pilha.getLast(), i = c % 3, j = c / 3; List<int[]> op = new ArrayList<>();
            for (int[] d : dir) { int a = i + d[0], b = j + d[1]; if (a >= 0 && a < 3 && b >= 0 && b < 3 && !visto[b * 3 + a]) op.add(d); }
            if (op.isEmpty()) { pilha.removeLast(); continue; }
            int[] d = op.get(r.nextInt(op.size())); int n = (j + d[1]) * 3 + i + d[0]; portas[c] |= d[2]; portas[n] |= d[3]; visto[n] = true; dist[n] = dist[c] + 1; pai[n] = c; pilha.add(n);
        }
        for (int k = 0; k < 2; k++) { int i = r.nextInt(2), j = r.nextInt(3), c = j * 3 + i; if (c != 1 && c + 1 != 1) { portas[c] |= L; portas[c + 1] |= O; } } // atalhos
        portas[7] |= S; // (1,2) leva ao salão
        int longe = -1, segunda = -1;
        for (int c = 0; c < 9; c++) if (c != 1 && c != 7 && Integer.bitCount(portas[c]) == 1) { if (longe < 0 || dist[c] > dist[longe]) { segunda = longe; longe = c; } else segunda = c; }
        if (longe < 0) longe = 8;
        for (int c = 0; c < 9; c++) { int q = r.nextInt(100); tipos[c] = c == 1 ? DESCANSO : c == longe ? COMBATE : c == segunda ? TESOURO : q < 52 ? COMBATE : q < 76 ? ENIGMA : ESPINHOS; }
        boolean temEnigma = false; for (int t : tipos) temEnigma |= t == ENIGMA; if (!temEnigma) for (int c = 0; c < 9; c++) if (tipos[c] == COMBATE && c != longe && c != 7) { tipos[c] = ENIGMA; break; }
        if (segunda >= 0 && r.nextBoolean()) { tipos[segunda] = SEGREDO; secreta[segunda] = portas[segunda]; }
        List<Peca> v = new ArrayList<>();
        for (int c = 0; c < 9; c++) {
            int px = x + (c % 3 - 1) * CELULA, pz = z + c / 3 * CELULA, a = var(tipos[c], portas[c], tema, c == longe, secreta[c], r.nextInt(4096));
            v.add(new Peca(c == 1 ? Peca.Tipo.M_ENTRADA : Peca.Tipo.M_SALA, Reino.VALMORIA, px, y - FUNDO, pz, Direction.SOUTH, a));
        }
        v.add(new Peca(Peca.Tipo.M_SALAO, Reino.VALMORIA, x, y - FUNDO, z + SALAO_Z, Direction.SOUTH, var(CHEFE, N, tema, false, 0, r.nextInt(4096))));
        return v;
    }

    /** Constrói na hora, para comandos e testes. */
    public static List<Peca> construir(ServerLevel l, BlockPos p, int tema, long semente) {
        List<Peca> v = planta(RandomSource.create(semente), tema, p.getX(), p.getY(), p.getZ());
        for (Peca q : v) q.postProcess(l, l.structureManager(), l.getChunkSource().getGenerator(), l.random, q.getBoundingBox(), new ChunkPos(p), p);
        return v;
    }
}
