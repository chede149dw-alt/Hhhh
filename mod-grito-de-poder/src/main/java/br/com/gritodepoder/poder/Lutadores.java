package br.com.gritodepoder.poder;

import br.com.gritodepoder.GritoDePoder;
import br.com.gritodepoder.Sons;
import br.com.gritodepoder.entidade.GolpeSolto;
import br.com.gritodepoder.rede.EfeitoS2C;
import br.com.gritodepoder.rede.EsperasS2C;
import br.com.gritodepoder.rede.EstadoS2C;
import br.com.gritodepoder.rede.VozC2S;
import net.fabricmc.fabric.api.networking.v1.PlayerLookup;
import net.fabricmc.fabric.api.networking.v1.ServerPlayNetworking;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.core.BlockPos;
import net.minecraft.ChatFormatting;
import net.minecraft.core.registries.Registries;
import net.minecraft.network.chat.Component;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.sounds.SoundSource;
import net.minecraft.util.Mth;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.effect.MobEffect;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.core.Holder;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.LightningBolt;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.level.ClipContext;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.HitResult;
import net.minecraft.world.phys.Vec3;

import java.util.HashMap;
import java.util.Map;
import java.util.UUID;

/** As regras do jogo: ki, carga, dano. Tudo é decidido aqui, no servidor. */
public final class Lutadores {
    private static final Map<UUID, Lutador> TODOS = new HashMap<>();

    /** Volume a partir do qual conta como "ainda gritando". */
    private static final float GRITANDO = 0.25F;
    private static final double ALCANCE_FEIXE = 72;
    private static final int DURACAO_TRANSFORMACAO = 20 * 90;
    /** Ticks de preparo antes de o Chidori disparar e de a transformação completar. */
    private static final int PREPARO_CHIDORI = 14, PREPARO_TRANSFORMACAO = 34;

    private Lutadores() {
    }

    private static Lutador de(ServerPlayer p) {
        return TODOS.computeIfAbsent(p.getUUID(), u -> new Lutador());
    }

    /** Quem sai no meio volta com o mesmo ki e as mesmas esperas: reconectar não é atalho. */
    public static void sair(ServerPlayer p) {
        Lutador l = TODOS.get(p.getUUID());
        if (l == null) return;
        l.parar();
        if (l.transformado > 0) l.destransformar();
        l.esperasMudaram = true;
    }

    public static void esquecer(ServerPlayer p) {
        TODOS.remove(p.getUUID());
    }

    public static void limpar() {
        TODOS.clear();
        Parados.soltarTodos();
    }

    public static void encherKi(ServerPlayer p) {
        Lutador l = de(p);
        l.ki = Lutador.KI_MAX;
        l.liberarTudo();
        l.sujo = true;
    }

    public static void liberar(ServerPlayer p) {
        de(p).liberarTudo();
    }

    public static float ki(ServerPlayer p) {
        return de(p).ki;
    }

    /** Segundos que faltam para o golpe sair de novo. */
    public static int faltam(ServerPlayer p, Poder poder) {
        return de(p).faltam(poder);
    }

    // ---------------------------------------------------------------- voz

    public static void ouvir(ServerPlayer p, VozC2S voz) {
        Poder poder = Poder.porIndice(voz.poder());
        if (poder == null || !p.isAlive() || p.isSpectator()) return;
        float volume = Float.isFinite(voz.volume()) ? Mth.clamp(voz.volume(), 0F, 1F) : 0F;
        Lutador l = de(p);
        l.volume = volume;
        if (volume > GRITANDO) l.silencio = 0;

        switch (voz.acao()) {
            case VozC2S.INICIAR -> iniciar(p, l, poder);
            case VozC2S.VERSO + 2, VozC2S.VERSO + 3, VozC2S.VERSO + 4 -> Feiticos.verso(p, l, poder, voz.acao() - VozC2S.VERSO);
            case VozC2S.SOLTAR -> {
                if (poder.feitico()) {
                    // Sem dizer os versos não sai; só quem tem cheats pode pular (o comando e o toque na lista).
                    if (l.poder != poder && p.hasPermissions(2)) iniciar(p, l, poder);
                    Feiticos.ultimo(p, l, poder);
                    return;
                }
                if (l.poder != poder) iniciar(p, l, poder);
                if (l.poder == poder && l.fase == Fase.CARREGANDO) l.soltarLogo = true;
            }
            default -> {
            }
        }
    }

    private static void iniciar(ServerPlayer p, Lutador l, Poder poder) {
        if (l.poder == poder) return;
        // Um golpe já saindo não é interrompido; uma carga pode ser trocada por outro poder.
        if (l.poder != null && l.fase == Fase.SOLTANDO) return;
        if (poder == Poder.SUPER_SAIYAJIN && l.com(poder)) return;
        int faltam = l.faltam(poder);
        if (faltam > 0) {
            recusar(p, Component.translatable("gritodepoder.espere", poder.nome, faltam));
            return;
        }
        if (l.ki < poder.custo && !p.isCreative()) {
            recusar(p, "gritodepoder.sem_ki");
            ServerPlayNetworking.send(p, estado(p, l));
            return;
        }
        switch (poder) {
            case KAMEHAMEHA, GENKI_DAMA, TROVAO, ABISMO -> l.comecar(poder, Fase.CARREGANDO, Integer.MAX_VALUE);
            case RASENGAN -> {
                pagar(p, l, poder, poder.custo);
                l.comecar(poder, Fase.NA_MAO, 20 * 12);
            }
            case CHIDORI -> {
                pagar(p, l, poder, poder.custo);
                l.comecar(poder, Fase.CARREGANDO, PREPARO_CHIDORI);
            }
            case SHINRA_TENSEI -> {
                pagar(p, l, poder, poder.custo);
                l.comecar(poder, Fase.SOLTANDO, 16);
                shinraTensei(p, l);
            }
            case SUPER_SAIYAJIN -> {
                pagar(p, l, poder, poder.custo);
                l.comecar(poder, Fase.CARREGANDO, PREPARO_TRANSFORMACAO);
                tocar(p, Sons.TRANSFORMAR, 2F, 1F);
            }
            default -> {
                Golpe g = Golpes.de(poder);
                String nao = g.impedimento.apply(p, l);
                if (nao != null) {
                    if (!nao.isEmpty()) recusar(p, nao);
                    return;
                }
                // O domínio só gasta quando abre.
                if (poder != Poder.EXPANSAO_DE_DOMINIO) pagar(p, l, poder, poder.custo);
                l.comecar(poder, Fase.CARREGANDO, g.preparo);
                g.comeco.accept(p, l);
            }
        }
    }

    static void recusar(ServerPlayer p, String motivo) {
        recusar(p, Component.translatable(motivo));
    }

    private static void recusar(ServerPlayer p, net.minecraft.network.chat.MutableComponent motivo) {
        p.displayClientMessage(motivo.withStyle(ChatFormatting.RED), true);
        tocar(p, Sons.SEM_KI, 0.7F, 1F);
    }

    /** Cobra o golpe. A partir daqui ele conta como usado e, quando acabar, entra em espera. */
    static void pagar(ServerPlayer p, Lutador l, Poder poder, float quanto) {
        gastar(p, l, quanto);
        l.pagar(poder);
    }

    private static void gastar(ServerPlayer p, Lutador l, float quanto) {
        if (!p.isCreative()) l.ki = Math.max(0, l.ki - quanto);
        l.sujo = true;
    }

    // ---------------------------------------------------------------- tick

    public static void tick(MinecraftServer servidor) {
        Parados.tick();
        Mundo.tick();
        for (ServerPlayer p : servidor.getPlayerList().getPlayers()) {
            Lutador l = de(p);
            if (!p.isAlive() || p.isSpectator()) {
                if (l.poder != null || l.transformado > 0) {
                    l.parar();
                    if (l.transformado > 0) l.destransformar();
                }
            } else {
                tickLutador(p, l);
            }
            // Golpe ativo: manda todo tick. Parado: só quando muda, e 1x por segundo para quem acabou de chegar perto.
            boolean lembrete = servidor.getTickCount() % 20 == 0 && (l.transformado > 0 || l.ki < Lutador.KI_MAX);
            if (l.poder != null || l.sujo || lembrete) {
                enviarEstado(p, l);
                l.sujo = false;
            }
            if (l.esperasMudaram) {
                if (ServerPlayNetworking.canSend(p, EsperasS2C.TYPE)) ServerPlayNetworking.send(p, new EsperasS2C(l.esperas.clone()));
                l.esperasMudaram = false;
            }
        }
    }

    private static void tickLutador(ServerPlayer p, Lutador l) {
        l.passarTempo();
        l.silencio++;
        if (l.silencio > 10) l.volume = 0;

        if (l.transformado > 0) tickTransformado(p, l);
        if (l.poder == null) {
            if (l.ki < Lutador.KI_MAX) l.ki = Math.min(Lutador.KI_MAX, l.ki + (l.transformado > 0 ? 0.6F : 0.3F));
            return;
        }

        l.ticks++;
        switch (l.poder) {
            case KAMEHAMEHA -> {
                if (l.fase == Fase.CARREGANDO) carregarKamehameha(p, l);
                else soltarFeixe(p, l);
            }
            case GENKI_DAMA -> tickGenkiDama(p, l);
            case RASENGAN -> tickRasengan(p, l);
            case CHIDORI -> tickChidori(p, l);
            case SHINRA_TENSEI -> {
                l.carga = l.ticks / 16F;
                if (--l.restante <= 0) l.parar();
            }
            case SUPER_SAIYAJIN -> {
                l.carga = l.ticks / (float) PREPARO_TRANSFORMACAO;
                if (--l.restante <= 0) {
                    l.parar();
                    l.transformar(Poder.SUPER_SAIYAJIN, DURACAO_TRANSFORMACAO);
                    efeito(p.serverLevel(), EfeitoS2C.TRANSFORMACAO, p.position(), 7F, Poder.SUPER_SAIYAJIN.cor);
                    empurrar(p, p.position(), 5, 0.9, 0);
                }
            }
            case TROVAO, ABISMO -> Feiticos.tick(p, l);
            case FINAL_FLASH, MASENKO, GRAN_REY_CERO -> {
                if (l.fase == Fase.SOLTANDO) soltarFeixe(p, l);
                else tickGolpe(p, l);
            }
            default -> tickGolpe(p, l);
        }
    }

    private static void tickGolpe(ServerPlayer p, Lutador l) {
        Golpe g = Golpes.de(l.poder);
        if (l.fase == Fase.CARREGANDO) {
            l.carga = Math.min(1F, l.ticks / (float) g.preparo);
            lento(p, 2, 4);
            g.preparando.accept(p, l);
            if (l.ticks < g.preparo) return;
            // Expansão de Domínio espera o segundo grito: "Santuário!".
            if (l.poder == Poder.EXPANSAO_DE_DOMINIO && !l.soltarLogo) {
                if (l.silencio > 20 * 12) l.parar();
                return;
            }
            l.mudarFase(Fase.SOLTANDO, g.duracao);
            g.soltar.accept(p, l);
        } else {
            g.saindo.accept(p, l);
            l.restante--;
        }
        if (l.restante <= 0) l.parar();
    }

    // ---------------------------------------------------------------- Kamehameha

    private static void carregarKamehameha(ServerPlayer p, Lutador l) {
        // Falar baixo carrega devagar; gritar carrega quase quatro vezes mais rápido.
        l.carga = Math.min(1F, l.carga + 0.007F + 0.018F * l.volume);
        lento(p, 2, 4);
        if (l.soltarLogo && l.ticks >= 10) {
            pagar(p, l, l.poder, 20 + 25 * l.carga);
            l.mudarFase(Fase.SOLTANDO, (int) (24 + 40 * l.carga));
            tocar(p, Sons.FEIXE_INICIO, 3F, 1.1F - 0.25F * l.carga);
        } else if (l.silencio > 20 * 7) {
            l.parar();
        }
    }

    private static void soltarFeixe(ServerPlayer p, Lutador l) {
        ServerLevel mundo = p.serverLevel();
        lento(p, 4, 4);

        Vec3 olho = p.getEyePosition();
        Vec3 dir = p.getLookAngle();
        l.alcance = (float) Math.min(ALCANCE_FEIXE, l.alcance + 4.5);
        Vec3 fim = olho.add(dir.scale(l.alcance));
        HitResult bloco = mundo.clip(new ClipContext(olho, fim, ClipContext.Block.COLLIDER, ClipContext.Fluid.NONE, p));
        boolean bateu = bloco.getType() != HitResult.Type.MISS;
        if (bateu) {
            fim = bloco.getLocation();
            l.alcance = (float) fim.distanceTo(olho);
        }

        double raio = raioFeixe(l.carga);
        if (l.ticks % 3 == 0) {
            float dano = (2.5F + 4.5F * l.carga) * l.forca();
            for (LivingEntity e : mundo.getEntitiesOfClass(LivingEntity.class, new AABB(olho, fim).inflate(raio + 1.5))) {
                if (e == p || !e.isAlive()) continue;
                Vec3 centro = e.getBoundingBox().getCenter();
                if (distanciaAoSegmento(centro, olho, fim) > raio + e.getBbWidth() * 0.5 + e.getBbHeight() * 0.25) continue;
                ferir(p, e, dano);
                e.setDeltaMovement(e.getDeltaMovement().scale(0.4).add(dir.scale(0.7 + 0.6 * l.carga)).add(0, 0.08, 0));
                e.hurtMarked = true;
            }
            if (bateu && l.ticks % 6 == 0) {
                cratera(p, fim, 1.1 + l.carga);
                explodir(p, fim, 2.2F + 3F * l.carga, 0.5F);
            }
        }

        // Continuar gritando segura o Kamehameha, até acabar o ki ou dar 7 segundos.
        boolean segurando = l.poder == Poder.KAMEHAMEHA && l.volume > GRITANDO && l.silencio < 6 && l.ticks < 140 && (l.ki > 1 || p.isCreative());
        if (segurando && l.restante < 12) gastar(p, l, 0.7F);
        else l.restante--;

        if (l.restante <= 0) {
            if (bateu) {
                cratera(p, fim, 1.8 + 2.4 * l.carga);
                explodir(p, fim, 3.5F + 5F * l.carga, 1F);
                efeito(mundo, EfeitoS2C.EXPLOSAO, fim, 4F + 6F * l.carga, l.poder.cor);
            }
            l.parar();
        }
    }

    public static double raioFeixe(float carga) {
        return 0.35 + 0.95 * carga;
    }

    // ---------------------------------------------------------------- Genki Dama

    private static void tickGenkiDama(ServerPlayer p, Lutador l) {
        l.carga = Math.min(1F, l.carga + 0.004F + 0.009F * l.volume);
        lento(p, 3, 4);
        if (l.soltarLogo && l.ticks >= 24) {
            pagar(p, l, l.poder, 45 + 35 * l.carga);
            Vec3 olho = p.getEyePosition();
            Vec3 alvo = olho.add(p.getLookAngle().scale(80));
            HitResult hit = p.level().clip(new ClipContext(olho, alvo, ClipContext.Block.COLLIDER, ClipContext.Fluid.NONE, p));
            float raio = raioGenkiDama(l.carga);
            Vec3 origem = centroGenkiDama(p.position(), p.getBbHeight(), l.carga);
            GolpeSolto esfera = new GolpeSolto(p.level(), p, GolpeSolto.Tipo.GENKI_DAMA, origem, hit.getLocation().subtract(origem).normalize().scale(0.95), raio, l.forca());
            p.level().addFreshEntity(esfera);
            tocar(p, Sons.ARREMESSO, 3F, 1F);
            l.parar();
        } else if (l.silencio > 20 * 12) {
            l.parar();
        }
    }

    public static float raioGenkiDama(float carga) {
        return 0.5F + 3.7F * carga;
    }

    public static Vec3 centroGenkiDama(Vec3 pes, float altura, float carga) {
        return pes.add(0, altura + 1.1 + raioGenkiDama(carga) * 1.15, 0);
    }

    // ---------------------------------------------------------------- Rasengan

    private static void tickRasengan(ServerPlayer p, Lutador l) {
        l.carga = Math.min(1F, l.ticks / 14F);
        if (--l.restante <= 0) {
            l.parar();
            return;
        }
        // Correndo de encontro ao inimigo também acerta, sem precisar clicar.
        if (p.isSprinting() && l.carga >= 1F) {
            Vec3 frente = p.getEyePosition().add(p.getLookAngle().scale(1.3));
            for (LivingEntity e : p.serverLevel().getEntitiesOfClass(LivingEntity.class, AABB.ofSize(frente, 1.8, 2.2, 1.8))) {
                if (e != p && e.isAlive()) {
                    acertarComRasengan(p, e.getBoundingBox().getCenter());
                    return;
                }
            }
        }
    }

    /** @return true se o golpe estava na mão e foi gasto agora. */
    public static boolean acertarComRasengan(ServerPlayer p, Vec3 onde) {
        Lutador l = TODOS.get(p.getUUID());
        if (l == null || l.poder != Poder.RASENGAN || l.fase != Fase.NA_MAO || l.carga < 1F) return false;
        ServerLevel mundo = p.serverLevel();
        Vec3 dir = p.getLookAngle();
        for (LivingEntity e : mundo.getEntitiesOfClass(LivingEntity.class, AABB.ofSize(onde, 3, 3, 3))) {
            if (e == p || !e.isAlive()) continue;
            ferir(p, e, 13F * l.forca());
            e.setDeltaMovement(dir.x * 2.4, 0.45 + Math.max(0, dir.y), dir.z * 2.4);
            e.hurtMarked = true;
        }
        explodir(p, onde, 1.8F, 1F);
        efeito(mundo, EfeitoS2C.ESPIRAL, onde, 3.2F, Poder.RASENGAN.cor);
        l.parar();
        return true;
    }

    // ---------------------------------------------------------------- Chidori

    private static void tickChidori(ServerPlayer p, Lutador l) {
        if (l.fase == Fase.CARREGANDO) {
            l.carga = l.ticks / (float) PREPARO_CHIDORI;
            if (--l.restante <= 0) l.mudarFase(Fase.SOLTANDO, 14);
            return;
        }
        l.carga = 1F;
        Vec3 dir = p.getLookAngle();
        if (l.ticks <= 7) {
            p.setDeltaMovement(dir.x * 1.7, Mth.clamp(dir.y * 1.3, -0.8, 0.9) + 0.08, dir.z * 1.7);
            p.hurtMarked = true;
        }
        p.fallDistance = 0;
        Vec3 frente = p.getEyePosition().add(dir.scale(1.2));
        for (LivingEntity e : p.serverLevel().getEntitiesOfClass(LivingEntity.class, AABB.ofSize(frente, 3, 3, 3))) {
            if (e == p || !e.isAlive() || !l.jaAcertados.add(e.getId())) continue;
            ferir(p, e, 14F * l.forca());
            e.setDeltaMovement(dir.x * 0.9, 0.35, dir.z * 0.9);
            e.hurtMarked = true;
            LightningBolt raio = EntityType.LIGHTNING_BOLT.create(p.level());
            if (raio != null) {
                raio.moveTo(e.position());
                raio.setVisualOnly(true);
                p.level().addFreshEntity(raio);
            }
        }
        if (--l.restante <= 0) l.parar();
    }

    // ---------------------------------------------------------------- Shinra Tensei

    private static void shinraTensei(ServerPlayer p, Lutador l) {
        // Quanto mais alto o grito, maior a onda.
        double raio = 8 + 7 * l.volume;
        Vec3 centro = p.position().add(0, 1, 0);
        empurrar(p, centro, raio, 2.6, 7F * l.forca());
        efeito(p.serverLevel(), EfeitoS2C.ONDA, centro, (float) raio, Poder.SHINRA_TENSEI.cor);
        tocar(p, Sons.ONDA, 3F, 1F);
    }

    static void empurrar(ServerPlayer p, Vec3 centro, double raio, double forca, float dano) {
        for (Entity e : p.serverLevel().getEntities(p, AABB.ofSize(centro, raio * 2, raio * 2, raio * 2))) {
            if (e.isSpectator() || e instanceof GolpeSolto) continue;
            Vec3 d = e.position().add(0, e.getBbHeight() * 0.5, 0).subtract(centro);
            double dist = d.length();
            if (dist > raio) continue;
            double f = forca * (1 - 0.6 * dist / raio);
            Vec3 v = (dist < 0.01 ? new Vec3(0, 1, 0) : d.scale(1 / dist)).scale(f);
            e.setDeltaMovement(v.x, Math.max(v.y, 0) + 0.45, v.z);
            e.hurtMarked = true;
            if (dano > 0 && e instanceof LivingEntity vivo) ferir(p, vivo, dano);
        }
    }

    // ---------------------------------------------------------------- transformações

    private static void poderes(ServerPlayer p, Lutador l) {
        boolean saiyajin = l.aura == Poder.SUPER_SAIYAJIN, kaioken = l.aura == Poder.KAIOKEN;
        efeitoPocao(p, MobEffects.DAMAGE_BOOST, kaioken ? 2 : 1);
        efeitoPocao(p, MobEffects.MOVEMENT_SPEED, saiyajin ? 1 : 2);
        efeitoPocao(p, MobEffects.JUMP, l.aura == Poder.QUINTA_MARCHA ? 4 : 1);
        if (l.aura == Poder.SUSANOO) {
            // Armadura gigante: quase nada passa.
            efeitoPocao(p, MobEffects.DAMAGE_RESISTANCE, 2);
            efeitoPocao(p, MobEffects.FIRE_RESISTANCE, 0);
        }
        if (l.aura == Poder.OITAVO_PORTAO) {
            efeitoPocao(p, MobEffects.DAMAGE_BOOST, 5);
            efeitoPocao(p, MobEffects.MOVEMENT_SPEED, 4);
            efeitoPocao(p, MobEffects.DAMAGE_RESISTANCE, 1);
        }
        if (l.aura == Poder.QUINTA_MARCHA) efeitoPocao(p, MobEffects.REGENERATION, 1);
        if (saiyajin) {
            efeitoPocao(p, MobEffects.DAMAGE_RESISTANCE, 0);
            efeitoPocao(p, MobEffects.REGENERATION, 0);
        }
        // Kaioken é mais forte, mas o corpo paga: meio coração a cada 3 segundos, sem nunca matar.
        if (kaioken && l.transformado % 60 == 0 && !p.isCreative() && p.getHealth() > 4) p.setHealth(p.getHealth() - 1);
    }

    private static void tickTransformado(ServerPlayer p, Lutador l) {
        l.transformado--;
        if (l.transformado % 20 == 0) {
            Constelacao c = Constelacao.de(l.aura);
            if (c != null) for (Constelacao.Dom d : c.dons) efeitoPocao(p, d.efeito(), d.nivel());
            else poderes(p, l);
        }
        p.fallDistance = 0;
        if (l.transformado == 0) {
            if (l.aura == Poder.OITAVO_PORTAO && !p.isCreative()) {
                // O preço: sobra quase nada de vida e o corpo não responde por um tempo.
                p.setHealth(Math.min(p.getHealth(), 2));
                p.addEffect(new MobEffectInstance(MobEffects.WEAKNESS, 300, 1));
                lento(p, 2, 300);
                recusar(p, "gritodepoder.portao_fim");
            }
            l.destransformar();
        }
    }

    /** Instinto Superior: o corpo desvia sozinho da maioria dos golpes. Devolve true quando desviou. */
    public static boolean desviou(ServerPlayer p, DamageSource fonte) {
        Lutador l = TODOS.get(p.getUUID());
        if (l == null || !l.com(Poder.INSTINTO_SUPERIOR) || fonte.getEntity() == null || fonte.getEntity() == p || p.getRandom().nextFloat() > 0.75F) return false;
        Vec3 lado = Mira.frentePlana(p).yRot((float) (Math.PI / 2 * (p.getRandom().nextBoolean() ? 1 : -1)));
        p.setDeltaMovement(p.getDeltaMovement().add(lado.scale(0.55)));
        p.hurtMarked = true;
        efeito(p.serverLevel(), EfeitoS2C.CLONE, p.position(), lado.scale(-0.4), 0, Poder.INSTINTO_SUPERIOR.cor, 10, p.getId());
        tocar(p, Sons.TELEPORTE, 0.6F, 1.8F);
        return true;
    }

    // ---------------------------------------------------------------- utilidades

    static void efeitoPocao(ServerPlayer p, Holder<MobEffect> efeito, int nivel) {
        p.addEffect(new MobEffectInstance(efeito, 45, nivel, true, false, false));
    }

    static void lento(LivingEntity e, int nivel, int ticks) {
        e.addEffect(new MobEffectInstance(MobEffects.MOVEMENT_SLOWDOWN, ticks, nivel, true, false, false));
    }

    public static void ferir(ServerPlayer autor, LivingEntity alvo, float dano) {
        var tipo = autor.level().registryAccess().registryOrThrow(Registries.DAMAGE_TYPE).getHolderOrThrow(GritoDePoder.DANO_ENERGIA);
        alvo.invulnerableTime = 0;
        alvo.hurt(new DamageSource(tipo, autor), dano);
    }

    public static void explodir(ServerPlayer autor, Vec3 onde, float raio, float volume) {
        ServerLevel mundo = autor.serverLevel();
        boolean quebra = Mundo.podeQuebrar(autor);
        mundo.explode(autor, onde.x, onde.y, onde.z, raio, false,
                quebra ? Level.ExplosionInteraction.TNT : Level.ExplosionInteraction.NONE);
        mundo.playSound(null, onde.x, onde.y, onde.z, Sons.EXPLOSAO, SoundSource.PLAYERS, 4F * volume, 1.15F - raio * 0.05F);
    }

    /** Abre um buraco redondo. A explosão do jogo quase não marca pedra; obsidiana e rocha matriz continuam de pé. */
    public static void cratera(ServerPlayer autor, Vec3 onde, double raio) {
        ServerLevel mundo = autor.serverLevel();
        if (!Mundo.podeQuebrar(autor)) return;
        BlockPos centro = BlockPos.containing(onde);
        int r = Mth.ceil(raio) + 1;
        for (BlockPos pos : BlockPos.betweenClosed(centro.offset(-r, -r, -r), centro.offset(r, r, r))) {
            // Borda irregular, para não sair uma bola perfeita.
            double borda = raio * (0.86 + 0.14 * autor.getRandom().nextDouble());
            if (Vec3.atCenterOf(pos).distanceToSqr(onde) > borda * borda) continue;
            BlockState b = mundo.getBlockState(pos);
            if (!Mundo.quebravel(autor, mundo, pos, b)) continue;
            mundo.setBlock(pos.immutable(), Blocks.AIR.defaultBlockState(), 3);
        }
    }

    static void tocar(ServerPlayer p, SoundEvent som, float volume, float tom) {
        p.serverLevel().playSound(null, p.getX(), p.getEyeY(), p.getZ(), som, SoundSource.PLAYERS, volume, tom);
    }

    static void tocarEm(ServerLevel mundo, Vec3 onde, SoundEvent som, float volume, float tom) {
        mundo.playSound(null, onde.x, onde.y, onde.z, som, SoundSource.PLAYERS, volume, tom);
    }

    static double distanciaAoSegmento(Vec3 p, Vec3 a, Vec3 b) {
        Vec3 ab = b.subtract(a);
        double t = ab.lengthSqr() < 1e-6 ? 0 : Mth.clamp(p.subtract(a).dot(ab) / ab.lengthSqr(), 0, 1);
        return p.distanceTo(a.add(ab.scale(t)));
    }

    public static void efeito(ServerLevel mundo, byte tipo, Vec3 pos, float tamanho, int cor) {
        efeito(mundo, tipo, pos, Vec3.ZERO, tamanho, cor, 0, -1);
    }

    static void efeito(ServerLevel mundo, byte tipo, Vec3 pos, Vec3 dir, float tamanho, int cor) {
        efeito(mundo, tipo, pos, dir, tamanho, cor, 0, -1);
    }

    static void efeito(ServerLevel mundo, byte tipo, Vec3 pos, Vec3 dir, float tamanho, int cor, int duracao, int entidade) {
        EfeitoS2C pacote = new EfeitoS2C(tipo, pos, dir, tamanho, cor, duracao, entidade);
        for (ServerPlayer p : PlayerLookup.around(mundo, pos, 160)) ServerPlayNetworking.send(p, pacote);
    }

    private static EstadoS2C estado(ServerPlayer p, Lutador l) {
        return new EstadoS2C(p.getId(), (byte) (l.poder == null ? -1 : l.poder.ordinal()),
                (byte) (l.fase == null ? 0 : l.fase.ordinal()), l.carga, l.alcance, l.volume,
                (byte) (l.transformado > 0 ? l.aura.ordinal() : -1), l.ki);
    }

    private static void enviarEstado(ServerPlayer p, Lutador l) {
        EstadoS2C pacote = estado(p, l);
        ServerPlayNetworking.send(p, pacote);
        for (ServerPlayer perto : PlayerLookup.tracking(p)) if (perto != p) ServerPlayNetworking.send(perto, pacote);
    }
}
