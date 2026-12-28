package br.com.gritodepoder.cliente.render.gigante;

import org.joml.Matrix4f;
import org.joml.Vector3f;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

/**
 * Parte que gira de um gigante, com a malha presa nela. Medidas em blocos, y para cima e a frente em +z (a esquerda da criatura é +x).
 * Giro positivo em x inclina para a frente quem está de pé e joga para trás quem está pendurado (braço, perna).
 */
public final class Osso {
    /** Materiais: cada um tem a sua faixa na textura de grão. */
    public static final byte PELE = 0, PANO = 1, PELO = 2, LUZ = 3, METAL = 4;

    /** Linha da textura de grão de cada material; o metal é liso como a luz. */
    public static int faixa(byte material) {
        return material == METAL ? 3 : material;
    }

    /** Reflexo no metal: a cor clareia onde a normal fica entre a luz de cima e quem olha. Recebe a normal e o canto visto da câmera. */
    public static int polir(int cor, float nx, float ny, float nz, float x, float y, float z) {
        float d = (float) Math.sqrt(x * x + y * y + z * z), hx = 0.25F - x / d, hy = 0.95F - y / d, hz = 0.2F - z / d, h = (float) Math.sqrt(hx * hx + hy * hy + hz * hz);
        float e = Math.max(0, (nx * hx + ny * hy + nz * hz) / h), borda = 1 - Math.abs(nx * x + ny * y + nz * z) / d;
        e *= e;
        e *= e;
        return Argila.misturar(cor, 0xFFF8DC, Math.min(0.85F, 0.75F * e * e * e + 0.3F * borda * borda * borda));
    }

    public final Vector3f pivo;
    public final List<Osso> filhos = new ArrayList<>();
    public final Matrix4f m = new Matrix4f();
    public float rx, ry, rz, x, y, z, tam = 1;
    public boolean visivel = true;
    /** Por canto: posição, normal (3 + 3) e textura (2). Por face: cor e material. */
    float[] pos = new float[0], nor = new float[0], uv = new float[0];
    int[] cor = new int[0];
    byte[] mat = new byte[0];
    int faces;
    /** Pele que acompanha dois ossos: peso de 0 a 0,5 por canto; negativo puxa para {@link #antes}, positivo para {@link #depois}. */
    private float[] peso;
    Osso antes, depois;

    public Osso(float x, float y, float z) {
        pivo = new Vector3f(x, y, z);
    }

    /** Pivô dado no espaço do modelo inteiro, com tudo em repouso: assim o desenho inteiro usa as mesmas coordenadas. */
    public Osso filho(float x, float y, float z) {
        Osso o = new Osso(x, y, z);
        filhos.add(o);
        return o;
    }

    public void parado() {
        rx = ry = rz = x = y = z = 0;
        tam = 1;
        visivel = true;
        for (Osso f : filhos) f.parado();
    }

    /** A malha fica nas coordenadas do modelo; o osso gira em volta do seu pivô. */
    public void armar(Matrix4f pai) {
        m.set(pai).translate(pivo.x + x, pivo.y + y, pivo.z + z).rotateY(ry).rotateX(rx).rotateZ(rz).scale(tam).translate(-pivo.x, -pivo.y, -pivo.z);
        for (Osso f : filhos) f.armar(m);
    }

    /** Peso de um canto da última face criada. */
    void pesar(int canto, float w) {
        if (peso == null || peso.length < faces * 4) peso = peso == null ? new float[Math.max(256, faces * 8)] : Arrays.copyOf(peso, faces * 8);
        peso[(faces - 1) * 4 + canto] = w;
    }

    void face(Vector3f[] p, Vector3f[] n, float[] t, int c, byte material) {
        if (cor.length == faces) {
            int k = Math.max(64, faces * 2);
            pos = Arrays.copyOf(pos, k * 12);
            nor = Arrays.copyOf(nor, k * 12);
            uv = Arrays.copyOf(uv, k * 8);
            cor = Arrays.copyOf(cor, k);
            mat = Arrays.copyOf(mat, k);
        }
        for (int i = 0; i < 4; i++) {
            int a = (faces * 4 + i) * 3, b = (faces * 4 + i) * 2;
            pos[a] = p[i].x;
            pos[a + 1] = p[i].y;
            pos[a + 2] = p[i].z;
            nor[a] = n[i].x;
            nor[a + 1] = n[i].y;
            nor[a + 2] = n[i].z;
            uv[b] = t[i * 2];
            uv[b + 1] = t[i * 2 + 1];
        }
        cor[faces] = c;
        mat[faces++] = material;
    }

    public int total() {
        int n = faces;
        for (Osso f : filhos) n += f.total();
        return n;
    }

    public interface Canto {
        /** Um canto já no lugar. A cada quatro fecha uma face. */
        void em(float x, float y, float z, float nx, float ny, float nz, float u, float v, int cor, byte material);
    }

    /** Percorre todas as faces visíveis, já com os giros. */
    public void percorrer(Canto c) {
        if (!visivel) return;
        float m00 = m.m00(), m01 = m.m01(), m02 = m.m02(), m10 = m.m10(), m11 = m.m11(), m12 = m.m12(), m20 = m.m20(), m21 = m.m21(), m22 = m.m22(), m30 = m.m30(), m31 = m.m31(), m32 = m.m32();
        float e = 1 / (float) Math.sqrt(m00 * m00 + m01 * m01 + m02 * m02);
        for (int i = 0; i < faces * 4; i++) {
            int a = i * 3;
            float x = pos[a], y = pos[a + 1], z = pos[a + 2], nx = nor[a], ny = nor[a + 1], nz = nor[a + 2];
            float px = m00 * x + m10 * y + m20 * z + m30, py = m01 * x + m11 * y + m21 * z + m31, pz = m02 * x + m12 * y + m22 * z + m32;
            float qx = (m00 * nx + m10 * ny + m20 * nz) * e, qy = (m01 * nx + m11 * ny + m21 * nz) * e, qz = (m02 * nx + m12 * ny + m22 * nz) * e;
            float w = peso == null || i >= peso.length ? 0 : peso[i];
            if (w != 0) {
                Matrix4f o = w < 0 ? antes.m : depois.m;
                w = Math.abs(w);
                px += (o.m00() * x + o.m10() * y + o.m20() * z + o.m30() - px) * w;
                py += (o.m01() * x + o.m11() * y + o.m21() * z + o.m31() - py) * w;
                pz += (o.m02() * x + o.m12() * y + o.m22() * z + o.m32() - pz) * w;
                qx += ((o.m00() * nx + o.m10() * ny + o.m20() * nz) * e - qx) * w;
                qy += ((o.m01() * nx + o.m11() * ny + o.m21() * nz) * e - qy) * w;
                qz += ((o.m02() * nx + o.m12() * ny + o.m22() * nz) * e - qz) * w;
            }
            c.em(px, py, pz, qx, qy, qz, uv[i * 2], uv[i * 2 + 1], cor[i >> 2], mat[i >> 2]);
        }
        for (Osso f : filhos) f.percorrer(c);
    }
}
