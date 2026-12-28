package br.com.gritodepoder.poder;

import br.com.gritodepoder.Sons;
import br.com.gritodepoder.entidade.GolpeSolto;
import br.com.gritodepoder.rede.EfeitoS2C;
import net.minecraft.core.BlockPos;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.util.Mth;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.LightningBolt;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.level.levelgen.Heightmap;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;

/**
 * Magias: difíceis de falar e muito mais fortes. O jogador diz os versos na ordem; a cada verso o feitiço cresce.
 * O microfone pode perder um verso no meio, então pular um é aceito. Demorar demais entre dois desfaz tudo, sem gastar ki.
 */
final class Feiticos {
    private static final int PACIENCIA = 20 * 9;
    static final double RAIO_ABISMO = 34;

    private Feiticos() {
    }

    static void verso(ServerPlayer p, Lutador l, Poder poder, int n) {
        if (!poder.feitico() || l.poder != poder || l.fase != Fase.CARREGANDO || n <= l.versos || n > l.versos + 2) return;
        l.versos = n;
        l.semVerso = 0;
        Lutadores.tocar(p, Sons.CONJURAR, 1.4F, 0.6F + 0.15F * n);
        Lutadores.efeito(p.serverLevel(), EfeitoS2C.ONDA, p.position().add(0, 0.9, 0), 2.5F + n, poder.cor);
    }

    /** O último verso, que é o nome do feitiço. */
    static void ultimo(ServerPlayer p, Lutador l, Poder poder) {
        if (l.poder != poder || l.fase != Fase.CARREGANDO) return;
        if (l.versos < Poder.VERSOS - 2 && !p.hasPermissions(2)) return;
        // Com cheats o feitiço pula direto para o fim, mas só quando ninguém começou a recitar.
        if (l.versos > 1 && l.versos < Poder.VERSOS - 2) return;
        l.versos = Poder.VERSOS;
        l.soltarLogo = true;
    }

    static void tick(ServerPlayer p, Lutador l) {
        if (l.fase == Fase.SOLTANDO) {
            if (--l.restante <= 0) l.parar();
            return;
        }
        float alvo = l.versos / (float) Poder.VERSOS;
        l.carga += (alvo - l.carga) * 0.12F;
        Lutadores.lento(p, 3, 4);
        if (l.soltarLogo && l.ticks >= 16) {
            Lutadores.pagar(p, l, l.poder, l.poder.custo);
            Poder f = l.poder;
            l.mudarFase(Fase.SOLTANDO, 24);
            if (f == Poder.TROVAO) trovao(p, l);
            else buraco(p, l);
        } else if (++l.semVerso > PACIENCIA) {
            l.parar();
            Lutadores.recusar(p, "gritodepoder.feitico_desfeito");
        }
    }

    // ---------------------------------------------------------------- a nuvem que persegue

    private static void trovao(ServerPlayer p, Lutador l) {
        LivingEntity alvo = Mira.alguem(p, 64);
        Vec3 onde = alvo != null ? alvo.position() : Mira.ponto(p, 48);
        GolpeSolto g = new GolpeSolto(p.level(), p, GolpeSolto.Tipo.NUVEM, onde.add(0, altura(p.serverLevel(), onde), 0), Vec3.ZERO, 16F, l.forca());
        g.perseguir(alvo, onde);
        p.level().addFreshEntity(g);
        Lutadores.tocar(p, Sons.TROVAO, 6F, 0.6F);
    }

    /** Em caverna a nuvem fica logo abaixo do teto. */
    private static double altura(ServerLevel mundo, Vec3 pes) {
        BlockPos b = BlockPos.containing(pes);
        for (int h = 3; h < 18; h++) if (!mundo.getBlockState(b.above(h)).getCollisionShape(mundo, b.above(h)).isEmpty()) return Math.max(3, h - 1.5);
        return 17;
    }

    static void nuvem(GolpeSolto g, ServerPlayer dono, ServerLevel mundo) {
        int t = g.tickCount, vida = GolpeSolto.Tipo.NUVEM.vida;
        if (g.alvo == null || !g.alvo.isAlive() || g.alvo.level() != mundo) g.alvo = proximo(g, dono, mundo);
        Vec3 chao = g.alvo != null ? g.alvo.position() : g.destino;
        g.destino = chao;
        Vec3 falta = chao.add(0, altura(mundo, chao), 0).subtract(g.position());
        // Mais rápida que alguém correndo: não dá para fugir a pé.
        g.setDeltaMovement(falta.length() < 0.2 ? Vec3.ZERO : falta.normalize().scale(Math.min(0.62, falta.length() * 0.2)));
        g.hasImpulse = true;
        if (t == 30 || t % 60 == 0) Lutadores.tocarEm(mundo, g.position(), Sons.TROVAO, 4F, 0.5F + mundo.random.nextFloat() * 0.3F);
        if (t < 40) return;
        if (t == vida - 6) {
            // Despedida: um raio que abre o chão.
            Vec3 c = g.alvo != null ? g.alvo.position() : pe(mundo, g.position());
            for (int i = 0; i < 7; i++) raio(mundo, c.add(mundo.random.nextGaussian() * 2.5, 0, mundo.random.nextGaussian() * 2.5));
            Soltos.ferirEmVolta(g, dono, mundo, c, 11, 90);
            Lutadores.cratera(dono, c, 5.5);
            Lutadores.explodir(dono, c, 6F, 2F);
            Lutadores.efeito(mundo, EfeitoS2C.EXPLOSAO, c, 13F, Poder.TROVAO.cor);
            Lutadores.tocarEm(mundo, c, Sons.TROVAO, 8F, 0.7F);
            return;
        }
        if (t % 16 == 0 && g.alvo != null && horizontal(g.alvo.position(), g.position()) < g.raio()) {
            Vec3 c = g.alvo.position();
            raio(mundo, c);
            Lutadores.efeito(mundo, EfeitoS2C.EXPLOSAO, c, 3.5F, Poder.TROVAO.cor);
            Soltos.ferirEmVolta(g, dono, mundo, c, 3.5, 16);
            Lutadores.cratera(dono, c.add(0, -0.6, 0), 1.2);
            Lutadores.tocarEm(mundo, c, Sons.TROVAO, 3F, 1.1F);
        }
        // Raios soltos em volta, para quem estiver embaixo da nuvem.
        if (t % 11 == 0) {
            double a = mundo.random.nextDouble() * Math.PI * 2, d = g.raio() * Math.sqrt(mundo.random.nextDouble());
            Vec3 c = pe(mundo, g.position().add(Math.cos(a) * d, 0, Math.sin(a) * d));
            raio(mundo, c);
            Soltos.ferirEmVolta(g, dono, mundo, c, 2.5, 9);
        }
    }

    private static double horizontal(Vec3 a, Vec3 b) {
        return Math.hypot(a.x - b.x, a.z - b.z);
    }

    private static LivingEntity proximo(GolpeSolto g, ServerPlayer dono, ServerLevel mundo) {
        // Só procura outro jogador sozinha se o primeiro alvo era um; assim não vai atrás do amigo ao lado.
        boolean gente = g.alvo instanceof ServerPlayer;
        LivingEntity melhor = null;
        double menor = Double.MAX_VALUE;
        for (LivingEntity e : Soltos.perto(mundo, g.destino, 40)) {
            // Só vai atrás de quem luta: bicho de fazenda e aldeão não entram na lista.
            if (e == dono || !(e instanceof net.minecraft.world.entity.monster.Enemy || gente && e instanceof ServerPlayer j && !j.isCreative())) continue;
            double d = e.distanceToSqr(g.destino);
            if (d < menor) {
                menor = d;
                melhor = e;
            }
        }
        return melhor;
    }

    private static Vec3 pe(ServerLevel mundo, Vec3 daqui) {
        BlockPos b = Mundo.chao(mundo, daqui.x, daqui.y - 2, daqui.z, 0, 24);
        return b == null ? new Vec3(daqui.x, mundo.getHeight(Heightmap.Types.MOTION_BLOCKING, (int) daqui.x, (int) daqui.z), daqui.z) : new Vec3(daqui.x, b.getY() + 1, daqui.z);
    }

    private static void raio(ServerLevel mundo, Vec3 onde) {
        LightningBolt r = EntityType.LIGHTNING_BOLT.create(mundo);
        if (r == null) return;
        r.moveTo(onde);
        r.setVisualOnly(true);
        mundo.addFreshEntity(r);
    }

    // ---------------------------------------------------------------- o buraco negro

    private static void buraco(ServerPlayer p, Lutador l) {
        Vec3 onde = Mira.ponto(p, 40);
        // Longe o bastante para quem conjurou não ser o primeiro a cair.
        Vec3 d = onde.subtract(p.position());
        if (d.horizontalDistance() < 16) onde = p.position().add(Mira.frentePlana(p).scale(16)).add(0, Math.max(0, d.y), 0);
        GolpeSolto g = new GolpeSolto(p.level(), p, GolpeSolto.Tipo.ABISMO, onde.add(0, 9, 0), Vec3.ZERO, 6.5F, l.forca());
        p.level().addFreshEntity(g);
        Lutadores.tocarEm(p.serverLevel(), onde, Sons.VAZIO, 8F, 0.5F);
        Lutadores.tocarEm(p.serverLevel(), onde, Sons.DOMINIO, 6F, 0.6F);
    }

    static void abismo(GolpeSolto g, ServerPlayer dono, ServerLevel mundo) {
        int t = g.tickCount, vida = GolpeSolto.Tipo.ABISMO.vida;
        Vec3 c = g.position();
        double cresce = Mth.clamp(t / 60.0, 0, 1);
        boolean fim = t == vida - 4;
        for (Entity e : mundo.getEntities(g, AABB.ofSize(c, RAIO_ABISMO * 2, RAIO_ABISMO * 2, RAIO_ABISMO * 2))) {
            if (e == dono || e.isSpectator() || e instanceof GolpeSolto || e instanceof ServerPlayer j && j.isCreative()) continue;
            Vec3 d = c.subtract(e.getBoundingBox().getCenter());
            double longe = d.length();
            if (longe > RAIO_ABISMO) continue;
            if (fim) {
                if (e instanceof LivingEntity vivo) Lutadores.ferir(dono, vivo, (float) (130 * (1 - 0.6 * longe / RAIO_ABISMO)) * g.forca);
                e.setDeltaMovement(d.scale(-3 / Math.max(1, longe)).add(0, 0.8, 0));
            } else {
                double puxa = (0.12 + 0.75 * Mth.square(1 - longe / RAIO_ABISMO)) * cresce;
                Vec3 dentro = d.scale(1 / Math.max(0.5, longe)), gira = dentro.cross(new Vec3(0, 1, 0));
                e.setDeltaMovement(e.getDeltaMovement().scale(0.7).add(dentro.scale(puxa)).add(gira.scale(puxa * 0.6)).add(0, 0.05 * cresce, 0));
                // Os pedaços de chão somem no horizonte; item largado por alguém, não.
                if (longe < 4 && e instanceof net.minecraft.world.entity.item.FallingBlockEntity) {
                    e.discard();
                    continue;
                }
                if (longe < 6 && t % 10 == 0 && e instanceof LivingEntity vivo) Lutadores.ferir(dono, vivo, 18F * g.forca);
            }
            e.fallDistance = 0;
            e.hurtMarked = true;
        }
        if (fim) {
            Lutadores.cratera(dono, c.add(0, -7, 0), 9);
            Lutadores.explodir(dono, c, 6F, 2F);
            Lutadores.efeito(mundo, EfeitoS2C.EXPLOSAO, c, 20F, Poder.ABISMO.cor);
            Lutadores.efeito(mundo, EfeitoS2C.ONDA, c, 34F, Poder.ABISMO.cor);
            Lutadores.tocarEm(mundo, c, Sons.EXPLOSAO, 9F, 0.5F);
            g.discard();
            return;
        }
        // O que encosta no buraco some.
        if (t > 10 && t % 5 == 0) Lutadores.cratera(dono, c, g.raio() * 1.25 * cresce);
        // O chão se desfaz em pedaços que sobem.
        if (t > 20 && t % 3 == 0) Mundo.arrancar(dono, c.add(0, -9, 0), 6 + 12 * cresce, 3, 1.6);
        if (t % 40 == 1) Lutadores.tocarEm(mundo, c, Sons.VAZIO, 5F, 0.5F + 0.3F * (float) cresce);
    }
}
