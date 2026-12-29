package br.chede.sinopartido.entidade;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.combate.Formas;
import br.chede.sinopartido.core.Dados;
import br.chede.sinopartido.core.Forma;
import br.chede.sinopartido.core.Progresso;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.SimpleContainer;
import net.minecraft.world.entity.player.Inventory;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.inventory.AbstractContainerMenu;
import net.minecraft.world.inventory.Slot;
import net.minecraft.world.item.ItemStack;

/** Relicário: oferece materiais à relíquia e troca de forma. */
public class MenuRelicario extends AbstractContainerMenu {
    public static final int OFERECER = 0, NENHUMA = 1, FORMA = 10;
    private final SimpleContainer oferta = new SimpleContainer(1);

    public MenuRelicario(int id, Inventory inv) {
        super(Registros.MENU_RELICARIO, id);
        addSlot(new Slot(oferta, 0, 22, 100) { @Override public boolean mayPlace(ItemStack s) { return !(s.getItem() instanceof br.chede.sinopartido.item.ReliquiaItem); } });
        for (int y = 0; y < 3; y++) for (int x = 0; x < 9; x++) addSlot(new Slot(inv, 9 + x + y * 9, 89 + x * 18, 134 + y * 18));
        for (int x = 0; x < 9; x++) addSlot(new Slot(inv, x, 89 + x * 18, 192));
    }

    @Override public boolean stillValid(Player p) { return true; }
    @Override public void removed(Player p) { super.removed(p); clearContainer(p, oferta); }
    @Override public boolean clickMenuButton(Player p, int b) {
        if (!(p instanceof ServerPlayer j)) return true;
        Dados d = Progresso.de(j);
        if (b == OFERECER) { Formas.oferecer(j, d, oferta.getItem(0)); oferta.setChanged(); return true; }
        if (b == NENHUMA) { Formas.usar(j, d, null); return true; }
        int i = b - FORMA; if (i < 0 || i >= Forma.values().length) return false;
        Formas.usar(j, d, Forma.values()[i]); return true;
    }

    @Override public ItemStack quickMoveStack(Player p, int i) {
        Slot s = slots.get(i); if (!s.hasItem()) return ItemStack.EMPTY;
        ItemStack a = s.getItem(), antes = a.copy();
        if (i == 0 ? !moveItemStackTo(a, 1, 37, true) : !moveItemStackTo(a, 0, 1, false)) return ItemStack.EMPTY;
        if (a.isEmpty()) s.setByPlayer(ItemStack.EMPTY); else s.setChanged();
        return antes;
    }
}
