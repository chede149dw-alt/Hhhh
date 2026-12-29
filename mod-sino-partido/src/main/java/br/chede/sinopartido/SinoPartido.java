package br.chede.sinopartido;

import br.chede.sinopartido.combate.Combate;
import br.chede.sinopartido.core.Config;
import br.chede.sinopartido.core.Progresso;
import br.chede.sinopartido.horda.Horda;
import br.chede.sinopartido.mundo.ModMundo;
import br.chede.sinopartido.rede.Rede;
import net.fabricmc.api.ModInitializer;
import net.minecraft.resources.ResourceLocation;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class SinoPartido implements ModInitializer {
    public static final String ID = "sinopartido";
    public static final Logger LOG = LoggerFactory.getLogger("O Sino Partido");

    public static ResourceLocation id(String s) { return ResourceLocation.fromNamespaceAndPath(ID, s); }

    @Override
    public void onInitialize() {
        Config.carregar();
        Registros.iniciar();
        Rede.registrarTipos();
        br.chede.sinopartido.magia.Agenda.iniciar();
        ModMundo.iniciar();
        Progresso.iniciar();
        Combate.iniciar();
        br.chede.sinopartido.magia.Conjuracao.iniciar();
        Horda.iniciar();
        br.chede.sinopartido.mundo.Eventos.iniciar();
        br.chede.sinopartido.mundo.Arena.iniciar();
        br.chede.sinopartido.core.Grupo.iniciar();
        Comandos.iniciar();
    }
}
