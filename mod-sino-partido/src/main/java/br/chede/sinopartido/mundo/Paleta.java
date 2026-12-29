package br.chede.sinopartido.mundo;

import br.chede.sinopartido.core.Reino;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;

/** Materiais de construção de cada reino. */
public record Paleta(Block pedra, Block pedraEscada, Block pedraMureta, Block parede, Block viga, Block tabua, Block cerca, Block telha, Block telhaBloco, Block telhaLaje,
                     Block chao, Block subsolo, Block caminho, Block caminho2, Block luz, Block vidro, Block porta, Block tapete, Block la, Block estandarte, Block cama, Block folha) {
    public static Paleta de(Reino r) {
        return switch (r) {
            case VALMORIA -> new Paleta(Blocks.STONE_BRICKS, Blocks.STONE_BRICK_STAIRS, Blocks.STONE_BRICK_WALL, Blocks.CALCITE, Blocks.STRIPPED_DARK_OAK_LOG, Blocks.OAK_PLANKS, Blocks.DARK_OAK_FENCE,
                    Blocks.DARK_PRISMARINE_STAIRS, Blocks.DARK_PRISMARINE, Blocks.DARK_PRISMARINE_SLAB, Blocks.GRASS_BLOCK, Blocks.DIRT, Blocks.STONE_BRICKS, Blocks.GRAVEL, Blocks.LANTERN, Blocks.WHITE_STAINED_GLASS_PANE, Blocks.DARK_OAK_DOOR, Blocks.CYAN_CARPET, Blocks.CYAN_WOOL, Blocks.CYAN_WALL_BANNER, Blocks.CYAN_BED, Blocks.AZALEA_LEAVES);
            case KESSENDRA -> new Paleta(Blocks.CUT_SANDSTONE, Blocks.SANDSTONE_STAIRS, Blocks.SANDSTONE_WALL, Blocks.SMOOTH_SANDSTONE, Blocks.STRIPPED_ACACIA_LOG, Blocks.ACACIA_PLANKS, Blocks.ACACIA_FENCE,
                    Blocks.RED_SANDSTONE_STAIRS, Blocks.CUT_RED_SANDSTONE, Blocks.RED_SANDSTONE_SLAB, Blocks.SAND, Blocks.SANDSTONE, Blocks.SMOOTH_RED_SANDSTONE, Blocks.SMOOTH_SANDSTONE, Blocks.LANTERN, Blocks.ORANGE_STAINED_GLASS_PANE, Blocks.ACACIA_DOOR, Blocks.ORANGE_CARPET, Blocks.ORANGE_WOOL, Blocks.ORANGE_WALL_BANNER, Blocks.ORANGE_BED, Blocks.JUNGLE_LEAVES);
            case ORMHALD -> new Paleta(Blocks.DEEPSLATE_BRICKS, Blocks.DEEPSLATE_BRICK_STAIRS, Blocks.DEEPSLATE_BRICK_WALL, Blocks.SPRUCE_PLANKS, Blocks.STRIPPED_SPRUCE_LOG, Blocks.SPRUCE_PLANKS, Blocks.SPRUCE_FENCE,
                    Blocks.DARK_OAK_STAIRS, Blocks.DARK_OAK_PLANKS, Blocks.DARK_OAK_SLAB, Blocks.SNOW_BLOCK, Blocks.DIRT, Blocks.POLISHED_ANDESITE, Blocks.COBBLED_DEEPSLATE, Blocks.SOUL_LANTERN, Blocks.LIGHT_BLUE_STAINED_GLASS_PANE, Blocks.SPRUCE_DOOR, Blocks.LIGHT_BLUE_CARPET, Blocks.LIGHT_BLUE_WOOL, Blocks.LIGHT_BLUE_WALL_BANNER, Blocks.LIGHT_BLUE_BED, Blocks.SPRUCE_LEAVES);
            case IGARAUNA -> new Paleta(Blocks.MUD_BRICKS, Blocks.MUD_BRICK_STAIRS, Blocks.MUD_BRICK_WALL, Blocks.BAMBOO_PLANKS, Blocks.JUNGLE_LOG, Blocks.JUNGLE_PLANKS, Blocks.JUNGLE_FENCE,
                    Blocks.MANGROVE_STAIRS, Blocks.MANGROVE_PLANKS, Blocks.MANGROVE_SLAB, Blocks.GRASS_BLOCK, Blocks.DIRT, Blocks.PACKED_MUD, Blocks.MOSS_BLOCK, Blocks.LANTERN, Blocks.LIME_STAINED_GLASS_PANE, Blocks.JUNGLE_DOOR, Blocks.LIME_CARPET, Blocks.LIME_WOOL, Blocks.LIME_WALL_BANNER, Blocks.LIME_BED, Blocks.FLOWERING_AZALEA_LEAVES);
        };
    }
}
