package br.com.gritodepoder.entidade;

import br.com.gritodepoder.GritoDePoder;
import br.com.gritodepoder.poder.Soltos;
import net.minecraft.network.syncher.EntityDataAccessor;
import net.minecraft.network.syncher.EntityDataSerializers;
import net.minecraft.network.syncher.SynchedEntityData;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.util.Mth;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.projectile.Projectile;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.Vec3;

import java.util.ArrayDeque;
import java.util.Deque;
import java.util.HashSet;
import java.util.Set;

/** Golpe que já saiu da mão e segue sozinho pelo mundo. O que cada um faz está em {@link Soltos}. */
public class GolpeSolto extends Projectile {
    public enum Tipo {
        GENKI_DAMA(160, 0), METEORO(120, 14), FOGO(80, 8), DRAGAO(140, 26), TORNADO(160, 0), GETSUGA(34, 0), GETSUGA_PRETO(40, 0), VAZIO(64, 0),
        HADOUKEN(50, 8), KIENZAN(50, 5), BIG_BANG(60, 8), PETALAS(20 * 9, 0), PUNHO(40, 14), BIJUU(80, 6),
        DRAGAO_NEGRO(140, 30), FENIX(44, 14), LEIGAN(40, 9), EXCALIBUR(34, 0), CARDUME(20 * 9, 0),
        ESCUDO(20 * 10, 0), REDOMA(20 * 12, 0), CRISTAL(20 * 14, 0), NUVEM(20 * 25, 0), ABISMO(20 * 11, 0);

        /** Ticks até sumir sozinho. */
        public final int vida;
        /** Quantas posições antigas o cliente guarda para desenhar cauda ou corpo. */
        final int memoria;

        Tipo(int vida, int memoria) {
            this.vida = vida;
            this.memoria = memoria;
        }

        private static final Tipo[] TODOS = values();
    }

    private static final EntityDataAccessor<Float> RAIO = SynchedEntityData.defineId(GolpeSolto.class, EntityDataSerializers.FLOAT);
    private static final EntityDataAccessor<Integer> TIPO = SynchedEntityData.defineId(GolpeSolto.class, EntityDataSerializers.INT);

    public float forca = 1F;
    public LivingEntity alvo;
    public Vec3 destino;
    public int ultimoAviso = -9;
    public final Set<Integer> jaAcertados = new HashSet<>();
    /** Só no cliente: por onde passou, do mais antigo ao mais novo. */
    public final Deque<Vec3> rastro = new ArrayDeque<>();

    public GolpeSolto(EntityType<? extends GolpeSolto> tipo, Level mundo) {
        super(tipo, mundo);
        noPhysics = true;
    }

    public GolpeSolto(Level mundo, LivingEntity dono, Tipo tipo, Vec3 pos, Vec3 velocidade, float raio, float forca) {
        this(GritoDePoder.GOLPE, mundo);
        setOwner(dono);
        setPos(pos);
        setDeltaMovement(velocidade);
        entityData.set(RAIO, raio);
        entityData.set(TIPO, tipo.ordinal());
        this.forca = forca;
    }

    public void perseguir(LivingEntity quem, Vec3 onde) {
        alvo = quem;
        destino = onde;
    }

    public float raio() {
        return entityData.get(RAIO);
    }

    public Tipo tipo() {
        return Tipo.TODOS[Mth.clamp(entityData.get(TIPO), 0, Tipo.TODOS.length - 1)];
    }

    @Override
    protected void defineSynchedData(SynchedEntityData.Builder b) {
        b.define(RAIO, 1F);
        b.define(TIPO, 0);
    }

    @Override
    public void tick() {
        super.tick();
        if (level().isClientSide) {
            rastro.addLast(position());
            while (rastro.size() > tipo().memoria + 1) rastro.removeFirst();
        } else {
            // Sem dono (saiu do jogo) ou velho demais: some sem fazer nada.
            if (!(getOwner() instanceof ServerPlayer dono) || dono.level() != level() || tickCount > tipo().vida) {
                discard();
                return;
            }
            Soltos.tick(this, dono);
            if (isRemoved()) return;
        }
        setPos(position().add(getDeltaMovement()));
    }

    @Override
    public boolean shouldRenderAtSqrDistance(double d) {
        return d < 200 * 200;
    }

    /** Um golpe não sobrevive a fechar o mundo: ninguém quer entrar e levar uma Genki Dama antiga. */
    @Override
    public boolean shouldBeSaved() {
        return false;
    }

    @Override
    public boolean isPickable() {
        return false;
    }

    @Override
    public boolean hurt(DamageSource fonte, float dano) {
        return false;
    }

    @Override
    protected boolean canHitEntity(Entity e) {
        return false;
    }
}
