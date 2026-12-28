package br.com.gritodepoder.poder;

import br.com.gritodepoder.Sons;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvent;

import java.util.EnumMap;
import java.util.Map;
import java.util.function.BiConsumer;

/** Tempos e regras de cada golpe de "fala e sai". Tempos em ticks (20 = 1 segundo). */
final class Golpes {
    private static final Map<Poder, Golpe> TODOS = new EnumMap<>(Poder.class);

    static {
        TODOS.put(Poder.MURALHA_DE_TERRA, new Golpe(6, 14, Terra::muralha));
        TODOS.put(Poder.ESTACAS_DE_PEDRA, new Golpe(7, 16, Terra::estacas));
        TODOS.put(Poder.TERREMOTO, new Golpe(10, 50, Terra::terremoto).saindo(Terra::tremer));
        TODOS.put(Poder.PRISAO_DE_TERRA, new Golpe(5, 20, Terra::prisao).so(Terra::alvoDaPrisao));
        TODOS.put(Poder.METEORO, new Golpe(16, 22, Terra::meteoro).comeco(som(Sons.CONJURAR, 1.5F, 0.7F)));

        TODOS.put(Poder.BOLA_DE_FOGO, new Golpe(12, 14, Elementos::bolaDeFogo).comeco(som(Sons.CONJURAR, 1F, 1.2F)));
        TODOS.put(Poder.AMATERASU, new Golpe(12, 14, Elementos::amaterasu).comeco(som(Sons.CONJURAR, 1F, 0.6F)));
        TODOS.put(Poder.DRAGAO_DE_AGUA, new Golpe(16, 24, Elementos::dragaoDeAgua).comeco(som(Sons.AGUA, 1.2F, 1.2F)));
        TODOS.put(Poder.ERA_DO_GELO, new Golpe(10, 18, Elementos::eraDoGelo));
        TODOS.put(Poder.TORNADO, new Golpe(12, 18, Elementos::tornado).comeco(som(Sons.CORTE, 1.2F, 0.6F)));
        TODOS.put(Poder.KIRIN, new Golpe(26, 20, Elementos::kirin).comeco(som(Sons.TROVAO, 1.4F, 0.7F)));

        TODOS.put(Poder.FINAL_FLASH, new Golpe(26, 40, Anime::finalFlash));
        TODOS.put(Poder.MAKANKOSAPPO, new Golpe(28, 16, Anime::makankosappo).saindo(Anime::perfurar));
        TODOS.put(Poder.KAIOKEN, new Golpe(16, 0, Anime::transformar).so((p, l) -> Anime.jaTransformado(l, Poder.KAIOKEN)));
        TODOS.put(Poder.TELETRANSPORTE, new Golpe(6, 4, Anime::teletransporte));
        TODOS.put(Poder.GETSUGA_TENSHOU, new Golpe(7, 9, Anime::getsugaTenshou));
        TODOS.put(Poder.BANKAI, new Golpe(26, 0, Anime::transformar).so((p, l) -> Anime.jaTransformado(l, Poder.BANKAI)).comeco(som(Sons.TRANSFORMAR, 1.6F, 1.15F)));
        TODOS.put(Poder.GOMU_GOMU, new Golpe(8, 13, Anime::gomuGomu).saindo(Anime::esticar));
        TODOS.put(Poder.HAKI_DO_REI, new Golpe(10, 16, Anime::hakiDoRei));
        TODOS.put(Poder.VAZIO_ROXO, new Golpe(36, 16, Anime::vazioRoxo).comeco(som(Sons.CONJURAR, 1.6F, 0.8F)));
        TODOS.put(Poder.ZA_WARUDO, new Golpe(14, 22, Anime::zaWarudo));
        TODOS.put(Poder.EXPANSAO_DE_DOMINIO, new Golpe(24, 30, Dominio::abrir).comeco(som(Sons.CONJURAR, 1.6F, 0.5F)));

        TODOS.put(Poder.HADOUKEN, new Golpe(9, 10, Novos::hadouken).comeco(som(Sons.CONJURAR, 0.9F, 1.5F)));
        TODOS.put(Poder.KIENZAN, new Golpe(14, 10, Novos::kienzan).comeco(som(Sons.CORTE, 1.2F, 0.7F)));
        TODOS.put(Poder.CLARAO_SOLAR, new Golpe(9, 16, Novos::claraoSolar).comeco(som(Sons.CONJURAR, 1F, 1.7F)));
        TODOS.put(Poder.BIG_BANG_ATTACK, new Golpe(18, 12, Novos::bigBang).comeco(som(Sons.CONJURAR, 1.4F, 0.9F)));
        TODOS.put(Poder.MASENKO, new Golpe(14, 22, Novos::masenko));
        TODOS.put(Poder.INSTINTO_SUPERIOR, new Golpe(24, 0, Anime::transformar).so((p, l) -> Anime.jaTransformado(l, Poder.INSTINTO_SUPERIOR)).comeco(som(Sons.TRANSFORMAR, 1.6F, 1.4F)));
        TODOS.put(Poder.TSUKUYOMI, new Golpe(12, 14, Novos::tsukuyomi).so(Novos::precisaDeAlvo).comeco(som(Sons.CONJURAR, 1.2F, 0.5F)));
        TODOS.put(Poder.SUSANOO, new Golpe(24, 0, Anime::transformar).so((p, l) -> Anime.jaTransformado(l, Poder.SUSANOO)).comeco(som(Sons.TRANSFORMAR, 1.6F, 0.7F)));
        TODOS.put(Poder.CLONES_DAS_SOMBRAS, new Golpe(8, 30, Novos::clones).so(Novos::precisaDeAlvo).comeco(som(Sons.TELEPORTE, 1F, 0.8F)));
        TODOS.put(Poder.SOCO_SERIO, new Golpe(30, 20, Novos::socoSerio).comeco(som(Sons.TERRA, 1.5F, 0.5F)));
        TODOS.put(Poder.GRAN_REY_CERO, new Golpe(24, 40, Novos::cero).comeco(som(Sons.CONJURAR, 1.4F, 0.6F)));
        TODOS.put(Poder.SENBONZAKURA, new Golpe(12, 14, Novos::senbonzakura).comeco(som(Sons.VENTO, 1.2F, 1.4F)));
        TODOS.put(Poder.QUINTA_MARCHA, new Golpe(24, 0, Anime::transformar).so((p, l) -> Anime.jaTransformado(l, Poder.QUINTA_MARCHA)).comeco(som(Sons.ESTICAR, 1.6F, 0.8F)));
        TODOS.put(Poder.SANTORYU, new Golpe(9, 10, Novos::santoryu).saindo(Novos::avancar));
        TODOS.put(Poder.DIABLE_JAMBE, new Golpe(8, 12, Novos::diableJambe).comeco(som(Sons.FOGO, 1F, 1.3F)));
        TODOS.put(Poder.PUNHO_DE_FOGO, new Golpe(14, 14, Novos::punhoDeFogo).comeco(som(Sons.FOGO, 1.2F, 0.9F)));
        TODOS.put(Poder.SHAMBLES, new Golpe(6, 6, Novos::shambles).so(Novos::precisaDeAlvo));
        TODOS.put(Poder.OITAVO_PORTAO, new Golpe(30, 0, Anime::transformar).so((p, l) -> Anime.jaTransformado(l, Poder.OITAVO_PORTAO)).comeco(som(Sons.TRANSFORMAR, 2F, 0.55F)));
        // Tapa no chão e fumaça.
        TODOS.put(Poder.MESTRE_SAPO, new Golpe(20, 16, Invocacao::chamar).comeco(som(Sons.CONJURAR, 1.4F, 0.9F)));
        TODOS.put(Poder.KURAMA, new Golpe(26, 20, Invocacao::chamar).comeco(som(Sons.CONJURAR, 1.6F, 0.6F)));
        TODOS.put(Poder.DETROIT_SMASH, new Golpe(20, 16, Novos::detroitSmash).comeco(som(Sons.VENTO, 1.4F, 0.7F)));
        TODOS.put(Poder.PLUS_ULTRA, new Golpe(12, 16, Novos::plusUltra).comeco(som(Sons.TRANSFORMAR, 1.2F, 1.5F)));
        TODOS.put(Poder.KOKUSEN, new Golpe(7, 12, Novos::kokusen).so(Novos::precisaDeAlvoPerto));
        TODOS.put(Poder.TECNICA_AZUL, new Golpe(12, 40, Novos::azul).comeco(som(Sons.VAZIO, 1F, 1.5F)));
        TODOS.put(Poder.PO_DE_DIAMANTE, new Golpe(12, 14, Novos::poDeDiamante).comeco(som(Sons.GELO, 1F, 1.5F)));

        // Defesa tem que sair na hora.
        TODOS.put(Poder.ESCUDO_AEREO, new Golpe(2, 8, Escudos::aereo));
        TODOS.put(Poder.ESCUDO_EM_AREA, new Golpe(3, 10, Escudos::redoma));
        TODOS.put(Poder.MAHORAGA, new Golpe(26, 20, Invocacao::chamar).comeco(som(Sons.CONJURAR, 1.6F, 0.4F)));

        TODOS.put(Poder.SHORYUKEN, new Golpe(6, 14, Estrelas::shoryuken).saindo(Estrelas::subindo));
        TODOS.put(Poder.LEIGAN, new Golpe(12, 10, Estrelas::leigan).comeco(som(Sons.CONJURAR, 1F, 1.6F)));
        TODOS.put(Poder.CHAMAS_NEGRAS, new Golpe(22, 18, Estrelas::chamasNegras).comeco(som(Sons.FOGO, 1.4F, 0.6F)));
        TODOS.put(Poder.FORCA_PEGASO, new Golpe(14, 42, Estrelas::forcaPegaso).saindo(Estrelas::socosDeLuz).comeco(som(Sons.CONJURAR, 1.2F, 1.4F)));
        TODOS.put(Poder.COLERA_DO_DRAGAO, new Golpe(14, 18, Estrelas::coleraDoDragao).comeco(som(Sons.AGUA, 1.2F, 1.2F)));
        TODOS.put(Poder.EXCALIBUR, new Golpe(12, 12, Estrelas::excalibur).comeco(som(Sons.CORTE, 1.2F, 1.5F)));
        TODOS.put(Poder.EXECUCAO_AURORA, new Golpe(24, 34, Estrelas::execucaoAurora).comeco(som(Sons.GELO, 1.2F, 1.4F)));
        TODOS.put(Poder.OUTRA_DIMENSAO, new Golpe(14, 18, Estrelas::outraDimensao).so(Novos::precisaDeAlvo).comeco(som(Sons.VAZIO, 1.2F, 1.4F)));
        TODOS.put(Poder.EXPLOSAO_GALACTICA, new Golpe(20, 30, Estrelas::explosaoGalactica).comeco(som(Sons.CONJURAR, 1.6F, 0.6F)));
        TODOS.put(Poder.CORRENTE_DE_ANDROMEDA, new Golpe(10, 30, Estrelas::corrente).so(Novos::precisaDeAlvo));
        TODOS.put(Poder.AVE_FENIX, new Golpe(14, 14, Estrelas::aveFenix).comeco(som(Sons.FOGO, 1.2F, 1.3F)));
        TODOS.put(Poder.AGULHA_ESCARLATE, new Golpe(10, 48, Estrelas::agulha).so(Novos::precisaDeAlvo));
        TODOS.put(Poder.RELAMPAGO_DE_PLASMA, new Golpe(12, 42, Estrelas::plasma).comeco(som(Sons.RAIO, 1.2F, 1.4F)));
        TODOS.put(Poder.PUNHOS_ESPECTRAIS, new Golpe(10, 42, Golpe.NADA).saindo(Estrelas::punhosEspectrais).comeco(som(Sons.HAKI, 1F, 1.6F)));
        TODOS.put(Poder.ERGA_SE, new Golpe(18, 18, Estrelas::ergaSe).comeco(som(Sons.CONJURAR, 1.4F, 0.4F)));
        TODOS.put(Poder.ZOLTRAAK, new Golpe(6, 10, Estrelas::zoltraak));
        TODOS.put(Poder.SESSENTA_E_QUATRO_PALMAS, new Golpe(10, 66, Estrelas::palmas).so(Novos::precisaDeAlvoPerto));
        TODOS.put(Poder.LOTUS_PRIMARIA, new Golpe(6, 40, Estrelas::lotus).so(Novos::precisaDeAlvoPerto));
        TODOS.put(Poder.CAIXAO_DE_AREIA, new Golpe(12, 46, Estrelas::caixaoDeAreia).so(Novos::precisaDeAlvo).comeco(som(Sons.TERRA, 1F, 1.5F)));
        TODOS.put(Poder.KIKOHO, new Golpe(16, 18, Estrelas::kikoho).comeco(som(Sons.CONJURAR, 1.4F, 1.2F)));
        TODOS.put(Poder.MURALHA_DE_CRISTAL, new Golpe(3, 14, Escudos::cristal));
        TODOS.put(Poder.CHIFRADA_SOLAR, new Golpe(10, 18, Signos::chifrada).saindo(Signos::correndo));
        TODOS.put(Poder.ESTOURO_DA_MANADA, new Golpe(16, 24, Signos::manada).comeco(som(Sons.TERREMOTO, 1.2F, 1.2F)));
        TODOS.put(Poder.ESPELHO_PARTIDO, new Golpe(12, 24, Signos::espelho).so(Novos::precisaDeAlvo));
        TODOS.put(Poder.MARE_DE_PRATA, new Golpe(14, 20, Signos::mare).comeco(som(Sons.AGUA, 1.2F, 1.3F)));
        TODOS.put(Poder.RUGIDO_DO_MEIO_DIA, new Golpe(14, 20, Signos::rugido).comeco(som(Sons.HAKI, 1.2F, 1.4F)));
        TODOS.put(Poder.JARDIM_DE_LUZ, new Golpe(16, 20, Signos::jardim).comeco(som(Sons.CONJURAR, 1.2F, 1.6F)));
        TODOS.put(Poder.PESO_DO_MUNDO, new Golpe(14, 28, Signos::peso).comeco(som(Sons.CONJURAR, 1.4F, 0.6F)));
        TODOS.put(Poder.FERRAO_DO_CREPUSCULO, new Golpe(10, 22, Signos::ferrao).so(Novos::precisaDeAlvo));
        TODOS.put(Poder.FLECHA_DO_INFINITO, new Golpe(16, 22, Signos::flecha).comeco(som(Sons.ESTICAR, 1.2F, 1.3F)));
        TODOS.put(Poder.SALTO_DA_MONTANHA, new Golpe(6, 46, Signos::salto).saindo(Signos::caindo));
        TODOS.put(Poder.RIO_DE_ESTRELAS, new Golpe(14, 46, Signos::rio).comeco(som(Sons.AGUA, 1.2F, 1.7F)));
        TODOS.put(Poder.CARDUME_CELESTE, new Golpe(12, 14, Signos::cardume).comeco(som(Sons.AGUA, 1F, 1.9F)));
        TODOS.put(Poder.ULTIMA_ESTRELA, new Golpe(40, 136, Signos::ultimaEstrela).so(Signos::precisaDeAlvoJunto).comeco(som(Sons.DOMINIO, 2F, 0.6F)));
        TODOS.put(Poder.RAPOSA_BOREAL, new Golpe(26, 20, Invocacao::chamar).comeco(som(Sons.GELO, 1.6F, 1.3F)));
        for (Constelacao c : Constelacao.values()) TODOS.put(c.poder, new Golpe(40, 0, Estrelas::vestir).so((p, l) -> Anime.jaTransformado(l, c.poder)).comeco(som(Sons.CONJURAR, 2F, 1.2F)));
    }

    private Golpes() {
    }

    static Golpe de(Poder p) {
        return TODOS.get(p);
    }

    private static BiConsumer<ServerPlayer, Lutador> som(SoundEvent s, float volume, float tom) {
        return (p, l) -> Lutadores.tocar(p, s, volume, tom);
    }
}
