package br.com.gritodepoder.poder;

import br.com.gritodepoder.GritoDePoder;
import net.minecraft.core.Holder;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.ai.attributes.Attribute;
import net.minecraft.world.entity.ai.attributes.AttributeInstance;
import net.minecraft.world.entity.ai.attributes.AttributeModifier;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.player.Player;

import java.util.HashMap;
import java.util.Iterator;
import java.util.List;
import java.util.Map;

/** Quem está congelado (gelo, tempo parado) ou desmaiado (Haki). Os mixins perguntam aqui antes de cada tick. */
public final class Parados {
    private static final AttributeModifier PRESO = new AttributeModifier(GritoDePoder.id("preso"), -1, AttributeModifier.Operation.ADD_MULTIPLIED_TOTAL);
    private static final List<Holder<Attribute>> CORPO = List.of(Attributes.MOVEMENT_SPEED, Attributes.JUMP_STRENGTH, Attributes.ATTACK_DAMAGE, Attributes.BLOCK_BREAK_SPEED);

    private static final Map<Entity, Integer> CONGELADOS = new HashMap<>(), TONTOS = new HashMap<>();
    private static int agora;

    private Parados() {
    }

    static void congelar(Entity e, int ticks) {
        CONGELADOS.merge(e, agora + ticks, Math::max);
        if (e instanceof Player p) prender(p, true);
    }

    static void atordoar(LivingEntity e, int ticks) {
        TONTOS.merge(e, agora + ticks, Math::max);
        if (e instanceof Player p) prender(p, true);
    }

    static void soltar(Entity e) {
        if (CONGELADOS.remove(e) != null && e instanceof Player p && !TONTOS.containsKey(p)) prender(p, false);
    }

    /** Jogador não pode ter o tick pulado (a conexão cairia): ele fica sem conseguir andar, pular nem bater. */
    private static void prender(Player p, boolean sim) {
        for (Holder<Attribute> a : CORPO) {
            AttributeInstance i = p.getAttribute(a);
            if (i == null) continue;
            i.removeModifier(PRESO.id());
            if (sim) i.addTransientModifier(PRESO);
        }
    }

    public static boolean pularTick(Entity e) {
        if (CONGELADOS.isEmpty() || e instanceof Player || !CONGELADOS.containsKey(e)) return false;
        // O tempo de proteção entre golpes também não passaria: sem isto só o primeiro soco contaria.
        if (e.invulnerableTime > 0) e.invulnerableTime--;
        return true;
    }

    public static boolean semReacao(Entity e) {
        return !TONTOS.isEmpty() && TONTOS.containsKey(e);
    }

    static boolean congelado(Entity e) {
        return CONGELADOS.containsKey(e);
    }

    static void tick() {
        agora++;
        limpar(CONGELADOS, TONTOS);
        limpar(TONTOS, CONGELADOS);
    }

    private static void limpar(Map<Entity, Integer> mapa, Map<Entity, Integer> outro) {
        for (Iterator<Map.Entry<Entity, Integer>> it = mapa.entrySet().iterator(); it.hasNext(); ) {
            var m = it.next();
            if (m.getValue() > agora && !m.getKey().isRemoved()) continue;
            it.remove();
            if (m.getKey() instanceof Player p && !outro.containsKey(p)) prender(p, false);
        }
    }

    static void soltarTodos() {
        CONGELADOS.clear();
        TONTOS.clear();
    }
}
