package br.com.gritodepoder.poder;

import br.com.gritodepoder.Sons;
import br.com.gritodepoder.entidade.GolpeSolto;
import br.com.gritodepoder.rede.EfeitoS2C;
import net.minecraft.core.BlockPos;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.level.ClipContext;
import net.minecraft.world.level.block.BaseFireBlock;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.HitResult;
import net.minecraft.world.phys.Vec3;

/** O que cada golpe solto faz enquanto anda e quando bate. */
public final class Soltos {
    private Soltos() {
    }

    public static void tick(GolpeSolto g, ServerPlayer dono) {
        ServerLevel mundo = (ServerLevel) g.level();
        switch (g.tipo()) {
            case GENKI_DAMA, METEORO, FOGO, HADOUKEN, BIG_BANG, BIJUU, LEIGAN -> {
                Vec3 onde = batida(g, dono, mundo, true);
                if (onde != null) estourar(g, dono, mundo, onde);
            }
            case DRAGAO, DRAGAO_NEGRO -> dragao(g, dono, mundo);
            case TORNADO -> tornado(g, dono, mundo);
            case GETSUGA, GETSUGA_PRETO, EXCALIBUR -> getsuga(g, dono, mundo);
            case VAZIO -> vazio(g, dono, mundo);
            case KIENZAN -> Novos.disco(g, dono, mundo);
            case PETALAS, CARDUME -> Novos.petalas(g, dono, mundo);
            case PUNHO, FENIX -> Novos.punho(g, dono, mundo);
            case ESCUDO, REDOMA, CRISTAL -> Escudos.tick(g, dono, mundo);
            case NUVEM -> Feiticos.nuvem(g, dono, mundo);
            case ABISMO -> Feiticos.abismo(g, dono, mundo);
        }
    }

    /** Onde o golpe encosta neste tick (chão, parede ou alguém), ou null se segue livre. */
    static Vec3 batida(GolpeSolto g, ServerPlayer dono, ServerLevel mundo, boolean gente) {
        Vec3 de = g.position(), para = de.add(g.getDeltaMovement());
        double raio = g.raio();
        // Afunda metade do raio no chão antes de estourar.
        Vec3 ponta = para.add(g.getDeltaMovement().normalize().scale(raio * 0.5));
        HitResult hit = mundo.clip(new ClipContext(de, ponta, ClipContext.Block.COLLIDER, ClipContext.Fluid.NONE, g));
        if (hit.getType() != HitResult.Type.MISS) return hit.getLocation();
        if (gente) for (LivingEntity e : perto(mundo, para, raio)) if (e != dono) return para;
        return null;
    }

    static Iterable<LivingEntity> perto(ServerLevel mundo, Vec3 c, double raio) {
        return mundo.getEntitiesOfClass(LivingEntity.class, AABB.ofSize(c, raio * 2, raio * 2, raio * 2),
                e -> e.isAlive() && !e.isSpectator() && e.getBoundingBox().distanceToSqr(c) < raio * raio);
    }

    /** Dano que cai com a distância. */
    static void ferirEmVolta(GolpeSolto g, ServerPlayer dono, ServerLevel mundo, Vec3 c, double alcance, float dano) {
        for (LivingEntity e : perto(mundo, c, alcance)) {
            if (e == dono) continue;
            double d = Math.sqrt(e.getBoundingBox().distanceToSqr(c));
            Lutadores.ferir(dono, e, (float) (dano * (1 - 0.6 * d / alcance)) * g.forca);
        }
    }

    private static void estourar(GolpeSolto g, ServerPlayer dono, ServerLevel mundo, Vec3 onde) {
        float r = g.raio();
        switch (g.tipo()) {
            case METEORO -> {
                ferirEmVolta(g, dono, mundo, onde, r * 3.5 + 2, 16 + 7 * r);
                Lutadores.cratera(dono, onde, 1.5 + 1.7 * r);
                Lutadores.explodir(dono, onde, 3F + 1.6F * r, 1.5F);
                Mundo.arrancar(dono, onde, r * 3.2, 26, 1.3);
                Mundo.incendiar(dono, onde, r * 3.5, 26);
                Lutadores.efeito(mundo, EfeitoS2C.EXPLOSAO, onde, r * 3.4F + 3, Poder.METEORO.cor);
                Lutadores.tocarEm(mundo, onde, Sons.TERREMOTO, 5F, 0.9F);
            }
            case FOGO -> {
                for (LivingEntity e : perto(mundo, onde, r * 2 + 1)) if (e != dono) e.igniteForSeconds(6);
                ferirEmVolta(g, dono, mundo, onde, r * 2.2 + 1.5, 11 + 3 * r);
                Lutadores.cratera(dono, onde, 0.6 + 0.9 * r);
                Lutadores.explodir(dono, onde, 1.6F + 0.8F * r, 1F);
                Mundo.incendiar(dono, onde, r * 2 + 1, 10);
                Lutadores.efeito(mundo, EfeitoS2C.EXPLOSAO, onde, r * 2.2F + 1.5F, Poder.BOLA_DE_FOGO.cor);
            }
            case HADOUKEN -> {
                ferirEmVolta(g, dono, mundo, onde, 3, 14);
                Lutadores.cratera(dono, onde, 1.1);
                Lutadores.explodir(dono, onde, 1.6F, 0.9F);
                Lutadores.efeito(mundo, EfeitoS2C.EXPLOSAO, onde, 3F, Poder.HADOUKEN.cor);
            }
            case LEIGAN -> {
                ferirEmVolta(g, dono, mundo, onde, 4, 24);
                Lutadores.cratera(dono, onde, 1.8);
                Lutadores.explodir(dono, onde, 2.2F, 1.1F);
                Lutadores.efeito(mundo, EfeitoS2C.EXPLOSAO, onde, 4.5F, Poder.LEIGAN.cor);
            }
            case BIJUU -> {
                ferirEmVolta(g, dono, mundo, onde, 11, 45);
                Lutadores.cratera(dono, onde, 6.5);
                Lutadores.explodir(dono, onde, 5F, 1.4F);
                Lutadores.efeito(mundo, EfeitoS2C.EXPLOSAO, onde, 16F, 0xA03CFF);
            }
            case BIG_BANG -> {
                ferirEmVolta(g, dono, mundo, onde, 8, 28);
                Lutadores.cratera(dono, onde, 4);
                Lutadores.explodir(dono, onde, 4.5F, 1.4F);
                Lutadores.efeito(mundo, EfeitoS2C.EXPLOSAO, onde, 9F, Poder.BIG_BANG_ATTACK.cor);
            }
            default -> {
                ferirEmVolta(g, dono, mundo, onde, r * 2.6 + 2, 14 + 9 * r);
                Lutadores.cratera(dono, onde, 1.5 + 1.5 * r);
                Lutadores.explodir(dono, onde, 2.5F + 1.6F * r, 1.4F);
                Lutadores.efeito(mundo, EfeitoS2C.EXPLOSAO, onde, r * 3.2F + 3, Poder.GENKI_DAMA.cor);
            }
        }
        g.discard();
    }

    private static void dragao(GolpeSolto g, ServerPlayer dono, ServerLevel mundo) {
        boolean negro = g.tipo() == GolpeSolto.Tipo.DRAGAO_NEGRO;
        Vec3 aqui = g.position();
        Vec3 alvo = g.alvo != null && g.alvo.isAlive() ? g.alvo.getBoundingBox().getCenter() : g.destino == null ? aqui.add(g.getDeltaMovement()) : g.destino;
        Vec3 falta = alvo.subtract(aqui);
        // Sobe primeiro e depois faz a curva em direção ao alvo, cada vez mais firme.
        double vira = Math.min(0.35, Math.max(0, (g.tickCount - 6) * 0.018));
        Vec3 v = g.getDeltaMovement().normalize().lerp(falta.normalize(), vira).normalize().scale(Math.min(1.35, 0.8 + g.tickCount * 0.02));
        g.setDeltaMovement(v);
        g.hasImpulse = true;
        for (LivingEntity e : perto(mundo, aqui, g.raio() + 0.6)) {
            if (e == dono || !g.jaAcertados.add(e.getId())) continue;
            Lutadores.ferir(dono, e, 17F * g.forca);
            if (negro) e.igniteForSeconds(10);
            else e.clearFire();
            e.setDeltaMovement(v.x * 1.3, 0.55, v.z * 1.3);
            e.hurtMarked = true;
        }
        boolean chegou = falta.length() < 1.6, bateu = g.tickCount > 12 && batida(g, dono, mundo, false) != null;
        if (!chegou && !bateu) return;
        for (LivingEntity e : perto(mundo, aqui, 5)) {
            if (e == dono) continue;
            if (g.jaAcertados.add(e.getId())) Lutadores.ferir(dono, e, 9F * g.forca);
            Lutadores.lento(e, 1, 60);
        }
        if (negro) {
            Lutadores.cratera(dono, aqui, 3);
            Lutadores.explodir(dono, aqui, 4F, 1.2F);
            Mundo.incendiar(dono, aqui, 6, 20);
            Lutadores.efeito(mundo, EfeitoS2C.EXPLOSAO, aqui, 9F, Poder.CHAMAS_NEGRAS.cor);
            g.discard();
            return;
        }
        for (BlockPos b : BlockPos.betweenClosed(BlockPos.containing(aqui).offset(-5, -3, -5), BlockPos.containing(aqui).offset(5, 3, 5)))
            if (mundo.getBlockState(b).getBlock() instanceof BaseFireBlock && mundo.mayInteract(dono, b)) mundo.setBlock(b.immutable(), Blocks.AIR.defaultBlockState(), 3);
        Lutadores.efeito(mundo, EfeitoS2C.ESPLASH, chegou ? alvo : aqui, 5F, Poder.DRAGAO_DE_AGUA.cor);
        mundo.sendParticles(ParticleTypes.SPLASH, aqui.x, aqui.y, aqui.z, 160, 2, 1, 2, 0.4);
        Lutadores.tocarEm(mundo, aqui, Sons.AGUA, 3F, 0.7F);
        g.discard();
    }

    private static void tornado(GolpeSolto g, ServerPlayer dono, ServerLevel mundo) {
        double raio = g.raio();
        // Anda colado no chão, subindo e descendo com o terreno.
        Vec3 aqui = g.position(), v = g.getDeltaMovement();
        BlockPos chao = Mundo.chao(mundo, aqui.x + v.x, aqui.y, aqui.z + v.z, 4, 8);
        double sobe = chao == null ? 0 : Math.clamp(chao.getY() + 1 - aqui.y, -0.4, 0.5);
        g.setDeltaMovement(v.x, sobe, v.z);
        if (g.tickCount % 5 == 0) Mundo.arrancar(dono, aqui, raio, 1, 0.7);
        for (Entity e : mundo.getEntities(g, AABB.ofSize(aqui.add(0, 5, 0), raio * 4, 14, raio * 4))) {
            if (e == dono || e.isSpectator() || e instanceof GolpeSolto) continue;
            Vec3 d = aqui.subtract(e.position());
            double plano = Math.sqrt(d.x * d.x + d.z * d.z), alto = e.getY() - aqui.y;
            if (plano > raio * 2) continue;
            Vec3 dentro = plano < 0.01 ? Vec3.ZERO : new Vec3(d.x / plano, 0, d.z / plano), gira = new Vec3(-dentro.z, 0, dentro.x);
            // Puxa para uma órbita e gira; em cima, cospe para fora.
            double puxa = plano > raio * 0.7 ? 0.35 : -0.1;
            e.setDeltaMovement(dentro.scale(puxa).add(gira.scale(0.55)).add(v.x, alto < 8 ? 0.32 : -0.05, v.z));
            e.hurtMarked = true;
            e.fallDistance = 0;
            if (e instanceof LivingEntity vivo && vivo.isAlive() && g.tickCount % 12 == 0) Lutadores.ferir(dono, vivo, 2.5F * g.forca);
        }
    }

    /** Corta tudo o que está na linha da meia-lua, sem parar em ninguém. */
    private static void getsuga(GolpeSolto g, ServerPlayer dono, ServerLevel mundo) {
        Vec3 v = g.getDeltaMovement(), dir = v.normalize(), aqui = g.position();
        double r = g.raio();
        for (LivingEntity e : mundo.getEntitiesOfClass(LivingEntity.class, new AABB(aqui, aqui.add(v)).inflate(r))) {
            if (e == dono || !e.isAlive() || g.jaAcertados.contains(e.getId())) continue;
            if (Lutadores.distanciaAoSegmento(e.getBoundingBox().getCenter(), aqui, aqui.add(v)) > r + e.getBbWidth() * 0.5) continue;
            g.jaAcertados.add(e.getId());
            Lutadores.ferir(dono, e, (g.tipo() == GolpeSolto.Tipo.GETSUGA_PRETO ? 17F : g.tipo() == GolpeSolto.Tipo.EXCALIBUR ? 24F : 13F) * g.forca);
            e.setDeltaMovement(dir.x * 0.9, 0.3, dir.z * 0.9);
            e.hurtMarked = true;
            Lutadores.efeito(mundo, EfeitoS2C.CORTE, e.getBoundingBox().getCenter(), 3F, g.tipo() == GolpeSolto.Tipo.EXCALIBUR ? Poder.EXCALIBUR.cor : Poder.GETSUGA_TENSHOU.cor);
        }
        // O corte é em pé: fino na largura e comprido na altura.
        for (double passo = 0; passo < v.length(); passo += 0.85) {
            // O rasgo começa um pouco à frente, para não abrir o chão debaixo de quem cortou.
            Vec3 perto = aqui.add(dir.scale(passo)).subtract(dono.position());
            if (perto.horizontalDistanceSqr() < 9) continue;
            for (double h = -r; h <= r; h += 0.9) Lutadores.cratera(dono, aqui.add(dir.scale(passo - 0.35 * h * h / r)).add(0, h, 0), 0.75);
        }
    }

    /** Apaga o que toca. */
    private static void vazio(GolpeSolto g, ServerPlayer dono, ServerLevel mundo) {
        Vec3 aqui = g.position();
        double r = g.raio();
        Lutadores.cratera(dono, aqui, r * 1.25);
        for (LivingEntity e : perto(mundo, aqui, r * 1.4)) {
            if (e == dono || g.tickCount % 4 != 0 && g.jaAcertados.contains(e.getId())) continue;
            g.jaAcertados.add(e.getId());
            Lutadores.ferir(dono, e, 28F * g.forca);
        }
    }
}
