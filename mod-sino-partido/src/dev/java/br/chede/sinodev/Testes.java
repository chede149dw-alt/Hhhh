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
}
