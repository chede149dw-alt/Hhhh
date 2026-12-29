package br.chede.sinopartido.entidade;

import br.chede.sinopartido.rede.Rede;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.nbt.ListTag;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.Entity;

import java.util.LinkedHashMap;
import java.util.Map;

/** Entidades que abrem a tela de diálogo. */
public interface Conversavel {
    void responder(ServerPlayer j, int opcao);

    class Fala {
        final Component texto;
        final Map<Integer, Component> opcoes = new LinkedHashMap<>();
        public Fala(Component texto) { this.texto = texto; }
        public Fala op(int id, String chave, Object... a) { opcoes.put(id, Component.translatable("fala.sinopartido." + chave, a)); return this; }
    }

    static void mostrar(ServerPlayer j, Entity e, Fala f) {
        CompoundTag t = new CompoundTag();
        t.putInt("quem", e.getId());
        t.putString("nome", Component.Serializer.toJson(e.getDisplayName(), j.registryAccess()));
        t.putString("texto", Component.Serializer.toJson(f.texto, j.registryAccess()));
        ListTag l = new ListTag();
        f.opcoes.forEach((id, c) -> { CompoundTag o = new CompoundTag(); o.putInt("id", id); o.putString("t", Component.Serializer.toJson(c, j.registryAccess())); l.add(o); });
        t.put("ops", l);
        Rede.enviar(j, "dialogo", t);
    }

    static void fechar(ServerPlayer j) { Rede.enviar(j, "dialogo", new CompoundTag()); }
}
