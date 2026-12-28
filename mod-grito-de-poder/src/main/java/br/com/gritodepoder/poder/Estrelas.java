package br.com.gritodepoder.poder;

import br.com.gritodepoder.GritoDePoder;
import br.com.gritodepoder.Sons;
import br.com.gritodepoder.entidade.GolpeSolto;
import br.com.gritodepoder.entidade.SoldadoSombra;
import br.com.gritodepoder.rede.EfeitoS2C;
import net.minecraft.core.BlockPos;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.phys.Vec3;

import java.util.List;

/** Golpes da versão 0.3. */
final class Estrelas {
    private Estrelas() {
    }

    /** Uma cena presa a uma vítima: roda até {@code dura}, ou até ela cair ou o dono sair. */
    private static void cena(ServerPlayer p, LivingEntity e, int dura, java.util.function.IntConsumer passo) {
        int[] t = {0};
        Mundo.cena(() -> {
            if (!e.isAlive() || p.hasDisconnected() || e.level() != p.level()) return false;
            passo.accept(t[0]);
            return ++t[0] < dura;
        });
    }

    private static Vec3 meio(LivingEntity e) {
        return e.getBoundingBox().getCenter();
    }

    private static void linha(ServerPlayer p, Vec3 de, Vec3 ate, float grossa, int cor, int dura) {
        Lutadores.efeito(p.serverLevel(), EfeitoS2C.FEIXE, de, ate.subtract(de), grossa, cor, dura, -1);
    }

    private static Vec3 mao(ServerPlayer p) {
        return p.getEyePosition().add(p.getLookAngle().scale(1.1)).add(0, -0.35, 0);
    }

    // ---------------------------------------------------------------- socos e chutes

    static void shoryuken(ServerPlayer p, Lutador l) {
        l.jaAcertados.clear();
        Vec3 f = Mira.frentePlana(p);
        Novos.jogar(p, new Vec3(f.x * 0.7, 1.1, f.z * 0.7));
        Lutadores.efeito(p.serverLevel(), EfeitoS2C.SUBIDA, p.position(), Vec3.ZERO, 6F, Poder.SHORYUKEN.cor, 22, -1);
        Lutadores.tocar(p, Sons.FOGO, 2F, 1.4F);
    }

    static void subindo(ServerPlayer p, Lutador l) {
        p.fallDistance = 0;
        for (LivingEntity e : Novos.gente(p, p.position().add(Mira.frentePlana(p).scale(2.4)).add(0, 1, 0), 3.4)) {
            if (!l.jaAcertados.add(e.getId())) continue;
            Lutadores.ferir(p, e, 20F * l.forca());
            e.igniteForSeconds(4);
            Novos.jogar(e, new Vec3(0, 1.35, 0));
            Lutadores.tocarEm(p.serverLevel(), e.position(), Sons.IMPACTO, 2F, 0.9F);
        }
    }

    /** Cem socos de luz num cone à frente. */
    static void forcaPegaso(ServerPlayer p, Lutador l) {
        Lutadores.tocar(p, Sons.ONDA, 2.5F, 1.6F);
        l.jaAcertados.clear();
    }

    static void socosDeLuz(ServerPlayer p, Lutador l) {
        if (l.ticks % 3 != 0) return;
        Vec3 dir = p.getLookAngle();
        Lutadores.efeito(p.serverLevel(), EfeitoS2C.RAJADA, mao(p), dir, 20F, Poder.FORCA_PEGASO.cor);
        Lutadores.tocar(p, Sons.ARREMESSO, 1F, 1.6F + 0.3F * p.getRandom().nextFloat());
        for (LivingEntity e : Novos.cone(p, 20, 0.82)) {
            Lutadores.ferir(p, e, 3.2F * l.forca());
            Novos.jogar(e, new Vec3(dir.x * 0.45, 0.12, dir.z * 0.45));
        }
    }

    /** Punhos que se soltam do corpo e martelam quem está perto. */
    static void punhosEspectrais(ServerPlayer p, Lutador l) {
        if (l.ticks % 2 != 0) return;
        Vec3 dir = p.getLookAngle();
        ServerLevel mundo = p.serverLevel();
        boolean fim = l.ticks >= 40;
        Lutadores.efeito(mundo, EfeitoS2C.RAJADA, mao(p), dir, 7F, Poder.PUNHOS_ESPECTRAIS.cor);
        for (LivingEntity e : Novos.cone(p, 7.5, 0.6)) {
            Lutadores.ferir(p, e, (fim ? 14F : 2.2F) * l.forca());
            Vec3 c = meio(e).add((p.getRandom().nextDouble() - 0.5) * 0.8, (p.getRandom().nextDouble() - 0.5) * 1.2, 0);
            Lutadores.efeito(mundo, EfeitoS2C.BATE_ESCUDO, c, dir.scale(-1), fim ? 2.4F : 0.9F, Poder.PUNHOS_ESPECTRAIS.cor);
            Novos.jogar(e, fim ? new Vec3(dir.x * 2.4, 0.6, dir.z * 2.4) : Vec3.ZERO);
        }
        Lutadores.tocar(p, Sons.IMPACTO, fim ? 3F : 0.9F, fim ? 0.7F : 1.4F + 0.3F * p.getRandom().nextFloat());
    }

    static void palmas(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        LivingEntity e = Mira.alguem(p, 9);
        if (e == null) return;
        float forca = l.forca();
        Lutadores.efeito(mundo, EfeitoS2C.TRIGRAMA, p.position(), Vec3.ZERO, 7F, Poder.SESSENTA_E_QUATRO_PALMAS.cor, 70, -1);
        Parados.atordoar(e, 80);
        // 2, 4, 8, 16, 32: cada leva vem mais depressa e o corpo trava de vez.
        cena(p, e, 66, t -> {
            boolean bate = t < 16 ? t % 8 == 0 : t < 32 ? t % 4 == 0 : t % 2 == 0;
            if (!bate && t != 65) return;
            boolean fim = t == 65;
            Vec3 lado = new Vec3(Math.cos(t * 2.4), 0.3 * Math.sin(t), Math.sin(t * 2.4));
            Lutadores.efeito(mundo, EfeitoS2C.BATE_ESCUDO, meio(e).add(lado.scale(0.5)), lado, fim ? 3F : 0.9F, Poder.SESSENTA_E_QUATRO_PALMAS.cor);
            Lutadores.ferir(p, e, (fim ? 12F : 1.7F) * forca);
            Lutadores.tocarEm(mundo, e.position(), Sons.IMPACTO, fim ? 2.5F : 0.8F, fim ? 0.8F : 1.7F);
            if (fim) {
                e.addEffect(new MobEffectInstance(MobEffects.WEAKNESS, 300, 2));
                Lutadores.lento(e, 3, 160);
                Novos.jogar(e, e.position().subtract(p.position()).normalize().scale(1.6).add(0, 0.4, 0));
            }
        });
    }

    /** Joga para o alto, agarra e desce girando de cabeça. */
    static void lotus(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        LivingEntity e = Mira.alguem(p, 9);
        if (e == null) return;
        float forca = l.forca();
        Vec3 chao = e.position();
        boolean grande = e.getBbWidth() > 3;
        Lutadores.ferir(p, e, 6F * forca);
        Parados.atordoar(e, 50);
        Lutadores.efeito(mundo, EfeitoS2C.SUBIDA, chao, Vec3.ZERO, 10F, Poder.LOTUS_PRIMARIA.cor, 40, -1);
        Lutadores.tocarEm(mundo, chao, Sons.VENTO, 2F, 1.4F);
        cena(p, e, 40, t -> {
            e.fallDistance = 0;
            if (!grande) Novos.jogar(e, new Vec3(0, t < 16 ? 0.7 : t < 22 ? 0.05 : -1.6, 0));
            if (t < 24 || !(e.onGround() || t == 39) || !l.jaAcertados.add(-e.getId() - 1)) return;
            Lutadores.ferir(p, e, 30F * forca);
            Mundo.arrancar(p, e.position(), 4, 14, 0.9);
            Lutadores.cratera(p, e.position(), 1.8);
            Lutadores.efeito(mundo, EfeitoS2C.ONDA, e.position().add(0, 0.3, 0), 6F, Poder.LOTUS_PRIMARIA.cor);
            Lutadores.tocarEm(mundo, e.position(), Sons.EXPLOSAO, 2.5F, 0.9F);
        });
        l.jaAcertados.clear();
    }

    // ---------------------------------------------------------------- energia

    static void leigan(ServerPlayer p, Lutador l) {
        Novos.atirar(p, l, GolpeSolto.Tipo.LEIGAN, 1.4, 2.8, 0.55F + 0.35F * l.volume, Sons.FEIXE_INICIO, 1.7F);
    }

    static void excalibur(ServerPlayer p, Lutador l) {
        Vec3 dir = p.getLookAngle();
        p.level().addFreshEntity(new GolpeSolto(p.level(), p, GolpeSolto.Tipo.EXCALIBUR, p.getEyePosition().add(dir.scale(3.5)), dir.scale(1.9), 4F + 1.5F * l.volume, l.forca()));
        Lutadores.tocar(p, Sons.CORTE, 3F, 0.5F);
        Lutadores.tocar(p, Sons.FEIXE_INICIO, 2.5F, 1.4F);
    }

    static void zoltraak(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        Vec3 de = mao(p), ate = Mira.bloco(p, 48).getLocation();
        linha(p, de, ate, 0.45F, Poder.ZOLTRAAK.cor, 12);
        for (LivingEntity e : naLinha(p, de, ate, 1)) Lutadores.ferir(p, e, 17F * l.forca());
        Lutadores.cratera(p, ate, 0.9);
        Lutadores.efeito(mundo, EfeitoS2C.BATE_ESCUDO, de, p.getLookAngle(), 1.4F, Poder.ZOLTRAAK.cor);
        Lutadores.tocar(p, Sons.PERFURAR, 2F, 1.6F);
    }

    private static List<LivingEntity> naLinha(ServerPlayer p, Vec3 de, Vec3 ate, double folga) {
        List<LivingEntity> l = p.serverLevel().getEntitiesOfClass(LivingEntity.class, new net.minecraft.world.phys.AABB(de, ate).inflate(folga + 1), e -> e != p && e.isAlive() && !e.isSpectator());
        l.removeIf(e -> Lutadores.distanciaAoSegmento(meio(e), de, ate) > folga + e.getBbWidth() * 0.5 + e.getBbHeight() * 0.25);
        return l;
    }

    /** Dragão que nasce do punho e sobe levando quem estiver na frente. */
    static void coleraDoDragao(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        Vec3 c = p.position().add(Mira.frentePlana(p).scale(4));
        Lutadores.efeito(mundo, EfeitoS2C.DRAGAO_SOBE, c, Vec3.ZERO, 16F, Poder.COLERA_DO_DRAGAO.cor, 44, -1);
        Lutadores.tocar(p, Sons.AGUA, 3F, 0.6F);
        Lutadores.tocar(p, Sons.ONDA, 3F, 0.8F);
        for (LivingEntity e : Novos.gente(p, c.add(0, 1.5, 0), 5)) {
            Lutadores.ferir(p, e, 26F * l.forca());
            Novos.jogar(e, new Vec3(0, 2.1, 0));
        }
        Mundo.arrancar(p, c, 4, 16, 1.5);
    }

    static void chamasNegras(ServerPlayer p, Lutador l) {
        Vec3 dir = p.getLookAngle();
        GolpeSolto d = new GolpeSolto(p.level(), p, GolpeSolto.Tipo.DRAGAO_NEGRO, p.getEyePosition().add(dir.scale(2)), dir.scale(0.8), 1.3F + 0.4F * l.volume, l.forca() * 1.6F);
        d.perseguir(Mira.alguem(p, 56), Mira.ponto(p, 48));
        p.level().addFreshEntity(d);
        Lutadores.tocar(p, Sons.FOGO, 3F, 0.5F);
        Lutadores.tocar(p, Sons.HAKI, 2F, 0.7F);
    }

    static void aveFenix(ServerPlayer p, Lutador l) {
        Novos.atirar(p, l, GolpeSolto.Tipo.FENIX, 3, 1.25, 1.8F + 0.7F * l.volume, Sons.FOGO, 1.1F);
    }

    static void execucaoAurora(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        Vec3 de = mao(p), dir = p.getLookAngle(), ate = de.add(dir.scale(28));
        for (int i = -1; i <= 1; i++) linha(p, de, ate.add(dir.cross(new Vec3(0, 1, 0)).normalize().scale(i * 4)), i == 0 ? 1.6F : 0.9F, i == 0 ? 0xE8FCFF : i < 0 ? 0x7CFFD8 : 0xB08CFF, 34);
        Lutadores.efeito(mundo, EfeitoS2C.ONDA_GELO, p.position(), 6F, Poder.EXECUCAO_AURORA.cor);
        Lutadores.tocar(p, Sons.GELO, 4F, 0.7F);
        for (LivingEntity e : Novos.cone(p, 28, 0.88)) {
            Lutadores.ferir(p, e, 30F * l.forca());
            if (!e.isAlive()) continue;
            Parados.congelar(e, 120);
            e.clearFire();
            Lutadores.efeito(mundo, EfeitoS2C.GELO, e.position(), new Vec3(e.getBbWidth(), e.getBbHeight(), 0), 1F, Poder.EXECUCAO_AURORA.cor, 120, e.getId());
        }
    }

    static void explosaoGalactica(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        Vec3 c = Mira.ponto(p, 36).add(0, 3, 0);
        float forca = l.forca();
        Lutadores.efeito(mundo, EfeitoS2C.GALAXIA, c, Vec3.ZERO, 9F, Poder.EXPLOSAO_GALACTICA.cor, 40, -1);
        Lutadores.tocarEm(mundo, c, Sons.VAZIO, 4F, 0.8F);
        int[] t = {0};
        Mundo.cena(() -> {
            if (p.hasDisconnected()) return false;
            if (++t[0] < 40) return true;
            for (LivingEntity e : Novos.gente(p, c, 11)) {
                Lutadores.ferir(p, e, 48F * forca);
                Vec3 d = meio(e).subtract(c).normalize();
                Novos.jogar(e, new Vec3(d.x * 1.8, 0.9, d.z * 1.8));
            }
            Lutadores.cratera(p, c.add(0, -2, 0), 5);
            Lutadores.explodir(p, c, 5F, 1.4F);
            Lutadores.efeito(mundo, EfeitoS2C.EXPLOSAO, c, 14F, Poder.EXPLOSAO_GALACTICA.cor);
            return false;
        });
    }

    /** Quinze agulhas; a última é a pior. */
    static void agulha(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        LivingEntity e = Mira.alguem(p, 40);
        if (e == null) return;
        float forca = l.forca();
        cena(p, e, 47, t -> {
            if (t % 3 != 0) return;
            boolean ultima = t >= 42;
            Vec3 c = meio(e).add((p.getRandom().nextDouble() - 0.5) * e.getBbWidth(), (p.getRandom().nextDouble() - 0.5) * e.getBbHeight() * 0.8, 0);
            linha(p, mao(p), c, ultima ? 0.5F : 0.12F, Poder.AGULHA_ESCARLATE.cor, ultima ? 14 : 7);
            Lutadores.ferir(p, e, (ultima ? 16F : 1.8F) * forca);
            Lutadores.lento(e, 1, 40);
            e.addEffect(new MobEffectInstance(MobEffects.POISON, 120, 1));
            Lutadores.tocarEm(mundo, e.position(), Sons.PERFURAR, ultima ? 2F : 0.6F, ultima ? 0.9F : 2F);
            if (ultima) Lutadores.efeito(mundo, EfeitoS2C.EXPLOSAO, c, 2.5F, Poder.AGULHA_ESCARLATE.cor);
        });
    }

    /** Uma teia de riscos de luz enche o lugar mirado. */
    static void plasma(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        Vec3 c = Mira.ponto(p, 32).add(0, 1.5, 0);
        float forca = l.forca();
        var r = p.getRandom();
        int[] t = {0};
        Mundo.cena(() -> {
            if (p.hasDisconnected()) return false;
            for (int i = 0; i < 4; i++) {
                double a = r.nextDouble() * Math.PI * 2, b = a + Math.PI * (0.7 + 0.6 * r.nextDouble());
                linha(p, c.add(Math.cos(a) * 7, r.nextDouble() * 5 - 1.5, Math.sin(a) * 7), c.add(Math.cos(b) * 7, r.nextDouble() * 5 - 1.5, Math.sin(b) * 7), 0.16F, Poder.RELAMPAGO_DE_PLASMA.cor, 6);
            }
            if (t[0] % 6 == 0) {
                for (LivingEntity e : Novos.gente(p, c, 7)) {
                    Lutadores.ferir(p, e, 5F * forca);
                    Parados.atordoar(e, 10);
                }
                Lutadores.tocarEm(mundo, c, Sons.RAIO, 1.6F, 1.5F);
            }
            return ++t[0] < 42;
        });
    }

    /** Coluna quadrada de luz. Cansa quem usa. */
    static void kikoho(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        Vec3 onde = Mira.ponto(p, 40);
        BlockPos chao = Mundo.chao(mundo, onde.x, onde.y + 1, onde.z, 3, 12);
        Vec3 c = chao == null ? onde : Vec3.atBottomCenterOf(chao.above());
        Lutadores.efeito(mundo, EfeitoS2C.QUADRADO, c, Vec3.ZERO, 5F, Poder.KIKOHO.cor, 26, -1);
        for (LivingEntity e : Novos.gente(p, c.add(0, 1, 0), 7.5)) {
            if (Math.abs(e.getX() - c.x) > 5.5 || Math.abs(e.getZ() - c.z) > 5.5) continue;
            Lutadores.ferir(p, e, 40F * l.forca());
            Novos.jogar(e, new Vec3(0, -1, 0));
        }
        for (int x = -4; x <= 4; x += 2) for (int z = -4; z <= 4; z += 2) for (int y = 0; y >= -4; y -= 2) Lutadores.cratera(p, c.add(x, y, z), 1.35);
        Lutadores.tocarEm(mundo, c, Sons.EXPLOSAO, 4F, 0.7F);
        if (!p.isCreative() && p.getHealth() > 7) p.setHealth(p.getHealth() - 5);
    }

    // ---------------------------------------------------------------- prender e sumir

    /** Um rasgo no espaço engole o alvo e o cospe lá do alto. */
    static void outraDimensao(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        LivingEntity e = Mira.alguem(p, 40);
        if (e == null) return;
        float forca = l.forca();
        Vec3 onde = meio(e);
        Lutadores.efeito(mundo, EfeitoS2C.DIMENSAO, onde, Vec3.ZERO, 4F, Poder.OUTRA_DIMENSAO.cor, 60, -1);
        Lutadores.tocarEm(mundo, onde, Sons.DOMINIO, 3F, 1.4F);
        Parados.atordoar(e, 70);
        // Grande demais para caber no rasgo: só se machuca.
        boolean cabe = e.getBbHeight() < 5 && e.getBbWidth() < 4;
        cena(p, e, 32, t -> {
            if (t < 30 && cabe) Novos.jogar(e, onde.subtract(meio(e)).scale(0.3));
            if (t != 30) return;
            Lutadores.ferir(p, e, 12F * forca);
            if (!cabe || !e.isAlive()) return;
            Vec3 alto = new Vec3(e.getX(), Math.min(mundo.getMaxBuildHeight() - 4, e.getY() + 42), e.getZ());
            if (e instanceof ServerPlayer outro) outro.connection.teleport(alto.x, alto.y, alto.z, outro.getYRot(), outro.getXRot());
            else e.teleportTo(alto.x, alto.y, alto.z);
            e.fallDistance = 0;
            Lutadores.efeito(mundo, EfeitoS2C.DIMENSAO, alto, Vec3.ZERO, 3F, Poder.OUTRA_DIMENSAO.cor, 30, -1);
        });
    }

    static void corrente(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        LivingEntity primeiro = Mira.alguem(p, 32);
        if (primeiro == null) return;
        float forca = l.forca();
        List<LivingEntity> presos = Novos.gente(p, meio(primeiro), 10);
        presos.removeIf(e -> e != primeiro && !(e instanceof net.minecraft.world.entity.monster.Enemy));
        presos.sort(java.util.Comparator.comparingDouble(e -> e.distanceToSqr(primeiro)));
        for (LivingEntity e : presos.subList(0, Math.min(5, presos.size()))) {
            Lutadores.efeito(mundo, EfeitoS2C.CORRENTES, mao(p), meio(e).subtract(mao(p)), 1F, Poder.CORRENTE_DE_ANDROMEDA.cor, 80, -1);
            Parados.atordoar(e, 84);
            Vec3 fica = e.position();
            cena(p, e, 80, t -> {
                Vec3 volta = fica.subtract(e.position());
                if (volta.length() > 0.5) Novos.jogar(e, volta.scale(0.4));
                if (t % 16 == 15) {
                    Lutadores.ferir(p, e, 4F * forca);
                    Lutadores.efeito(mundo, EfeitoS2C.BATE_ESCUDO, meio(e), p.getLookAngle().scale(-1), 1.2F, Poder.CORRENTE_DE_ANDROMEDA.cor);
                }
            });
        }
        Lutadores.tocar(p, Sons.CORTE, 2F, 1.5F);
        Lutadores.tocarEm(mundo, primeiro.position(), Sons.IMPACTO, 1.5F, 1.8F);
    }

    static void caixaoDeAreia(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        LivingEntity e = Mira.alguem(p, 36);
        if (e == null) return;
        float forca = l.forca();
        Lutadores.efeito(mundo, EfeitoS2C.AREIA, e.position(), new Vec3(e.getBbWidth(), e.getBbHeight(), 0), 1F, Poder.CAIXAO_DE_AREIA.cor, 56, e.getId());
        Lutadores.tocarEm(mundo, e.position(), Sons.TERRA, 2F, 1.4F);
        Parados.congelar(e, 50);
        cena(p, e, 47, t -> {
            if (t != 46) return;
            Parados.soltar(e);
            Lutadores.ferir(p, e, 38F * forca);
            Lutadores.efeito(mundo, EfeitoS2C.POEIRA, e.position(), 4F, Poder.CAIXAO_DE_AREIA.cor);
            Lutadores.efeito(mundo, EfeitoS2C.ONDA, meio(e), 4F, Poder.CAIXAO_DE_AREIA.cor);
            Lutadores.tocarEm(mundo, e.position(), Sons.PEDRA_QUEBRA, 3F, 0.7F);
        });
    }

    /** Guerreiros de sombra se levantam em volta de quem chamou. */
    static void ergaSe(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        for (var e : mundo.getEntities(GritoDePoder.SOLDADO, s -> s.meuDono(p))) Invocacao.despedir(e);
        double g0 = Math.toRadians(p.getYRot());
        for (int i = 0; i < 6; i++) {
            double g = g0 + i * Math.PI / 3 + 0.5;
            Vec3 c = p.position().add(Math.cos(g) * 3, 0, Math.sin(g) * 3);
            BlockPos chao = Mundo.chao(mundo, c.x, c.y, c.z, 3, 5);
            SoldadoSombra s = GritoDePoder.SOLDADO.create(mundo);
            if (s == null) continue;
            Vec3 onde = chao == null ? p.position() : new Vec3(c.x, chao.getY() + 1, c.z);
            if (!mundo.noCollision(s, s.getDimensions(s.getPose()).makeBoundingBox(onde))) onde = p.position();
            s.moveTo(onde.x, onde.y, onde.z, p.getYRot(), 0);
            s.setYBodyRot(p.getYRot());
            s.setYHeadRot(p.getYRot());
            s.seguir(p);
            mundo.addFreshEntity(s);
            Lutadores.efeito(mundo, EfeitoS2C.SOMBRA, onde, Vec3.ZERO, 1.2F, Poder.ERGA_SE.cor, 46, -1);
        }
        Lutadores.tocar(p, Sons.HAKI, 3F, 0.8F);
        Lutadores.tocar(p, Sons.DOMINIO, 2F, 0.7F);
    }

    // ---------------------------------------------------------------- armaduras

    static void vestir(ServerPlayer p, Lutador l) {
        l.transformar(l.poder, 20 * 90);
        ServerLevel mundo = p.serverLevel();
        Lutadores.tocar(p, Sons.CONJURAR, 2F, 1.7F);
        int cor = l.poder.cor;
        Poder qual = l.poder;
        int[] t = {0};
        // Cada peça encaixa com uma batida; a última fecha com um clarão.
        Mundo.cena(() -> {
            if (p.hasDisconnected() || !l.com(qual)) return false;
            int n = ++t[0];
            if (n == Constelacao.CAI) {
                Lutadores.efeito(mundo, EfeitoS2C.ONDA, p.position().add(0, 1, 0), 9F, 0xFFD45A);
                Lutadores.efeito(mundo, EfeitoS2C.POEIRA, p.position(), 5F, 0xFFD45A);
                Lutadores.tocar(p, Sons.EXPLOSAO, 2F, 1.5F);
                Lutadores.empurrar(p, p.position(), 7, 1.2, 0);
            }
            if (n > Constelacao.VEM + 4 && n < Constelacao.VESTIR - 4 && n % 4 == 0) Lutadores.tocar(p, Sons.IMPACTO, 1F, 1F + 0.012F * n);
            if (n < Constelacao.VESTIR) return true;
            Lutadores.efeito(mundo, EfeitoS2C.TRANSFORMACAO, p.position(), 6F, cor);
            Lutadores.tocar(p, Sons.TRANSFORMAR, 2F, 1.3F);
            Lutadores.empurrar(p, p.position(), 5, 0.8, 0);
            return false;
        });
    }
}
