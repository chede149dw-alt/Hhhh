package br.com.gritodepoder.poder;

import br.com.gritodepoder.Sons;
import br.com.gritodepoder.entidade.GolpeSolto;
import br.com.gritodepoder.rede.EfeitoS2C;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.util.Mth;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;

import java.util.List;

/** Golpes de anime da versão 0.2. */
final class Novos {
    private Novos() {
    }

    // ---------------------------------------------------------------- utilidades

    static String precisaDeAlvo(ServerPlayer p, Lutador l) {
        return Mira.alguem(p, 48) == null ? "gritodepoder.sem_alvo" : null;
    }

    static String precisaDeAlvoPerto(ServerPlayer p, Lutador l) {
        return Mira.alguem(p, 7) == null ? "gritodepoder.sem_alvo" : null;
    }

    private static List<LivingEntity> gente(ServerPlayer p, Vec3 c, double raio) {
        return p.serverLevel().getEntitiesOfClass(LivingEntity.class, AABB.ofSize(c, raio * 2, raio * 2, raio * 2),
                e -> e != p && e.isAlive() && !e.isSpectator() && e.getBoundingBox().distanceToSqr(c) < raio * raio);
    }

    /** Quem está num cone à frente. {@code abre} é o cosseno da metade do ângulo. */
    private static List<LivingEntity> cone(ServerPlayer p, double longe, double abre) {
        Vec3 olho = p.getEyePosition(), dir = p.getLookAngle();
        List<LivingEntity> l = gente(p, olho, longe);
        l.removeIf(e -> {
            Vec3 d = e.getBoundingBox().getCenter().subtract(olho);
            return d.length() > 2 && d.normalize().dot(dir) < abre || !p.hasLineOfSight(e);
        });
        return l;
    }

    private static void jogar(Entity e, Vec3 v) {
        e.setDeltaMovement(v);
        e.hurtMarked = true;
    }

    private static GolpeSolto atirar(ServerPlayer p, Lutador l, GolpeSolto.Tipo tipo, double longe, double veloz, float raio, SoundEvent som, float tom) {
        Vec3 dir = p.getLookAngle();
        GolpeSolto g = new GolpeSolto(p.level(), p, tipo, p.getEyePosition().add(dir.scale(longe)).add(0, -0.2, 0), dir.scale(veloz), raio, l.forca());
        p.level().addFreshEntity(g);
        Lutadores.tocar(p, som, 2.5F, tom);
        return g;
    }

    // ---------------------------------------------------------------- energia

    static void hadouken(ServerPlayer p, Lutador l) {
        atirar(p, l, GolpeSolto.Tipo.HADOUKEN, 1.4, 1.5, 0.5F + 0.3F * l.volume, Sons.ARREMESSO, 1.5F);
    }

    static void bigBang(ServerPlayer p, Lutador l) {
        atirar(p, l, GolpeSolto.Tipo.BIG_BANG, 2.2, 1.7, 1.1F + 0.5F * l.volume, Sons.FEIXE_INICIO, 1.3F);
    }

    static void masenko(ServerPlayer p, Lutador l) {
        l.carga = 0.25F + 0.2F * l.volume;
        Lutadores.tocar(p, Sons.FEIXE_INICIO, 2.4F, 1.6F);
    }

    static void cero(ServerPlayer p, Lutador l) {
        l.carga = 0.8F + 0.2F * l.volume;
        Lutadores.tocar(p, Sons.FEIXE_INICIO, 3F, 0.7F);
    }

    static void kienzan(ServerPlayer p, Lutador l) {
        atirar(p, l, GolpeSolto.Tipo.KIENZAN, 2, 1.7, 1.3F + 0.4F * l.volume, Sons.CORTE, 1.3F);
    }

    /** O disco fatia tudo na altura dele e não para em ninguém. */
    static void disco(GolpeSolto g, ServerPlayer dono, ServerLevel mundo) {
        Vec3 v = g.getDeltaMovement(), aqui = g.position(), lado = v.cross(new Vec3(0, 1, 0)).normalize();
        double r = g.raio();
        for (LivingEntity e : Soltos.perto(mundo, aqui, r + 0.8)) {
            if (e == dono || !g.jaAcertados.add(e.getId())) continue;
            Lutadores.ferir(dono, e, 19F * g.forca);
            Lutadores.efeito(mundo, EfeitoS2C.CORTE, e.getBoundingBox().getCenter(), 3F, Poder.KIENZAN.cor);
        }
        for (double passo = 0; passo < v.length(); passo += 0.9)
            for (double k = -r; k <= r; k += 0.9) Lutadores.cratera(dono, aqui.add(v.normalize().scale(passo)).add(lado.scale(k)), 0.7);
    }

    static void claraoSolar(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        Lutadores.efeito(mundo, EfeitoS2C.CLARAO, p.getEyePosition(), Vec3.ZERO, 20F, Poder.CLARAO_SOLAR.cor, 30, p.getId());
        Lutadores.tocar(p, Sons.FEIXE_INICIO, 3F, 2F);
        for (LivingEntity e : cone(p, 22, 0.2)) {
            e.addEffect(new MobEffectInstance(MobEffects.BLINDNESS, 160, 0));
            Parados.atordoar(e, 120);
            Lutadores.efeito(mundo, EfeitoS2C.TONTO, e.position(), new Vec3(e.getBbWidth(), e.getBbHeight(), 0), 1F, Poder.CLARAO_SOLAR.cor, 120, e.getId());
        }
    }

    // ---------------------------------------------------------------- ilusão e clones

    static void tsukuyomi(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        LivingEntity e = Mira.alguem(p, 48);
        if (e == null) return;
        float forca = l.forca();
        Parados.congelar(e, 160);
        Lutadores.efeito(mundo, EfeitoS2C.TSUKUYOMI, e.position(), new Vec3(e.getBbWidth(), e.getBbHeight(), 0), 1F, Poder.TSUKUYOMI.cor, 160, e.getId());
        Lutadores.tocarEm(mundo, e.position(), Sons.DOMINIO, 2F, 1.3F);
        int[] t = {0};
        Mundo.cena(() -> {
            if (!e.isAlive() || p.hasDisconnected() || e.level() != mundo) return false;
            if (++t[0] % 20 == 0) {
                Lutadores.ferir(p, e, 4F * forca);
                Lutadores.efeito(mundo, EfeitoS2C.CORTE, e.getBoundingBox().getCenter(), 2.5F, Poder.TSUKUYOMI.cor);
                Lutadores.tocarEm(mundo, e.position(), Sons.CORTE, 1F, 0.8F);
            }
            return t[0] < 160;
        });
    }

    static void clones(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        LivingEntity e = Mira.alguem(p, 48);
        if (e == null) return;
        float forca = l.forca();
        Lutadores.tocar(p, Sons.TELEPORTE, 2F, 0.9F);
        Parados.atordoar(e, 45);
        int[] t = {0};
        Mundo.cena(() -> {
            if (!e.isAlive() || p.hasDisconnected() || e.level() != mundo) return false;
            int n = t[0]++;
            // Um clone a cada 4 ticks aparece em volta e pula no alvo; o golpe acerta 8 ticks depois.
            if (n % 4 == 0 && n < 40) {
                double g = n * 0.6;
                Vec3 de = new Vec3(Math.cos(g) * 4, 0, Math.sin(g) * 4);
                Lutadores.efeito(mundo, EfeitoS2C.CLONE, e.position().add(de), de.scale(-0.75), 1F, Poder.CLONES_DAS_SOMBRAS.cor, 14, p.getId());
            }
            if (n >= 8 && n % 4 == 0) {
                Lutadores.ferir(p, e, 4F * forca);
                Lutadores.efeito(mundo, EfeitoS2C.ESPIRAL, e.getBoundingBox().getCenter(), 1.3F, 0xFFE0A0);
                Lutadores.tocarEm(mundo, e.position(), Sons.IMPACTO, 1.2F, 1.2F);
                if (n >= 44) jogar(e, new Vec3(0, 1.1, 0));
            }
            return n < 48;
        });
    }

    // ---------------------------------------------------------------- socos

    /** Um soco só. Abre um corredor inteiro à frente. */
    static void socoSerio(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        Vec3 dir = p.getLookAngle(), olho = p.getEyePosition();
        float forca = l.forca();
        Lutadores.efeito(mundo, EfeitoS2C.SOCO, olho, dir, 48F, Poder.SOCO_SERIO.cor);
        Lutadores.tocar(p, Sons.EXPLOSAO, 6F, 0.6F);
        Lutadores.tocar(p, Sons.ONDA, 5F, 0.5F);
        double[] anda = {2};
        Mundo.cena(() -> {
            for (int i = 0; i < 6 && anda[0] < 48; i++, anda[0] += 1.6) {
                Vec3 c = olho.add(dir.scale(anda[0]));
                double r = 1.5 + anda[0] * 0.11;
                for (LivingEntity e : gente(p, c, r + 1.5)) {
                    if (!l.jaAcertados.add(-e.getId() - 1)) continue;
                    Lutadores.ferir(p, e, 70F * forca);
                    jogar(e, dir.scale(4).add(0, 0.6, 0));
                }
                if (anda[0] > 3.5) Lutadores.cratera(p, c, r);
            }
            return anda[0] < 48 && !p.hasDisconnected();
        });
    }

    /** O vento do soco: joga tudo para o alto e abre o céu. */
    static void detroitSmash(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        Vec3 frente = p.position().add(Mira.frentePlana(p).scale(5)).add(0, 1, 0);
        for (LivingEntity e : gente(p, frente, 11)) {
            Lutadores.ferir(p, e, 24F * l.forca());
            Vec3 d = e.position().subtract(p.position()).normalize();
            jogar(e, new Vec3(d.x * 1.4, 1.7, d.z * 1.4));
        }
        Mundo.arrancar(p, frente, 7, 22, 1.4);
        Lutadores.cratera(p, frente.add(0, -1, 0), 2.6);
        Lutadores.efeito(mundo, EfeitoS2C.SOCO, frente.add(0, -1, 0), new Vec3(0, 1, 0), 40F, Poder.DETROIT_SMASH.cor);
        Lutadores.efeito(mundo, EfeitoS2C.ONDA, frente, 13F, Poder.DETROIT_SMASH.cor);
        Lutadores.tocar(p, Sons.ONDA, 4F, 0.7F);
        Lutadores.tocar(p, Sons.VENTO, 4F, 0.8F);
    }

    static void kokusen(ServerPlayer p, Lutador l) {
        LivingEntity e = Mira.alguem(p, 8);
        if (e == null) return;
        Vec3 c = e.getBoundingBox().getCenter(), dir = p.getLookAngle();
        // Raio negro: às vezes o golpe sai 2,5 vezes mais forte.
        boolean perfeito = p.getRandom().nextFloat() < 0.3F;
        Lutadores.ferir(p, e, (perfeito ? 45F : 22F) * l.forca());
        jogar(e, new Vec3(dir.x * 1.8, 0.5, dir.z * 1.8));
        Lutadores.efeito(p.serverLevel(), EfeitoS2C.RAIO_NEGRO, c, dir, perfeito ? 7F : 4F, Poder.KOKUSEN.cor);
        Lutadores.tocar(p, Sons.IMPACTO, 3F, 0.6F);
        Lutadores.tocar(p, Sons.TROVAO, 2F, 1.5F);
    }

    static void diableJambe(ServerPlayer p, Lutador l) {
        Vec3 dir = p.getLookAngle(), c = p.getEyePosition().add(dir.scale(2.4));
        jogar(p, new Vec3(dir.x * 0.9, 0.35, dir.z * 0.9));
        Lutadores.efeito(p.serverLevel(), EfeitoS2C.ARCO, p.position().add(0, 1, 0), dir, 3.4F, Poder.DIABLE_JAMBE.cor);
        Lutadores.tocar(p, Sons.FOGO, 2.5F, 1.2F);
        for (LivingEntity e : gente(p, c, 3.2)) {
            Lutadores.ferir(p, e, 18F * l.forca());
            e.igniteForSeconds(7);
            jogar(e, new Vec3(dir.x * 2.1, 0.7, dir.z * 2.1));
            Lutadores.efeito(p.serverLevel(), EfeitoS2C.EXPLOSAO, e.getBoundingBox().getCenter(), 2.4F, Poder.DIABLE_JAMBE.cor);
        }
    }

    static void punhoDeFogo(ServerPlayer p, Lutador l) {
        atirar(p, l, GolpeSolto.Tipo.PUNHO, 2.5, 1.3, 1.5F + 0.6F * l.volume, Sons.FOGO, 0.7F);
    }

    /** Atravessa todo mundo e só para na parede. */
    static void punho(GolpeSolto g, ServerPlayer dono, ServerLevel mundo) {
        for (LivingEntity e : Soltos.perto(mundo, g.position(), g.raio() + 0.8)) {
            if (e == dono || !g.jaAcertados.add(e.getId())) continue;
            Lutadores.ferir(dono, e, 19F * g.forca);
            e.igniteForSeconds(8);
            Vec3 d = g.getDeltaMovement().normalize();
            jogar(e, new Vec3(d.x * 1.6, 0.4, d.z * 1.6));
        }
        if (g.tickCount % 3 == 0) Mundo.incendiar(dono, g.position().add(0, -1, 0), g.raio(), 2);
        Vec3 onde = Soltos.batida(g, dono, mundo, false);
        if (onde == null) return;
        Lutadores.cratera(dono, onde, 2.6);
        Lutadores.explodir(dono, onde, 3F, 1F);
        Mundo.incendiar(dono, onde, 5, 18);
        Lutadores.efeito(mundo, EfeitoS2C.EXPLOSAO, onde, 6F, Poder.PUNHO_DE_FOGO.cor);
        g.discard();
    }

    // ---------------------------------------------------------------- espadas

    static void santoryu(ServerPlayer p, Lutador l) {
        l.jaAcertados.clear();
        Vec3 dir = p.getLookAngle();
        Lutadores.tocar(p, Sons.CORTE, 2.5F, 0.9F);
        for (int i = -1; i <= 1; i++)
            Lutadores.efeito(p.serverLevel(), EfeitoS2C.ARCO, p.position().add(0, 1.1 + i * 0.4, 0).add(dir.scale(3)), dir, 3.2F, Poder.SANTORYU.cor, 12 + i * 3, -1);
    }

    static void avancar(ServerPlayer p, Lutador l) {
        Vec3 dir = p.getLookAngle();
        if (l.ticks <= 5) jogar(p, new Vec3(dir.x * 2, Mth.clamp(dir.y, -0.5, 0.5) + 0.05, dir.z * 2));
        p.fallDistance = 0;
        for (LivingEntity e : gente(p, p.position().add(0, 1, 0).add(dir.scale(2.5)), 3.4)) {
            if (!l.jaAcertados.add(e.getId())) continue;
            // Três espadas, três cortes de uma vez.
            Lutadores.ferir(p, e, 18F * l.forca());
            for (int i = 0; i < 3; i++) Lutadores.efeito(p.serverLevel(), EfeitoS2C.CORTE, e.getBoundingBox().getCenter().add(0, i * 0.3 - 0.3, 0), 3F, Poder.SANTORYU.cor);
        }
    }

    // ---------------------------------------------------------------- outros

    static void senbonzakura(ServerPlayer p, Lutador l) {
        LivingEntity alvo = Mira.alguem(p, 48);
        Vec3 onde = Mira.ponto(p, 32);
        GolpeSolto g = new GolpeSolto(p.level(), p, GolpeSolto.Tipo.PETALAS, p.getEyePosition(), p.getLookAngle().scale(0.7), 2.6F + l.volume, l.forca());
        g.perseguir(alvo, onde.add(0, 1, 0));
        p.level().addFreshEntity(g);
        Lutadores.tocar(p, Sons.VENTO, 2.5F, 1.5F);
    }

    static void petalas(GolpeSolto g, ServerPlayer dono, ServerLevel mundo) {
        // Quando o alvo cai, as pétalas procuram outro por perto.
        if (g.alvo == null || !g.alvo.isAlive()) for (LivingEntity e : Soltos.perto(mundo, g.position(), 14)) if (e != dono && dono.hasLineOfSight(e)) g.alvo = e;
        Vec3 para = g.alvo != null && g.alvo.isAlive() ? g.alvo.getBoundingBox().getCenter() : g.destino;
        Vec3 falta = para.subtract(g.position());
        g.setDeltaMovement(falta.length() < 0.3 ? Vec3.ZERO : falta.normalize().scale(Math.min(0.75, falta.length() * 0.3)));
        g.hasImpulse = true;
        if (g.tickCount % 7 != 0) return;
        for (LivingEntity e : Soltos.perto(mundo, g.position(), g.raio())) {
            if (e == dono) continue;
            Lutadores.ferir(dono, e, 3F * g.forca);
            Lutadores.lento(e, 2, 20);
        }
        if (g.tickCount % 14 == 0) Lutadores.tocarEm(mundo, g.position(), Sons.CORTE, 0.7F, 1.7F);
    }

    /** Troca de lugar com o alvo. */
    static void shambles(ServerPlayer p, Lutador l) {
        LivingEntity e = Mira.alguem(p, 52);
        if (e == null) return;
        ServerLevel mundo = p.serverLevel();
        Vec3 eu = p.position(), ele = e.position();
        if (!mundo.noCollision(p, p.getDimensions(p.getPose()).makeBoundingBox(ele).deflate(0.05)) && !p.isCreative()) ele = ele.add(0, 0.1, 0);
        Lutadores.efeito(mundo, EfeitoS2C.TELEPORTE, eu, 2F, Poder.SHAMBLES.cor);
        Lutadores.efeito(mundo, EfeitoS2C.TELEPORTE, ele, 2F, Poder.SHAMBLES.cor);
        if (e instanceof ServerPlayer outro) outro.connection.teleport(eu.x, eu.y, eu.z, outro.getYRot(), outro.getXRot());
        else e.teleportTo(eu.x, eu.y, eu.z);
        p.connection.teleport(ele.x, ele.y, ele.z, p.getYRot() + 180, p.getXRot());
        p.fallDistance = 0;
        Parados.atordoar(e, 30);
        Lutadores.tocarEm(mundo, eu, Sons.TELEPORTE, 1.6F, 1.2F);
        Lutadores.tocarEm(mundo, ele, Sons.TELEPORTE, 1.6F, 0.9F);
    }

    static void plusUltra(ServerPlayer p, Lutador l) {
        p.heal(12);
        l.ki = Math.min(Lutador.KI_MAX, l.ki + 60);
        l.sujo = true;
        for (MobEffectInstance e : List.copyOf(p.getActiveEffects())) if (!e.getEffect().value().isBeneficial()) p.removeEffect(e.getEffect());
        p.addEffect(new MobEffectInstance(MobEffects.REGENERATION, 200, 1));
        p.addEffect(new MobEffectInstance(MobEffects.ABSORPTION, 600, 1));
        p.addEffect(new MobEffectInstance(MobEffects.DAMAGE_BOOST, 400, 0));
        Lutadores.efeito(p.serverLevel(), EfeitoS2C.TRANSFORMACAO, p.position(), 5F, Poder.PLUS_ULTRA.cor);
        Lutadores.tocar(p, Sons.TRANSFORMAR, 2F, 1.6F);
    }

    static void azul(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        Vec3 c = Mira.ponto(p, 32).add(0, 2, 0);
        float forca = l.forca();
        Lutadores.efeito(mundo, EfeitoS2C.AZUL, c, Vec3.ZERO, 14F, Poder.TECNICA_AZUL.cor, 50, -1);
        Lutadores.tocarEm(mundo, c, Sons.VAZIO, 3F, 1.3F);
        int[] t = {0};
        Mundo.cena(() -> {
            if (p.hasDisconnected()) return false;
            boolean fim = ++t[0] >= 50;
            for (Entity e : mundo.getEntities(p, AABB.ofSize(c, 28, 28, 28))) {
                if (e.isSpectator() || e instanceof GolpeSolto) continue;
                Vec3 d = c.subtract(e.getBoundingBox().getCenter());
                double longe = d.length();
                if (longe > 14) continue;
                jogar(e, longe < 1 ? d.scale(0.4) : d.scale((0.35 + 0.5 * (1 - longe / 14)) / longe).add(0, 0.05, 0));
                e.fallDistance = 0;
                if (!(e instanceof LivingEntity vivo) || !vivo.isAlive()) continue;
                if (longe < 4 && t[0] % 10 == 0) Lutadores.ferir(p, vivo, 3.5F * forca);
                if (fim && longe < 6) Lutadores.ferir(p, vivo, 14F * forca);
            }
            if (t[0] % 6 == 0) Mundo.arrancar(p, c.add(0, -2, 0), 8, 2, 0.8);
            if (!fim) return true;
            Lutadores.cratera(p, c, 3);
            Lutadores.explodir(p, c, 2.5F, 1F);
            Lutadores.efeito(mundo, EfeitoS2C.EXPLOSAO, c, 6F, Poder.TECNICA_AZUL.cor);
            return false;
        });
    }

    static void poDeDiamante(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        Vec3 dir = p.getLookAngle();
        Lutadores.efeito(mundo, EfeitoS2C.SOCO, p.getEyePosition(), dir, 18F, Poder.PO_DE_DIAMANTE.cor);
        Lutadores.tocar(p, Sons.GELO, 3F, 1.3F);
        for (LivingEntity e : cone(p, 18, 0.8)) {
            Lutadores.ferir(p, e, 13F * l.forca());
            if (!e.isAlive()) continue;
            Parados.congelar(e, 80);
            e.clearFire();
            Lutadores.efeito(mundo, EfeitoS2C.GELO, e.position(), new Vec3(e.getBbWidth(), e.getBbHeight(), 0), 1F, Poder.PO_DE_DIAMANTE.cor, 80, e.getId());
        }
    }
}
