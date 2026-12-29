package br.chede.sinopartido.mixin;

import br.chede.sinopartido.core.Conquista;
import br.chede.sinopartido.core.Progresso;
import com.llamalad7.mixinextras.injector.ModifyReturnValue;
import net.minecraft.ChatFormatting;
import net.minecraft.network.chat.Component;
import net.minecraft.world.entity.player.Player;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;

/** Mostra o título escolhido depois do nome do jogador. */
@Mixin(Player.class)
public class PlayerMixin {
    @ModifyReturnValue(method = "getDisplayName", at = @At("RETURN"))
    private Component sinopartido$titulo(Component nome) {
        Player p = (Player) (Object) this; Conquista c = Conquista.de(p.level().isClientSide ? Conquista.NO_CLIENTE.apply(p.getUUID()) : Progresso.de(p).titulo);
        return c == null ? nome : Component.empty().append(nome).append(Component.literal(" · ").append(c.nomeTitulo()).withStyle(ChatFormatting.GOLD));
    }
}
