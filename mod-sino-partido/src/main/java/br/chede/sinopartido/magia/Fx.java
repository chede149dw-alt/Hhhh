package br.chede.sinopartido.magia;

import br.chede.sinopartido.Registros;
import net.minecraft.core.particles.ColorParticleOption;
import net.minecraft.core.particles.ParticleOptions;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.phys.Vec3;

/** Desenhos de partículas usados por magias, golpes e avisos de ataque. */
public final class Fx {
    private Fx() {}

    public static ParticleOptions cor(int rgb) { return ColorParticleOption.create(Registros.BRILHO, 0xFF000000 | rgb); }

    /** Envia uma partícula com velocidade exata (contagem 0). */
    public static void uma(ServerLevel l, ParticleOptions p, Vec3 o, Vec3 vel) {
        for (ServerPlayer j : l.players()) l.sendParticles(j, p, true, o.x, o.y, o.z, 0, vel.x, vel.y, vel.z, 1);
    }

    public static void nuvem(ServerLevel l, ParticleOptions p, Vec3 o, int n, double raio, double vel) {
        for (ServerPlayer j : l.players()) l.sendParticles(j, p, true, o.x, o.y, o.z, n, raio, raio, raio, vel);
    }

    public static void anel(ServerLevel l, Vec3 c, double r, int cor, int n) {
        ParticleOptions p = cor(cor);
        for (int i = 0; i < n; i++) {
            double a = i * Math.PI * 2 / n;
            uma(l, p, c.add(Math.cos(a) * r, 0, Math.sin(a) * r), new Vec3(0, 0.02, 0));
        }
    }

    /** Anel que se expande a partir do centro. */
    public static void onda(ServerLevel l, Vec3 c, double vel, int cor, int n) {
        ParticleOptions p = cor(cor);
        for (int i = 0; i < n; i++) {
            double a = i * Math.PI * 2 / n;
            uma(l, p, c.add(Math.cos(a) * 0.4, 0, Math.sin(a) * 0.4), new Vec3(Math.cos(a) * vel, 0.01, Math.sin(a) * vel));
        }
    }

    public static void coluna(ServerLevel l, Vec3 c, double alt, int cor, int n) {
        ParticleOptions p = cor(cor);
        for (int i = 0; i < n; i++) {
            double a = i * 0.7, y = alt * i / n;
            uma(l, p, c.add(Math.cos(a) * 0.8, y, Math.sin(a) * 0.8), new Vec3(0, 0.05, 0));
        }
    }

    public static void linha(ServerLevel l, Vec3 a, Vec3 b, int cor, int n) {
        ParticleOptions p = cor(cor);
        for (int i = 0; i <= n; i++) uma(l, p, a.lerp(b, i / (double) n), Vec3.ZERO);
    }

    /** Arco de corte à frente do olhar. */
    public static void corte(ServerLevel l, Vec3 olho, Vec3 dir, double r, double abre, double inclina, int cor) {
        ParticleOptions p = cor(cor);
        Vec3 f = new Vec3(dir.x, 0, dir.z).normalize();
        Vec3 lado = new Vec3(-f.z, 0, f.x);
        for (int i = 0; i <= 26; i++) {
            double t = (i / 26.0 - 0.5) * 2, a = t * abre;
            Vec3 d = f.scale(Math.cos(a)).add(lado.scale(Math.sin(a)));
            for (double k = 0.8; k <= 1.0; k += 0.1) uma(l, p, olho.add(d.scale(r * k)).add(0, -0.5 + t * inclina, 0), d.scale(0.03));
        }
    }
}
