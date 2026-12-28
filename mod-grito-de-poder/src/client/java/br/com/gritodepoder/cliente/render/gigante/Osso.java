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
    public static final byte PELE = 0, PANO = 1, PELO = 2, LUZ = 3, METAL = 4, CRISTAL = 5;

    /** Linha da textura de grão de cada material; o metal é liso como a luz. */
    public static int faixa(byte material) {
        return material == METAL ? 3 : material == CRISTAL ? 4 : material;
    }

    /** Reflexo no metal: a cor clareia onde a normal fica entre a luz de cima e quem olha. Recebe a normal e o canto visto da câmera. */
    public static int polir(int cor, float nx, float ny, float nz, float x, float y, float z) {
        float d = (float) Math.sqrt(x * x + y * y + z * z), hx = 0.25F - x / d, hy = 0.95F - y / d, hz = 0.2F - z / d, h = (float) Math.sqrt(hx * hx + hy * hy + hz * hz);
        float e = Math.max(0, (nx * hx + ny * hy + nz * hz) / h), borda = 1 - Math.abs(nx * x + ny * y + nz * z) / d;
        e *= e;
        e *= e;
        return Argila.misturar(cor, 0xFFF8DC, Math.min(0.85F, 0.75F * e * e * e + 0.3F * borda * borda * borda));
    }

    private static int somar(int c, int luz, float f) {
        return Argila.rgb((c >> 16 & 255) + (int) ((luz >> 16 & 255) * f), (c >> 8 & 255) + (int) ((luz >> 8 & 255) * f), (c & 255) + (int) ((luz & 255) * f));
    }

    /**
     * Cristal: reflete um céu de mentira (azul em cima, claro no horizonte, escuro embaixo e um sol), e nas beiradas a luz atravessa e acende por dentro.
     *
     * @param fosco 0 polido, 1 fosco: espalha o reflexo
     */
    public static int lapidar(int cor, float nx, float ny, float nz, float x, float y, float z, float fosco) {
        float d = (float) Math.sqrt(x * x + y * y + z * z), vx = -x / d, vy = -y / d, vz = -z / d, c = nx * vx + ny * vy + nz * vz;
        float rx = 2 * c * nx - vx, ry = 2 * c * ny - vy, rz = 2 * c * nz - vz, raso = 1 - Math.min(1, Math.abs(c));
        int ceu = ry > 0 ? Argila.misturar(0xD4F0FF, 0x3F86F0, (float) Math.sqrt(ry)) : Argila.misturar(0xB8DCF4, 0x14204E, Math.min(1, -ry * 2.2F));
        float sol = Math.max(0, rx * 0.36F + ry * 0.8F + rz * 0.48F);
        sol = (float) Math.pow(sol, 40 - 30 * fosco) * (1 - 0.6F * fosco);
        float f = (0.16F + 0.7F * raso * raso * raso) * (1 - 0.55F * fosco);
        int r = somar(Argila.misturar(cor, ceu, f), 0xFFFFFF, 0.9F * sol);
        return somar(r, 0x3CE8C8, 0.42F * raso * raso);
    }

    /** Sombra de contato de cada canto (0 a 1); nulo enquanto não for assada. */
    float[] luz;

    /**
     * Assa a oclusão de ambiente em todos os cantos: quem tem outras faces por perto, na sua frente, escurece.
     * Conta com a malha em repouso; o resultado gira junto com os ossos.
     */
    public void assar(float alcance, float forca) {
        List<Osso> todos = new ArrayList<>();
        juntar(todos);
        java.util.Map<Long, List<float[]>> grade = new java.util.HashMap<>();
        for (Osso o : todos) for (int i = 0; i < o.faces; i++) {
            float[] f = new float[7];
            for (int k = 0; k < 4; k++) for (int e = 0; e < 3; e++) {
                f[e] += o.pos[(i * 4 + k) * 3 + e] / 4;
                f[3 + e] += o.nor[(i * 4 + k) * 3 + e] / 4;
            }
            int a = i * 12;
            float ux = o.pos[a + 6] - o.pos[a], uy = o.pos[a + 7] - o.pos[a + 1], uz = o.pos[a + 8] - o.pos[a + 2], wx = o.pos[a + 9] - o.pos[a + 3], wy = o.pos[a + 10] - o.pos[a + 4], wz = o.pos[a + 11] - o.pos[a + 5];
            float cx = uy * wz - uz * wy, cy = uz * wx - ux * wz, cz = ux * wy - uy * wx;
            f[6] = 0.5F * (float) Math.sqrt(cx * cx + cy * cy + cz * cz);
            grade.computeIfAbsent(casa(f[0], f[1], f[2], alcance, 0, 0, 0), q -> new ArrayList<>()).add(f);
        }
        for (Osso o : todos) {
            o.luz = new float[o.faces * 4];
            for (int i = 0; i < o.luz.length; i++) {
                float nx = o.nor[i * 3], ny = o.nor[i * 3 + 1], nz = o.nor[i * 3 + 2], x = o.pos[i * 3] + nx * 0.06F, y = o.pos[i * 3 + 1] + ny * 0.06F, z = o.pos[i * 3 + 2] + nz * 0.06F, tapa = 0;
                for (int c = 0; c < 27; c++) {
                    List<float[]> l = grade.get(casa(x, y, z, alcance, c % 3 - 1, c / 3 % 3 - 1, c / 9 - 1));
                    if (l == null) continue;
                    for (float[] f : l) {
                        float dx = f[0] - x, dy = f[1] - y, dz = f[2] - z, d2 = dx * dx + dy * dy + dz * dz;
                        if (d2 > alcance * alcance || d2 < 1e-3F) continue;
                        float d = (float) Math.sqrt(d2), c1 = (nx * dx + ny * dy + nz * dz) / d;
                        if (c1 <= 0.05F) continue;
                        float c2 = Math.abs(f[3] * dx + f[4] * dy + f[5] * dz) / d, area = f[6] / 3.1416F;
                        tapa += (1 - 1 / (float) Math.sqrt(area / d2 + 1)) * c1 * (0.3F + 0.7F * c2) * (1 - d / alcance);
                    }
                }
                o.luz[i] = (float) Math.exp(-tapa * forca);
            }
        }
    }

    private void juntar(List<Osso> l) {
        l.add(this);
        for (Osso f : filhos) f.juntar(l);
    }

    private static long casa(float x, float y, float z, float t, int dx, int dy, int dz) {
        return ((long) Math.floor(x / t) + dx + 500) * 1000003L + ((long) Math.floor(y / t) + dy + 500) * 1009L + (long) Math.floor(z / t) + dz + 500;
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
            // A sombra puxa para o azul em vez de só escurecer.
            int tinta = cor[i >> 2];
            if (luz != null && mat[i >> 2] != LUZ) {
                float s = luz[i];
                tinta = Argila.rgb((int) ((tinta >> 16 & 255) * s * (0.8F + 0.2F * s)), (int) ((tinta >> 8 & 255) * s), (int) ((tinta & 255) * (0.25F + 0.75F * s)));
            }
            c.em(px, py, pz, qx, qy, qz, uv[i * 2], uv[i * 2 + 1], tinta, mat[i >> 2]);
        }
        for (Osso f : filhos) f.percorrer(c);
    }
}
