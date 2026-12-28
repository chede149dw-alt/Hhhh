package br.com.gritodepoder.poder;

import br.com.gritodepoder.Sons;
import br.com.gritodepoder.entidade.GolpeSolto;
import br.com.gritodepoder.rede.EfeitoS2C;
import net.minecraft.core.BlockPos;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.phys.Vec3;

import java.util.HashSet;
import java.util.Set;

/** Um golpe para cada constelação, mais forte para quem está com a armadura dela, e a Última Estrela. */
public final class Signos {
    /** Última Estrela: ticks subindo e quanto tempo a estrela nova fica no céu depois. */
    public static final int SOBE = 130, FICA = 240;

    private Signos() {
    }

    private static float forca(Lutador l, Poder armadura) {
        return l.forca() * (l.com(armadura) ? 1.5F : 1);
    }

    private static void som(ServerLevel m, Vec3 c, SoundEvent s, float volume, float tom) {
        Lutadores.tocarEm(m, c, s, volume, tom);
    }

    private static void efeito(ServerPlayer p, byte tipo, Vec3 c, Vec3 dir, double tam, Poder q, int dura) {
        Lutadores.efeito(p.serverLevel(), tipo, c, dir, (float) tam, q.cor, dura, p.getId());
    }

    /** Roda {@code passo} por alguns ticks, enquanto o dono estiver neste mundo. */
    private static void cena(ServerPlayer p, int dura, java.util.function.IntConsumer passo) {
        ServerLevel mundo = p.serverLevel();
        int[] t = {0};
        Mundo.cena(() -> {
            if (p.hasDisconnected() || p.level() != mundo) return false;
            passo.accept(t[0]);
            return ++t[0] < dura;
        });
    }

    private static Vec3 chao(ServerPlayer p, Vec3 c) {
        BlockPos b = Mundo.chao(p.serverLevel(), c.x, c.y + 1, c.z, 4, 10);
        return b == null ? c : new Vec3(c.x, b.getY() + 1, c.z);
    }

    // ---------------------------------------------------------------- fogo

    static void chifrada(ServerPlayer p, Lutador l) {
        l.jaAcertados.clear();
        efeito(p, EfeitoS2C.INVESTIDA, p.position(), Mira.frentePlana(p), 2.4, Poder.CHIFRADA_SOLAR, 16);
        Lutadores.tocar(p, Sons.FOGO, 2.5F, 0.9F);
        Lutadores.tocar(p, Sons.TERRA, 2F, 1.2F);
    }

    static void correndo(ServerPlayer p, Lutador l) {
        Vec3 f = Mira.frentePlana(p);
        if (l.ticks <= 12) Novos.jogar(p, new Vec3(f.x * 1.6, Math.min(0.1, p.getDeltaMovement().y), f.z * 1.6));
        p.fallDistance = 0;
        for (LivingEntity e : Novos.gente(p, p.position().add(f.scale(2.4)).add(0, 1, 0), 3.2)) {
            if (!l.jaAcertados.add(e.getId())) continue;
            Lutadores.ferir(p, e, 24F * forca(l, Poder.ARMADURA_ARIES));
            e.igniteForSeconds(6);
            Novos.jogar(e, new Vec3(f.x * 2.2, 0.9, f.z * 2.2));
            Lutadores.efeito(p.serverLevel(), EfeitoS2C.EXPLOSAO, e.getBoundingBox().getCenter(), 3.5F, Poder.CHIFRADA_SOLAR.cor);
            som(p.serverLevel(), e.position(), Sons.IMPACTO, 3F, 0.7F);
        }
    }

    static void rugido(ServerPlayer p, Lutador l) {
        Vec3 dir = p.getLookAngle();
        efeito(p, EfeitoS2C.RUGIDO, p.getEyePosition(), dir, 18, Poder.RUGIDO_DO_MEIO_DIA, 30);
        Lutadores.tocar(p, Sons.HAKI, 4F, 0.6F);
        Lutadores.tocar(p, Sons.ONDA, 4F, 0.7F);
        for (LivingEntity e : Novos.cone(p, 18, 0.55)) {
            Lutadores.ferir(p, e, 22F * forca(l, Poder.ARMADURA_LEAO));
            Novos.jogar(e, new Vec3(dir.x * 2.3, 0.6, dir.z * 2.3));
            Parados.atordoar(e, 50);
            e.addEffect(new MobEffectInstance(MobEffects.WEAKNESS, 160, 1));
        }
        Mundo.arrancar(p, p.position().add(Mira.frentePlana(p).scale(5)), 5, 16, 0.9);
    }

    /** Uma flecha atravessa tudo; onde ela para, o céu manda as outras. */
    static void flecha(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        float forca = forca(l, Poder.ARMADURA_SAGITARIO);
        Vec3 de = p.getEyePosition().add(p.getLookAngle()).add(0, -0.2, 0), ate = Mira.bloco(p, 64).getLocation();
        Lutadores.efeito(mundo, EfeitoS2C.FEIXE, de, ate.subtract(de), 0.7F, Poder.FLECHA_DO_INFINITO.cor, 14, -1);
        var acertou = Estrelas.naLinha(p, de, ate, 1.2);
        for (LivingEntity e : acertou) Lutadores.ferir(p, e, 20F * forca);
        Lutadores.tocar(p, Sons.ARREMESSO, 3F, 1.6F);
        Lutadores.tocar(p, Sons.PERFURAR, 2F, 1.3F);
        // As outras caem em cima do primeiro que ela atravessou.
        Vec3 c = chao(p, acertou.stream().min(java.util.Comparator.comparingDouble(e -> e.distanceToSqr(p))).map(LivingEntity::position).orElse(ate));
        efeito(p, EfeitoS2C.CHUVA, c, Vec3.ZERO, 7, Poder.FLECHA_DO_INFINITO, 62);
        cena(p, 60, t -> {
            if (t < 14 || t % 5 != 0) return;
            for (LivingEntity e : Novos.gente(p, c.add(0, 1, 0), 7)) Lutadores.ferir(p, e, 4.5F * forca);
            som(mundo, c, Sons.IMPACTO, 1.4F, 1.7F);
        });
    }

    // ---------------------------------------------------------------- terra

    static void manada(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        float forca = forca(l, Poder.ARMADURA_TOURO);
        Vec3 f = Mira.frentePlana(p), ini = p.position();
        efeito(p, EfeitoS2C.MANADA, ini, f, 34, Poder.ESTOURO_DA_MANADA, 40);
        Set<Integer> foi = new HashSet<>();
        cena(p, 40, t -> {
            Vec3 c = chao(p, ini.add(f.scale(1 + t * 0.85)));
            for (LivingEntity e : Novos.gente(p, c.add(0, 1.2, 0), 4.5)) {
                if (!foi.add(e.getId())) continue;
                Lutadores.ferir(p, e, 27F * forca);
                Novos.jogar(e, new Vec3(f.x * 1.5, 0.85, f.z * 1.5));
            }
            if (t % 4 == 0) Mundo.arrancar(p, c, 3, 5, 0.6);
            if (t % 5 == 0) som(mundo, c, Sons.TERREMOTO, 2F, 1.3F);
        });
    }

    static void jardim(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        float forca = forca(l, Poder.ARMADURA_VIRGEM);
        Vec3 c = chao(p, Mira.ponto(p, 24));
        efeito(p, EfeitoS2C.JARDIM, c, Vec3.ZERO, 8, Poder.JARDIM_DE_LUZ, 160);
        som(mundo, c, Sons.CONJURAR, 3F, 1.6F);
        cena(p, 160, t -> {
            if (t % 10 != 5) return;
            for (LivingEntity e : Novos.gente(p, c.add(0, 1, 0), 8)) {
                Lutadores.ferir(p, e, 3.2F * forca);
                Lutadores.lento(e, 3, 25);
            }
            if (p.position().distanceTo(c) < 8) p.heal(1.5F);
        });
    }

    static void salto(ServerPlayer p, Lutador l) {
        Vec3 f = Mira.frentePlana(p);
        l.jaAcertados.clear();
        Novos.jogar(p, new Vec3(f.x * 0.85, 1.5, f.z * 0.85));
        Lutadores.efeito(p.serverLevel(), EfeitoS2C.POEIRA, p.position(), 3F, Poder.SALTO_DA_MONTANHA.cor);
        Lutadores.tocar(p, Sons.TERRA, 2.5F, 1.1F);
    }

    static void caindo(ServerPlayer p, Lutador l) {
        p.fallDistance = 0;
        if (l.ticks == 16) Novos.jogar(p, new Vec3(p.getDeltaMovement().x, -2.2, p.getDeltaMovement().z));
        // -1 marca que já bateu no chão.
        if (l.ticks < 8 || !(p.onGround() || l.ticks == 44) || !l.jaAcertados.add(-1)) return;
        float forca = forca(l, Poder.ARMADURA_CAPRICORNIO);
        Vec3 c = p.position();
        efeito(p, EfeitoS2C.PICOS, c, Vec3.ZERO, 8, Poder.SALTO_DA_MONTANHA, 34);
        Lutadores.efeito(p.serverLevel(), EfeitoS2C.ONDA, c.add(0, 0.4, 0), 9F, Poder.SALTO_DA_MONTANHA.cor);
        for (LivingEntity e : Novos.gente(p, c.add(0, 1, 0), 8)) {
            Lutadores.ferir(p, e, 30F * forca);
            Novos.jogar(e, new Vec3(0, 1.1, 0));
        }
        Mundo.arrancar(p, c, 7, 26, 1.2);
        Lutadores.tocar(p, Sons.TERREMOTO, 4F, 0.8F);
        Lutadores.tocar(p, Sons.EXPLOSAO, 3F, 0.8F);
    }

    // ---------------------------------------------------------------- ar

    /** De onde cada espelho atira. O desenho usa a mesma conta. */
    public static Vec3 espelho(Vec3 c, int i) {
        double g = i * Math.PI / 4;
        return c.add(Math.cos(g) * 5, 0.8 + (i % 2) * 1.8, Math.sin(g) * 5);
    }

    static void espelho(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        LivingEntity e = Mira.alguem(p, 40);
        if (e == null) return;
        float forca = forca(l, Poder.ARMADURA_GEMEOS);
        Vec3 c = e.getBoundingBox().getCenter();
        efeito(p, EfeitoS2C.ESPELHO, c, Vec3.ZERO, 5, Poder.ESPELHO_PARTIDO, 66);
        Parados.atordoar(e, 66);
        som(mundo, c, Sons.GELO, 2F, 1.9F);
        cena(p, 61, t -> {
            if (!e.isAlive()) return;
            Vec3 m = e.getBoundingBox().getCenter();
            if (t >= 12 && t < 56 && t % 4 == 0) {
                // A luz entra por um espelho, acerta e sai pelo da frente.
                Vec3 de = espelho(c, t / 4 * 3 % 8);
                Lutadores.efeito(mundo, EfeitoS2C.FEIXE, de, m.subtract(de), 0.22F, Poder.ESPELHO_PARTIDO.cor, 8, -1);
                Lutadores.ferir(p, e, 3.6F * forca);
                som(mundo, m, Sons.PERFURAR, 0.8F, 1.9F);
            }
            if (t == 60) {
                Lutadores.ferir(p, e, 14F * forca);
                Lutadores.efeito(mundo, EfeitoS2C.ONDA, c, 6F, Poder.ESPELHO_PARTIDO.cor);
                som(mundo, c, Sons.GELO, 3F, 1.2F);
            }
        });
    }

    static void peso(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        float forca = forca(l, Poder.ARMADURA_LIBRA);
        LivingEntity alvo = Mira.alguem(p, 36);
        Vec3 c = chao(p, alvo == null ? Mira.ponto(p, 32) : alvo.position());
        efeito(p, EfeitoS2C.BALANCA, c, Vec3.ZERO, 5, Poder.PESO_DO_MUNDO, 46);
        som(mundo, c, Sons.VAZIO, 3F, 0.7F);
        cena(p, 23, t -> {
            if (t < 20) for (LivingEntity e : Novos.gente(p, c.add(0, 1, 0), 5)) Lutadores.lento(e, 5, 10);
            if (t != 22) return;
            for (LivingEntity e : Novos.gente(p, c.add(0, 1, 0), 6)) {
                Lutadores.ferir(p, e, 42F * forca);
                Parados.atordoar(e, 50);
            }
            Mundo.arrancar(p, c, 6, 20, 0.9);
            Lutadores.cratera(p, c, 2.4);
            Lutadores.efeito(mundo, EfeitoS2C.ONDA, c.add(0, 0.4, 0), 9F, Poder.PESO_DO_MUNDO.cor);
            som(mundo, c, Sons.EXPLOSAO, 4F, 0.6F);
        });
    }

    static void rio(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        float forca = forca(l, Poder.ARMADURA_AQUARIO);
        Vec3 dir = p.getLookAngle(), de = p.getEyePosition().add(dir).add(0, -0.4, 0);
        efeito(p, EfeitoS2C.RIO, de, dir, 30, Poder.RIO_DE_ESTRELAS, 56);
        Lutadores.tocar(p, Sons.AGUA, 3F, 1.4F);
        cena(p, 48, t -> {
            if (t % 5 != 4) return;
            Vec3 ate = de.add(dir.scale(Math.min(30, t * 1.8)));
            for (LivingEntity e : Estrelas.naLinha(p, de, ate, 3)) {
                Lutadores.ferir(p, e, 4.2F * forca);
                e.clearFire();
                Novos.jogar(e, dir.scale(0.9).add(0, 0.15, 0));
            }
            som(mundo, de, Sons.AGUA, 1.2F, 1.7F);
        });
    }

    // ---------------------------------------------------------------- água

    static void mare(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        float forca = forca(l, Poder.ARMADURA_CANCER);
        Vec3 f = Mira.frentePlana(p), ini = p.position(), lado = new Vec3(-f.z, 0, f.x);
        efeito(p, EfeitoS2C.MARE, ini, f, 26, Poder.MARE_DE_PRATA, 36);
        Lutadores.tocar(p, Sons.AGUA, 4F, 0.8F);
        p.heal(8);
        p.clearFire();
        Set<Integer> foi = new HashSet<>();
        cena(p, 32, t -> {
            Vec3 c = ini.add(f.scale(1.5 + t * 0.8));
            for (LivingEntity e : Novos.gente(p, c.add(0, 1.5, 0), 8)) {
                Vec3 d = e.position().subtract(c);
                if (Math.abs(d.dot(f)) > 1.8 || Math.abs(d.dot(lado)) > 7) continue;
                if (foi.add(e.getId())) Lutadores.ferir(p, e, 20F * forca);
                e.clearFire();
                Novos.jogar(e, new Vec3(f.x * 1.1, 0.3, f.z * 1.1));
            }
        });
    }

    static void ferrao(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        LivingEntity e = Mira.alguem(p, 36);
        if (e == null) return;
        float forca = forca(l, Poder.ARMADURA_ESCORPIAO);
        Vec3 c = e.position(), d = c.subtract(p.position());
        efeito(p, EfeitoS2C.FERRAO, c, new Vec3(d.x, 0, d.z).normalize(), 2 + e.getBbHeight(), Poder.FERRAO_DO_CREPUSCULO, 30);
        Parados.atordoar(e, 30);
        som(mundo, c, Sons.TERRA, 2F, 1.5F);
        cena(p, 14, t -> {
            if (t != 13 || !e.isAlive()) return;
            Lutadores.ferir(p, e, 32F * forca);
            e.addEffect(new MobEffectInstance(MobEffects.POISON, 200, 2));
            Lutadores.lento(e, 2, 160);
            Lutadores.efeito(mundo, EfeitoS2C.EXPLOSAO, e.getBoundingBox().getCenter(), 3F, Poder.FERRAO_DO_CREPUSCULO.cor);
            som(mundo, c, Sons.PERFURAR, 3F, 0.7F);
        });
    }

    static void cardume(ServerPlayer p, Lutador l) {
        GolpeSolto g = new GolpeSolto(p.level(), p, GolpeSolto.Tipo.CARDUME, p.getEyePosition(), p.getLookAngle().scale(0.7), 2.8F + l.volume, forca(l, Poder.ARMADURA_PEIXES) * 1.25F);
        g.perseguir(Mira.alguem(p, 48), Mira.ponto(p, 32).add(0, 1, 0));
        p.level().addFreshEntity(g);
        Lutadores.tocar(p, Sons.AGUA, 2.5F, 1.8F);
    }

    // ---------------------------------------------------------------- sacrifício

    static String precisaDeAlvoJunto(ServerPlayer p, Lutador l) {
        return Mira.alguem(p, 14) == null ? "gritodepoder.sem_alvo" : null;
    }

    /** Altura a que os dois chegam, sem passar do teto do mundo. */
    private static double altura(ServerPlayer p) {
        return Math.clamp(p.serverLevel().getMaxBuildHeight() - 8 - p.getY(), 4, 70);
    }

    /** Você e o alvo viram dois cometas em volta da mesma estrela, sobem e acabam juntos. Uma estrela nova fica no céu. */
    static void ultimaEstrela(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        LivingEntity e = Mira.alguem(p, 14);
        if (e == null) return;
        Vec3 volta = p.position(), ini = volta.lerp(e.position(), 0.5);
        double alto = altura(p);
        // Grande demais para carregar: a estrela sobe só com você e explode perto dele.
        boolean leva = e.getBbWidth() < 4 && e.getBbHeight() < 6;
        double sobe = leva ? alto : Math.min(alto, e.getBbHeight() * 0.7);
        Lutadores.efeito(mundo, EfeitoS2C.ULTIMA, ini, new Vec3(sobe, SOBE, 0), 1.7F, Poder.ULTIMA_ESTRELA.cor, SOBE + FICA, -1);
        Lutadores.tocar(p, Sons.CONJURAR, 4F, 0.5F);
        if (leva) Parados.atordoar(e, SOBE + 10);
        int[] t = {0};
        Mundo.cena(() -> {
            boolean acabou = p.hasDisconnected() || !p.isAlive() || p.level() != mundo || !e.isAlive() || e.level() != mundo;
            if (acabou) {
                // O outro caiu ou fugiu antes: quem chamou desce devagar, vivo.
                if (!p.hasDisconnected()) p.addEffect(new MobEffectInstance(MobEffects.SLOW_FALLING, 600, 0));
                return false;
            }
            int n = ++t[0];
            Vec3 c = centro(ini, sobe, n);
            levar(p, cometa(c, n, 0));
            if (leva) levar(e, cometa(c, n, 1).add(0, -e.getBbHeight() * 0.5, 0));
            if (n % 20 == 0) som(mundo, c, Sons.AURA, 3F, 0.8F + n * 0.006F);
            if (n < SOBE) return true;
            Lutadores.efeito(mundo, EfeitoS2C.EXPLOSAO, c, 24F, Poder.ULTIMA_ESTRELA.cor);
            som(mundo, c, Sons.EXPLOSAO, 10F, 0.5F);
            som(mundo, volta, Sons.TROVAO, 4F, 0.5F);
            for (LivingEntity x : Novos.gente(p, c, 12)) if (x != e) Lutadores.ferir(p, x, 60F);
            Lutadores.ferir(p, e, 500F);
            // Volta ao lugar de onde saiu, para as coisas dele caírem no chão e não do céu.
            p.connection.teleport(volta.x, volta.y, volta.z, p.getYRot(), p.getXRot());
            p.setDeltaMovement(Vec3.ZERO);
            p.fallDistance = 0;
            if (!p.isCreative()) p.hurt(mundo.damageSources().magic(), 100000F);
            return false;
        });
    }

    /** Centro da estrela no tick n: demora a sair do chão e depois dispara. */
    public static Vec3 centro(Vec3 ini, double alto, double n) {
        double f = Math.clamp((n - 24) / (SOBE - 24), 0, 1);
        return ini.add(0, 1.2 + alto * f * f, 0);
    }

    public static Vec3 cometa(Vec3 c, double n, int qual) {
        double g = n * (0.08 + n * 0.0012) + qual * Math.PI, r = 1.9;
        return c.add(Math.cos(g) * r, 0, Math.sin(g) * r);
    }

    private static void levar(LivingEntity e, Vec3 onde) {
        Vec3 d = onde.subtract(e.position());
        Novos.jogar(e, d.length() > 3 ? d.normalize().scale(3) : d);
        e.fallDistance = 0;
    }
}
