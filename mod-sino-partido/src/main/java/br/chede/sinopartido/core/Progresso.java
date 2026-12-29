package br.chede.sinopartido.core;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.SinoPartido;
import br.chede.sinopartido.entidade.Chefe;
import br.chede.sinopartido.entidade.Companheiro;
import br.chede.sinopartido.item.ReliquiaItem;
import br.chede.sinopartido.magia.Feitico;
import br.chede.sinopartido.magia.Fx;
import br.chede.sinopartido.mundo.Veio;
import br.chede.sinopartido.rede.Rede;
import net.fabricmc.fabric.api.attachment.v1.AttachmentRegistry;
import net.fabricmc.fabric.api.attachment.v1.AttachmentType;
import net.fabricmc.fabric.api.entity.event.v1.ServerLivingEntityEvents;
import net.fabricmc.fabric.api.entity.event.v1.ServerPlayerEvents;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.fabricmc.fabric.api.networking.v1.EntityTrackingEvents;
import net.fabricmc.fabric.api.networking.v1.ServerPlayConnectionEvents;
import net.minecraft.ChatFormatting;
import net.minecraft.core.Holder;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.Mob;
import net.minecraft.world.entity.ai.attributes.Attribute;
import net.minecraft.world.entity.ai.attributes.AttributeInstance;
import net.minecraft.world.entity.ai.attributes.AttributeModifier;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.monster.Enemy;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;

/** Nível, atributos, espécie e sincronização dos dados do jogador. */
public final class Progresso {
    private Progresso() {}

    public static final AttachmentType<Dados> DADOS = AttachmentRegistry.<Dados>builder()
            .persistent(Dados.CODEC).copyOnDeath().initializer(Dados::new).buildAndRegister(SinoPartido.id("dados"));

    public static Dados de(Player p) { return p.getAttachedOrCreate(DADOS); }

    public static void iniciar() {
        ServerPlayConnectionEvents.JOIN.register((h, s, srv) -> srv.execute(() -> {
            ServerPlayer j = h.getPlayer();
            Dados d = de(j);
            aplicarAtributos(j, d);
            sincronizar(j, d);
            aparencia(j, d);
            if (!d.temJuramento()) Rede.enviar(j, "escolha", new CompoundTag());
        }));
        ServerPlayerEvents.AFTER_RESPAWN.register((antigo, novo, vivo) -> {
            Dados d = de(novo);
            d.mana = d.manaMax(); d.vigor = d.vigorMax(); d.sujo = true;
            aplicarAtributos(novo, d);
            novo.setHealth(novo.getMaxHealth());
        });
        EntityTrackingEvents.START_TRACKING.register((alvo, j) -> {
            if (alvo instanceof ServerPlayer outro) Rede.enviar(j, "aparencia", tagAparencia(outro, de(outro)));
        });
        ServerTickEvents.END_SERVER_TICK.register(srv -> { for (ServerPlayer j : srv.getPlayerList().getPlayers()) tick(j); });
        // Última Muralha: ápice do ramo Corpo
        ServerLivingEntityEvents.ALLOW_DEATH.register((e, f, q) -> {
            if (!(e instanceof ServerPlayer j) || f.is(net.minecraft.tags.DamageTypeTags.BYPASSES_INVULNERABILITY)) return true;
            Dados d = de(j); if (Arvore.nivel(d, Arvore.CORPO, Arvore.APICE) == 0 || d.ultimaMuralha > 0) return true;
            d.ultimaMuralha = 3600; j.setHealth(j.getMaxHealth() * 0.35f); j.addEffect(new MobEffectInstance(MobEffects.DAMAGE_RESISTANCE, 80, 3)); Fx.onda(j.serverLevel(), j.position().add(0, 1, 0), 0.6, 0x7BC64A, 70);
            j.level().playSound(null, j.blockPosition(), Registros.SOM_BADALADA, SoundSource.PLAYERS, 1f, 1.2f); j.displayClientMessage(Component.translatable("msg.sinopartido.ultima_muralha").withStyle(ChatFormatting.GREEN), true); return false;
        });
        ServerLivingEntityEvents.AFTER_DEATH.register((morto, fonte) -> {
            Entity autor = fonte.getEntity();
            if (autor instanceof Companheiro c) { c.ganharXp((int) (xpDe(morto) * (c.dono() instanceof ServerPlayer x ? 1 + Arvore.nivel(de(x), Arvore.ALMA, 2) * 0.2f : 1))); if (c.dono() instanceof ServerPlayer dono) autor = dono; }
            if (autor instanceof ServerPlayer j && morto != j) aoAbater(j, morto);
        });
    }

    // ---------------------------------------------------------------- escolha inicial
    public static void escolher(ServerPlayer j, Especie e, Juramento jur) {
        Dados d = de(j);
        if (d.temJuramento() || jur == Juramento.NENHUM) return;
        d.especie = e; d.juramento = jur;
        d.mana = d.manaMax(); d.vigor = d.vigorMax();
        d.feiticos |= Feitico.CHAMA.bit() | Feitico.AGUA_CALMA.bit();
        j.addItem(new ItemStack(Registros.RELIQUIAS.get(jur)));
        j.addItem(new ItemStack(Registros.BUSSOLA));
        j.addItem(new ItemStack(Registros.DOBRAO, 20));
        j.addItem(new ItemStack(Registros.POCAO_VIDA, 3));
        aplicarAtributos(j, d);
        j.setHealth(j.getMaxHealth());
        aparencia(j, d);
        sincronizar(j, d);
        j.level().playSound(null, j.blockPosition(), Registros.SOM_BADALADA, SoundSource.PLAYERS, 1f, 1.3f);
        Fx.anel(j.serverLevel(), j.position().add(0, 0.2, 0), 2.5, jur.cor, 48);
        Fx.coluna(j.serverLevel(), j.position(), 4, jur.cor, 60);
        j.sendSystemMessage(Component.translatable("msg.sinopartido.jurou", jur.nome().withStyle(ChatFormatting.GOLD)));
        j.sendSystemMessage(Component.translatable("msg.sinopartido.dica").withStyle(ChatFormatting.GRAY));
    }

    // ---------------------------------------------------------------- xp e nível
    public static int xpDe(LivingEntity m) {
        if (m instanceof Chefe c) return 250 + c.nivel() * 20;
        if (m instanceof Enemy) return 6 + (int) (m.getMaxHealth() / 3f);
        return m instanceof Mob ? 2 : 0;
    }

    private static void aoAbater(ServerPlayer j, LivingEntity morto) {
        int xp = xpDe(morto);
        ganharXp(j, xp); java.util.List<ServerPlayer> grupo = Grupo.perto(j, 64);
        for (ServerPlayer o : j.serverLevel().players()) if (o != j && !grupo.contains(o) && o.distanceToSqr(j) < 32 * 32) ganharXp(o, xp / 2);
        String quem = BuiltInRegistries.ENTITY_TYPE.getKey(morto.getType()).toString(); for (ServerPlayer o : grupo) { ganharXp(o, xp); marcar(o, Missao.CACA, quem); }
        Dados d = de(j); if (morto instanceof Enemy) Profissao.ganhar(j, Profissao.CACADOR, morto instanceof Chefe ? 25 : morto instanceof br.chede.sinopartido.entidade.Criatura c && c.elite() > 0 ? 6 : 1);
        marcar(j, Missao.CACA, quem);
        Ancestral.aoAbater(d);
        if (morto instanceof br.chede.sinopartido.entidade.Monstro m) {
            int n = ++d.abates[m.tipo.ordinal()]; d.sujo = true;
            if (n == 1 || n == 10 || n == 50) j.sendSystemMessage(Component.translatable("msg.sinopartido.bestiario." + n, m.getType().getDescription()).withStyle(ChatFormatting.AQUA));
        }
        if (morto instanceof br.chede.sinopartido.entidade.Criatura c && c.elite() > 0) marcar(j, Missao.ELITE, "-");
        if (morto instanceof Chefe) for (ServerPlayer o : j.serverLevel().players()) if (o != j && !grupo.contains(o) && o.distanceToSqr(j) < 80 * 80) marcar(o, Missao.CACA, BuiltInRegistries.ENTITY_TYPE.getKey(morto.getType()).toString());
    }

    /** Avança o contrato e o capítulo real que combinem com o que acabou de acontecer. */
    public static void marcar(ServerPlayer j, int tipo, String alvo) {
        Dados d = de(j);
        for (Missao m : new Missao[]{d.missao, d.missaoReal, d.missaoHistoria, d.missaoPessoal}) if (m != null && m.tipo == tipo && !m.entrega && m.feito < m.total && (m.alvo.equals("-") || m.alvo.equals(alvo))) {
            m.feito++; d.sujo = true;
            if (m.feito >= m.total) j.displayClientMessage(Component.translatable(m.capitulo >= 100 ? "msg.sinopartido.missao_volte" : m.capitulo > 0 ? "msg.sinopartido.missao_real_pronta" : "msg.sinopartido.missao_pronta", m.capitulo >= 200 && m.capitulo < 300 ? Historia.procurar(d).nome() : m.capitulo >= 100 && m.capitulo < 200 ? Personagem.de(m.reino).nome() : m.capitulo >= 300 ? Component.translatable("msg.sinopartido.seu_mestre") : Reino.de(m.reino).nome()).withStyle(ChatFormatting.GOLD), false);
        }
    }

    public static void talento(ServerPlayer j, Dados d, int i) {
        if (i < 0 || i >= d.arvore.length || !Arvore.pode(d, i / Arvore.NOS, i % Arvore.NOS)) return;
        d.arvore[i]++; aplicarAtributos(j, d); d.sujo = true;
        j.level().playSound(null, j.blockPosition(), Registros.SOM_NIVEL, SoundSource.PLAYERS, 0.5f, 1.4f);
    }

    public static void escolherCaminho(ServerPlayer j, Dados d, int i) {
        Caminho c = Caminho.de(i);
        if (d.nivel < Caminho.NIVEL || d.caminho != Caminho.NENHUM || c == Caminho.NENHUM || c.de != d.juramento) return;
        d.caminho = c; aoSubir(j, d);
        Fx.coluna(j.serverLevel(), j.position(), 6, d.juramento.cor, 90);
        j.level().playSound(null, j.blockPosition(), Registros.SOM_BADALADA, SoundSource.PLAYERS, 1f, 1.5f);
        j.sendSystemMessage(Component.translatable("msg.sinopartido.caminho", c.nome()).withStyle(ChatFormatting.GOLD));
    }

    public static void ganharXp(ServerPlayer j, int quanto) {
        quanto = (int) Math.round(quanto * (1 + Profissao.EXPLORADOR.nivel(de(j)) * 0.02));
        Dados d = de(j);
        if (!d.temJuramento() || quanto <= 0) return;
        d.xp += Math.max(1, (int) Math.round(quanto * Config.ATUAL.multiplicadorDeXp * (br.chede.sinopartido.mundo.Eventos.noiteDourada() ? 2 : 1)));
        d.sujo = true;
        boolean subiu = false;
        while (d.nivel < Dados.NIVEL_MAX && d.xp >= d.xpProximo()) {
            d.xp -= d.xpProximo(); d.nivel++; d.pontos += 2; subiu = true;
        }
        if (d.nivel >= Dados.NIVEL_MAX) d.xp = 0;
        if (subiu) { aoSubir(j, d); Tutorial.marcar(j, Tutorial.NIVEL); }
    }

    public static void aoSubir(ServerPlayer j, Dados d) {
        for (Feitico f : Feitico.values()) if (f.porNivel && d.nivel >= f.nivel && !d.sabe(f.ordinal())) {
            d.feiticos |= f.bit();
            j.sendSystemMessage(Component.translatable("msg.sinopartido.aprendeu", f.nome(), f.palavras).withStyle(ChatFormatting.AQUA));
        }
        aplicarAtributos(j, d);
        d.mana = d.manaMax(); d.vigor = d.vigorMax(); d.sujo = true;
        j.heal(j.getMaxHealth());
        j.level().playSound(null, j.blockPosition(), Registros.SOM_NIVEL, SoundSource.PLAYERS, 0.8f, 1f);
        Fx.anel(j.serverLevel(), j.position().add(0, 0.3, 0), 1.6, 0xF2D35B, 40);
        j.displayClientMessage(Component.translatable("msg.sinopartido.subiu", d.nivel).withStyle(ChatFormatting.GOLD), true);
    }

    public static void gastarPonto(ServerPlayer j, Dados d, int qual) {
        if (d.pontos <= 0 || qual < 0 || qual > 3) return;
        d.pontos--;
        switch (qual) { case 0 -> d.forca++; case 1 -> d.vitalidade++; case 2 -> d.destreza++; default -> d.espirito++; }
        d.sujo = true;
        aplicarAtributos(j, d);
    }

    public static void reputacao(ServerPlayer j, Reino r, int delta) {
        Dados d = de(j);
        d.reputacao[r.ordinal()] = Math.clamp(d.reputacao[r.ordinal()] + delta, -100, 100);
        d.sujo = true;
        j.displayClientMessage(Component.translatable(delta >= 0 ? "msg.sinopartido.rep_mais" : "msg.sinopartido.rep_menos", r.nome(), Math.abs(delta))
                .withStyle(delta >= 0 ? ChatFormatting.GREEN : ChatFormatting.RED), true);
    }

    // ---------------------------------------------------------------- atributos do corpo
    public static void aplicarAtributos(ServerPlayer j, Dados d) {
        boolean ok = d.temJuramento();
        mod(j, Attributes.MAX_HEALTH, "vida", ok ? d.juramento.vida + d.especie.vida + d.vitalidade * 1.0 + d.nivel * 0.5 + (d.conjunto == 3 ? 8 : 0) + Arvore.nivel(d, Arvore.CORPO, 0) * 2 + (d.dominou(Forma.CASCA) ? 4 : 0) + (d.dominou(Forma.TITA) ? 6 : 0) + (d.forma == Forma.TITA ? 6 : 0) + (d.fim == 1 ? 10 : 0) : 0, AttributeModifier.Operation.ADD_VALUE);
        mod(j, Attributes.MAX_HEALTH, "rachadura", ok ? -d.rachadura * 0.004 : 0, AttributeModifier.Operation.ADD_MULTIPLIED_TOTAL);
        mod(j, Attributes.ATTACK_DAMAGE, "eco", ok ? (d.eco > 0 ? 0.5 : 0) + (d.fim == 2 ? 0.1 : 0) + (d.dom > 0 ? d.especie == Especie.GUARA || d.especie == Especie.BANDEIRIM ? 0.2 : 0.05 : 0) : 0, AttributeModifier.Operation.ADD_MULTIPLIED_TOTAL);
        mod(j, Attributes.ARMOR, "armadura", ok ? d.especie.armadura + d.vitalidade * 0.2 + Arvore.nivel(d, Arvore.CORPO, 4) * 1.5 + (d.forma == Forma.CASCA ? 5 : 0) : 0, AttributeModifier.Operation.ADD_VALUE);
        mod(j, Attributes.ATTACK_DAMAGE, "forca", ok ? d.poderFisico() - 1 : 0, AttributeModifier.Operation.ADD_MULTIPLIED_TOTAL);
        mod(j, Attributes.ATTACK_DAMAGE, "especie_dano", ok ? d.especie.dano : 0, AttributeModifier.Operation.ADD_VALUE);
        mod(j, Attributes.MOVEMENT_SPEED, "velocidade", ok ? d.especie.velocidade + d.destreza * 0.004 + (d.caminho == Caminho.VANGUARDA ? 0.1 : 0) + (d.conjunto == 3 ? 0.05 : 0) + (d.dominou(Forma.FERA) ? 0.04 : 0) + (d.forma == Forma.FERA ? 0.1 : 0) + (d.dom > 0 ? d.especie == Especie.GUARA ? 0.35 : d.especie == Especie.ARARI ? 0.2 : 0 : 0) : 0, AttributeModifier.Operation.ADD_MULTIPLIED_BASE);
        mod(j, Attributes.ATTACK_SPEED, "destreza", ok ? d.destreza * 0.01 : 0, AttributeModifier.Operation.ADD_MULTIPLIED_BASE);
        mod(j, Attributes.KNOCKBACK_RESISTANCE, "firmeza", ok ? (d.especie == Especie.TATUM ? d.dom > 0 ? 1 : 0.4 : 0) + (d.forma == Forma.TITA ? 0.4 : 0) : 0, AttributeModifier.Operation.ADD_VALUE);
        mod(j, Attributes.JUMP_STRENGTH, "salto", ok && d.especie == Especie.ARARI ? 0.1 : 0, AttributeModifier.Operation.ADD_VALUE);
        mod(j, Attributes.SAFE_FALL_DISTANCE, "queda", ok && d.especie == Especie.ARARI ? 6 : 0, AttributeModifier.Operation.ADD_VALUE);
        mod(j, Attributes.OXYGEN_BONUS, "folego", ok ? (d.especie == Especie.JACARIN ? 8 : d.especie == Especie.CAPIVAR ? 3 : 0) + (br.chede.sinopartido.combate.Formas.tem(d, Forma.CORAL) ? 6 : 0) : 0, AttributeModifier.Operation.ADD_VALUE);
        mod(j, Attributes.WATER_MOVEMENT_EFFICIENCY, "nado", ok ? Math.min(1, (d.especie == Especie.JACARIN ? 0.7 : d.especie == Especie.CAPIVAR ? 0.4 : 0) + (d.forma == Forma.CORAL ? 0.5 : 0)) : 0, AttributeModifier.Operation.ADD_VALUE);
        mod(j, Attributes.ENTITY_INTERACTION_RANGE, "alcance", ok && d.especie == Especie.BANDEIRIM ? d.dom > 0 ? 1.2 : 0.5 : 0, AttributeModifier.Operation.ADD_VALUE);
        mod(j, Attributes.SCALE, "ancestral", ok && d.dom > 0 ? 0.06 + Ancestral.estagio(d.nivel) * 0.05 : 0, AttributeModifier.Operation.ADD_MULTIPLIED_BASE);
        if (j.getHealth() > j.getMaxHealth()) j.setHealth(j.getMaxHealth());
    }

    private static void mod(LivingEntity e, Holder<Attribute> a, String n, double v, AttributeModifier.Operation op) {
        AttributeInstance i = e.getAttribute(a);
        if (i == null) return;
        i.removeModifier(SinoPartido.id(n));
        if (v != 0) i.addTransientModifier(new AttributeModifier(SinoPartido.id(n), v, op));
    }

    // ---------------------------------------------------------------- tick
    private static void tick(ServerPlayer j) {
        Dados d = de(j);
        if (!d.temJuramento()) {
            if (j.tickCount % 200 == 100 && !j.isCreative()) Rede.enviar(j, "escolha", new CompoundTag());
            return;
        }
        for (int i = 0; i < 3; i++) if (d.recargaHab[i] > 0) d.recargaHab[i]--;
        for (int i = 0; i < 32; i++) if (d.recargaFeitico[i] > 0) d.recargaFeitico[i]--;
        if (d.recargaSuprema > 0) d.recargaSuprema--;
        if (d.recargaDupla > 0) d.recargaDupla--;
        if (d.ultimaMuralha > 0) d.ultimaMuralha--;
        Ancestral.tick(j, d); if (j.tickCount % 100 == 0) Conquista.conferir(j, d);
        if (d.nivel >= 30 && j.tickCount % (d.nivel >= 50 ? 6 : 14) == 0 && !j.isInvisible() && Config.ATUAL.aurasPorNivel) Fx.nuvem(j.serverLevel(), Fx.cor(d.nivel >= 50 ? 0xFFD98A : d.juramento.cor), j.position().add(0, 0.1, 0), 1, 0.35, 0.02);
        if (d.especie == Especie.CAPIVAR && j.tickCount % 60 == 0 && j.tickCount - j.getLastHurtByMobTimestamp() > 160) j.heal(1);
        br.chede.sinopartido.combate.Formas.aura(j, d);
        if (d.forma == Forma.GEADA || d.dominou(Forma.GEADA)) j.setTicksFrozen(0);
        if (d.proximoForte > 0) d.proximoForte--;
        if (d.eco > 0) { d.eco--; if (d.eco % 20 == 0) { d.rachadura = Math.min(100, d.rachadura + (d.dominou(Forma.RACHADA) ? 4 : 6)); d.sujo = true; aplicarAtributos(j, d); if (d.rachadura >= 100) d.eco = 0; } if (d.eco == 0) { aplicarAtributos(j, d); d.sujo = true; } if (j.tickCount % 4 == 0) Fx.nuvem(j.serverLevel(), Fx.cor(0xB02A4A), j.position().add(0, 1, 0), 3, 0.35, 0.02); }
        else if (d.rachadura > 0 && j.tickCount % 200 == 0) { d.rachadura = Math.max(0, d.rachadura - 1); aplicarAtributos(j, d); d.sujo = true; }
        if (d.comboTempo > 0 && --d.comboTempo == 0) d.combo = 0;
        if (d.esquiva > 0) d.esquiva--;
        if (d.esquivaRecarga > 0) d.esquivaRecarga--;
        if (d.semVigor > 0) d.semVigor--;
        boolean guardando = j.isUsingItem() && j.getUseItem().getItem() instanceof ReliquiaItem;
        if (d.semVigor == 0) d.vigor = Math.min(d.vigorMax(), d.vigor + (guardando ? 0.35f : j.isSprinting() ? 0.7f : 1.3f) * (d.conjunto == 1 ? 1.3f : 1) * (1 + Arvore.nivel(d, Arvore.CORPO, 1) * 0.1f));
        d.mana = Math.min(d.manaMax(), d.mana + (0.045f + d.espirito * 0.004f) * (1 + Arvore.nivel(d, Arvore.MAGIA, 1) * 0.2f) + d.veioAqui * 0.25f + (d.conjunto == 2 ? 0.05f : 0));

        if (j.tickCount % 20 == 0) {
            Forma fo = j.getMainHandItem().is(Registros.RELIQUIAS.get(d.juramento)) ? Forma.de(j.getMainHandItem()) : null; if (fo != d.forma) { d.forma = fo; aplicarAtributos(j, d); }
            int cj = conjunto(j); if (cj != d.conjunto) { d.conjunto = cj; aplicarAtributos(j, d); if (cj > 0) j.displayClientMessage(Component.translatable("msg.sinopartido.conjunto." + cj).withStyle(ChatFormatting.AQUA), true); }
            d.veioAqui = Veio.intensidade(j.serverLevel(), j.getX(), j.getZ());
            if (d.veioAqui > 0.35f) d.veio = Math.min(100, d.veio + d.veioAqui * 2.0f * (1 + Arvore.nivel(d, Arvore.MAGIA, 4) * 0.25f));
            if ((d.especie == Especie.GUARA || d.especie == Especie.CORUJAL) && j.level().isNight()) j.addEffect(new MobEffectInstance(MobEffects.NIGHT_VISION, 260, 0, true, false, false));
        }
        if (d.especie == Especie.ARARI && !j.onGround() && j.isShiftKeyDown() && j.getDeltaMovement().y < -0.2 && !j.getAbilities().flying)
            j.addEffect(new MobEffectInstance(MobEffects.SLOW_FALLING, 10, 0, true, false, false));
        if (j.tickCount % (d.sujo ? 2 : 10) == 0) sincronizar(j, d);
    }

    /** 1 = sonante, 2 = veio, 3 = cadente, se as quatro peças combinarem. */
    private static int conjunto(ServerPlayer j) {
        int v = 0;
        for (ItemStack s : j.getArmorSlots()) {
            int k = s.getItem() instanceof net.minecraft.world.item.ArmorItem a ? a.getMaterial() == Registros.MAT_SONANTE ? 1 : a.getMaterial() == Registros.MAT_VEIO ? 2 : a.getMaterial() == Registros.MAT_CADENTE ? 3 : 0 : 0;
            if (k == 0 || v != 0 && v != k) return 0;
            v = k;
        }
        return v;
    }

    public static void sincronizar(ServerPlayer j, Dados d) { d.sujo = false; Rede.enviar(j, "dados", d.paraCliente()); }

    private static CompoundTag tagAparencia(ServerPlayer j, Dados d) {
        CompoundTag t = new CompoundTag();
        t.putUUID("quem", j.getUUID()); t.putInt("especie", d.temJuramento() ? d.especie.ordinal() : 0); t.putInt("juramento", d.juramento.ordinal()); t.putInt("titulo", d.titulo); t.putInt("dom", d.dom > 0 ? Ancestral.estagio(d.nivel) : 0);
        return t;
    }

    public static void aparencia(ServerPlayer j, Dados d) { Rede.aoRedor(j, "aparencia", tagAparencia(j, d)); }
}
