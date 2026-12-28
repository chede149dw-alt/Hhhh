package br.com.gritodepoder.poder;

import br.com.gritodepoder.GritoDePoder;
import br.com.gritodepoder.Sons;
import br.com.gritodepoder.entidade.GolpeSolto;
import br.com.gritodepoder.entidade.Invocado;
import br.com.gritodepoder.entidade.Kurama;
import br.com.gritodepoder.entidade.Mahoraga;
import br.com.gritodepoder.entidade.MestreSapo;
import br.com.gritodepoder.entidade.RaposaBoreal;
import br.com.gritodepoder.rede.EfeitoS2C;
import net.minecraft.core.BlockPos;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.tags.BlockTags;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.OwnableEntity;
import net.minecraft.world.entity.Mob;
import net.minecraft.world.entity.NeutralMob;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.monster.Enemy;
import net.minecraft.world.entity.npc.AbstractVillager;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;

/** Mahoraga, Mestre Sapo e Kurama: chamar, os golpes deles e a despedida. */
public final class Invocacao {
    private Invocacao() {
    }

    private static EntityType<? extends Invocado> tipo(Poder p) {
        return switch (p) {
            case MESTRE_SAPO -> GritoDePoder.MESTRE_SAPO;
            case KURAMA -> GritoDePoder.KURAMA;
            case RAPOSA_BOREAL -> GritoDePoder.RAPOSA_BOREAL;
            default -> GritoDePoder.MAHORAGA;
        };
    }

    private static int cor(Invocado m) {
        return (m instanceof RaposaBoreal ? Poder.RAPOSA_BOREAL : m instanceof br.com.gritodepoder.entidade.SoldadoSombra ? Poder.ERGA_SE : m instanceof MestreSapo ? Poder.MESTRE_SAPO : m instanceof Kurama ? Poder.KURAMA : Poder.MAHORAGA).cor;
    }

    /** Uma invocação por vez: chamar outra manda a anterior embora. */
    static void chamar(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        if (l.invocado != null && l.invocado.isAlive()) despedir(l.invocado);
        Invocado m = tipo(l.poder).create(mundo);
        if (m == null) return;
        Vec3 frente = Mira.frentePlana(p), onde = null;
        // Do tamanho de verdade se couber na frente; em lugar apertado vem menor.
        for (double escala : new double[]{1, 0.75, 0.5, 0.33}) {
            m.getAttribute(Attributes.SCALE).setBaseValue(escala);
            m.refreshDimensions();
            for (double d = m.getBbWidth() * 0.5 + 4; d >= m.getBbWidth() * 0.5 && onde == null; d -= 2)
                for (int y = 0; y <= 4 && onde == null; y++) {
                    Vec3 c = p.position().add(frente.scale(d)).add(0, y, 0);
                    if (cabe(m, m.getDimensions(m.getPose()).makeBoundingBox(c).deflate(0.05), p)) onde = c;
                }
            if (onde != null) break;
        }
        if (onde == null) onde = p.position();
        m.moveTo(onde.x, onde.y, onde.z, p.getYRot(), 0);
        m.setYHeadRot(p.getYRot());
        m.setYBodyRot(p.getYRot());
        m.seguir(p);
        mundo.addFreshEntity(m);
        l.invocado = m;
        boolean sombra = m instanceof Mahoraga;
        Lutadores.efeito(mundo, sombra ? EfeitoS2C.SOMBRA : m instanceof RaposaBoreal ? EfeitoS2C.ONDA_GELO : EfeitoS2C.FUMACA, onde, Vec3.ZERO, sombra ? 4.5F : 11F * m.getScale(), cor(m), sombra ? 60 : 50, -1);
        Lutadores.tocarEm(mundo, onde, sombra ? Sons.DOMINIO : Sons.EXPLOSAO, 4F, sombra ? 0.7F : 1.2F);
        Lutadores.tocarEm(mundo, onde, Sons.TERREMOTO, 3F, 0.7F);
    }

    /** Folha e tronco não contam: ele derruba, se puder. */
    private static boolean cabe(Invocado m, AABB caixa, ServerPlayer dono) {
        if (m.level().noCollision(m, caixa)) return true;
        if (!Mundo.podeQuebrar(dono)) return false;
        for (BlockPos b : BlockPos.betweenClosed(BlockPos.containing(caixa.minX, caixa.minY, caixa.minZ), BlockPos.containing(caixa.maxX, caixa.maxY, caixa.maxZ))) {
            var e = m.level().getBlockState(b);
            if (!e.is(BlockTags.LEAVES) && !e.is(BlockTags.LOGS) && !e.getCollisionShape(m.level(), b).isEmpty()) return false;
        }
        return true;
    }

    /** O monstro mais perto. Quem é neutro só conta se estiver bravo. */
    public static LivingEntity inimigo(Invocado m) {
        LivingEntity melhor = null;
        for (Mob e : m.level().getEntitiesOfClass(Mob.class, m.getBoundingBox().inflate(36, 12, 36), e -> e.isAlive() && e instanceof Enemy && !(e instanceof NeutralMob n && !n.isAngry())))
            if (melhor == null || e.distanceToSqr(m) < melhor.distanceToSqr(m)) melhor = e;
        return melhor;
    }

    public static void despedir(Invocado m) {
        if (!(m.level() instanceof ServerLevel mundo)) return;
        Lutadores.efeito(mundo, m instanceof RaposaBoreal ? EfeitoS2C.ONDA_GELO : !(m instanceof MestreSapo || m instanceof Kurama) ? EfeitoS2C.SOMBRA : EfeitoS2C.FUMACA, m.position(), Vec3.ZERO, m.getBbHeight() < 3 ? 1.2F : m instanceof Mahoraga ? 3.5F : 11F * m.getScale(), cor(m), 40, -1);
        Lutadores.tocarEm(mundo, m.position(), Sons.VAZIO, 2F, 0.7F);
        m.ejectPassengers();
        m.discard();
    }

    public static void adaptar(Mahoraga m) {
        ServerLevel mundo = (ServerLevel) m.level();
        Lutadores.efeito(mundo, EfeitoS2C.ONDA, m.position().add(0, 4.6, 0), 3F, 0xFFE9A0);
        // Duas batidas de metal: a roda girou.
        Lutadores.tocarEm(mundo, m.position(), Sons.CORTE, 2.5F, 0.5F);
        Lutadores.tocarEm(mundo, m.position(), Sons.IMPACTO, 2.5F, 1.6F);
    }

    /** Outro jogador, bicho de estimação e aldeão só apanham se forem o alvo. */
    private static boolean podeFerir(Invocado m, ServerPlayer dono, LivingEntity e, Entity alvo) {
        return e != m && e != dono && e.isAlive() && (e == alvo || !(e instanceof Player) && !(e instanceof OwnableEntity) && !(e instanceof AbstractVillager) && !(e instanceof Invocado));
    }

    private static void bater(Invocado m, LivingEntity e, float dano, Vec3 joga) {
        e.invulnerableTime = 0;
        e.hurt(m.damageSources().mobAttack(m), dano);
        e.setDeltaMovement(e.getDeltaMovement().add(joga));
        e.hurtMarked = true;
    }

    public static void golpear(Invocado m, ServerPlayer dono, Entity alvo) {
        ServerLevel mundo = dono.serverLevel();
        double r = m.getBbWidth() * 0.5 + 3;
        Vec3 d = alvo.position().subtract(m.position()), dir = new Vec3(d.x, 0, d.z).normalize(), c = m.position().add(dir.scale(r)).add(0, 2, 0);
        for (LivingEntity e : mundo.getEntitiesOfClass(LivingEntity.class, AABB.ofSize(c, r * 2, 8, r * 2), e -> podeFerir(m, dono, e, alvo)))
            bater(m, e, m.dano(e), new Vec3(dir.x, 0.32, dir.z).scale(m.getBbHeight() < 3 ? 0.25 : 1.1));
        Lutadores.efeito(mundo, EfeitoS2C.ARCO, m.position().add(0, 1.6 + r * 0.25, 0), dir, (float) r + 2, cor(m));
        Lutadores.tocarEm(mundo, c, Sons.CORTE, 2.5F, 0.55F);
        if (m.getBbWidth() > 4) {
            Mundo.arrancar(dono, c.add(0, -2, 0), 3, 8, 0.6);
            Lutadores.tocarEm(mundo, c, Sons.TERREMOTO, 2F, 1.1F);
        }
    }

    /** Fim do salto: o chão treme. */
    public static void pisar(Invocado m, ServerPlayer dono) {
        ServerLevel mundo = dono.serverLevel();
        double r = m.raioDaQueda();
        for (LivingEntity e : mundo.getEntitiesOfClass(LivingEntity.class, m.getBoundingBox().inflate(r, 1, r), e -> podeFerir(m, dono, e, m.getTarget())))
            bater(m, e, m.danoDaQueda(), new Vec3(0, 0.7, 0));
        if (r > 2) Mundo.arrancar(dono, m.position(), (int) r, 12, 0.6);
        Lutadores.efeito(mundo, EfeitoS2C.ONDA, m.position().add(0, 0.2, 0), (float) r + 2, cor(m));
        Lutadores.tocarEm(mundo, m.position(), Sons.EXPLOSAO, 1.6F, 1.3F);
    }

    /** A língua estica, gruda e puxa. */
    public static void lingua(MestreSapo m, ServerPlayer dono, LivingEntity alvo) {
        ServerLevel mundo = dono.serverLevel();
        Vec3 boca = m.position().add(Vec3.directionFromRotation(0, m.yBodyRot).scale(8.6 * m.getScale())).add(0, 8.9 * m.getScale(), 0), c = alvo.getBoundingBox().getCenter();
        Vec3 d = boca.subtract(c);
        bater(m, alvo, 8, d.normalize().scale(Math.min(2.6, d.length() * 0.16)).add(0, 0.35, 0));
        Lutadores.efeito(mundo, EfeitoS2C.LINGUA, boca, c.subtract(boca), 2.6F * m.getScale(), 0xFF6E8C, 12, m.getId());
        Lutadores.tocarEm(mundo, boca, Sons.ESTICAR, 2F, 0.8F);
    }

    /** Onde a esfera se forma, na frente do focinho. */
    public static Vec3 boca(Kurama m, float giro, Vec3 pes) {
        return pes.add(Vec3.directionFromRotation(0, giro).scale(16.2 * m.getScale())).add(0, 13 * m.getScale(), 0);
    }

    public static Vec3 boca(RaposaBoreal m, float giro, Vec3 pes) {
        return pes.add(Vec3.directionFromRotation(0, giro).scale(11.8 * m.getScale())).add(0, 12.3 * m.getScale(), 0);
    }

    /** Sopro de aurora: três faixas de luz que congelam quem estiver no caminho. */
    public static void aurora(RaposaBoreal m, ServerPlayer dono, LivingEntity alvo) {
        ServerLevel mundo = dono.serverLevel();
        Vec3 de = boca(m, m.yBodyRot, m.position()), ate = alvo.getBoundingBox().getCenter(), dir = ate.subtract(de).normalize(), lado = dir.cross(new Vec3(0, 1, 0)).normalize();
        ate = ate.add(dir.scale(4));
        int[] cores = {0x5CF0C8, 0xE4FFF8, 0x9A7CFF};
        for (int i = 0; i < 3; i++) Lutadores.efeito(mundo, EfeitoS2C.FEIXE, de, ate.add(lado.scale((i - 1) * 2.2)).subtract(de), (i == 1 ? 1.1F : 0.7F) * m.getScale() + 0.2F, cores[i], 26, -1);
        for (LivingEntity e : mundo.getEntitiesOfClass(LivingEntity.class, new AABB(de, ate).inflate(3), e -> podeFerir(m, dono, e, alvo))) {
            if (Lutadores.distanciaAoSegmento(e.getBoundingBox().getCenter(), de, ate) > 2.6 + e.getBbWidth() * 0.5) continue;
            bater(m, e, 26, Vec3.ZERO);
            if (!e.isAlive()) continue;
            Parados.congelar(e, 50);
            Lutadores.efeito(mundo, EfeitoS2C.GELO, e.position(), new Vec3(e.getBbWidth(), e.getBbHeight(), 0), 1F, 0x5CF0C8, 50, e.getId());
        }
        Lutadores.tocarEm(mundo, de, Sons.GELO, 4F, 1.1F);
        Lutadores.tocarEm(mundo, de, Sons.FEIXE_INICIO, 3F, 1.8F);
    }

    public static void juntar(Kurama m) {
        Lutadores.tocarEm((ServerLevel) m.level(), m.position(), Sons.VAZIO, 3F, 1.5F);
    }

    public static void esfera(Kurama m, ServerPlayer dono, LivingEntity alvo) {
        Vec3 boca = boca(m, m.yBodyRot, m.position());
        Vec3 v = alvo.getBoundingBox().getCenter().subtract(boca).normalize().scale(1.5);
        dono.level().addFreshEntity(new GolpeSolto(dono.level(), dono, GolpeSolto.Tipo.BIJUU, boca, v, 0.6F + 1.4F * m.getScale(), 1F));
        Lutadores.tocarEm(dono.serverLevel(), boca, Sons.FEIXE_INICIO, 4F, 0.6F);
    }

    /** Grande demais para passar entre as árvores: as folhas e o mato no caminho caem. */
    public static void abrirMato(Invocado m, ServerPlayer dono) {
        if (!Mundo.podeQuebrar(dono)) return;
        AABB b = m.getBoundingBox().inflate(0.4, 0, 0.4);
        for (BlockPos p : BlockPos.betweenClosed(BlockPos.containing(b.minX, b.minY + 0.5, b.minZ), BlockPos.containing(b.maxX, b.maxY, b.maxZ)))
            if (m.level().getBlockState(p).is(BlockTags.LEAVES) || m.getBbWidth() > 3 && m.level().getBlockState(p).is(BlockTags.LOGS)) m.level().destroyBlock(p, false);
    }
}
