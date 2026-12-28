package br.com.gritodepoder.entidade;

import br.com.gritodepoder.Sons;
import br.com.gritodepoder.poder.Invocacao;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.network.syncher.EntityDataAccessor;
import net.minecraft.network.syncher.EntityDataSerializers;
import net.minecraft.network.syncher.SynchedEntityData;
import net.minecraft.tags.DamageTypeTags;
import net.minecraft.tags.EntityTypeTags;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.level.Level;

import java.util.HashMap;
import java.util.Map;

/** O general se adapta: cada tipo de golpe machuca menos que da vez anterior, e no terceiro a roda gira e aquele golpe não faz mais nada. */
public class Mahoraga extends Invocado {
    private static final int GOLPES_PARA_ADAPTAR = 3;
    private static final EntityDataAccessor<Integer> VOLTAS = SynchedEntityData.defineId(Mahoraga.class, EntityDataSerializers.INT);
    private final Map<String, Integer> levados = new HashMap<>();
    /** Só no cliente: a roda gira devagar até a posição certa. */
    public float giro, giroAntes;

    public Mahoraga(EntityType<? extends Mahoraga> tipo, Level mundo) {
        super(tipo, mundo);
    }

    public int voltas() {
        return entityData.get(VOLTAS);
    }

    @Override
    protected void defineSynchedData(SynchedEntityData.Builder b) {
        super.defineSynchedData(b);
        b.define(VOLTAS, 0);
    }

    @Override
    public void tick() {
        super.tick();
        if (!level().isClientSide) return;
        giroAntes = giro;
        giro += (voltas() * 45 - giro) * 0.18F;
    }

    @Override
    protected int descansoDoSalto() {
        return 90;
    }

    @Override
    public float danoDaQueda() {
        return 14;
    }

    @Override
    public double raioDaQueda() {
        return 4;
    }

    /** A espada é feita contra maldição: em morto-vivo dói o dobro. */
    @Override
    public float dano(LivingEntity e) {
        return super.dano(e) * (e.getType().is(EntityTypeTags.UNDEAD) ? 2 : 1);
    }

    @Override
    public boolean hurt(DamageSource fonte, float quanto) {
        if (level().isClientSide || fonte.is(DamageTypeTags.BYPASSES_INVULNERABILITY)) return super.hurt(fonte, quanto);
        String golpe = fonte.getMsgId() + (fonte.getDirectEntity() == null ? "" : BuiltInRegistries.ENTITY_TYPE.getKey(fonte.getDirectEntity().getType()))
                + (fonte.getWeaponItem() == null ? "" : fonte.getWeaponItem().getItem());
        int vezes = levados.getOrDefault(golpe, 0);
        if (vezes >= GOLPES_PARA_ADAPTAR) {
            playSound(Sons.IMPACTO, 0.7F, 1.9F);
            return false;
        }
        if (!super.hurt(fonte, quanto * (1 - vezes / (float) GOLPES_PARA_ADAPTAR))) return false;
        levados.put(golpe, vezes + 1);
        if (vezes + 1 == GOLPES_PARA_ADAPTAR && isAlive()) {
            entityData.set(VOLTAS, voltas() + 1);
            heal(60);
            Invocacao.adaptar(this);
        }
        return true;
    }
}
