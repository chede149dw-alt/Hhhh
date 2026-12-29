package br.chede.sinopartido.core;

import com.mojang.serialization.Codec;
import net.minecraft.network.chat.Component;
import net.minecraft.network.chat.MutableComponent;
import net.minecraft.util.StringRepresentable;

/** Os quatro reinos. */
public enum Reino implements StringRepresentable {
    VALMORIA("valmoria", 0x3FB6A8, Especie.HUMANO),
    KESSENDRA("kessendra", 0xE59B3A, Especie.GUARA),
    ORMHALD("ormhald", 0x9CC3E6, Especie.TATUM),
    IGARAUNA("igarauna", 0x5FBF5A, Especie.ARARI);

    public static final Codec<Reino> CODEC = StringRepresentable.fromEnum(Reino::values);

    public final String id;
    public final int cor;
    public final Especie povo;

    Reino(String id, int cor, Especie povo) { this.id = id; this.cor = cor; this.povo = povo; }

    @Override public String getSerializedName() { return id; }
    public MutableComponent nome() { return Component.translatable("reino.sinopartido." + id); }
    public MutableComponent lema() { return Component.translatable("reino.sinopartido." + id + ".lema"); }
    public static Reino de(int i) { Reino[] v = values(); return v[Math.floorMod(i, v.length)]; }
}
