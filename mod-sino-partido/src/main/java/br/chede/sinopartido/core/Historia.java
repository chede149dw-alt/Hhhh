package br.chede.sinopartido.core;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.combate.Combate;
import br.chede.sinopartido.entidade.Conversavel;
import br.chede.sinopartido.entidade.Rival;
import br.chede.sinopartido.entidade.TipoChefe;
import br.chede.sinopartido.horda.Horda;
import br.chede.sinopartido.magia.Agenda;
import br.chede.sinopartido.magia.Fx;
import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.network.chat.Component;
import net.minecraft.network.chat.MutableComponent;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.item.ItemStack;

/** A história do sino, em doze capítulos, e as lições dos Primeiros Juramentados. */
public final class Historia {
    private Historia() {}
    private record Cap(Personagem abre, Personagem fecha, int tipo, String alvo, int total, int moedas, int xp) {}
    private static final Cap[] CAPS = {
            new Cap(Personagem.UMBELINO, Personagem.UMBELINO, Missao.SANTUARIO, "-", 1, 30, 120), new Cap(Personagem.UMBELINO, Personagem.IRAE, Missao.FALAR, "irae", 1, 30, 120), new Cap(Personagem.IRAE, Personagem.IRAE, Missao.BADALADA, "-", 1, 60, 300),
            new Cap(Personagem.IRAE, Personagem.BALTAZAR, Missao.FALAR, "baltazar", 1, 40, 200), new Cap(Personagem.BALTAZAR, Personagem.BALTAZAR, Missao.ENTREGA, "sinopartido:lingote_sonante", 12, 80, 400), new Cap(Personagem.BALTAZAR, Personagem.BALTAZAR, Missao.DUELO, "-", 1, 120, 800),
            new Cap(Personagem.BALTAZAR, Personagem.NHANDU, Missao.FALAR, "nhandu", 1, 40, 300), new Cap(Personagem.NHANDU, Personagem.NHANDU, Missao.AVESSO, "-", 1, 120, 900), new Cap(Personagem.NHANDU, Personagem.CORA, Missao.FALAR, "cora", 1, 40, 300),
            new Cap(Personagem.CORA, Personagem.CORA, Missao.ENTREGA, "sinopartido:fragmento_do_sino", 3, 160, 1200), new Cap(Personagem.CORA, Personagem.UMBELINO, Missao.FALAR, "umbelino", 1, 40, 300), new Cap(Personagem.UMBELINO, Personagem.UMBELINO, Missao.CACA, "sinopartido:badalador", 1, 500, 4000)};
    public static final int TOTAL = CAPS.length;

    /** Quem o jogador deve procurar agora, ou null no fim da história. */
    public static Personagem procurar(Dados d) { return d.historia >= TOTAL ? null : d.missaoHistoria == null ? CAPS[d.historia].abre : CAPS[d.historia].fecha; }

    /** Opção de história para mostrar no diálogo desta pessoa: 0 nada, 1 começar, 2 concluir, 3 lembrar. */
    public static int opcao(ServerPlayer j, Dados d, Personagem p) {
        if (d.historia >= TOTAL) return 0;
        Cap c = CAPS[d.historia]; Missao m = d.missaoHistoria;
        if (m == null) return c.abre == p ? 1 : 0;
        if (c.fecha == p && (m.tipo == Missao.FALAR || pronta(j, m))) return 2;
        return c.abre == p || c.fecha == p ? 3 : 0;
    }

    public static boolean pronta(ServerPlayer j, Missao m) { return m.entrega ? j.getInventory().countItem(net.minecraft.core.registries.BuiltInRegistries.ITEM.get(net.minecraft.resources.ResourceLocation.parse(m.alvo))) >= m.total : m.feito >= m.total; }

    public static void conversar(ServerPlayer j, Dados d, Personagem p, Entity quem) {
        int o = opcao(j, d, p); if (o == 0) return;
        int n = d.historia; Cap c = CAPS[n]; String k = "historia.sinopartido." + n;
        if (o == 3) { Conversavel.mostrar(j, quem, new Conversavel.Fala(Component.translatable(k + ".lembra").append("\n\n").append(alvo(j, d.missaoHistoria))).op(0, "sair")); return; }
        if (o == 1) {
            Missao m = new Missao(); m.tipo = c.tipo; m.entrega = c.tipo == Missao.ENTREGA; m.alvo = c.alvo; m.total = c.total; m.moedas = c.moedas; m.xp = c.xp; m.capitulo = 200 + n; d.missaoHistoria = m; d.sujo = true;
            Conversavel.mostrar(j, quem, new Conversavel.Fala(Component.translatable(k, j.getDisplayName()).append("\n\n").append(alvo(j, m))).op(0, "aceitar"));
            if (c.tipo == Missao.DUELO) duelo(j); if (n == TOTAL - 1) chamarFinal(j);
            return;
        }
        Missao m = d.missaoHistoria;
        if (m.entrega && !j.hasInfiniteMaterials()) Carteira.tirar(j, net.minecraft.core.registries.BuiltInRegistries.ITEM.get(net.minecraft.resources.ResourceLocation.parse(m.alvo)), m.total);
        d.missaoHistoria = null; d.historia++; d.sujo = true; Carteira.dar(j, m.moedas); Progresso.ganharXp(j, m.xp);
        if (n == 6) j.getInventory().placeItemBackInInventory(new ItemStack(Registros.CHAVE_AVESSO)); // para o capítulo no Avesso
        if (n == 4) j.getInventory().placeItemBackInInventory(new ItemStack(Registros.FERRO_CADENTE, 3));
        MutableComponent t = Component.translatable(k + ".fim", j.getDisplayName()).append("\n\n").append(Component.translatable("fala.sinopartido.historia_premio", m.moedas, m.xp).withStyle(ChatFormatting.GOLD));
        Conversavel.Fala f = new Conversavel.Fala(t);
        if (d.historia >= TOTAL) f.op(91, "final_refazer").op(92, "final_partido"); else f.op(CAPS[d.historia].abre == p ? 90 : 0, CAPS[d.historia].abre == p ? "historia_segue" : "sair");
        Conversavel.mostrar(j, quem, f); j.level().playSound(null, j.blockPosition(), Registros.SOM_NIVEL, j.getSoundSource(), 1f, 0.9f);
    }

    private static Component alvo(ServerPlayer j, Missao m) { return Component.translatable("fala.sinopartido.historia_objetivo", m.texto()).withStyle(ChatFormatting.GOLD); }

    /** A decisão final muda o mundo do jogador para sempre. */
    public static void decidir(ServerPlayer j, Dados d, int qual, Entity quem) {
        if (d.historia < TOTAL || d.fim != 0) return;
        d.fim = qual; d.sujo = true; Progresso.aplicarAtributos(j, d);
        ServerLevel l = j.serverLevel(); Fx.onda(l, j.position().add(0, 1, 0), 0.9, qual == 1 ? 0xF2D35B : 0x5FF0D0, 90); Combate.som(j, Registros.SOM_BADALADA, 2f, qual == 1 ? 1f : 0.6f);
        Conversavel.mostrar(j, quem, new Conversavel.Fala(Component.translatable("historia.sinopartido.final." + qual, j.getDisplayName())).op(0, "sair"));
        br.chede.sinopartido.rede.Rede.enviar(j, "titulo", Horda.titulo("historia.sinopartido.final." + qual + ".titulo", "historia.sinopartido.final." + qual + ".sub", qual == 1 ? 0xF2D35B : 0x5FF0D0, 0));
    }

    /** Jaciara chega por uma fenda e desafia só este jogador. Pode ser chamada de novo falando com Baltazar. */
    public static void duelo(ServerPlayer j) {
        ServerLevel l = j.serverLevel(); if (!l.getEntitiesOfClass(Rival.class, j.getBoundingBox().inflate(80)).isEmpty()) return;
        j.sendSystemMessage(Component.translatable("msg.sinopartido.rival_vem").withStyle(ChatFormatting.LIGHT_PURPLE));
        Agenda.em(l, 200, () -> {
            if (!j.isAlive() || j.serverLevel() != l || Progresso.de(j).missaoHistoria == null) return;
            BlockPos p = Horda.lugar(l, j.blockPosition(), l.random, l.random.nextDouble() * 6.28); Rival r = Registros.RIVAL.create(l); if (r == null) return;
            r.moveTo(p.getX() + 0.5, p.getY(), p.getZ() + 0.5, 0, 0); r.definirNivel(Math.max(5, Progresso.de(j).nivel)); r.desafiar(j); l.addFreshEntity(r);
            Fx.coluna(l, r.position(), 4, 0x5FF0D0, 80); Fx.onda(l, r.position().add(0, 1, 0), 0.5, 0x5FF0D0, 60); r.playSound(Registros.SOM_FENDA, 2f, 0.7f);
            br.chede.sinopartido.rede.Rede.enviar(j, "titulo", Horda.titulo("personagem.sinopartido.jaciara", "personagem.sinopartido.jaciara.sub", 0xC8D8E8, 0));
        });
    }

    public static void chamarFinal(ServerPlayer j) {
        ServerLevel l = j.serverLevel(); j.sendSystemMessage(Component.translatable("msg.sinopartido.final_vem").withStyle(ChatFormatting.RED));
        for (int k = 0; k < 5; k++) Agenda.em(l, 60 + k * 50, () -> { if (j.isAlive()) { Combate.som(j, Registros.SOM_BADALADA, 2f, 0.5f); Combate.tremer(j, 0.8f); } });
        Agenda.em(l, 320, () -> { if (j.isAlive() && j.serverLevel() == l && Progresso.de(j).missaoHistoria != null) Horda.invocarChefe(l, TipoChefe.BADALADOR, Horda.lugar(l, j.blockPosition(), l.random, l.random.nextDouble() * 6.28), Math.max(20, Progresso.de(j).nivel)); });
    }

    // ---------------------------------------------------------------- lições dos mestres
    public static final int LICOES = 3;
    public static Missao licao(int n) {
        Missao m = new Missao(); m.capitulo = 300 + n; m.alvo = "-"; m.total = 1; m.moedas = 50 + n * 40; m.xp = 300 + n * 400;
        switch (n) { case 0 -> { m.tipo = Missao.CACA; m.alvo = "sinopartido:estilhaco"; m.total = 6; } case 1 -> m.tipo = Missao.ARENA; default -> { m.tipo = Missao.ELITE; m.total = 4; } }
        return m;
    }
}
