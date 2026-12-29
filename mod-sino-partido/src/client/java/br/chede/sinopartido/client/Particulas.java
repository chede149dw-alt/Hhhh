package br.chede.sinopartido.client;

import net.fabricmc.fabric.api.client.particle.v1.FabricSpriteProvider;
import net.minecraft.client.multiplayer.ClientLevel;
import net.minecraft.client.particle.*;
import net.minecraft.core.particles.ColorParticleOption;
import net.minecraft.core.particles.SimpleParticleType;

public final class Particulas {
    private Particulas() {}

    static class Luz extends TextureSheetParticle {
        private final float tam;
        Luz(ClientLevel l, double x, double y, double z, double vx, double vy, double vz, float tam, int vida) {
            super(l, x, y, z); xd = vx; yd = vy; zd = vz; this.tam = tam; quadSize = tam; lifetime = vida; friction = .9f; hasPhysics = false; gravity = 0;
        }
        @Override public ParticleRenderType getRenderType() { return ParticleRenderType.PARTICLE_SHEET_TRANSLUCENT; }
        @Override public int getLightColor(float f) { return 0xF000F0; }
        @Override public float getQuadSize(float parc) { float k = (age + parc) / lifetime; return tam * (1 - k * k); }
        @Override public void tick() { super.tick(); alpha = 1 - (age / (float) lifetime) * .6f; }
    }

    public static class Brilho implements ParticleProvider<ColorParticleOption> {
        private final FabricSpriteProvider s; public Brilho(FabricSpriteProvider s) { this.s = s; }
        @Override public Particle createParticle(ColorParticleOption o, ClientLevel l, double x, double y, double z, double vx, double vy, double vz) {
            Luz p = new Luz(l, x, y, z, vx, vy, vz, .13f + l.random.nextFloat() * .07f, 9 + l.random.nextInt(9));
            float k = .85f + l.random.nextFloat() * .3f; p.setColor(Math.min(1, o.getRed() * k), Math.min(1, o.getGreen() * k), Math.min(1, o.getBlue() * k)); p.pickSprite(s); return p;
        }
    }

    public static class Runa implements ParticleProvider<SimpleParticleType> {
        private final FabricSpriteProvider s; public Runa(FabricSpriteProvider s) { this.s = s; }
        @Override public Particle createParticle(SimpleParticleType o, ClientLevel l, double x, double y, double z, double vx, double vy, double vz) {
            Luz p = new Luz(l, x, y, z, vx * .5, .05, vz * .5, .16f, 22 + l.random.nextInt(10)); p.setColor(1f, .93f, .65f); p.pickSprite(s); return p;
        }
    }
}
