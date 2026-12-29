package br.chede.sinodev;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.combate.Combate;
import br.chede.sinopartido.combate.Habilidades;
import br.chede.sinopartido.core.*;
import br.chede.sinopartido.entidade.*;
import br.chede.sinopartido.horda.Horda;
import br.chede.sinopartido.magia.Conjuracao;
import br.chede.sinopartido.magia.Feitico;
import net.fabricmc.fabric.api.event.player.AttackEntityCallback;
import net.fabricmc.fabric.api.gametest.v1.FabricGameTest;
import net.minecraft.core.BlockPos;
import net.minecraft.gametest.framework.GameTest;
import net.minecraft.gametest.framework.GameTestHelper;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.util.RandomSource;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.EquipmentSlot;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.monster.Zombie;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.GameType;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.phys.Vec3;

import java.util.*;

public class Testes implements FabricGameTest {
    private static void chao(GameTestHelper h) { for (int x = 0; x < 8; x++) for (int z = 0; z < 8; z++) h.setBlock(x, 0, z, Blocks.STONE); }
    private static ServerPlayer heroi(GameTestHelper h, Juramento j) {
        ServerPlayer p = h.makeMockServerPlayerInLevel(); p.setGameMode(GameType.SURVIVAL); chao(h);
        Vec3 v = h.absoluteVec(new Vec3(3.5, 1, 1.5)); p.moveTo(v.x, v.y, v.z, 0, 0); p.setYHeadRot(0);
        Progresso.escolher(p, Especie.HUMANO, j); p.setItemInHand(InteractionHand.MAIN_HAND, new ItemStack(Registros.RELIQUIAS.get(j)));
        campo(ServerPlayer.class, p, "spawnInvulnerableTime", 0);
        return p;
    }
    private static void campo(Class<?> c, Object o, String n, int v) { String real = n.equals("spawnInvulnerableTime") ? "field_13998" : "field_6273"; try { java.lang.reflect.Field f; try { f = c.getDeclaredField(n); } catch (NoSuchFieldException e) { f = c.getDeclaredField(real); } f.setAccessible(true); f.setInt(o, v); } catch (Exception e) { throw new RuntimeException(e); } }
    private static Zombie zumbi(GameTestHelper h, double x, double z) { Zombie q = h.spawnWithNoFreeWill(EntityType.ZOMBIE, new Vec3(x, 1, z)); q.setItemSlot(EquipmentSlot.HEAD, new ItemStack(Items.IRON_HELMET)); return q; }
    private static void vestir(ServerPlayer p) { p.getMainHandItem().forEachModifier(EquipmentSlot.MAINHAND, (a, m) -> { var i = p.getAttribute(a); if (i != null) { i.removeModifier(m.id()); i.addTransientModifier(m); } }); }
    private static void fim(ServerPlayer p) { p.server.getPlayerList().remove(p); }

    @GameTest(template = EMPTY_STRUCTURE) public void palavras(GameTestHelper h) {
        for (Feitico f : Feitico.values()) h.assertTrue(Feitico.ouvir(f.palavras) == f, "não reconhece " + f.palavras);
        h.assertTrue(Feitico.ouvir("estrela") == Feitico.ESTRELA_VIVA, "parcial"); h.assertTrue(Feitico.ouvir("vento") == null, "ambíguo deve falhar"); h.assertTrue(Feitico.ouvir("do vento") == Feitico.ASAS_DO_VENTO, "desempate"); h.assertTrue(Feitico.ouvir("bom dia") == null, "conversa"); h.assertTrue(Feitico.ouvir("") == null, "vazio");
        h.assertTrue(Feitico.ouvir("DRAGÃO ANTIGO!") == Feitico.DRAGAO_ANTIGO, "acento e maiúscula"); h.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE) public void salvarDados(GameTestHelper h) {
        Dados d = new Dados(); d.juramento = Juramento.LANCEIRO; d.especie = Especie.ARARI; d.nivel = 17; d.reputacao[2] = -30; d.premios[1] = 2; d.feiticos = 77; d.missao = new Missao(); d.missao.alvo = "minecraft:zombie"; d.missao.total = 5;
        CompoundTag t = d.salvar(); Dados e = Dados.ler(t); h.assertTrue(e.salvar().equals(t) && e.juramento == Juramento.LANCEIRO && e.reputacao[2] == -30 && e.missao.total == 5, "ida e volta"); h.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE) public void hordaCresce(GameTestHelper h) {
        int ant = 0; for (int n = 1; n <= 12; n++) { int q = Horda.quantos(n, 1, 1); h.assertTrue(q >= ant, "encolheu"); ant = q; }
        h.assertTrue(Horda.quantos(5, 2, 1) < Horda.quantos(5, 2, 3), "grupo maior = horda maior"); h.assertTrue(Horda.quantos(12, 3, 1) > Horda.quantos(1, 1, 1) * 2, "cresce de verdade");
        h.assertFalse(Horda.sortear(RandomSource.create(1), 1, 1, 9).contains(TipoMonstro.BADALO), "badalo cedo demais"); h.assertTrue(Horda.sortear(RandomSource.create(1), 5, 2, 12).contains(TipoMonstro.BADALO), "faltou badalo"); h.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE) public void nivelEAtributos(GameTestHelper h) {
        ServerPlayer p = heroi(h, Juramento.GUARDIAO); Dados d = Progresso.de(p); float v = p.getMaxHealth(); h.assertTrue(v > 27, "vida do guardião " + v); Progresso.ganharXp(p, 5000);
        h.assertTrue(d.nivel > 5 && d.pontos == (d.nivel - 1) * 2, "nível/pontos"); h.assertTrue(d.sabe(Feitico.VENTO_CORTANTE.ordinal()), "aprende por nível"); int pt = d.pontos; Progresso.gastarPonto(p, d, 1); h.assertTrue(d.pontos == pt - 1 && p.getMaxHealth() > v, "ponto"); fim(p); h.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE) public void comboEHabilidades(GameTestHelper h) {
        ServerPlayer p = heroi(h, Juramento.GUERREIRO); Dados d = Progresso.de(p); d.nivel = 20; Zombie a = zumbi(h, 3.5, 3.5), b = zumbi(h, 4.8, 3.3); float vb = b.getHealth();
        for (int i = 0; i < 3; i++) { a.setHealth(20); campo(LivingEntity.class, p, "attackStrengthTicker", 100); AttackEntityCallback.EVENT.invoker().interact(p, p.level(), InteractionHand.MAIN_HAND, a, null); if (i < 2) h.assertTrue(d.combo == i + 1, "combo " + d.combo); }
        h.assertTrue(d.combo == 0, "finalizador zera"); h.assertTrue(b.getHealth() < vb, "finalizador atinge o vizinho");
        d.vigor = 100; Habilidades.usar(p, d, 0); h.assertTrue(d.recargaHab[0] > 0 && d.vigor == 80, "habilidade gasta vigor"); Habilidades.usar(p, d, 0); h.assertTrue(d.vigor == 80, "recarga bloqueia"); fim(p); h.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE) public void defesaEEsquiva(GameTestHelper h) {
        ServerPlayer p = heroi(h, Juramento.GUARDIAO); Dados d = Progresso.de(p); Zombie z = zumbi(h, 3.5, 3); float v = p.getHealth();
        p.startUsingItem(InteractionHand.MAIN_HAND); p.hurt(p.damageSources().mobAttack(z), 6); h.assertTrue(p.getHealth() == v, "aparo anula"); h.assertTrue(z.hasEffect(Registros.ATORDOADO), "aparo atordoa");
        p.stopUsingItem(); d.vigor = 100; Combate.esquivar(p, d, 180); h.assertTrue(d.esquiva > 0 && d.vigor == 75, "esquiva"); p.hurt(p.damageSources().mobAttack(z), 6); h.assertTrue(p.getHealth() == v, "invulnerável na esquiva"); d.esquiva = 0; p.hurt(p.damageSources().mobAttack(z), 6); h.assertTrue(p.getHealth() < v, "sem defesa fere"); fim(p); h.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE, timeoutTicks = 200) public void todosOsFeiticos(GameTestHelper h) {
        ServerPlayer p = heroi(h, Juramento.LANCEIRO); Dados d = Progresso.de(p); d.nivel = 40; d.feiticos = -1; zumbi(h, 3.5, 5);
        for (Feitico f : Feitico.values()) h.runAfterDelay(1 + f.ordinal() * 3L, () -> { d.mana = 200; d.veio = 100; h.assertTrue(Conjuracao.conjurar(p, d, f.ordinal(), true), "falhou " + f.id); h.assertFalse(Conjuracao.conjurar(p, d, f.ordinal(), false), "sem recarga " + f.id); });
        h.runAfterDelay(100, () -> { d.recargaFeitico = new int[32]; d.mana = 0; h.assertFalse(Conjuracao.conjurar(p, d, 0, true), "sem mana"); fim(p); h.succeed(); });
    }

    @GameTest(template = EMPTY_STRUCTURE, timeoutTicks = 200) public void monstrosAtacam(GameTestHelper h) {
        chao(h); Companheiro c = Registros.COMPANHEIRO.create(h.getLevel()); c.configurar(Especie.TATUM, Companheiro.Papel.LAMINA, 10, false); c.setNoAi(true); c.moveTo(h.absoluteVec(new Vec3(4, 1, 4))); h.getLevel().addFreshEntity(c); float vida = c.getHealth();
        Monstro m = Registros.MONSTROS.get(TipoMonstro.RASTEJO).create(h.getLevel()); m.moveTo(h.absoluteVec(new Vec3(4, 1, 2))); m.definirNivel(5); h.assertTrue(m.getMaxHealth() > 14 && m.nivel() == 5, "nível escala"); h.getLevel().addFreshEntity(m); m.setTarget(c); boolean[] golpeou = {false};
        h.onEachTick(() -> golpeou[0] |= m.golpe() != 0); h.succeedWhen(() -> { h.assertTrue(golpeou[0], "não golpeou"); h.assertTrue(c.getHealth() < vida || !m.isAlive(), "ninguém se feriu"); c.discard(); m.discard(); });
    }

    @GameTest(template = EMPTY_STRUCTURE) public void companheiroNaoMorre(GameTestHelper h) {
        ServerPlayer p = heroi(h, Juramento.ARQUEIRO); Companheiro c = Registros.COMPANHEIRO.create(h.getLevel()); c.configurar(Especie.GUARA, Companheiro.Papel.CURA, 3, true); c.moveTo(p.position()); h.getLevel().addFreshEntity(c);
        c.hurt(c.damageSources().generic(), 100); h.assertTrue(c.isAlive() && c.cativo(), "cativo protegido"); c.libertar(p); h.assertTrue(!c.cativo() && Progresso.de(p).libertos == 1, "libertar"); c.responder(p, 1); h.assertTrue(p.getUUID().equals(c.donoId()), "entra no grupo");
        c.invulnerableTime = 0; c.hurt(c.damageSources().generic(), 1000); h.assertTrue(c.isAlive() && c.ferido(), "cai ferido, não morre");
        CompoundTag t = new CompoundTag(); c.saveWithoutId(t); Companheiro n = Registros.COMPANHEIRO.create(h.getLevel()); n.load(t); h.assertTrue(p.getUUID().equals(n.donoId()) && n.ferido() && n.nivel() == 3, "salva e carrega"); c.discard(); fim(p); h.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE) public void lojasEContratos(GameTestHelper h) {
        ServerPlayer p = heroi(h, Juramento.GUERREIRO); Dados d = Progresso.de(p);
        for (Morador.Oficio o : new Morador.Oficio[]{Morador.Oficio.FERREIRO, Morador.Oficio.MAGO, Morador.Oficio.MERCADOR, Morador.Oficio.ESTALAJADEIRO, Morador.Oficio.GUILDA}) for (Reino r : Reino.values()) { Morador m = Registros.MORADOR.create(h.getLevel()).configurar(o, r.povo, r, 0); h.assertTrue(m.getOffers().size() >= 3, o + " vazio em " + r); m.getOffers().forEach(q -> h.assertTrue(!q.getResult().isEmpty() && q.getBaseCostA().getCount() <= 64, "oferta ruim")); }
        Morador g = Registros.MORADOR.create(h.getLevel()).configurar(Morador.Oficio.GUILDA, Especie.HUMANO, Reino.VALMORIA, 0); g.moveTo(p.position()); h.getLevel().addFreshEntity(g); g.responder(p, 3); h.assertTrue(d.missao != null, "ganhou contrato"); d.missao.entrega = false; d.missao.feito = d.missao.total; int xp = d.xp, nv = d.nivel; g.responder(p, 4); h.assertTrue(d.missao == null && d.missoesFeitas == 1 && d.reputacao[0] > 0 && (d.xp > xp || d.nivel > nv), "pagou"); g.discard(); fim(p); h.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE, timeoutTicks = 400) public void chefesLutamEMorrem(GameTestHelper h) {
        ServerLevel l = h.getLevel(); BlockPos o = h.absolutePos(new BlockPos(4, 1, 4)); List<Chefe> v = new ArrayList<>(); Set<String> golpes = new TreeSet<>();
        for (int x = -12; x <= 12; x++) for (int z = -12; z <= 12; z++) l.setBlockAndUpdate(o.offset(x, 39, z), Blocks.STONE.defaultBlockState());
        Companheiro alvo = Registros.COMPANHEIRO.create(l); alvo.configurar(Especie.TATUM, Companheiro.Papel.LANCA, 60, false); alvo.moveTo(o.getX(), o.getY() + 40, o.getZ()); l.addFreshEntity(alvo);
        for (TipoChefe t : TipoChefe.values()) { Chefe c = Registros.CHEFES.get(t).create(l); c.moveTo(o.getX() + 6 * (t.ordinal() % 2 == 0 ? 1 : -1), o.getY() + 41, o.getZ() + 6 * (t.ordinal() < 2 ? 1 : -1)); c.definirNivel(3); l.addFreshEntity(c); v.add(c); }
        h.onEachTick(() -> v.forEach(c -> { if (!c.isAlive()) return; alvo.setHealth(alvo.getMaxHealth()); alvo.moveTo(o.getX(), o.getY() + 40, o.getZ()); if (!alvo.ferido()) c.setTarget(alvo); if (c.golpe() != 0) golpes.add(c.tipo + ":" + Chefe.Golpe.values()[c.golpe()]); }));
        h.runAfterDelay(120, () -> v.forEach(c -> c.setHealth(c.getMaxHealth() * .5f)));
        h.runAfterDelay(300, () -> { System.out.println("GOLPES " + golpes); for (Chefe c : v) h.assertTrue(c.fase() >= 2, c.tipo + " não mudou de fase"); for (TipoChefe t : TipoChefe.values()) h.assertTrue(golpes.stream().filter(g -> g.startsWith(t.name())).count() >= 2, t + " usou poucos golpes"); v.forEach(LivingEntity::kill); alvo.discard(); h.succeed(); });
    }

    // ================================================================ versão 1.1
    @GameTest(template = EMPTY_STRUCTURE) public void temperaERefino(GameTestHelper h) {
        ServerPlayer p = heroi(h, Juramento.GUERREIRO); Dados d = Progresso.de(p); d.nivel = 30; vestir(p); double antes = Combate.danoBase(p); ItemStack s = p.getMainHandItem();
        Morador m = Registros.MORADOR.create(h.getLevel()).configurar(Morador.Oficio.FERREIRO, Especie.HUMANO, Reino.VALMORIA, 0); m.moveTo(p.position()); h.getLevel().addFreshEntity(m);
        m.responder(p, 34); h.assertTrue(Tempera.de(s) == 0, "sem material não tempera");
        for (int t = 1; t <= 3; t++) { for (ItemStack c : Tempera.custo(t)) p.getInventory().add(c.copy()); Carteira.dar(p, Tempera.PRECO[t]); int di = Carteira.total(p); m.responder(p, 34); h.assertTrue(Tempera.de(s) == t, "têmpera " + t); h.assertTrue(Carteira.total(p) == di - Tempera.PRECO[t], "cobrou certo"); }
        Tempera.aplicar(s, 3, 10); vestir(p); h.assertTrue(Combate.danoBase(p) > antes * 1.8, "ficou mais forte: " + antes + " -> " + Combate.danoBase(p)); d.recargaSuprema = 0; br.chede.sinopartido.combate.Supremas.usar(p, d); h.assertTrue(d.recargaSuprema > 0, "supremo"); m.discard(); fim(p); h.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE) public void carteira(GameTestHelper h) {
        ServerPlayer p = heroi(h, Juramento.GUERREIRO); p.getInventory().clearContent(); p.getInventory().add(new ItemStack(Registros.COROA, 2)); p.getInventory().add(new ItemStack(Registros.DOBRAO, 5));
        h.assertTrue(Carteira.total(p) == 55, "soma"); h.assertTrue(Carteira.pagar(p, 17), "paga"); h.assertTrue(Carteira.total(p) == 38, "troco: " + Carteira.total(p)); h.assertFalse(Carteira.pagar(p, 39), "não fia"); h.assertTrue(Carteira.total(p) == 38, "nada sumiu"); fim(p); h.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE) public void campanhaDoRei(GameTestHelper h) {
        ServerPlayer p = heroi(h, Juramento.LANCEIRO); Dados d = Progresso.de(p);
        for (Reino r : Reino.values()) { Morador rei = Registros.MORADOR.create(h.getLevel()).configurar(Morador.Oficio.REI, r.povo, r, 0); rei.moveTo(p.position()); h.getLevel().addFreshEntity(rei);
            for (int c = 0; c < 5; c++) { rei.responder(p, 10); h.assertTrue(d.missaoReal != null && d.missaoReal.capitulo == c + 1, r + " cap " + c); Missao m = d.missaoReal; rei.responder(p, 11); h.assertTrue(d.missaoReal != null, "não paga antes da hora"); int di = Carteira.total(p);
                if (m.entrega) p.getInventory().add(new ItemStack(net.minecraft.core.registries.BuiltInRegistries.ITEM.get(net.minecraft.resources.ResourceLocation.parse(m.alvo)), m.total)); else for (int k = 0; k < m.total; k++) Progresso.marcar(p, m.tipo, m.alvo);
                rei.responder(p, 11); h.assertTrue(d.campanha[r.ordinal()] == c + 1 && Carteira.total(p) >= di + m.moedas, r + " pagou cap " + c); p.getInventory().clearContent(); }
            rei.discard(); }
        CompoundTag t = d.salvar(); h.assertTrue(Dados.ler(t).campanha[3] == 5, "salva"); fim(p); h.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE, timeoutTicks = 200) public void mercadoAudicaoEEnsino(GameTestHelper h) {
        ServerPlayer p = heroi(h, Juramento.ARQUEIRO); Dados d = Progresso.de(p); d.nivel = 20; ServerLevel l = h.getLevel(); Morador s = Registros.MORADOR.create(l).configurar(Morador.Oficio.SOMBRA, Especie.GUARA, Reino.VALMORIA, 0); s.moveTo(p.position()); l.addFreshEntity(s);
        Companheiro c = Registros.COMPANHEIRO.create(l); c.configurar(Especie.HUMANO, Companheiro.Papel.CURA, 10, true); c.moveTo(p.position().add(1.5, 0, 0)); l.addFreshEntity(c); p.getInventory().clearContent();
        c.responder(p, 23); h.assertTrue(c.cativo(), "sem dinheiro não solta"); Carteira.dar(p, c.resgate()); c.responder(p, 22); c.responder(p, 23); h.assertTrue(!c.cativo() && Carteira.total(p) == 0, "liberdade paga"); c.responder(p, 1);
        double v = c.getMaxHealth(); h.assertTrue(c.botao(p, 1) && c.getMaxHealth() > v, "treino sobe atributo"); h.assertTrue(c.sabe(Feitico.AGUA_CALMA), "curandeiro cura");
        h.assertFalse(c.botao(p, MenuCompanheiro.ENSINAR + Feitico.VENTO_CORTANTE.ordinal()), "jogador precisa saber"); d.feiticos |= Feitico.VENTO_CORTANTE.bit(); p.getInventory().add(new ItemStack(Registros.ESSENCIA, 3)); h.assertTrue(c.botao(p, MenuCompanheiro.ENSINAR + Feitico.VENTO_CORTANTE.ordinal()) && c.sabe(Feitico.VENTO_CORTANTE), "ensinou");
        MenuCompanheiro m = new MenuCompanheiro(1, p.getInventory(), c); m.slots.get(1).set(new ItemStack(Registros.PEITORAL_VEIO)); h.assertTrue(c.getItemBySlot(EquipmentSlot.CHEST).is(Registros.PEITORAL_VEIO), "veste armadura"); h.assertFalse(m.slots.get(0).mayPlace(new ItemStack(Registros.PEITORAL_VEIO)), "vaga errada recusa");
        CompoundTag t = new CompoundTag(); c.saveWithoutId(t); Companheiro n = Registros.COMPANHEIRO.create(l); n.load(t); h.assertTrue(n.sabe(Feitico.VENTO_CORTANTE) && n.nota().equals(c.nota()) && Math.abs(n.getMaxHealth() - c.getMaxHealth()) < .01, "ficha salva");
        Zombie z = zumbi(h, 3.5, 5); z.setHealth(20); d.mana = 200; h.assertTrue(br.chede.sinopartido.magia.Dupla.conjurar(p, d, Feitico.CHAMA.ordinal(), true), "dupla"); h.runAfterDelay(100, () -> { h.assertTrue(!z.isAlive() || z.getHealth() < 20, "dupla fere"); c.discard(); s.discard(); fim(p); h.succeed(); });
    }

    @GameTest(template = EMPTY_STRUCTURE) public void todaDuplaFunciona(GameTestHelper h) {
        h.assertTrue(br.chede.sinopartido.magia.Dupla.de("vento", "brasa") == br.chede.sinopartido.magia.Dupla.TORNADO_DE_BRASA && br.chede.sinopartido.magia.Dupla.de("raiz", "raiz") == br.chede.sinopartido.magia.Dupla.CORO_SIMPLES, "combinações");
        ServerPlayer p = heroi(h, Juramento.GUARDIAO); Dados d = Progresso.de(p); d.feiticos = -1; d.nivel = 40; Companheiro c = Registros.COMPANHEIRO.create(h.getLevel()); c.configurar(Especie.HUMANO, Companheiro.Papel.CURA, 60, true); c.moveTo(p.position()); h.getLevel().addFreshEntity(c); c.libertar(p); c.responder(p, 1);
        for (Feitico f : Companheiro.ENSINAVEIS) c.lancar(f, 1); for (Feitico f : Feitico.values()) { d.mana = 200; d.recargaDupla = 0; h.assertTrue(br.chede.sinopartido.magia.Dupla.conjurar(p, d, f.ordinal(), false), "dupla com " + f); } c.discard(); fim(p); h.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE) public void ecoCobraPreco(GameTestHelper h) {
        ServerPlayer p = heroi(h, Juramento.GUERREIRO); Dados d = Progresso.de(p); d.nivel = 12; Progresso.aplicarAtributos(p, d); vestir(p); float v = p.getMaxHealth(), q = Combate.danoBase(p); br.chede.sinopartido.combate.Supremas.eco(p, d); h.assertTrue(d.eco > 0 && Combate.danoBase(p) > q * 1.4, "mais forte"); d.rachadura = 60; d.eco = 0; Progresso.aplicarAtributos(p, d); h.assertTrue(p.getMaxHealth() < v * .8, "vida racha"); d.rachadura = 80; br.chede.sinopartido.combate.Supremas.eco(p, d); h.assertTrue(d.eco == 0, "limite"); fim(p); h.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE, timeoutTicks = 260) public void monstrosNovos(GameTestHelper h) {
        ServerLevel l = h.getLevel(); BlockPos o = h.absolutePos(new BlockPos(4, 60, 4)); for (int x = -9; x <= 9; x++) for (int z = -9; z <= 9; z++) l.setBlockAndUpdate(o.offset(x, -1, z), Blocks.STONE.defaultBlockState());
        Companheiro c = Registros.COMPANHEIRO.create(l); c.configurar(Especie.TATUM, Companheiro.Papel.LAMINA, 60, false); c.setNoAi(true); c.moveTo(Vec3.atBottomCenterOf(o)); l.addFreshEntity(c); Map<TipoMonstro, Monstro> v = new EnumMap<>(TipoMonstro.class); Set<TipoMonstro> bateram = EnumSet.noneOf(TipoMonstro.class); int k = 0;
        for (TipoMonstro t : new TipoMonstro[]{TipoMonstro.FIANDEIRA, TipoMonstro.ESCUDEIRO, TipoMonstro.VITRALHO, TipoMonstro.CEIFADOR, TipoMonstro.TOUPEIRA}) { Monstro m = Registros.MONSTROS.get(t).create(l); m.moveTo(o.getX() + Math.cos(k) * 5, o.getY(), o.getZ() + Math.sin(k++) * 5); m.setPersistenceRequired(); l.addFreshEntity(m); v.put(t, m); }
        Monstro e = v.get(TipoMonstro.ESCUDEIRO); float ev = e.getMaxHealth(); e.tornarElite(Criatura.BLINDADO); h.assertTrue(e.getMaxHealth() > ev * 1.9 && e.elite() == 4, "elite");
        h.onEachTick(() -> { c.setHealth(c.getMaxHealth()); v.forEach((t, m) -> { if (m.isAlive()) { m.setTarget(c); if (m.golpe() != 0) bateram.add(t); } }); });
        h.runAfterDelay(230, () -> { h.assertTrue(bateram.size() == 5, "só atacaram " + bateram); v.values().forEach(m -> { h.assertFalse(m.isAlive() && m.isInvisible() && m.golpe() == 0, "ficou invisível"); m.discard(); }); c.discard(); h.succeed(); });
    }

    @GameTest(template = EMPTY_STRUCTURE) public void temasDaHorda(GameTestHelper h) {
        for (int n = 2; n < 30; n++) h.assertTrue(Horda.Tema.da(n) != Horda.Tema.da(n + 1), "tema repetido em " + n); for (Horda.Tema t : Horda.Tema.values()) h.assertTrue(Horda.sortear(RandomSource.create(3), 6, 2, 12, t).size() >= 12, "tema " + t); h.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE, timeoutTicks = 60) public void oncaCresce(GameTestHelper h) {
        ServerPlayer p = heroi(h, Juramento.GUERREIRO); Onca o = Registros.ONCA.create(h.getLevel()); o.moveTo(p.position()); o.tame(p); o.crescer(0); h.getLevel().addFreshEntity(o); float v = o.getMaxHealth(); h.assertFalse(o.adulta(), "filhote"); p.setItemInHand(InteractionHand.MAIN_HAND, new ItemStack(Items.COOKED_BEEF, 20)); for (int i = 0; i < 13; i++) o.mobInteract(p, InteractionHand.MAIN_HAND); h.assertTrue(o.adulta() && o.getMaxHealth() > v * 2, "adulta: " + o.crescida()); p.setItemInHand(InteractionHand.MAIN_HAND, ItemStack.EMPTY); o.mobInteract(p, InteractionHand.MAIN_HAND); h.assertTrue(p.getVehicle() == o, "monta"); p.stopRiding(); o.discard(); fim(p); h.succeed();
    }

    // ================================================================ versão 1.2
    @GameTest(template = EMPTY_STRUCTURE) public void formasSecretas(GameTestHelper h) {
        ServerPlayer p = heroi(h, Juramento.GUERREIRO); Dados d = Progresso.de(p); d.nivel = 30; ItemStack rel = p.getMainHandItem(); Set<net.minecraft.world.item.Item> mats = new HashSet<>();
        ItemStack lixo = new ItemStack(Items.DIRT, 64); br.chede.sinopartido.combate.Formas.oferecer(p, d, lixo); h.assertTrue(lixo.getCount() == 64 && d.formas == 0, "material errado não some");
        ItemStack pouco = new ItemStack(Items.BONE, 5); br.chede.sinopartido.combate.Formas.oferecer(p, d, pouco); h.assertTrue(pouco.getCount() == 5, "pouco não some");
        for (Forma f : Forma.values()) {
            h.assertTrue(mats.add(f.item()), "material repetido " + f); ItemStack m = new ItemStack(f.item(), f.quanto);
            if (f == Forma.RACHADA || f == Forma.AUREOLA) { br.chede.sinopartido.combate.Formas.oferecer(p, d, m); h.assertFalse(d.descobriu(f), "condição de " + f); if (f == Forma.RACHADA) d.rachadura = 60; else d.libertos = 3; }
            br.chede.sinopartido.combate.Formas.oferecer(p, d, m); h.assertTrue(d.descobriu(f) && m.isEmpty() && Forma.de(rel) == f, "despertar " + f);
            Zombie z = zumbi(h, 3.5, 3.5); d.forma = f; d.rachadura = 0; p.setHealth(p.getMaxHealth()); for (int i = 0; i < 60; i++) { if (!z.isAlive()) { z.discard(); z = zumbi(h, 3.5, 3.5); } br.chede.sinopartido.combate.Formas.acertar(p, d, z, 1, i % 3 == 2); } z.discard();
            h.assertTrue(p.isAlive(), "forma " + f + " matou o dono"); h.assertTrue(d.dominio[f.ordinal()] > 50, "domínio " + f); for (int i = 0; i < 60; i++) br.chede.sinopartido.combate.Formas.dominar(p, d, 1); h.assertTrue(d.dominou(f), "dominou " + f);
        }
        Dados e = Dados.ler(d.salvar()); h.assertTrue(e.formas == d.formas && e.dominou(Forma.TITA), "salva"); fim(p); h.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE) public void arvoreDeTalentos(GameTestHelper h) {
        ServerPlayer p = heroi(h, Juramento.GUARDIAO); Dados d = Progresso.de(p); d.nivel = 60; h.assertTrue(Arvore.livres(d) == 30, "pontos"); Progresso.talento(p, d, 1); h.assertTrue(d.arvore[1] == 0, "exige o anterior"); Progresso.talento(p, d, Arvore.CORPO * 6 + 5); h.assertTrue(Arvore.nivel(d, Arvore.CORPO, 5) == 0, "ápice fechado");
        Progresso.aplicarAtributos(p, d); float v = p.getMaxHealth(); for (int n = 0; n < 5; n++) for (int k = 0; k < 4; k++) Progresso.talento(p, d, Arvore.CORPO * 6 + n); h.assertTrue(Arvore.noRamo(d, Arvore.CORPO) == 15 && p.getMaxHealth() > v, "limite 3 e efeito"); Progresso.talento(p, d, Arvore.CORPO * 6 + 5); h.assertTrue(Arvore.nivel(d, Arvore.CORPO, 5) == 1, "ápice");
        int m = d.manaMax(); Progresso.talento(p, d, Arvore.MAGIA * 6); h.assertTrue(d.manaMax() == m + 12, "mana"); while (Arvore.livres(d) > 0) { int antes = Arvore.livres(d); for (int i = 0; i < 24; i++) Progresso.talento(p, d, i); if (antes == Arvore.livres(d)) break; } h.assertTrue(Arvore.gastos(d) <= 30, "não estoura");
        p.invulnerableTime = 0; p.hurt(p.damageSources().magic(), 9999); h.assertTrue(p.isAlive() && d.ultimaMuralha > 0, "última muralha"); fim(p); h.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE) public void feiticoCresce(GameTestHelper h) {
        ServerPlayer p = heroi(h, Juramento.ARQUEIRO); Dados d = Progresso.de(p); h.assertTrue(d.nivelFeitico(0) == 1, "começa no 1"); for (int i = 0; i < 11; i++) { d.mana = 100; d.recargaFeitico[0] = 0; Conjuracao.conjurar(p, d, 0, false); } h.assertTrue(d.nivelFeitico(0) == 2 && d.recargaFeitico[0] < Feitico.CHAMA.recarga, "nível 2 com recarga menor"); d.usos[0] = 999; h.assertTrue(d.nivelFeitico(0) == 5, "máximo 5");
        Set<String> ids = new HashSet<>(); for (Feitico f : Feitico.values()) h.assertTrue(ids.add(f.palavras), "frase repetida"); h.assertTrue(Feitico.values().length <= 31, "cabe nos bits"); fim(p); h.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE) public void comecoGuiado(GameTestHelper h) {
        ServerPlayer p = heroi(h, Juramento.GUERREIRO); Dados d = Progresso.de(p); int di = Carteira.total(p); h.assertTrue(d.tutorial == 0, "passo 0"); Tutorial.marcar(p, Tutorial.REINO); h.assertTrue(d.tutorial == 0, "não pula"); for (int i = 0; i < 6; i++) Tutorial.marcar(p, i); h.assertTrue(d.tutorial == Tutorial.FIM && Carteira.total(p) == di + 65, "fim e prêmio: " + (Carteira.total(p) - di)); Tutorial.marcar(p, 5); h.assertTrue(Carteira.total(p) == di + 65, "não repete");
        CompoundTag t = new CompoundTag(); t.putInt("nivel", 12); h.assertTrue(Dados.ler(t).tutorial == Tutorial.FIM, "veterano não vê o começo"); fim(p); h.succeed();
    }

    // ================================================================ versão 1.3
    @GameTest(template = EMPTY_STRUCTURE) public void historiaCompleta(GameTestHelper h) {
        ServerPlayer p = heroi(h, Juramento.GUARDIAO); Dados d = Progresso.de(p); ServerLevel l = h.getLevel(); Map<Personagem, Morador> v = new EnumMap<>(Personagem.class);
        for (Personagem q : Personagem.values()) if (!q.companheiro()) { Morador m = Registros.MORADOR.create(l).encarnar(q, q.reino == null ? Reino.VALMORIA : q.reino); m.moveTo(p.position()); l.addFreshEntity(m); v.put(q, m); }
        for (int c = 0; c < Historia.TOTAL; c++) {
            Personagem abre = Historia.procurar(d); h.assertTrue(abre != null, "sem quem procurar no cap " + c); v.get(abre).responder(p, 90); h.assertTrue(d.missaoHistoria != null, "não abriu cap " + c); Missao m = d.missaoHistoria; Personagem fecha = Historia.procurar(d);
            if (m.tipo != Missao.FALAR) { v.get(fecha).responder(p, 90); h.assertTrue(d.historia == c, "pagou antes da hora " + c); }
            if (m.entrega) p.getInventory().add(new ItemStack(net.minecraft.core.registries.BuiltInRegistries.ITEM.get(net.minecraft.resources.ResourceLocation.parse(m.alvo)), m.total)); else Progresso.marcar(p, m.tipo, m.alvo);
            v.get(fecha).responder(p, 90); h.assertTrue(d.historia == c + 1 && d.missaoHistoria == null, "cap " + c + " não fechou"); p.getInventory().clearContent();
        }
        float vida = p.getMaxHealth(); v.get(Personagem.IRAE).responder(p, 91); h.assertTrue(d.fim == 0, "só Umbelino decide"); v.get(Personagem.UMBELINO).responder(p, 91); h.assertTrue(d.fim == 1 && p.getMaxHealth() > vida, "final"); v.get(Personagem.UMBELINO).responder(p, 92); h.assertTrue(d.fim == 1, "não troca");
        int pt = Arvore.livres(d); for (int k = 0; k < 3; k++) { v.get(Personagem.CORA).responder(p, 95); h.assertTrue(d.missaoPessoal == null, "mestre errado"); v.get(Personagem.IRAE).responder(p, 95); Missao m = d.missaoPessoal; for (int n = 0; n < m.total; n++) Progresso.marcar(p, m.tipo, m.alvo); v.get(Personagem.IRAE).responder(p, 95); h.assertTrue(d.licoes == k + 1, "lição " + k); } h.assertTrue(d.talentosBonus == 4 && Arvore.livres(d) >= pt + 4, "pontos bônus");
        Dados e = Dados.ler(d.salvar()); h.assertTrue(e.historia == 12 && e.fim == 1 && e.licoes == 3, "salva"); h.assertFalse(v.get(Personagem.IRAE).hurt(p.damageSources().playerAttack(p), 50), "personagem protegido"); v.values().forEach(net.minecraft.world.entity.Entity::discard); fim(p); h.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE) public void companheirosUnicos(GameTestHelper h) {
        ServerPlayer p = heroi(h, Juramento.ARQUEIRO); Dados d = Progresso.de(p); ServerLevel l = h.getLevel();
        for (Personagem q : Personagem.values()) { if (!q.companheiro()) continue; Companheiro c = Registros.COMPANHEIRO.create(l); c.encarnar(q, 10); c.moveTo(p.position()); l.addFreshEntity(c);
            c.responder(p, 1); h.assertTrue(c.donoId() == null, q + " não devia aceitar ainda"); d.arenas = 9; d.missoesFeitas = 9; d.reputacao = new int[]{50, 50, 50, 50}; d.libertos = 9; int nv = d.nivel; d.nivel = 20; d.historia = 9; h.assertTrue(q.aceita(d), "condição " + q); c.responder(p, 1); h.assertTrue(p.getUUID().equals(c.donoId()) && (d.recrutados & q.bit()) != 0, q + " entra");
            c.responder(p, 9); h.assertTrue(d.missaoPessoal == null, "precisa de lealdade"); c.afinidade(60); c.responder(p, 9); Missao m = d.missaoPessoal; h.assertTrue(m != null, "pedido " + q); if (m.entrega) p.getInventory().add(new ItemStack(net.minecraft.core.registries.BuiltInRegistries.ITEM.get(net.minecraft.resources.ResourceLocation.parse(m.alvo)), m.total)); else for (int n = 0; n < m.total; n++) Progresso.marcar(p, m.tipo, m.alvo);
            c.responder(p, 9); h.assertTrue((d.assinaturas & q.bit()) != 0, "assinatura " + q); CompoundTag t = new CompoundTag(); c.saveWithoutId(t); Companheiro n = Registros.COMPANHEIRO.create(l); n.load(t); h.assertTrue(n.pers() == q, "salva quem é"); c.responder(p, 6); h.assertTrue((d.recrutados & q.bit()) == 0 && c.isRemoved(), "despede");
            d.arenas = d.missoesFeitas = d.libertos = d.historia = 0; d.reputacao = new int[4]; d.nivel = nv; p.getInventory().clearContent(); }
        fim(p); h.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE, timeoutTicks = 300) public void dueloComJaciara(GameTestHelper h) {
        ServerPlayer p = heroi(h, Juramento.GUERREIRO); Dados d = Progresso.de(p); d.missaoHistoria = new Missao(); d.missaoHistoria.tipo = Missao.DUELO; d.missaoHistoria.alvo = "-"; d.missaoHistoria.total = 1; Rival r = Registros.RIVAL.create(h.getLevel()); r.moveTo(h.absoluteVec(new Vec3(3.5, 1, 5))); r.desafiar(p); h.getLevel().addFreshEntity(r); boolean[] g = {false};
        h.onEachTick(() -> { if (r.isRemoved()) return; g[0] |= r.golpe() != 0; p.setHealth(p.getMaxHealth()); });
        h.runAfterDelay(120, () -> { h.assertTrue(g[0], "não atacou"); for (int i = 0; i < 4 && !r.rendida(); i++) { r.invulnerableTime = 0; r.hurt(p.damageSources().playerAttack(p), 9999); } h.assertTrue(r.rendida() && r.isAlive(), "se rende, não morre"); h.assertTrue(d.missaoHistoria.feito == 1, "conta para a história"); r.discard(); fim(p); h.succeed(); });
    }

    // ================================================================ versão 1.4
    @GameTest(template = EMPTY_STRUCTURE, timeoutTicks = 330) public void feraSelvagemAtaca(GameTestHelper h) {
        ServerLevel l = h.getLevel(); BlockPos o = h.absolutePos(new BlockPos(4, 100, 4)); for (int x = -11; x <= 11; x++) for (int z = -11; z <= 11; z++) l.setBlockAndUpdate(o.offset(x, -1, z), Blocks.STONE.defaultBlockState());
        Companheiro c = Registros.COMPANHEIRO.create(l); c.configurar(Especie.TATUM, Companheiro.Papel.LAMINA, 60, false); c.setNoAi(true); c.moveTo(Vec3.atBottomCenterOf(o)); l.addFreshEntity(c); Map<TipoMonstro, Monstro> v = new EnumMap<>(TipoMonstro.class); Map<TipoMonstro, Integer> dano = new EnumMap<>(TipoMonstro.class); int k = 0;
        for (TipoMonstro t : TipoMonstro.values()) { if (t.ordinal() < TipoMonstro.CAITETU.ordinal() || t.nada()) continue; Monstro m = Registros.MONSTROS.get(t).create(l); m.moveTo(o.getX() + .5 + Math.cos(k * .63) * 6, o.getY() + (t.voa() ? 2 : 0), o.getZ() + .5 + Math.sin(k++ * .63) * 6); m.setPersistenceRequired(); l.addFreshEntity(m); v.put(t, m); }
        net.fabricmc.fabric.api.entity.event.v1.ServerLivingEntityEvents.AFTER_DAMAGE.register((e, s, a, b, bl) -> { if (e == c && s.getEntity() instanceof Monstro m) dano.merge(m.tipo, 1, Integer::sum); });
        h.onEachTick(() -> { c.setHealth(c.getMaxHealth()); c.invulnerableTime = 0; v.forEach((t, m) -> { if (m.isAlive()) { m.setTarget(c); m.setHealth(m.getMaxHealth()); } }); });
        h.runAfterDelay(300, () -> { Set<TipoMonstro> faltou = EnumSet.copyOf(v.keySet()); faltou.removeAll(dano.keySet()); v.values().forEach(net.minecraft.world.entity.Entity::discard); c.discard(); h.assertTrue(faltou.isEmpty(), "não acertaram: " + faltou); h.succeed(); });
    }

    @GameTest(template = EMPTY_STRUCTURE, timeoutTicks = 120) public void elementosEBestiario(GameTestHelper h) {
        ServerPlayer p = heroi(h, Juramento.GUERREIRO); Dados d = Progresso.de(p); ServerLevel l = h.getLevel(); Monstro m = Registros.MONSTROS.get(TipoMonstro.COGUMELARGO).create(l); m.setNoAi(true); m.moveTo(h.absoluteVec(new Vec3(3, 1, 3))); l.addFreshEntity(m); float cheia = m.getMaxHealth(); float[] q = new float[3]; Elemento[] es = {Elemento.VENTO, Elemento.BRASA, Elemento.RAIZ};
        for (int i = 0; i < 3; i++) { m.setHealth(cheia); d.ultimaEscola = es[i]; Combate.ferirMagico(p, p, m, 10); q[i] = cheia - m.getHealth(); } h.assertTrue(q[1] > q[0] * 1.4 && q[2] < q[0] * 0.7, "fraqueza " + Arrays.toString(q)); d.abates[m.tipo.ordinal()] = 50; m.setHealth(cheia); d.ultimaEscola = Elemento.VENTO; Combate.ferirMagico(p, p, m, 10); h.assertTrue(cheia - m.getHealth() > q[0] * 1.05, "domínio do bestiário"); m.discard();
        Monstro o = Registros.MONSTROS.get(TipoMonstro.OSSADO).create(l); o.moveTo(h.absoluteVec(new Vec3(5, 1, 3))); l.addFreshEntity(o); o.hurt(p.damageSources().playerAttack(p), 999); h.assertTrue(o.isAlive() && o.golpe() == Monstro.CAIDO, "ossado cai e espera"); int n = d.abates[o.tipo.ordinal()];
        h.runAfterDelay(75, () -> { h.assertTrue(o.isAlive() && o.golpe() != Monstro.CAIDO && o.getHealth() > 5, "se remonta"); o.invulnerableTime = 0; o.hurt(p.damageSources().playerAttack(p), 999); h.assertTrue(!o.isAlive() && d.abates[o.tipo.ordinal()] == n + 1, "segunda queda é de verdade"); Dados e = Dados.ler(d.salvar()); h.assertTrue(e.abates[o.tipo.ordinal()] == n + 1, "salva"); fim(p); h.succeed(); });
    }

    @GameTest(template = EMPTY_STRUCTURE) public void formaAncestral(GameTestHelper h) {
        for (Especie e : Especie.values()) { ServerPlayer p = heroi(h, Juramento.LANCEIRO); Dados d = Progresso.de(p); d.especie = e; d.nivel = 4; h.assertFalse(Ancestral.usar(p, d), "cedo demais"); d.nivel = 36; Progresso.aplicarAtributos(p, d); double s = p.getAttributeValue(net.minecraft.world.entity.ai.attributes.Attributes.SCALE); Zombie z = zumbi(h, 4, 4); h.assertTrue(Ancestral.usar(p, d) && d.dom > 0, "ativa " + e); h.assertTrue(p.getAttributeValue(net.minecraft.world.entity.ai.attributes.Attributes.SCALE) > s, "cresce"); h.assertFalse(Ancestral.usar(p, d), "não repete"); while (d.dom > 0) Ancestral.tick(p, d); h.assertTrue(p.getAttributeValue(net.minecraft.world.entity.ai.attributes.Attributes.SCALE) == s && d.recargaDom > 0, "volta ao normal " + e); z.discard(); fim(p); } h.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE) public void domaEApito(GameTestHelper h) {
        ServerPlayer p = heroi(h, Juramento.ARQUEIRO); ServerLevel l = h.getLevel(); net.minecraft.world.item.Item[] comida = {net.minecraft.world.item.Items.BEEF, net.minecraft.world.item.Items.COD, Registros.ESTILHACO_VEIO};
        for (TipoFera t : TipoFera.values()) {
            Fera f = Registros.FERAS.get(t).create(l); f.moveTo(p.position()); f.tickCount = 1; l.addFreshEntity(f); ItemStack c = new ItemStack(comida[t.ordinal()], 64); h.assertTrue(f.isFood(c), "comida " + t); int vezes = 0; while (!f.isTame() && vezes++ < 20) { f.alimentar(p, c); for (int i = 0; i < 51; i++) f.tick(); } h.assertTrue(f.isTame() && f.isOwnedBy(p) && vezes >= 3, "domou em " + vezes);
            ItemStack a = new ItemStack(Registros.APITO_OSSO); f.setHealth(17); h.assertTrue(br.chede.sinopartido.item.ApitoOssoItem.guardar(p, a, f) && f.isRemoved() && br.chede.sinopartido.item.ApitoOssoItem.cheio(a), "guarda"); p.setItemInHand(InteractionHand.MAIN_HAND, a); Registros.APITO_OSSO.use(l, p, InteractionHand.MAIN_HAND); h.assertFalse(br.chede.sinopartido.item.ApitoOssoItem.cheio(a), "esvazia");
            var v = l.getEntitiesOfClass(Fera.class, p.getBoundingBox().inflate(6), q -> q.tipo == t && q.isAlive()); h.assertTrue(v.size() == 1 && v.getFirst().isOwnedBy(p) && v.getFirst().getHealth() == 17, "volta igual " + t); v.getFirst().discard();
        }
        fim(p); h.succeed();
    }

    // ================================================================ versão 1.5
    /** Toda planta sorteada tem caminho da entrada ao salão, uma única chave alcançável e portas que se encontram. */
    @GameTest(template = EMPTY_STRUCTURE) public void plantaDaMasmorra(GameTestHelper h) {
        for (int s = 0; s < 400; s++) {
            var v = br.chede.sinopartido.mundo.Masmorra.planta(RandomSource.create(s), s % 4, 0, 80, 0); h.assertTrue(v.size() == 10, "dez peças"); int[] portas = new int[9], var = new int[9];
            for (int c = 0; c < 9; c++) { int k = v.get(c).var(); var[c] = k; portas[c] = k >> 3 & 15; }
            Set<Integer> ok = new HashSet<>(List.of(1)); Deque<Integer> f = new ArrayDeque<>(List.of(1)); int[][] dir = {{0, -1}, {1, 0}, {0, 1}, {-1, 0}};
            while (!f.isEmpty()) { int c = f.poll(); for (int k = 0; k < 4; k++) if ((portas[c] >> k & 1) == 1) { int a = c % 3 + dir[k][0], b = c / 3 + dir[k][1]; if (c == 7 && k == 2) continue; h.assertTrue(a >= 0 && a < 3 && b >= 0 && b < 3, "porta para fora " + s); int n = b * 3 + a; h.assertTrue((portas[n] >> (k + 2) % 4 & 1) == 1, "porta sem par " + s + " " + c + ">" + n); if (ok.add(n)) f.add(n); } }
            h.assertTrue(ok.size() == 9, "sala isolada " + s); int chaves = 0, enigmas = 0; for (int c = 0; c < 9; c++) { if ((var[c] >> 9 & 1) == 1) { chaves++; h.assertTrue((var[c] & 7) == br.chede.sinopartido.mundo.Masmorra.COMBATE && c != 1, "chave no lugar errado"); } if ((var[c] & 7) == br.chede.sinopartido.mundo.Masmorra.ENIGMA) enigmas++; } h.assertTrue(chaves == 1 && enigmas >= 1, "chaves " + chaves + " enigmas " + enigmas + " em " + s);
        }
        h.succeed();
    }

    private static List<br.chede.sinopartido.bloco.SeloEntidade> selos(ServerLevel l, BlockPos o) { List<br.chede.sinopartido.bloco.SeloEntidade> r = new ArrayList<>(); for (int c = 0; c < 9; c++) if (l.getBlockEntity(o.offset((c % 3 - 1) * 16, -23, c / 3 * 16)) instanceof br.chede.sinopartido.bloco.SeloEntidade e) r.add(e); if (l.getBlockEntity(o.offset(0, -23, 54)) instanceof br.chede.sinopartido.bloco.SeloEntidade e) r.add(e); return r; }

    @GameTest(template = EMPTY_STRUCTURE, timeoutTicks = 400) public void masmorraFunciona(GameTestHelper h) {
        ServerLevel l = h.getLevel(); BlockPos o = h.absolutePos(new BlockPos(600, 150, 600)); for (int x = -3; x <= 3; x++) for (int z = -2; z <= 6; z++) l.setChunkForced((o.getX() >> 4) + x, (o.getZ() >> 4) + z, true);
        br.chede.sinopartido.mundo.Masmorra.construir(l, o, 0, 77); var v = selos(l, o); h.assertTrue(v.size() >= 6, "selos " + v.size()); ServerPlayer p = heroi(h, Juramento.GUERREIRO); Dados d = Progresso.de(p); d.nivel = 20;
        // escada: dá para subir da primeira sala até a superfície sem pular mais de meio bloco
        var chave = v.stream().filter(e -> e.chave).findFirst().orElseThrow(); var enigma = v.stream().filter(e -> e.tipo == br.chede.sinopartido.mundo.Masmorra.ENIGMA).findFirst().orElseThrow(); var chefe = v.stream().filter(e -> e.tipo == br.chede.sinopartido.mundo.Masmorra.CHEFE).findFirst().orElseThrow();
        BlockPos k = chave.getBlockPos().above(); p.moveTo(k.getX() + .5, k.getY(), k.getZ() + .5); p.serverLevel().players(); chave.comecar(l); h.assertTrue(chave.estado == 1 && !chave.vivos().isEmpty(), "abre o combate"); int barreiras = 0; for (BlockPos q : BlockPos.betweenClosed(k.offset(-7, 0, -7), k.offset(7, 3, 7))) if (l.getBlockState(q).is(Registros.BARREIRA)) barreiras++; h.assertTrue(barreiras >= 9 && barreiras % 9 == 0, "barreiras " + barreiras);
        chave.vivos().forEach(net.minecraft.world.entity.Entity::discard); chave.vencer(l); for (BlockPos q : BlockPos.betweenClosed(k.offset(-7, 0, -7), k.offset(7, 3, 7))) h.assertFalse(l.getBlockState(q).is(Registros.BARREIRA), "barreira esquecida"); h.assertTrue(chave.estado == 2, "vencida");
        ItemStack ch = new ItemStack(Registros.CHAVE_PARTIDA); BlockPos porta = o.offset(0, -22, 40); h.assertTrue(l.getBlockState(porta).is(Registros.PORTA_TRANCADA), "porta no lugar: " + l.getBlockState(porta)); p.setItemInHand(InteractionHand.MAIN_HAND, ch); l.getBlockState(porta).useItemOn(ch, l, p, InteractionHand.MAIN_HAND, new net.minecraft.world.phys.BlockHitResult(Vec3.atCenterOf(porta), net.minecraft.core.Direction.NORTH, porta, false)); h.assertTrue(l.getBlockState(porta).isAir() && ch.isEmpty(), "chave abre");
        enigma.usar(p); int[] m = enigma.melodia(); h.assertTrue(m.length >= 4, "melodia");
        h.runAfterDelay(170, () -> { h.assertFalse(enigma.tocando(), "ainda tocando"); for (int n : enigma.melodia().clone()) enigma.nota(p, n); h.assertTrue(enigma.estado == 2, "enigma resolvido"); chefe.comecar(l); h.assertTrue(chefe.vivos().size() == 1 && chefe.vivos().getFirst() instanceof Chefe c && c.tipo == TipoChefe.OSSAMENTA, "chefe do tema"); chefe.vivos().forEach(net.minecraft.world.entity.Entity::discard); chefe.vencer(l); h.assertTrue(chefe.estado == 2, "fim");
            for (int x = -3; x <= 3; x++) for (int z = -2; z <= 6; z++) l.setChunkForced((o.getX() >> 4) + x, (o.getZ() >> 4) + z, false); fim(p); h.succeed(); });
    }

    /** Sobe a escada andando como um morador: cada degrau tem no máximo meio bloco e espaço para a cabeça. */
    @GameTest(template = EMPTY_STRUCTURE) public void escadaDaMasmorra(GameTestHelper h) {
        ServerLevel l = h.getLevel(); BlockPos o = h.absolutePos(new BlockPos(900, 150, 900)); for (int x = -1; x <= 1; x++) for (int z = -1; z <= 1; z++) l.setChunkForced((o.getX() >> 4) + x, (o.getZ() >> 4) + z, true); br.chede.sinopartido.mundo.Masmorra.planta(RandomSource.create(5), 1, o.getX(), o.getY(), o.getZ()).get(1).postProcess(l, l.structureManager(), l.getChunkSource().getGenerator(), l.random, net.minecraft.world.level.levelgen.structure.BoundingBox.infinite(), new net.minecraft.world.level.ChunkPos(o), o);
        int[][] c = {{0, -2}, {1, -2}, {2, -2}, {2, -1}, {2, 0}, {2, 1}, {2, 2}, {1, 2}, {0, 2}, {-1, 2}, {-2, 2}, {-2, 1}, {-2, 0}, {-2, -1}, {-2, -2}, {-1, -2}};
        for (int k = 0; k < 44; k++) { double y = o.getY() - 22 + (k + 1) * .5; Vec3 p = new Vec3(o.getX() + .5 + c[k % 16][0], y, o.getZ() + .5 + c[k % 16][1]); h.assertTrue(l.noCollision(new net.minecraft.world.phys.AABB(p.x - .3, p.y + .01, p.z - .3, p.x + .3, p.y + 1.8, p.z + .3)), "sem espaço no degrau " + k); h.assertFalse(l.noCollision(new net.minecraft.world.phys.AABB(p.x - .3, p.y - .1, p.z - .3, p.x + .3, p.y, p.z + .3)), "sem piso no degrau " + k); }
        for (int x = -1; x <= 1; x++) for (int z = -1; z <= 1; z++) l.setChunkForced((o.getX() >> 4) + x, (o.getZ() >> 4) + z, false); h.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE, timeoutTicks = 420) public void guardioesLutam(GameTestHelper h) {
        ServerLevel l = h.getLevel(); Map<TipoChefe, Chefe> v = new EnumMap<>(TipoChefe.class); Map<TipoChefe, Set<Integer>> g = new EnumMap<>(TipoChefe.class); List<Companheiro> alvos = new ArrayList<>(); int n = 0;
        for (TipoChefe t : TipoChefe.values()) { if (t.ordinal() < TipoChefe.OSSAMENTA.ordinal()) continue; BlockPos o = h.absolutePos(new BlockPos(4 + 70 * n++, 130, 200)); l.setChunkForced(o.getX() >> 4, o.getZ() >> 4, true); for (int x = -1; x <= 1; x++) for (int z = -1; z <= 1; z++) l.setChunkForced((o.getX() >> 4) + x, (o.getZ() >> 4) + z, true); for (int x = -12; x <= 12; x++) for (int z = -12; z <= 12; z++) l.setBlock(o.offset(x, -1, z), Blocks.STONE.defaultBlockState(), 2);
            Companheiro c = Registros.COMPANHEIRO.create(l); c.configurar(Especie.TATUM, Companheiro.Papel.LAMINA, 60, false); c.setNoAi(true); c.moveTo(Vec3.atBottomCenterOf(o)); l.addFreshEntity(c); alvos.add(c); Chefe k = Registros.CHEFES.get(t).create(l); k.moveTo(o.getX() + 5, o.getY() + (t.voa ? 3 : 0), o.getZ()); l.addFreshEntity(k); k.setTarget(c); k.setHealth(k.getMaxHealth() * .5f); v.put(t, k); g.put(t, new HashSet<>()); }
        h.onEachTick(() -> { alvos.forEach(c -> c.setHealth(c.getMaxHealth())); int i = 0; for (var e : v.entrySet()) { Chefe k = e.getValue(); if (k.isAlive()) { k.setTarget(alvos.get(i)); if (k.golpe() != 0) g.get(e.getKey()).add(k.golpe()); } i++; } });
        h.runAfterDelay(380, () -> { try { g.forEach((t, s) -> h.assertTrue(s.size() >= 3, t + " só usou " + s)); } finally { v.values().forEach(k -> { l.getEntitiesOfClass(Monstro.class, k.getBoundingBox().inflate(40)).forEach(net.minecraft.world.entity.Entity::discard); k.discard(); }); alvos.forEach(net.minecraft.world.entity.Entity::discard); } h.succeed(); });
    }

    // ================================================================ versão 1.6
    @GameTest(template = EMPTY_STRUCTURE, timeoutTicks = 60) public void cozinha(GameTestHelper h) {
        ServerPlayer p = heroi(h, Juramento.GUERREIRO); Dados d = Progresso.de(p); ServerLevel l = h.getLevel(); Set<List<String>> unicas = new HashSet<>(); int n = 0; List<br.chede.sinopartido.bloco.FogareiroEntidade> v = new ArrayList<>();
        for (Receita r : Receita.values()) {
            h.assertTrue(unicas.add(r.itens) && Receita.de(r.mostra()) == r, "receita repetida " + r); for (ItemStack i : r.mostra()) h.assertFalse(i.isEmpty(), "ingrediente inexistente em " + r); BlockPos q = h.absolutePos(new BlockPos(1 + n % 4 * 2, 1, 1 + n / 4 * 2)); n++; l.setBlockAndUpdate(q, Registros.FOGAREIRO.defaultBlockState()); var e = (br.chede.sinopartido.bloco.FogareiroEntidade) l.getBlockEntity(q); List<ItemStack> m = new ArrayList<>(r.mostra()); Collections.reverse(m); for (ItemStack i : m) { h.assertTrue(br.chede.sinopartido.bloco.FogareiroEntidade.ingrediente(i), "não aceita " + i); e.por(p, i.copy()); } e.acender(p); h.assertTrue(e.cozinhando(), "acende"); v.add(e);
            for (int k = 0; k < 80; k++) br.chede.sinopartido.bloco.FogareiroEntidade.tick(l, q, l.getBlockState(q), e); h.assertTrue(!e.cozinhando() && e.dentro().isEmpty(), "termina"); var feito = l.getEntitiesOfClass(net.minecraft.world.entity.item.ItemEntity.class, new net.minecraft.world.phys.AABB(q).inflate(1.2)).stream().anyMatch(x -> x.getItem().is(r.prato())); h.assertTrue(feito, "sai " + r); l.getEntitiesOfClass(net.minecraft.world.entity.item.ItemEntity.class, new net.minecraft.world.phys.AABB(q).inflate(3)).forEach(net.minecraft.world.entity.Entity::discard); l.removeBlock(q, false);
        }
        h.assertTrue(Receita.de(List.of(new ItemStack(net.minecraft.world.item.Items.CARROT), new ItemStack(net.minecraft.world.item.Items.CARROT), new ItemStack(net.minecraft.world.item.Items.CARROT))) == null, "gororoba"); d.mana = 0; ItemStack s = new ItemStack(Registros.PRATOS.get(Receita.SORVETE.ordinal())); s.finishUsingItem(l, p); h.assertTrue(d.mana >= 60 && p.hasEffect(net.minecraft.world.effect.MobEffects.FIRE_RESISTANCE), "efeito do prato"); fim(p); h.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE) public void oficiosEConquistas(GameTestHelper h) {
        ServerPlayer p = heroi(h, Juramento.ARQUEIRO); Dados d = Progresso.de(p); for (Conquista c : Conquista.values()) h.assertTrue(p.server.getAdvancements().get(br.chede.sinopartido.SinoPartido.id("sino/" + c.id())) != null, "falta a conquista " + c.id());
        h.assertTrue(Profissao.nivelDe(0) == 0 && Profissao.nivelDe(24) == 1 && Profissao.nivelDe(99999) == 10, "níveis"); Profissao.ganhar(p, Profissao.MINERADOR, 5000); h.assertTrue(Profissao.MINERADOR.nivel(d) == 10 && Conquista.MESTRE.tem(d), "mestre"); Conquista.escolher(p, d, Conquista.NIVEL_60.ordinal()); h.assertTrue(d.titulo == -1, "título não ganho"); Conquista.escolher(p, d, Conquista.MESTRE.ordinal()); h.assertTrue(d.titulo == Conquista.MESTRE.ordinal() && p.getDisplayName().getString().length() > p.getName().getString().length() + 3, "título no nome: " + p.getDisplayName().getString());
        d.missoesFeitas = 16; h.assertTrue(Profissao.patente(d) == 3, "patente"); Dados e = Dados.ler(d.salvar()); h.assertTrue(e.titulo == d.titulo && e.oficios[2] == d.oficios[2], "salva"); h.assertTrue(Dados.ler(new CompoundTag()).titulo == -1, "personagem antigo sem título"); fim(p); h.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE) public void grupoFunciona(GameTestHelper h) {
        ServerPlayer a = heroi(h, Juramento.GUERREIRO), b = heroi(h, Juramento.GUARDIAO), c = heroi(h, Juramento.ARQUEIRO); if (a.getUUID().equals(b.getUUID())) { fim(a); fim(b); fim(c); throw new net.minecraft.gametest.framework.GameTestAssertException("jogadores de teste com a mesma identidade"); }
        h.assertFalse(Grupo.juntos(a, b), "começa só"); h.assertTrue(Grupo.unir(a, b) && Grupo.unir(a, c), "une"); h.assertTrue(Grupo.juntos(b, c) && Grupo.juntos(a, c), "todos juntos"); float v = b.getHealth(); b.invulnerableTime = 0; b.hurt(a.damageSources().playerAttack(a), 4); h.assertTrue(b.getHealth() == v, "sem fogo amigo"); h.assertFalse(Combate.inimigo(a, b), "não é inimigo");
        Grupo.sair(a.server, a.getUUID()); h.assertFalse(Grupo.juntos(a, b), "saiu"); h.assertTrue(Grupo.juntos(b, c), "os outros ficam"); Grupo.sair(a.server, b.getUUID()); h.assertFalse(Grupo.juntos(b, c), "grupo de um se desfaz"); fim(a); fim(b); fim(c); h.succeed();
    }

    // ================================================================ versão 1.7
    /** Todo talismã tem de onde vir: quatro dos selos das masmorras e dois dos próprios chefes. */
    @GameTest(template = EMPTY_STRUCTURE) public void talismasTemOrigem(GameTestHelper h) {
        ServerPlayer p = heroi(h, Juramento.GUERREIRO); ServerLevel l = h.getLevel(); h.assertTrue(Registros.TALISMAS.size() == 6, "seis talismãs"); int i = 0;
        for (TipoChefe t : new TipoChefe[]{TipoChefe.REVERSO, TipoChefe.NAUFRAGA}) { Chefe c = Registros.CHEFES.get(t).create(l); c.setNoAi(true); c.moveTo(h.absoluteVec(new Vec3(4, 1, 4))); l.addFreshEntity(c); c.hurt(p.damageSources().playerAttack(p), 99999); int k = 4 + i++; var v = l.getEntitiesOfClass(net.minecraft.world.entity.item.ItemEntity.class, c.getBoundingBox().inflate(8)); h.assertTrue(v.stream().anyMatch(x -> x.getItem().is(Registros.TALISMAS.get(k))), t + " não deixou o talismã"); v.forEach(net.minecraft.world.entity.Entity::discard); c.discard(); }
        fim(p); h.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE) public void chaveEscolheMundo(GameTestHelper h) {
        ServerPlayer p = heroi(h, Juramento.LANCEIRO); Dados d = Progresso.de(p); for (var x : br.chede.sinopartido.mundo.Avesso.Destino.values()) h.assertTrue(p.server.getLevel(x.mundo) != null, "mundo ausente " + x); ItemStack s = new ItemStack(Registros.CHAVE_AVESSO); p.setItemInHand(InteractionHand.MAIN_HAND, s); p.setShiftKeyDown(true); s.use(h.getLevel(), p, InteractionHand.MAIN_HAND); h.assertTrue(p.getMainHandItem().getOrDefault(Registros.FEITICO, 0) == 1, "agachar troca o destino");
        d.nivel = 5; h.assertFalse(br.chede.sinopartido.mundo.Avesso.atravessar(p, br.chede.sinopartido.mundo.Avesso.Destino.CINZAL), "nível baixo não entra"); h.assertTrue(p.level().dimension() == net.minecraft.world.level.Level.OVERWORLD, "ficou"); d.mundos = 7; h.assertTrue(Conquista.MUNDOS.tem(Dados.ler(d.salvar())), "conquista dos mundos"); fim(p); h.succeed();
    }
}
