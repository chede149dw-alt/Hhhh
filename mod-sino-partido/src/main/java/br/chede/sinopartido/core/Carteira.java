package br.chede.sinopartido.core;

import br.chede.sinopartido.Registros;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;

/** Conta e gasta dobrões e coroas juntos (1 coroa = 25 dobrões), devolvendo troco. */
public final class Carteira {
    private Carteira() {}
    public static final int COROA = 25;
    public static int total(ServerPlayer j) { return j.getInventory().countItem(Registros.DOBRAO) + COROA * j.getInventory().countItem(Registros.COROA); }
    public static void tirar(ServerPlayer j, Item i, int n) { if (n > 0) j.getInventory().clearOrCountMatchingItems(s -> s.is(i), n, j.inventoryMenu.getCraftSlots()); }

    public static boolean pagar(ServerPlayer j, int n) {
        if (j.hasInfiniteMaterials()) return true;
        if (total(j) < n) return false;
        int d = Math.min(n, j.getInventory().countItem(Registros.DOBRAO)); tirar(j, Registros.DOBRAO, d); n -= d;
        if (n > 0) { int c = (n + COROA - 1) / COROA; tirar(j, Registros.COROA, c); dar(j, c * COROA - n); }
        return true;
    }

    public static void dar(ServerPlayer j, int n) {
        int c = n >= 64 ? n / COROA : 0; n -= c * COROA;
        while (c > 0) { int k = Math.min(64, c); j.getInventory().placeItemBackInInventory(new ItemStack(Registros.COROA, k)); c -= k; }
        if (n > 0) j.getInventory().placeItemBackInInventory(new ItemStack(Registros.DOBRAO, n));
    }
}
