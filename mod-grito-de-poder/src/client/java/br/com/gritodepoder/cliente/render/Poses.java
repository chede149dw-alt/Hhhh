package br.com.gritodepoder.cliente.render;

import br.com.gritodepoder.cliente.VisaoLutador;
import br.com.gritodepoder.cliente.Visoes;
import br.com.gritodepoder.poder.Fase;
import br.com.gritodepoder.poder.Poder;
import net.minecraft.client.model.PlayerModel;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.util.Mth;
import net.minecraft.world.entity.Entity;

public final class Poses {
    private Poses() {
    }

    public static void aplicar(PlayerModel<?> m, Entity e, float idade) {
        VisaoLutador v = Visoes.de(e.getId());
        if (v == null || v.poder == null) return;
        float treme = Mth.sin(idade * 2.4F) * 0.02F;
        switch (v.poder) {
            case KAMEHAMEHA -> {
                if (v.fase == Fase.CARREGANDO) {
                    // Mãos em concha no lado direito do quadril.
                    bracos(m, 0.25F + treme, -0.25F, 0.12F, -0.75F + treme, 0.95F, 0.1F);
                    base(m, 0.32F);
                } else {
                    bracos(m, -Mth.HALF_PI + m.head.xRot + treme, -0.22F + m.head.yRot, 0, -Mth.HALF_PI + m.head.xRot - treme, 0.22F + m.head.yRot, 0);
                    base(m, 0.38F);
                }
            }
            case GENKI_DAMA -> bracos(m, -2.95F + treme, 0, 0.22F, -2.95F - treme, 0, -0.22F);
            case RASENGAN -> {
                m.rightArm.xRot = -1.25F + treme;
                m.rightArm.yRot = -0.1F;
                m.rightArm.zRot = 0;
            }
            case CHIDORI -> {
                if (v.fase == Fase.CARREGANDO) {
                    // Mão esquerda segurando o pulso direito.
                    bracos(m, -1.05F + treme * 2, -0.1F, 0, -0.85F, 0.75F, 0);
                    base(m, 0.35F);
                } else {
                    bracos(m, -Mth.HALF_PI + m.head.xRot, m.head.yRot, 0, 0.9F, 0, -0.35F);
                }
            }
            case SHINRA_TENSEI -> bracos(m, -Mth.HALF_PI, 0.35F, 0, -Mth.HALF_PI, -0.35F, 0);
            case SUPER_SAIYAJIN -> {
                bracos(m, -0.35F + treme * 2, 0, 0.55F, -0.35F - treme * 2, 0, -0.55F);
                m.head.xRot = -0.35F * v.carga(1F);
                m.hat.copyFrom(m.head);
                base(m, 0.12F);
            }
            default -> novas(m, v, idade, treme);
        }
        m.rightSleeve.copyFrom(m.rightArm);
        m.leftSleeve.copyFrom(m.leftArm);
        m.rightPants.copyFrom(m.rightLeg);
        m.leftPants.copyFrom(m.leftLeg);
    }

    private static void novas(PlayerModel<?> m, VisaoLutador v, float idade, float treme) {
        boolean preparo = v.fase == Fase.CARREGANDO;
        float c = v.carga(1F), xr = m.head.xRot, yr = m.head.yRot, frente = -Mth.HALF_PI + xr;
        // Quanto da pose de saída já passou, em ticks.
        float t = v.ticksFase + (idade - (int) idade);
        switch (v.poder) {
            case MURALHA_DE_TERRA -> {
                // Agacha com as mãos no chão e levanta puxando a terra.
                if (preparo) bracos(m, -0.5F, 0.1F, 0.15F, -0.5F, -0.1F, -0.15F);
                else {
                    float s = Math.min(1, t / 5);
                    bracos(m, -0.5F - 2.1F * s + treme * 2, 0, 0.35F, -0.5F - 2.1F * s - treme * 2, 0, -0.35F);
                }
                base(m, 0.42F);
            }
            case ESTACAS_DE_PEDRA -> {
                // Soco no chão.
                girar(m.rightArm, preparo ? -2.7F * c : -0.75F, 0, 0);
                girar(m.leftArm, 0.5F, 0, -0.25F);
                base(m, 0.45F);
            }
            case TERREMOTO -> {
                if (preparo) bracos(m, -2.8F * c, 0, 0.15F, -2.8F * c, 0, -0.15F);
                else bracos(m, -0.7F + treme * 3, 0.15F, 0, -0.7F - treme * 3, -0.15F, 0);
                base(m, 0.45F);
            }
            case PRISAO_DE_TERRA -> {
                girar(m.rightArm, frente + treme, yr, 0);
                girar(m.leftArm, 0.2F, 0, -0.3F);
                base(m, 0.3F);
            }
            case METEORO, KIRIN, TROVAO, ABISMO -> {
                float s = preparo ? c : Math.max(0, 1 - t / 6);
                if (v.poder == Poder.METEORO || v.poder.feitico()) bracos(m, -0.6F - 2.3F * s, 0, 0.25F, -0.6F - 2.3F * s, 0, -0.25F);
                else {
                    girar(m.rightArm, -0.5F - 2.5F * s + treme, 0, 0.05F);
                    girar(m.leftArm, 0.35F, 0, -0.35F);
                }
                base(m, 0.2F);
            }
            case BOLA_DE_FOGO -> {
                // Selo na frente da boca.
                bracos(m, -1.55F, -0.62F, 0, -1.55F, 0.62F, 0);
                base(m, 0.3F);
            }
            case AMATERASU -> {
                girar(m.rightArm, 0.15F, 0, 0.15F);
                girar(m.leftArm, -2.05F * c, 0.55F, 0);
            }
            case DRAGAO_DE_AGUA, TORNADO -> {
                if (preparo) bracos(m, -1.35F, -0.7F, 0, -1.35F, 0.7F, 0);
                else {
                    girar(m.rightArm, frente, yr, 0);
                    girar(m.leftArm, 0.5F, 0, -0.4F);
                }
                base(m, 0.35F);
            }
            case ERA_DO_GELO -> {
                if (preparo) bracos(m, -0.9F * c, -0.5F, 0, -0.9F * c, 0.5F, 0);
                else bracos(m, -0.55F, 0, 1.15F, -0.55F, 0, -1.15F);
                base(m, 0.4F);
            }
            case FINAL_FLASH, MASENKO, HADOUKEN, CLARAO_SOLAR, GRAN_REY_CERO, EXECUCAO_AURORA, EXPLOSAO_GALACTICA, KIKOHO, CHAMAS_NEGRAS, AVE_FENIX, RUGIDO_DO_MEIO_DIA, RIO_DE_ESTRELAS, MARE_DE_PRATA, CARDUME_CELESTE -> {
                if (preparo) {
                    float junta = Mth.clamp((c - 0.72F) / 0.28F, 0, 1);
                    bracos(m, frente * junta + treme, Mth.lerp(junta, 0, -0.22F + yr), Mth.lerp(junta, 1.5F, 0), frente * junta - treme, Mth.lerp(junta, 0, 0.22F + yr), Mth.lerp(junta, -1.5F, 0));
                } else bracos(m, frente + treme, -0.22F + yr, 0, frente - treme, 0.22F + yr, 0);
                base(m, 0.38F);
            }
            case MAKANKOSAPPO -> {
                // Dois dedos na testa; depois aponta.
                if (preparo) girar(m.rightArm, -2.25F, -0.55F, 0);
                else girar(m.rightArm, frente, yr, 0);
                girar(m.leftArm, preparo ? -0.9F : 0.3F, preparo ? 0.8F : 0, preparo ? 0 : -0.3F);
                base(m, 0.32F);
            }
            case KAIOKEN, BANKAI, INSTINTO_SUPERIOR, SUSANOO, QUINTA_MARCHA, OITAVO_PORTAO, PLUS_ULTRA -> {
                bracos(m, -0.35F + treme * 2, 0, 0.55F, -0.35F - treme * 2, 0, -0.55F);
                if (v.poder == Poder.BANKAI) {
                    // Espada imaginária na vertical, mão esquerda segurando o punho.
                    girar(m.rightArm, -1.5F + treme, 0, 0);
                    girar(m.leftArm, -1.25F, 0.65F, 0);
                }
                base(m, 0.2F);
            }
            case TELETRANSPORTE -> girar(m.rightArm, -2.25F, -0.55F, 0);
            case GETSUGA_TENSHOU, KIENZAN, SANTORYU, EXCALIBUR -> {
                float s = preparo ? c : 0;
                if (preparo) bracos(m, -2.9F * s, -0.15F, 0, -2.7F * s, 0.35F, 0);
                else bracos(m, -0.55F, -0.25F, 0, -0.6F, 0.45F, 0);
                base(m, 0.42F);
            }
            case GOMU_GOMU -> {
                if (preparo) {
                    // Puxa o braço bem para trás.
                    girar(m.rightArm, 1.25F * c, 0, 0.2F);
                    girar(m.leftArm, -1.2F, 0.2F, 0);
                } else {
                    // O braço esticado é desenhado à parte, com a mesma skin.
                    m.rightArm.visible = false;
                    m.rightSleeve.visible = false;
                    girar(m.leftArm, 0.6F, 0, -0.3F);
                }
                base(m, 0.45F);
            }
            case HAKI_DO_REI, TSUKUYOMI -> {
                bracos(m, 0.12F, 0, 0.14F, 0.12F, 0, -0.14F);
                base(m, 0.1F);
            }
            case VAZIO_ROXO -> {
                if (preparo) {
                    float junta = Mth.clamp((c - 0.55F) / 0.3F, 0, 1);
                    bracos(m, -1.45F, Mth.lerp(junta, 0.45F, -0.2F), 0, -1.45F, Mth.lerp(junta, -0.45F, 0.2F), 0);
                } else {
                    girar(m.rightArm, frente, yr, 0);
                    girar(m.leftArm, 0.3F, 0, -0.25F);
                }
                base(m, 0.25F);
            }
            case ZA_WARUDO -> {
                if (preparo) bracos(m, -0.9F, -0.9F, 0, -0.9F, 0.9F, 0);
                else bracos(m, -0.3F, 0, 1.45F, -0.3F, 0, -1.45F);
                base(m, 0.35F);
            }
            case EXPANSAO_DE_DOMINIO, CLONES_DAS_SOMBRAS, SENBONZAKURA, MAHORAGA, RAPOSA_BOREAL -> {
                // Selo com as duas mãos na altura do peito.
                bracos(m, -1.15F + treme, -0.72F, 0, -1.15F - treme, 0.72F, 0);
                base(m, 0.12F);
            }
            case SOCO_SERIO, DETROIT_SMASH, KOKUSEN, PUNHO_DE_FOGO, BIG_BANG_ATTACK, PO_DE_DIAMANTE, SHAMBLES, TECNICA_AZUL, FORCA_PEGASO, PUNHOS_ESPECTRAIS, RELAMPAGO_DE_PLASMA, SESSENTA_E_QUATRO_PALMAS, COLERA_DO_DRAGAO, LOTUS_PRIMARIA, CAIXAO_DE_AREIA, CORRENTE_DE_ANDROMEDA, OUTRA_DIMENSAO -> {
                // Puxa o braço e solta para a frente.
                girar(m.rightArm, preparo ? 1.1F * c + treme : frente, preparo ? 0 : yr, preparo ? 0.2F : 0);
                girar(m.leftArm, preparo ? -1.1F : 0.5F, preparo ? 0.2F : 0, preparo ? 0 : -0.3F);
                base(m, 0.42F);
            }
            case LEIGAN, AGULHA_ESCARLATE, ZOLTRAAK, FLECHA_DO_INFINITO, FERRAO_DO_CREPUSCULO, ESPELHO_PARTIDO -> {
                girar(m.rightArm, frente, yr, 0);
                girar(m.leftArm, -0.9F, 0.75F, 0);
                base(m, 0.3F);
            }
            case CHIFRADA_SOLAR -> {
                // Corpo baixo, braços para trás.
                bracos(m, 0.9F * c, 0, 0.35F, 0.9F * c, 0, -0.35F);
                base(m, 0.3F);
            }
            case ULTIMA_ESTRELA -> {
                if (preparo) bracos(m, -2.9F * c, 0, 0.15F, -2.9F * c, 0, -0.15F);
                else bracos(m, -0.35F, 0, 1.35F, -0.35F, 0, -1.35F);
            }
            case SHORYUKEN -> {
                girar(m.rightArm, preparo ? 0.9F * c : -3.05F, 0, preparo ? 0.3F : 0);
                girar(m.leftArm, 0.5F, 0, -0.2F);
                base(m, 0.3F);
            }
            case ERGA_SE, PESO_DO_MUNDO, JARDIM_DE_LUZ, ESTOURO_DA_MANADA -> {
                float ergue = preparo ? c : 1;
                bracos(m, -1.5F * ergue, 0, 0.5F, 0.1F, 0, -0.15F);
            }
            case ESCUDO_AEREO, ESCUDO_EM_AREA, MURALHA_DE_CRISTAL -> {
                girar(m.leftArm, frente, 0.25F + yr, 0);
                girar(m.rightArm, 0.3F, 0, 0.3F);
                base(m, 0.35F);
            }
            case MESTRE_SAPO, KURAMA -> {
                // Selo com as mãos e depois um tapa no chão.
                float desce = preparo ? Mth.clamp((c - 0.6F) / 0.3F, 0, 1) : 1;
                bracos(m, Mth.lerp(desce, -1.15F, -0.5F), Mth.lerp(desce, -0.72F, 0), 0, Mth.lerp(desce, -1.15F, -0.5F), Mth.lerp(desce, 0.72F, 0), 0);
                base(m, 0.12F + 0.4F * desce);
            }
            case DIABLE_JAMBE -> {
                if (!preparo) m.rightLeg.xRot = -1.7F * Math.max(0, 1 - t / 12);
                bracos(m, 0.2F, 0, 0.8F, 0.2F, 0, -0.8F);
            }
            default -> {
                if (v.poder.armadura()) bracos(m, -2.75F * c, -0.25F, 0.1F, -2.75F * c, 0.25F, -0.1F);
            }
        }
    }

    private static void bracos(PlayerModel<?> m, float dx, float dy, float dz, float ex, float ey, float ez) {
        girar(m.rightArm, dx, dy, dz);
        girar(m.leftArm, ex, ey, ez);
    }

    /** Pernas afastadas, uma na frente da outra. */
    private static void base(PlayerModel<?> m, float abertura) {
        girar(m.rightLeg, abertura, 0, 0.1F);
        girar(m.leftLeg, -abertura, 0, -0.1F);
    }

    private static void girar(ModelPart p, float x, float y, float z) {
        p.xRot = x;
        p.yRot = y;
        p.zRot = z;
    }
}
