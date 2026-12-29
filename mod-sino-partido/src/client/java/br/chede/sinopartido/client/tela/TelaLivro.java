package br.chede.sinopartido.client.tela;

import br.chede.sinopartido.client.Estado;
import br.chede.sinopartido.client.SinoPartidoClient;
import br.chede.sinopartido.combate.Habilidades;
import br.chede.sinopartido.core.Dados;
import br.chede.sinopartido.core.Reino;
import br.chede.sinopartido.entidade.TipoChefe;
import br.chede.sinopartido.magia.Feitico;
import br.chede.sinopartido.rede.Rede;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.client.gui.screens.Screen;
import net.minecraft.network.chat.Component;
import net.minecraft.network.chat.MutableComponent;
import net.minecraft.util.FormattedCharSequence;
import net.minecraft.util.Mth;

/** Livro do Juramentado: atributos, feitiços, reinos, chefes e guia. */
public class TelaLivro extends Screen {
    private static final String[] ABAS = {"heroi", "feiticos", "historia", "missoes", "reinos", "feras", "oficios", "guia"};
    private java.util.List<FormattedCharSequence> dica;
    public int aba; private double rola; private int fimTexto;
    public TelaLivro() { super(Component.translatable("tela.sinopartido.livro")); }
    @Override public boolean isPauseScreen() { return false; }
    @Override public void renderBackground(GuiGraphics g, int mx, int my, float p) { g.fill(0, 0, width, height, 0x80060A14); }

    private static final int W = 340, H = 206;
    private int x() { return width / 2 - W / 2; } private int y() { return Math.max(24, height / 2 - H / 2 + 6); }
    private static MutableComponent tr(String k, Object... a) { return Component.translatable(k, a); }

    @Override public void render(GuiGraphics g, int mx, int my, float p) {
        super.render(g, mx, my, p);
        int x = x(), y = y();
        for (int i = 0; i < 8; i++) { int ax = x + 2 + i * 42; boolean s = i == aba; Ui.painel(g, ax, y - 17, 41, 18); Component c = tr("tela.sinopartido.aba." + ABAS[i]); if (s) g.fill(ax + 1, y - 16, ax + 40, y - 14, Ui.TURQUESA); g.pose().pushPose(); g.pose().translate(ax + 20.5f, y - 9.5f, 0); g.pose().scale(.78f, .78f, 1); g.drawString(font, c, -font.width(c) / 2, 0, s ? Ui.TURQUESA : Ui.dentro(mx, my, ax, y - 17, 41, 17) ? Ui.OURO : Ui.APAGADO); g.pose().popPose(); }
        Ui.painel(g, x, y, W, H);
        switch (aba) { case 0 -> heroi(g, x, y, mx, my); case 1 -> feiticos(g, x, y, mx, my); case 2 -> historia(g, x, y, mx, my); case 3 -> missoes(g, x, y); case 4 -> reinos(g, x, y); case 5 -> feras(g, x, y, mx, my); case 6 -> oficios(g, x, y, mx, my); default -> guia(g, x, y); }
        if (dica != null) { g.renderTooltip(font, dica, mx, my); dica = null; }
    }

    private void heroi(GuiGraphics g, int x, int y, int mx, int my) {
        Dados d = Estado.dados;
        Ui.painel(g, x + 8, y + 8, 92, 126); g.enableScissor(x + 9, y + 9, x + 99, y + 133); Ui.boneco(g, minecraft.player, x + 54, y + 122, 52, Mth.clamp((x + 54 - mx) * -.4f, -50, 50)); g.disableScissor();
        g.pose().pushPose(); g.pose().translate(0, 0, 300);
        Component n = d.juramento.nome(), e = d.especie.nome();
        Ui.icone(g, "juramento_" + d.juramento.id, x + 10, y + 138, 28); g.drawString(font, n, x + 42, y + 142, 0xFF000000 | d.juramento.cor); g.drawString(font, e, x + 42, y + 153, Ui.TEXTO);
        g.drawString(font, tr("tela.sinopartido.nivel", d.nivel, d.xp, d.xpProximo()), x + 110, y + 10, Ui.OURO); g.drawString(font, tr("tela.sinopartido.pontos", d.pontos), x + 110, y + 22, d.pontos > 0 ? Ui.TURQUESA : Ui.APAGADO);
        int[] v = {d.forca, d.vitalidade, d.destreza, d.espirito};
        for (int i = 0; i < 4; i++) { int ay = y + 38 + i * 17; g.drawString(font, tr("atributo.sinopartido." + i), x + 110, ay, Ui.TEXTO); g.drawString(font, "" + v[i], x + 178, ay, Ui.OURO); if (d.pontos > 0) { boolean em = Ui.dentro(mx, my, x + 194, ay - 3, 14, 13); Ui.painel(g, x + 194, ay - 3, 14, 13); g.drawString(font, "+", x + 198, ay, em ? Ui.TURQUESA : Ui.OURO); } }
        g.drawString(font, tr("tela.sinopartido.feitos", d.badaladas), x + 220, y + 38, Ui.APAGADO); g.drawString(font, tr("tela.sinopartido.libertos", d.libertos), x + 220, y + 50, Ui.APAGADO); g.drawString(font, tr("tela.sinopartido.missoes", d.missoesFeitas), x + 220, y + 62, Ui.APAGADO); if (d.masmorras > 0) pequeno(g, tr("tela.sinopartido.masmorras", d.masmorras), x + 220, y + 26, 110, Ui.APAGADO);
        for (int i = 0; i < 4; i++) { boolean tem = (d.fragmentos & 1 << i) != 0; Ui.painel(g, x + 220 + i * 28, y + 76, 25, 25); Ui.icone(g, "chefe_" + TipoChefe.values()[i].id, x + 222 + i * 28, y + 78, 21); if (!tem) g.fill(x + 222 + i * 28, y + 78, x + 243 + i * 28, y + 99, 0xD0101420); }
        if (d.nivel >= br.chede.sinopartido.core.Caminho.NIVEL && d.caminho == br.chede.sinopartido.core.Caminho.NENHUM) {
            var ops = br.chede.sinopartido.core.Caminho.opcoes(d.juramento); g.drawString(font, tr("tela.sinopartido.segundo"), x + 110, y + 108, Ui.TURQUESA);
            for (int i = 0; i < ops.length; i++) { int cy = y + 121 + i * 40; boolean em = Ui.dentro(mx, my, x + 108, cy, 224, 37); Ui.painel(g, x + 108, cy, 224, 37); if (em) Ui.moldura(g, x + 108, cy, 224, 37, Ui.TURQUESA); g.drawString(font, ops[i].nome(), x + 114, cy + 5, Ui.OURO); pequeno(g, ops[i].descricao(), x + 114, cy + 16, 212, Ui.TEXTO); }
            g.pose().popPose(); return;
        }
        if (d.caminho != br.chede.sinopartido.core.Caminho.NENHUM) pequeno(g, d.caminho.nome(), x + 42, y + 164, 64, Ui.TURQUESA);
        for (int i = 0; i < 3; i++) {
            int hy = y + 112 + i * 30; boolean ok = d.nivel >= Habilidades.NIVEL[i]; Ui.icone(g, "hab_" + d.juramento.id + "_" + i, x + 110, hy, 24); String k = "habilidade.sinopartido." + d.juramento.id + "." + i;
            g.drawString(font, tr(k).copy().append(ok ? "  [" + SinoPartidoClient.HABS[i].getTranslatedKeyMessage().getString() + "]" : "  (" + Habilidades.NIVEL[i] + ")"), x + 138, hy + 1, ok ? Ui.OURO : Ui.APAGADO); pequeno(g, tr(k + ".desc"), x + 138, hy + 12, 194, Ui.TEXTO);
        }
        g.pose().popPose();
    }

    private void pequeno(GuiGraphics g, Component c, int x, int y, int larg, int cor) { g.pose().pushPose(); g.pose().translate(x, y, 0); g.pose().scale(.8f, .8f, 1); int i = 0; for (FormattedCharSequence s : font.split(c, (int) (larg / .8f))) g.drawString(font, s, 0, i++ * 10, cor); g.pose().popPose(); }

    private void feiticos(GuiGraphics g, int x, int y, int mx, int my) {
        Dados d = Estado.dados; pequeno(g, tr("tela.sinopartido.dica_voz", SinoPartidoClient.FALAR.getTranslatedKeyMessage(), SinoPartidoClient.LANCAR.getTranslatedKeyMessage(), SinoPartidoClient.RODA.getTranslatedKeyMessage()), x + 8, y + 7, W - 16, Ui.TURQUESA);
        for (Feitico f : Feitico.values()) {
            int i = f.ordinal(), fx = x + 7 + (i % 3) * 109, fy = y + 27 + (i / 3) * 22; boolean s = d.sabe(i), em = Ui.dentro(mx, my, fx, fy, 107, 21);
            Ui.painel(g, fx, fy, 107, 21); if (i == Estado.feiticoAtual) Ui.moldura(g, fx, fy, 107, 21, 0xFF000000 | f.cor); Ui.icone(g, "feitico_" + f.id, fx + 2, fy + 2, 17); if (!s) g.fill(fx + 2, fy + 2, fx + 19, fy + 19, 0xC0101420);
            pequeno(g, s ? Component.literal(f.palavras) : f.nome(), fx + 22, fy + 3, 84, s ? 0xFF000000 | f.cor : Ui.APAGADO);
            pequeno(g, s ? tr("tela.sinopartido.feitico_nivel", d.nivelFeitico(i), f.veio > 0 ? f.veio : f.mana, tr(f.veio > 0 ? "tela.sinopartido.veio" : "tela.sinopartido.mana")) : f.porNivel ? tr("tela.sinopartido.no_nivel_curto", f.nivel) : tr("tela.sinopartido.no_pergaminho", f.nivel), fx + 22, fy + 12, 84, Ui.APAGADO);
            if (em) { var t = new java.util.ArrayList<>(font.split(f.descricao(), 180)); if (s && d.nivelFeitico(i) < 5) t.addAll(font.split(tr("tela.sinopartido.feitico_usos", d.usos[i], Dados.degrau(d.nivelFeitico(i))).withStyle(net.minecraft.ChatFormatting.GRAY), 180)); dica = t; }
        }
    }

    private void historia(GuiGraphics g, int x, int y, int mx, int my) {
        Dados d = Estado.dados; int tot = br.chede.sinopartido.core.Historia.TOTAL; var quem = br.chede.sinopartido.core.Historia.procurar(d);
        g.drawString(font, tr("historia.sinopartido.titulo"), x + 10, y + 9, Ui.OURO); for (int i = 0; i < tot; i++) { int cx = x + 156 + i * 14; g.fill(cx, y + 9, cx + 11, y + 17, i < d.historia ? Ui.OURO : i == d.historia ? Ui.TURQUESA : 0xFF2A3348); }
        Ui.painel(g, x + 8, y + 23, W - 16, 72); int n = Math.min(d.historia, tot - 1);
        g.drawString(font, d.fim != 0 ? tr("historia.sinopartido.final." + d.fim + ".titulo") : tr("historia.sinopartido." + n + ".nome"), x + 15, y + 29, Ui.TURQUESA); pequeno(g, d.fim != 0 ? tr("historia.sinopartido.final." + d.fim + ".sub") : tr("historia.sinopartido." + n + ".resumo"), x + 15, y + 41, W - 32, Ui.TEXTO);
        if (quem != null) pequeno(g, tr(quem.reino == null ? "tela.sinopartido.procure_qualquer" : "tela.sinopartido.procure", quem.nome(), quem.reino == null ? Component.empty() : quem.reino.nome()), x + 15, y + 83, W - 32, Ui.OURO);
        g.drawString(font, tr("tela.sinopartido.elenco"), x + 10, y + 101, Ui.OURO); int k = 0;
        for (var p : br.chede.sinopartido.core.Personagem.values()) {
            if (!p.companheiro()) continue; int cx = x + 8 + (k % 2) * 163, cy = y + 113 + (k++ / 2) * 22; boolean tem = (d.recrutados & p.bit()) != 0, ass = (d.assinaturas & p.bit()) != 0;
            Ui.painel(g, cx, cy, 161, 21); g.fill(cx + 4, cy + 5, cx + 15, cy + 16, tem ? 0xFF000000 | p.especie.cor : 0xFF2A3348); if (ass) g.drawString(font, "★", cx + 6, cy + 7, 0xFFFFD98A);
            pequeno(g, p.nome(), cx + 20, cy + 3, 138, tem ? Ui.OURO : Ui.TEXTO); pequeno(g, tem ? tr(ass ? "tela.sinopartido.com_assinatura" : "tela.sinopartido.no_grupo") : p.fala("exige"), cx + 20, cy + 12, 150, Ui.APAGADO);
        }
    }

    public int fera; private final java.util.Map<Integer, br.chede.sinopartido.entidade.Monstro> modelos = new java.util.HashMap<>();
    private void feras(GuiGraphics g, int x, int y, int mx, int my) {
        var ts = br.chede.sinopartido.entidade.TipoMonstro.values(); int[] ab = Estado.dados.abates; int vistos = 0; for (var t : ts) if (ab[t.ordinal()] > 0) vistos++;
        g.drawString(font, tr("tela.sinopartido.bestiario", vistos, ts.length), x + 10, y + 8, Ui.OURO);
        for (var t : ts) {
            int i = t.ordinal(), cx = x + 8 + i % 2 * 97, cy = y + 21 + i / 2 * 16; boolean em = Ui.dentro(mx, my, cx, cy, 95, 15); Ui.painel(g, cx, cy, 95, 15); if (i == fera) Ui.moldura(g, cx, cy, 95, 15, Ui.TURQUESA);
            g.fill(cx + 3, cy + 4, cx + 10, cy + 11, ab[i] > 0 ? 0xFF000000 | t.cor2 : 0xFF2A3348); pequeno(g, ab[i] > 0 ? Component.translatable("entity.sinopartido." + t.id) : tr("tela.sinopartido.desconhecido"), cx + 13, cy + 4, 90, em ? Ui.OURO : ab[i] > 0 ? Ui.TEXTO : Ui.APAGADO); if (ab[i] >= 50) g.drawString(font, "★", cx + 86, cy + 4, 0xFFFFD98A);
        }
        var t = ts[Math.floorMod(fera, ts.length)]; int n = ab[t.ordinal()], px = x + 206; Ui.painel(g, px, y + 8, 126, 100); Ui.painel(g, px, y + 110, 126, 88);
        var m = modelos.computeIfAbsent(t.ordinal(), k -> br.chede.sinopartido.Registros.MONSTROS.get(t).create(minecraft.level)); m.tickCount = minecraft.player.tickCount;
        g.enableScissor(px + 1, y + 9, px + 125, y + 107); int e = (int) (70 / Math.max(t.altura, t.largura * 1.15f)); if (n == 0) com.mojang.blaze3d.systems.RenderSystem.setShaderColor(0, 0, 0, 1); Ui.boneco(g, m, px + 63, y + 58 + (int) (e * t.altura / 2), Math.min(52, e), (minecraft.player.tickCount * 1.5f) % 360); com.mojang.blaze3d.systems.RenderSystem.setShaderColor(1, 1, 1, 1); g.disableScissor();
        g.drawString(font, n > 0 ? Component.translatable("entity.sinopartido." + t.id) : tr("tela.sinopartido.desconhecido"), px + 6, y + 115, Ui.OURO); if (n == 0) return;
        pequeno(g, tr("tela.sinopartido.abates", n), px + 6, y + 126, 116, Ui.APAGADO); pequeno(g, Component.translatable("bestiario.sinopartido." + t.id), px + 6, y + 136, 116, Ui.TEXTO);
        if (n >= 10) { pequeno(g, tr("tela.sinopartido.fraco", t.fraco.nome()), px + 6, y + 178, 116, Ui.TEXTO); pequeno(g, tr("tela.sinopartido.forte", t.forte.nome()), px + 6, y + 187, 116, Ui.TEXTO); } else pequeno(g, tr("tela.sinopartido.fraco_oculto"), px + 6, y + 178, 116, Ui.APAGADO);
    }

    private void oficios(GuiGraphics g, int x, int y, int mx, int my) {
        Dados d = Estado.dados; int k = 0;
        for (var p : br.chede.sinopartido.core.Profissao.values()) { // quatro ofícios
            int n = p.nivel(d), xp = d.oficios[k], de = br.chede.sinopartido.core.Profissao.preciso(n), ate = br.chede.sinopartido.core.Profissao.preciso(Math.min(10, n + 1)), py = y + 8 + k++ * 28; Ui.painel(g, x + 8, py, 158, 27); g.drawString(font, p.nome().copy().append(" " + n), x + 13, py + 4, 0xFF000000 | p.cor); pequeno(g, p.descricao(), x + 13, py + 14, 150, Ui.APAGADO);
            float q = n >= 10 ? 1 : (xp - de) / (float) (ate - de); g.fill(x + 98, py + 6, x + 160, py + 10, 0xFF0A0E18); g.fill(x + 98, py + 6, x + 98 + (int) (62 * q), py + 10, 0xFF000000 | p.cor);
        }
        var rs = br.chede.sinopartido.core.Receita.values(); g.drawString(font, tr("tela.sinopartido.receitas", Integer.bitCount(d.receitas), rs.length), x + 10, y + 124, Ui.OURO);
        for (int i = 0; i < rs.length; i++) {
            int cx = x + 8 + i % 5 * 32, cy = y + 136 + i / 5 * 32; boolean sabe = (d.receitas & 1 << i) != 0, em = Ui.dentro(mx, my, cx, cy, 30, 30); Ui.painel(g, cx, cy, 30, 30); if (sabe) g.renderItem(new net.minecraft.world.item.ItemStack(rs[i].prato()), cx + 7, cy + 7); else g.drawString(font, "?", cx + 12, cy + 11, Ui.APAGADO);
            if (em) { var t = new java.util.ArrayList<FormattedCharSequence>(); if (!sabe) t.add(tr("tela.sinopartido.receita_oculta").getVisualOrderText()); else { t.add(rs[i].prato().getDescription().getVisualOrderText()); for (var s : rs[i].mostra()) t.add(Component.literal("· ").append(s.getHoverName()).withStyle(net.minecraft.ChatFormatting.GRAY).getVisualOrderText()); } dica = t; }
        }
        Ui.painel(g, x + 172, y + 8, 161, 27); g.drawString(font, tr("tela.sinopartido.patente", Component.translatable("patente.sinopartido." + br.chede.sinopartido.core.Profissao.patente(d))), x + 178, y + 17, Ui.OURO);
        g.drawString(font, tr("tela.sinopartido.titulos"), x + 174, y + 44, Ui.OURO); pequeno(g, tr("tela.sinopartido.titulo_dica"), x + 174, y + 56, 160, Ui.APAGADO); k = 0;
        for (var c : br.chede.sinopartido.core.Conquista.values()) {
            if (!c.titulo) continue; int cx = x + 172 + k % 2 * 81, cy = y + 72 + k++ / 2 * 16; boolean tem = c.tem(d), em = Ui.dentro(mx, my, cx, cy, 80, 15); Ui.painel(g, cx, cy, 80, 15); if (d.titulo == c.ordinal()) Ui.moldura(g, cx, cy, 80, 15, Ui.TURQUESA);
            float z = Math.min(.8f, 74f / font.width(c.nomeTitulo())); g.pose().pushPose(); g.pose().translate(cx + 3, cy + 4.5f, 0); g.pose().scale(z, z, 1); g.drawString(font, c.nomeTitulo(), 0, 0, tem ? em ? Ui.TURQUESA : Ui.TEXTO : 0xFF5A6070); g.pose().popPose(); if (em) dica = font.split(tr("tela.sinopartido.titulo_falta", tr("conquista.sinopartido." + c.id() + ".desc")), 180);
        }
    }

    private void missoes(GuiGraphics g, int x, int y) {
        Dados d = Estado.dados; int ty = y + 9;
        for (Reino r : Reino.values()) {
            int feitos = d.campanha[r.ordinal()]; Ui.icone(g, "reino_" + r.id, x + 9, ty, 26); g.drawString(font, tr("campanha.sinopartido." + r.id + ".titulo"), x + 41, ty, 0xFF000000 | r.cor);
            for (int i = 0; i < 5; i++) { int cx = x + 236 + i * 19; Ui.painel(g, cx, ty, 16, 16); if (i < feitos) Ui.icone(g, "rei", cx + 2, ty + 2, 12); else g.drawString(font, "" + (i + 1), cx + 5, ty + 4, Ui.APAGADO); }
            boolean aqui = d.missaoReal != null && d.missaoReal.reino == r.ordinal();
            pequeno(g, aqui ? d.missaoReal.texto().copy().append(d.missaoReal.entrega ? "" : "  " + d.missaoReal.feito + "/" + d.missaoReal.total) : tr(feitos >= 5 ? "tela.sinopartido.campanha_fim" : "tela.sinopartido.campanha_va"), x + 41, ty + 12, 188, aqui ? Ui.OURO : Ui.APAGADO); ty += 36;
        }
        g.fill(x + 10, ty, x + W - 10, ty + 1, Ui.LATAO2); g.drawString(font, tr("tela.sinopartido.contrato"), x + 12, ty + 7, Ui.OURO); pequeno(g, d.missao == null ? tr("tela.sinopartido.sem_contrato") : d.missao.texto(), x + 12, ty + 19, 300, Ui.TEXTO);
        g.drawString(font, tr("tela.sinopartido.arenas", d.arenas), x + 12, ty + 33, Ui.APAGADO);
    }

    private void reinos(GuiGraphics g, int x, int y) {
        for (Reino r : Reino.values()) {
            int ry = y + 10 + r.ordinal() * 48, rep = Estado.dados.reputacao[r.ordinal()]; Ui.icone(g, "reino_" + r.id, x + 10, ry, 36);
            g.drawString(font, r.nome(), x + 54, ry, 0xFF000000 | r.cor); pequeno(g, r.lema(), x + 54, ry + 11, 270, Ui.APAGADO);
            int bx = x + 54, by = ry + 24, w = 200; g.fill(bx - 1, by - 1, bx + w + 1, by + 7, 0xFF0A0E18); g.fill(bx, by, bx + w, by + 6, 0xFF232B40); int m = bx + w / 2, q = m + rep; g.fill(Math.min(m, q), by, Math.max(m, q), by + 6, rep >= 0 ? 0xFF000000 | r.cor : 0xFFC04040); g.fill(m, by - 2, m + 1, by + 8, Ui.LATAO);
            g.drawString(font, tr("rep.sinopartido." + (rep <= -50 ? 0 : rep < 0 ? 1 : rep < 15 ? 2 : rep < 40 ? 3 : rep < 75 ? 4 : 5)).copy().append(" " + rep), bx + w + 8, by - 1, Ui.TEXTO);
        }
    }

    private void guia(GuiGraphics g, int x, int y) {
        g.enableScissor(x + 4, y + 4, x + W - 4, y + H - 4); int ty = y + 10 - (int) rola, y0 = ty;
        for (int i = 0; net.minecraft.client.resources.language.I18n.exists("guia.sinopartido." + i); i++) {
            g.drawString(font, tr("guia.sinopartido." + i + ".t"), x + 12, ty, Ui.OURO); ty += 12;
            for (FormattedCharSequence s : font.split(tr("guia.sinopartido." + i, SinoPartidoClient.FALAR.getTranslatedKeyMessage(), SinoPartidoClient.ESQUIVA.getTranslatedKeyMessage(), SinoPartidoClient.RODA.getTranslatedKeyMessage()), W - 30)) { g.drawString(font, s, x + 12, ty, Ui.TEXTO); ty += 10; } ty += 7;
        }
        fimTexto = ty - y0 - H + 20; g.disableScissor(); int bh = Math.max(16, (H - 16) * H / Math.max(H, ty - y0)), by = y + 8 + (int) ((H - 16 - bh) * rola / Math.max(1, fimTexto)); g.fill(x + W - 6, by, x + W - 4, by + bh, Ui.LATAO);
    }

    @Override public boolean mouseScrolled(double mx, double my, double h, double v) { rola = Mth.clamp(rola - v * 14, 0, Math.max(0, fimTexto)); return true; }
    @Override public boolean mouseClicked(double mx, double my, int b) {
        int x = x(), y = y();
        for (int i = 0; i < 8; i++) if (Ui.dentro(mx, my, x + 2 + i * 42, y - 17, 41, 17)) { aba = i; rola = 0; return true; }
        if (aba == 0 && Estado.dados.nivel >= br.chede.sinopartido.core.Caminho.NIVEL && Estado.dados.caminho == br.chede.sinopartido.core.Caminho.NENHUM) { var ops = br.chede.sinopartido.core.Caminho.opcoes(Estado.dados.juramento); for (int i = 0; i < ops.length; i++) if (Ui.dentro(mx, my, x + 108, y + 121 + i * 40, 224, 37)) { SinoPartidoClient.enviar(Rede.CAMINHO, ops[i].ordinal(), 0, 0); return true; } }
        if (aba == 0) for (int i = 0; i < 4; i++) if (Ui.dentro(mx, my, x + 194, y + 35 + i * 17, 14, 13)) { SinoPartidoClient.enviar(Rede.ATRIBUTO, i, 0, 0); return true; }
        if (aba == 6) for (int i = 0, k = 0; i < br.chede.sinopartido.core.Conquista.values().length; i++) if (br.chede.sinopartido.core.Conquista.values()[i].titulo) { if (Ui.dentro(mx, my, x + 172 + k % 2 * 81, y + 72 + k / 2 * 16, 80, 15)) { SinoPartidoClient.enviar(Rede.TITULO, i + 1, 0, 0); return true; } k++; }
        if (aba == 5) for (int i = 0; i < br.chede.sinopartido.entidade.TipoMonstro.values().length; i++) if (Ui.dentro(mx, my, x + 8 + i % 2 * 97, y + 21 + i / 2 * 16, 95, 15)) { fera = i; return true; }
        if (aba == 1) for (Feitico f : Feitico.values()) if (Estado.dados.sabe(f.ordinal()) && Ui.dentro(mx, my, x + 7 + (f.ordinal() % 3) * 109, y + 27 + (f.ordinal() / 3) * 22, 107, 21)) { Estado.feiticoAtual = f.ordinal(); return true; }
        return super.mouseClicked(mx, my, b);
    }
    @Override public boolean keyPressed(int k, int s, int m) { if (SinoPartidoClient.LIVRO.matches(k, s)) { onClose(); return true; } return super.keyPressed(k, s, m); }
}
