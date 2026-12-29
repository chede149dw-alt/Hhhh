package br.chede.sinopartido.entidade;

import br.chede.sinopartido.Registros;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.Container;
import net.minecraft.world.entity.EquipmentSlot;
import net.minecraft.world.entity.player.Inventory;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.inventory.AbstractContainerMenu;
import net.minecraft.world.inventory.Slot;
import net.minecraft.world.item.ItemStack;
import org.jetbrains.annotations.Nullable;

/** Tela do companheiro: equipamento, atributos, ordens e feitiços. Para quem não é o grupo da pessoa, é só leitura. */
public class MenuCompanheiro extends AbstractContainerMenu {
    public static final EquipmentSlot[] VAGAS = {EquipmentSlot.HEAD, EquipmentSlot.CHEST, EquipmentSlot.LEGS, EquipmentSlot.FEET, EquipmentSlot.MAINHAND, EquipmentSlot.OFFHAND};
    public static final int PONTO = 0, ORDEM = 10, ENSINAR = 20, ESQUECER = 60;
    public final @Nullable Companheiro quem; private final Player leitor;
    /** Avaliado na hora: a pessoa pode ter acabado de entrar para o grupo. */
    public boolean meu() { return quem != null && leitor.getUUID().equals(quem.donoId()) && !quem.cativo(); }

    public MenuCompanheiro(int id, Inventory inv, Integer entidade) { this(id, inv, inv.player.level().getEntity(entidade) instanceof Companheiro c ? c : null); }

    public MenuCompanheiro(int id, Inventory inv, @Nullable Companheiro c) {
        super(Registros.MENU_COMPANHEIRO, id);
        quem = c; leitor = inv.player;
        Container eq = new Equipamento();
        for (int i = 0; i < 6; i++) { EquipmentSlot v = VAGAS[i]; addSlot(new Slot(eq, i, i < 4 ? 8 : 80, i < 4 ? 20 + i * 18 : 56 + (i - 4) * 18) {
            @Override public boolean mayPlace(ItemStack s) { return meu() && !(s.getItem() instanceof br.chede.sinopartido.item.ReliquiaItem) && (v.isArmor() ? quem.getEquipmentSlotForItem(s) == v : !(s.getItem() instanceof net.minecraft.world.item.ArmorItem)); }
            @Override public boolean mayPickup(Player p) { return meu(); }
            @Override public int getMaxStackSize() { return 1; }
        }); }
        for (int y = 0; y < 3; y++) for (int x = 0; x < 9; x++) addSlot(new Slot(inv, 9 + x + y * 9, 8 + x * 18, 134 + y * 18));
        for (int x = 0; x < 9; x++) addSlot(new Slot(inv, x, 8 + x * 18, 192));
    }

    @Override public boolean stillValid(Player p) { return quem != null && quem.isAlive() && quem.distanceToSqr(p) < 100; }
    @Override public boolean clickMenuButton(Player p, int b) { return p instanceof ServerPlayer j && meu() && stillValid(p) && quem.botao(j, b); }

    @Override public ItemStack quickMoveStack(Player p, int i) {
        Slot s = slots.get(i); if (!s.hasItem() || !meu()) return ItemStack.EMPTY;
        ItemStack a = s.getItem(), antes = a.copy();
        if (i < 6 ? !moveItemStackTo(a, 6, 42, true) : !moveItemStackTo(a, 0, 6, false)) return ItemStack.EMPTY;
        if (a.isEmpty()) s.setByPlayer(ItemStack.EMPTY); else s.setChanged();
        return antes;
    }

    /** Liga as vagas direto ao corpo do companheiro. */
    private class Equipamento implements Container {
        @Override public int getContainerSize() { return 6; }
        @Override public boolean isEmpty() { for (int i = 0; i < 6; i++) if (!getItem(i).isEmpty()) return false; return true; }
        @Override public ItemStack getItem(int i) { return quem == null ? ItemStack.EMPTY : quem.getItemBySlot(VAGAS[i]); }
        @Override public ItemStack removeItem(int i, int n) { ItemStack s = getItem(i); if (s.isEmpty() || n <= 0) return ItemStack.EMPTY; ItemStack r = s.split(n); if (quem != null && s.isEmpty()) quem.setItemSlot(VAGAS[i], ItemStack.EMPTY); return r; }
        @Override public ItemStack removeItemNoUpdate(int i) { ItemStack s = getItem(i); if (quem != null) quem.setItemSlot(VAGAS[i], ItemStack.EMPTY); return s; }
        @Override public void setItem(int i, ItemStack s) { if (quem != null) quem.setItemSlot(VAGAS[i], s); }
        @Override public void setChanged() { }
        @Override public boolean stillValid(Player p) { return true; }
        @Override public void clearContent() { }
    }
}
