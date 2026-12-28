package br.com.gritodepoder.poder;

import br.com.gritodepoder.Sons;
import br.com.gritodepoder.entidade.GolpeSolto;
import br.com.gritodepoder.rede.EfeitoS2C;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.tags.DamageTypeTags;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.monster.Enemy;
import net.minecraft.world.entity.projectile.AbstractArrow;
import net.minecraft.world.entity.projectile.Projectile;
import net.minecraft.world.phys.Vec3;

/** Defesa: um escudo parado no ar e uma redoma em volta do dono. Seguram golpe, flecha, explosão e gente mal-intencionada. */
public final class Escudos {
    private static final float LADO = 2.4F, REDOMA = 5F, CRISTAL = 4F;

    private Escudos() {
    }

    /** Mirando em alguém longe, o escudo aparece na cara dele; senão, logo à frente de quem chamou. */
    static void aereo(ServerPlayer p, Lutador l) {
        LivingEntity alvo = Mira.alguem(p, 40);
        Vec3 olho = p.getEyePosition(), dir = p.getLookAngle(), onde = olho.add(dir.scale(2.6)).add(0, -0.3, 0);
        if (alvo != null && alvo.distanceTo(p) > 6) {
            Vec3 c = alvo.getBoundingBox().getCenter();
            onde = c.subtract(c.subtract(olho).normalize().scale(1.4 + alvo.getBbWidth() * 0.5));
        }
        abrir(p, l, GolpeSolto.Tipo.ESCUDO, onde, LADO);
        Lutadores.tocarEm(p.serverLevel(), onde, Sons.IMPACTO, 1.6F, 1.5F);
    }

    static void redoma(ServerPlayer p, Lutador l) {
        abrir(p, l, GolpeSolto.Tipo.REDOMA, p.position().add(0, 1, 0), REDOMA);
        // Quem já estava em cima é jogado para fora.
        for (LivingEntity e : Soltos.perto(p.serverLevel(), p.position().add(0, 1, 0), REDOMA)) if (deFora(e, p)) afastar(e, e.position().subtract(p.position()), 1.4);
        Lutadores.efeito(p.serverLevel(), EfeitoS2C.ONDA, p.position().add(0, 1, 0), REDOMA + 2, Poder.ESCUDO_EM_AREA.cor);
        Lutadores.tocar(p, Sons.CONJURAR, 2F, 1.6F);
        Lutadores.tocar(p, Sons.IMPACTO, 1.6F, 1.2F);
    }

    /** Parede de cristal: maior que o escudo, e o que bate nela volta com mais força. */
    static void cristal(ServerPlayer p, Lutador l) {
        Vec3 f = Mira.frentePlana(p);
        abrir(p, l, GolpeSolto.Tipo.CRISTAL, p.position().add(f.scale(3)).add(0, 2.4, 0), CRISTAL);
        Lutadores.tocar(p, Sons.GELO, 2F, 1.8F);
        Lutadores.tocar(p, Sons.CONJURAR, 2F, 1.8F);
    }

    private static int cor(GolpeSolto g) {
        return (g.tipo() == GolpeSolto.Tipo.REDOMA ? Poder.ESCUDO_EM_AREA : g.tipo() == GolpeSolto.Tipo.CRISTAL ? Poder.MURALHA_DE_CRISTAL : Poder.ESCUDO_AEREO).cor;
    }

    private static void abrir(ServerPlayer p, Lutador l, GolpeSolto.Tipo tipo, Vec3 onde, float raio) {
        GolpeSolto g = new GolpeSolto(p.level(), p, tipo, onde, Vec3.ZERO, raio, l.forca());
        // O lado para onde o escudo olha vai junto no pacote de criação.
        g.setYRot(p.getYRot());
        g.setXRot(tipo == GolpeSolto.Tipo.CRISTAL ? 0 : p.getXRot());
        p.level().addFreshEntity(g);
    }

    /** Bicho hostil não entra. Amigo entra. */
    private static boolean deFora(Entity e, ServerPlayer dono) {
        return e != dono && e instanceof Enemy;
    }

    private static void afastar(Entity e, Vec3 para, double forca) {
        Vec3 d = new Vec3(para.x, 0, para.z);
        d = d.lengthSqr() < 1e-4 ? new Vec3(1, 0, 0) : d.normalize();
        e.setDeltaMovement(d.x * forca, Math.max(e.getDeltaMovement().y, forca > 1 ? 0.4 : 0), d.z * forca);
        e.hurtMarked = true;
    }

    static void tick(GolpeSolto g, ServerPlayer dono, ServerLevel mundo) {
        boolean redoma = g.tipo() == GolpeSolto.Tipo.REDOMA;
        if (redoma) {
            // Anda junto com o dono.
            g.setDeltaMovement(dono.position().add(0, 1, 0).subtract(g.position()));
            g.hasImpulse = true;
        }
        Vec3 c = g.position();
        double r = g.raio();
        for (Entity e : mundo.getEntities(g, g.getBoundingBox().inflate(r + 4))) {
            if (e instanceof Projectile pr) {
                if (pr.getOwner() != dono) rebater(g, pr, dono, mundo, c, r, redoma);
            } else if (e instanceof LivingEntity vivo && vivo.isAlive()) {
                Vec3 d = vivo.getBoundingBox().getCenter().subtract(c);
                if (redoma) {
                    if (deFora(e, dono) && d.length() < r + 0.6 + e.getBbWidth() * 0.5) afastar(e, d, 0.45);
                } else if (e != dono) {
                    // Parede: ninguém atravessa, só o dono.
                    Vec3 n = g.getLookAngle();
                    double lado = d.dot(n);
                    if (Math.abs(lado) < 0.5 + e.getBbWidth() * 0.5 && d.subtract(n.scale(lado)).length() < r + 0.2) afastar(e, n.scale(lado < 0 ? -1 : 1), 0.4);
                }
            }
        }
    }

    private static void rebater(GolpeSolto g, Projectile pr, ServerPlayer dono, ServerLevel mundo, Vec3 c, double r, boolean redoma) {
        if (pr instanceof GolpeSolto s && (s.tipo() == GolpeSolto.Tipo.ESCUDO || s.tipo() == GolpeSolto.Tipo.REDOMA || s.tipo() == GolpeSolto.Tipo.CRISTAL || s.tipo() == GolpeSolto.Tipo.NUVEM || s.tipo() == GolpeSolto.Tipo.ABISMO)) return;
        if (pr instanceof AbstractArrow && pr.getDeltaMovement().lengthSqr() < 0.01) return;
        Vec3 v = pr.getDeltaMovement(), aqui = pr.position(), n, bate;
        double folga = pr instanceof GolpeSolto s ? s.raio() : 0.3;
        if (redoma) {
            Vec3 d = aqui.subtract(c);
            // Já estava dentro (foi atirado daqui) ou ainda não chega neste tick.
            if (d.length() < r - 1.2 || d.length() - v.length() > r + folga) return;
            n = d.normalize();
            bate = c.add(n.scale(r));
        } else {
            n = g.getLookAngle();
            double lado = aqui.subtract(c).dot(n);
            if (lado < 0) n = n.scale(-1);
            lado = Math.abs(lado);
            if (lado - Math.abs(v.dot(n)) > folga + 0.2 || lado > v.length() + folga + 1) return;
            bate = aqui.subtract(n.scale(lado));
            if (bate.distanceTo(c) > r + folga) return;
        }
        double entra = v.dot(n);
        if (entra >= 0) return;
        if (pr instanceof GolpeSolto s) {
            Lutadores.efeito(mundo, EfeitoS2C.EXPLOSAO, bate, 2F + s.raio(), cor(g));
            pr.discard();
        } else {
            pr.setPos(bate.add(n.scale(0.4)));
            pr.setDeltaMovement(v.subtract(n.scale(2 * entra)).scale(g.tipo() == GolpeSolto.Tipo.CRISTAL ? 1.4 : 0.6));
            // Refletido, o tiro passa a ser de quem ergueu a parede.
            if (g.tipo() == GolpeSolto.Tipo.CRISTAL) pr.setOwner(dono);
            pr.hurtMarked = true;
            pr.hasImpulse = true;
        }
        avisar(mundo, g, bate, n);
    }

    private static void avisar(ServerLevel mundo, GolpeSolto g, Vec3 onde, Vec3 n) {
        if (g.tickCount - g.ultimoAviso < 4) return;
        g.ultimoAviso = g.tickCount;
        Lutadores.efeito(mundo, EfeitoS2C.BATE_ESCUDO, onde, n, 1.6F, cor(g));
        Lutadores.tocarEm(mundo, onde, Sons.IMPACTO, 1.2F, 1.9F);
    }

    /** O dano vem de fora e tem um escudo no caminho? Vale para golpe de perto, feixe, flecha e explosão. */
    public static boolean segurou(LivingEntity alvo, DamageSource fonte) {
        if (alvo instanceof Enemy || fonte.is(DamageTypeTags.BYPASSES_INVULNERABILITY) || !(alvo.level() instanceof ServerLevel mundo)) return false;
        Vec3 meio = alvo.getBoundingBox().getCenter();
        Vec3 de = fonte.getEntity() != null ? fonte.getEntity().getEyePosition() : fonte.getSourcePosition();
        if (de == null || fonte.getEntity() == alvo) return false;
        for (GolpeSolto g : mundo.getEntitiesOfClass(GolpeSolto.class, alvo.getBoundingBox().inflate(48), g -> g.tipo() == GolpeSolto.Tipo.ESCUDO || g.tipo() == GolpeSolto.Tipo.REDOMA || g.tipo() == GolpeSolto.Tipo.CRISTAL)) {
            if (g.getOwner() == fonte.getEntity() && fonte.getEntity() != null) continue;
            Vec3 c = g.position();
            double r = g.raio();
            if (g.tipo() == GolpeSolto.Tipo.REDOMA) {
                if (meio.distanceTo(c) > r + 0.5 || de.distanceTo(c) < r) continue;
                Vec3 n = de.subtract(c).normalize();
                avisar(mundo, g, c.add(n.scale(r)), n);
                return true;
            }
            Vec3 n = g.getLookAngle();
            double a = de.subtract(c).dot(n), b = meio.subtract(c).dot(n);
            if (a * b >= 0) continue;
            Vec3 cruza = de.lerp(meio, a / (a - b));
            if (cruza.distanceTo(c) > r + 0.3) continue;
            avisar(mundo, g, cruza, a > 0 ? n : n.scale(-1));
            return true;
        }
        return false;
    }
}
