package br.chede.sinopartido.entidade;

import br.chede.sinopartido.mundo.ModMundo;
import net.minecraft.core.BlockPos;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.entity.ai.goal.Goal;
import net.minecraft.world.phys.Vec3;

import java.util.*;

/** Vida na cidade: de dia o morador circula pelas ruas, visita lugares e conversa; à noite volta para perto de casa. Guardas fazem ronda. */
class Rotina extends Goal {
    /** Cruzamentos das ruas, em relação ao centro da cidade, e as ligações entre eles. */
    private static final int[][] NOS = {{0, -11}, {0, 12}, {0, 17}, {0, 25}, {0, 32}, {-21, 2}, {21, 2}, {-21, 17}, {21, 17}, {-7, -8}, {7, -8}, {-10, 2}, {10, 2}, {-10, 17}, {10, 17}, {-21, 29}, {21, 29}, {-21, -9}, {21, -9}, {-31, 2}, {31, 2}, {-31, 17}, {31, 17}, {-8, 9}, {8, 9}};
    private static final int[][] ARESTAS = {{0, 9}, {0, 10}, {9, 11}, {10, 12}, {11, 5}, {12, 6}, {11, 23}, {12, 24}, {23, 1}, {24, 1}, {1, 2}, {2, 3}, {3, 4}, {2, 13}, {2, 14}, {13, 7}, {14, 8}, {5, 7}, {6, 8}, {7, 15}, {8, 16}, {5, 17}, {6, 18}, {5, 19}, {6, 20}, {7, 21}, {8, 22}};
    private static final List<List<Integer>> VIZ = new ArrayList<>();
    static { for (int i = 0; i < NOS.length; i++) VIZ.add(new ArrayList<>()); for (int[] a : ARESTAS) { VIZ.get(a[0]).add(a[1]); VIZ.get(a[1]).add(a[0]); } }

    private final Morador m; private final Deque<Integer> rota = new ArrayDeque<>(); private BlockPos centro; private int espera, travado, procura; private Morador par;

    Rotina(Morador m) { this.m = m; setFlags(EnumSet.of(Flag.MOVE, Flag.LOOK)); espera = m.getRandom().nextInt(200); }

    @Override public boolean canUse() {
        if (m.ocupado() || m.getTarget() != null || !m.anda()) return false;
        if (centro == null && --procura <= 0) { procura = 200; if (m.level() instanceof ServerLevel l) centro = ModMundo.centroDaCidade(l, m.blockPosition()); if (centro != null) m.restrictTo(centro, 44); }
        return centro != null;
    }
    @Override public boolean canContinueToUse() { return !m.ocupado() && m.getTarget() == null; }
    @Override public void stop() { m.getNavigation().stop(); rota.clear(); }
    @Override public boolean requiresUpdateEveryTick() { return false; }

    private Vec3 lugar(int i) { return new Vec3(centro.getX() + NOS[i][0] + 0.5 + (m.getId() % 3 - 1), centro.getY(), centro.getZ() + NOS[i][1] + 0.5 + (m.getId() / 3 % 3 - 1)); }
    private int perto() { int b = 0; double q = 1e9; for (int i = 0; i < NOS.length; i++) { double d = lugar(i).distanceToSqr(m.position()); if (d < q) { q = d; b = i; } } return b; }

    private void planejar() {
        long hora = m.level().getDayTime() % 24000; boolean noite = hora > 13200 && hora < 23200 && m.oficio() != Morador.Oficio.GUARDA;
        int de = perto(), para = noite ? new int[]{15, 16, 17, 18, 19, 20, 21, 22}[Math.floorMod(m.getUUID().hashCode(), 8)] : m.getRandom().nextInt(NOS.length);
        if (de == para) { espera = noite ? 400 : 60; if (noite) return; }
        int[] ant = new int[NOS.length]; Arrays.fill(ant, -1); Deque<Integer> f = new ArrayDeque<>(List.of(de)); ant[de] = de;
        while (!f.isEmpty()) { int x = f.poll(); if (x == para) break; for (int y : VIZ.get(x)) if (ant[y] < 0) { ant[y] = x; f.add(y); } }
        if (ant[para] < 0) return;
        for (int x = para; x != de; x = ant[x]) rota.addFirst(x);
        if (lugar(de).distanceToSqr(m.position()) > 16) rota.addFirst(de);
    }

    @Override public void tick() {
        if (par != null) { // conversando
            m.getLookControl().setLookAt(par, 20, 20);
            if (!par.isAlive() || par.distanceToSqr(m) > 25) { par = null; espera = 0; }
        }
        if (espera > 0) { espera -= 2; if (espera <= 0) par = null; return; }
        if (rota.isEmpty()) { planejar(); return; }
        Vec3 p = lugar(rota.peek());
        if (p.distanceToSqr(m.position()) < 5) {
            rota.poll(); travado = 0;
            if (rota.isEmpty()) { espera = 80 + m.getRandom().nextInt(220); puxarConversa(); }
            else if (m.getRandom().nextInt(6) == 0) puxarConversa();
            return;
        }
        if (m.getNavigation().isDone()) { if (++travado > 14) { travado = 0; rota.clear(); espera = 60; return; } m.getNavigation().moveTo(p.x, p.y, p.z, m.oficio() == Morador.Oficio.GUARDA ? 0.85 : 0.72); }
    }

    private void puxarConversa() {
        for (Morador o : m.level().getEntitiesOfClass(Morador.class, m.getBoundingBox().inflate(4), o -> o != m && !o.ocupado() && o.getTarget() == null)) {
            par = o; espera = 120; int k = m.getRandom().nextInt(10); m.balao(1 + k, 60); br.chede.sinopartido.magia.Agenda.em((ServerLevel) m.level(), 62, () -> { if (o.isAlive()) o.balao(11 + k, 60); });
            o.getLookControl().setLookAt(m); return;
        }
        if (m.getRandom().nextInt(3) == 0) m.balao(21 + m.getRandom().nextInt(8), 60);
    }
}
