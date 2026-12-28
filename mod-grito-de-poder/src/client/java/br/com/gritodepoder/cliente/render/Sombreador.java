package br.com.gritodepoder.cliente.render;

import net.fabricmc.loader.api.FabricLoader;

import java.lang.invoke.MethodHandle;
import java.lang.invoke.MethodHandles;
import java.lang.invoke.MethodType;

/** Pergunta ao Iris, se ele estiver instalado, se há um pacote de shader ligado agora. */
final class Sombreador {
    private static final MethodHandle EM_USO = procurar();

    private Sombreador() {
    }

    private static MethodHandle procurar() {
        if (!FabricLoader.getInstance().isModLoaded("iris")) return null;
        try {
            Class<?> api = Class.forName("net.irisshaders.iris.api.v0.IrisApi");
            Object iris = api.getMethod("getInstance").invoke(null);
            return MethodHandles.publicLookup().findVirtual(api, "isShaderPackInUse", MethodType.methodType(boolean.class)).bindTo(iris);
        } catch (ReflectiveOperationException | LinkageError e) {
            return null;
        }
    }

    static boolean ligado() {
        if (EM_USO == null) return false;
        try {
            return (boolean) EM_USO.invoke();
        } catch (Throwable e) {
            return false;
        }
    }
}
