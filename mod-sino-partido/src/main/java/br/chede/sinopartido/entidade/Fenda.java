package br.chede.sinopartido.entidade;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.horda.Horda;
import br.chede.sinopartido.magia.Fx;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.syncher.SynchedEntityData;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.Level;

import java.util.ArrayDeque;
import java.util.Deque;

/** Rasgo no ar por onde a horda sai. Fecha quando a fila esvazia. */
public class Fenda extends Entity {
    public final Deque<TipoMonstro> fila = new ArrayDeque<>();
    public int nivel = 1;
    private int espera = 40;

    public Fenda(EntityType<?> t, Level l) { super(t, l); noPhysics = true; setNoGravity(true); }

    @Override public void tick() {
        super.tick();
        if (!(level() instanceof ServerLevel l)) return;
        if (tickCount % 5 == 0) Fx.nuvem(l, Fx.cor(0x5FF0D0), position().add(0, 1.6, 0), 5, 0.6, 0.02);
        if (--espera > 0) return;
        if (fila.isEmpty()) { Fx.onda(l, position().add(0, 1.5, 0), 0.3, 0x5FF0D0, 30); discard(); return; }
        espera = 14 + random.nextInt(14);
        Monstro m = Registros.MONSTROS.get(fila.poll()).create(l);
        if (m == null) return;
        m.moveTo(getX() + random.nextGaussian() * 0.6, getY() + 0.1, getZ() + random.nextGaussian() * 0.6, random.nextFloat() * 360, 0);
        m.definirNivel(nivel);
        m.daHorda = true;
        m.setPersistenceRequired();
        Player p = l.getNearestPlayer(this, 96);
        if (p != null && !p.isCreative()) m.setTarget(p);
        Horda.registrar(m);
        l.addFreshEntity(m);
        playSound(Registros.SOM_FENDA, 0.6f, 1.2f + random.nextFloat() * 0.3f);
    }

    @Override protected void defineSynchedData(SynchedEntityData.Builder b) { }
    @Override protected void readAdditionalSaveData(CompoundTag t) { }
    @Override protected void addAdditionalSaveData(CompoundTag t) { }
    @Override public boolean shouldBeSaved() { return false; }
    @Override public boolean shouldRenderAtSqrDistance(double d) { return d < 160 * 160; }
}
