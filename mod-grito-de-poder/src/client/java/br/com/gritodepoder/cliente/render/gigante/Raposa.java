package br.com.gritodepoder.cliente.render.gigante;

import org.joml.Vector3f;

import static br.com.gritodepoder.cliente.render.gigante.Argila.*;
import static br.com.gritodepoder.cliente.render.gigante.Osso.*;

/** Kurama: a raposa de nove caudas, com peito e mãos de gente. Uns 20 blocos até a ponta das orelhas, de quatro. */
public final class Raposa {
    private static final int LARANJA = 0xDE5A1C, FUNDO = 0xA2350F, CLARO = 0xF58C3C, PRETO = 0x1E1113, CARNE = 0x7E1A22, DENTE = 0xF4EDDC, GARRA = 0x2B2024;
    private static final int GOMOS = 7;
    private static final float GOMO = 2.5F;
    public final Osso raiz = new Osso(0, 0, 0), corpo, cabeca, queixo, orelhaD, orelhaE;
    public final Osso[] braco = new Osso[2], ante = new Osso[2], mao = new Osso[2], coxa = new Osso[2], canela = new Osso[2], pe = new Osso[2];
    public final Osso[][] cauda = new Osso[9][GOMOS];
    private final Argila a = new Argila(23);

    private static final float[][] TRONCO = {{0, 7.5F, -8.3F, 1.1F, 1.2F}, {0, 7.8F, -7, 2.7F, 2.7F}, {0, 8, -4.6F, 3.1F, 3.1F}, {0, 8.6F, -2, 2.8F, 2.8F}, {0, 9.6F, 0.9F, 4.1F, 4}, {0, 10.9F, 3.2F, 4.3F, 3.9F}, {0, 12.4F, 5.1F, 3, 2.9F}, {0, 13.7F, 6.6F, 2.1F, 2.2F}};
    private static final float[][] CARA = {{0, 14.3F, 6.2F, 1.3F, 1.4F}, {0, 14.9F, 7.4F, 2.35F, 2.2F}, {0, 14.9F, 9, 2.5F, 2.2F}, {0, 14.35F, 10.6F, 2.05F, 1.7F}, {0, 13.85F, 12, 1.5F, 1.2F}, {0, 13.6F, 13.3F, 1.15F, 0.92F}, {0, 13.6F, 14, 0.62F, 0.55F}};
    private static final Relevo FEICAO = (u, v) -> {
        float topo = morro(u, 0.25F, 0.3F), lado = Math.min(Math.abs(u - 0.13F), Math.abs(u - 0.37F));
        // Testa afundada entre as sobrancelhas, sobrancelha saltada, órbita funda e focinho enrugado de raiva.
        float r = 1 - 0.09F * morro(u, 0.25F, 0.06F) * morro(v, 0.45F, 0.16F);
        r += 0.1F * suave(1 - lado / 0.07F) * morro(v, 0.42F, 0.09F);
        r -= 0.08F * suave(1 - lado / 0.08F) * morro(v, 0.54F, 0.07F);
        r += 0.045F * (float) Math.sin(v * 95) * morro(v, 0.72F, 0.13F) * entre(0, 0.5F, topo) * (1 - morro(u, 0.25F, 0.05F));
        return r + 0.06F * morro(v, 0.3F, 0.12F) * (morro(u, 0.02F, 0.12F) + morro(u, 0.5F, 0.12F) + morro(u, 1.02F, 0.12F));
    };

    private static int pelo(Vector3f p) {
        float m = mancha(p, 0.5F, 31), f = mancha(v(p.x * 2.2F, p.y * 0.8F, p.z * 1.3F), 1.3F, 32);
        return misturar(misturar(LARANJA, FUNDO, entre(0.5F, 0.85F, m) * 0.6F), CLARO, entre(0.58F, 0.85F, f) * 0.55F);
    }

    private static Tinta mecha(int base, int ponta) {
        return (u, v, p) -> misturar(misturar(base, pelo(p), 0.35F), ponta, v * 0.8F);
    }

    public Raposa() {
        corpo = raiz.filho(0, 8.6F, -3);
        tronco();
        cabeca = corpo.filho(0, 13.6F, 6.6F);
        queixo = cabeca.filho(0, 13.6F, 9.2F);
        orelhaD = cabeca.filho(-1.35F, 16.4F, 7.6F);
        orelhaE = cabeca.filho(1.35F, 16.4F, 7.6F);
        cabeca();
        for (int i = 0; i < 2; i++) {
            float s = i == 0 ? -1 : 1;
            braco[i] = corpo.filho(s * 3, 11.4F, 2.7F);
            ante[i] = braco[i].filho(s * 5, 6.4F, 1.5F);
            mao[i] = ante[i].filho(s * 4.6F, 1.4F, 4.3F);
            coxa[i] = raiz.filho(s * 2, 8.2F, -6);
            canela[i] = coxa[i].filho(s * 4.2F, 4.8F, -2.9F);
            pe[i] = canela[i].filho(s * 3.9F, 2.6F, -7);
            membros(i, s);
        }
        caudas();
    }

    private void tronco() {
        // u: 0 = esquerda, 0,25 = costas, 0,75 = barriga. Costelas e músculo do peito em relevo.
        Relevo r = (u, v) -> 1 + 0.03F * (float) Math.sin(v * 70) * morro(v, 0.48F, 0.12F) * (morro(u, 0, 0.16F) + morro(u, 0.5F, 0.16F) + morro(u, 1, 0.16F))
                + 0.07F * morro(v, 0.68F, 0.14F) * (morro(u, 0.66F, 0.08F) + morro(u, 0.84F, 0.08F)) + 0.07F * morro(v, 0.7F, 0.16F) * (morro(u, 0.13F, 0.1F) + morro(u, 0.37F, 0.1F));
        a.tubo(corpo, PELO, 40, 34, TRONCO, CIMA, 2.1F, r, (u, v, p) -> misturar(pelo(p), CLARO, 0.45F * morro(u, 0.75F, 0.17F) * entre(0.2F, 0.5F, v)));
        // Crina no espinhaço.
        for (int i = 0; i < 22; i++) {
            float v = 0.12F + 0.8F * i / 21;
            for (int l = -1; l <= 1; l++) {
                Vector3f b = naPele(TRONCO, CIMA, 2.1F, r, 0.25F - l * 0.035F, v + a.entreAcaso(-0.01F, 0.01F));
                float c = a.entreAcaso(1.1F, 1.7F) * (0.7F + 0.7F * v) * (l == 0 ? 1.15F : 0.85F);
                a.lamina(corpo, PELO, b.sub(0, 0.2F, 0), v(b.x + l * 0.5F, b.y + 0.5F * c, b.z - 1.1F * c), v(l * 0.4F, 1, 0.3F).normalize(), 0.2F * c, 0.42F, 4, mecha(FUNDO, CLARO));
            }
        }
        // Juba: anéis de pelo comprido no pescoço, caindo para o peito.
        for (int l = 0; l < 7; l++) {
            float v = 0.95F - l * 0.055F;
            int n = 24;
            for (int i = 0; i < n; i++) {
                float u = (i + (l % 2) * 0.5F) / n, frente = morro(u, 0.75F, 0.3F);
                Vector3f b = naPele(TRONCO, CIMA, 2.1F, r, u, v), c = centro(TRONCO, v), fora = new Vector3f(b).sub(c).normalize();
                float t = a.entreAcaso(1.9F, 2.8F) * (1 + 0.3F * frente);
                Vector3f ponta = new Vector3f(b).fma(0.55F * t, fora).add(0, -0.45F * t * (0.4F + frente), -0.75F * t * (1 - 0.7F * frente));
                a.lamina(corpo, PELO, b.fma(-0.2F, fora), ponta, fora, 0.13F * t, 0.44F, 4, mecha(LARANJA, l % 2 == 0 ? CLARO : 0xEA7228));
            }
        }
    }

    private static Vector3f centro(float[][] k, float v) {
        float[] c = chave(k, v);
        return v(c[0], c[1], c[2]);
    }

    private void cabeca() {
        Vector3f olhoE = naPele(CARA, CIMA, 2.15F, FEICAO, 0.125F, 0.54F), olhoD = naPele(CARA, CIMA, 2.15F, FEICAO, 0.375F, 0.54F);
        a.tubo(cabeca, PELO, 48, 40, CARA, CIMA, 2.15F, FEICAO, (u, v, p) -> {
            // Céu da boca.
            if (v > 0.56F && u > 0.6F && u < 0.9F) return misturar(CARNE, 0x4A0C12, entre(0.75F, 0.55F, v));
            if (v > 0.55F && (u > 0.56F && u < 0.94F)) return PRETO;
            int c = pelo(p);
            // Preto do canto do olho até a orelha, afinando para o focinho.
            float s = p.x > 0 ? 1 : -1;
            Vector3f o = s > 0 ? olhoE : olhoD;
            float ate = reta(p, o.x - s * 0.35F, o.y - 0.25F, o.z + 1.1F, o.x, o.y, o.z), sobe = reta(p, o.x, o.y, o.z, s * 1.45F, 16.6F, 7.7F);
            if (ate < 0.34F || sobe < 0.62F) return misturar(PRETO, 0x3A1C1A, mancha(p, 3, 5) * 0.6F);
            if (v > 0.9F && u < 0.5F) return misturar(c, PRETO, 0.35F);
            return misturar(c, CLARO, 0.4F * morro(v, 0.62F, 0.12F) * (morro(u, 0.03F, 0.1F) + morro(u, 0.47F, 0.1F)));
        });
        a.bola(cabeca, PELE, 0, 14.12F, 13.85F, 0.6F, 0.45F, 0.45F, 14, 9, 2.6F, null, (u, v, p) -> Math.abs(Math.abs(p.x) - 0.3F) < 0.12F && p.z > 14.08F ? 0x050304 : 0x241719);
        olho(olhoE, 1);
        olho(olhoD, -1);
        // Dentes de cima: presas maiores perto da ponta.
        for (int s = -1; s <= 1; s += 2) {
            for (int i = 0; i < 9; i++) {
                float v = 0.6F + 0.041F * i, t = i == 7 ? 1.35F : i == 4 ? 0.75F : a.entreAcaso(0.42F, 0.58F);
                dente(cabeca, naPele(CARA, CIMA, 2.15F, FEICAO, s > 0 ? 0.925F : 0.575F, v), s * 0.06F, -t, 0.1F, t);
            }
            for (int i = 0; i < 2; i++) dente(cabeca, v(s * (0.15F + 0.3F * i), 13.2F, 14 - 0.12F * i), 0, -0.42F, 0.05F, 0.42F);
        }
        // Mandíbula.
        float[][] q = {{0, 13.35F, 8.6F, 1.7F, 0.6F}, {0, 13, 9.8F, 1.65F, 0.6F}, {0, 12.75F, 11.1F, 1.35F, 0.48F}, {0, 12.6F, 12.4F, 1.02F, 0.4F}, {0, 12.65F, 13.3F, 0.55F, 0.3F}};
        a.tubo(queixo, PELO, 26, 20, q, CIMA, 2.3F, null, (u, v, p) -> u > 0.06F && u < 0.44F ? misturar(CARNE, 0x4A0C12, entre(0.5F, 0.1F, v)) : u < 0.1F || u > 0.93F || u > 0.4F && u < 0.57F ? PRETO : misturar(pelo(p), CLARO, 0.35F));
        float[][] l = {{0, 13.45F, 9.4F, 0.8F, 0.24F}, {0, 13.25F, 10.8F, 0.78F, 0.2F}, {0, 13.1F, 12, 0.66F, 0.14F}, {0, 13.15F, 12.8F, 0.34F, 0.08F}};
        a.tubo(queixo, PELE, 12, 12, l, CIMA, 2, (u, v) -> 1 - 0.3F * morro(u, 0.25F, 0.06F), lisa(0xC24A56));
        for (int s = -1; s <= 1; s += 2)
            for (int i = 0; i < 8; i++) {
                float v = 0.3F + 0.09F * i, t = i == 7 ? 1.05F : a.entreAcaso(0.36F, 0.5F);
                dente(queixo, naPele(q, CIMA, 2.3F, null, s > 0 ? 0.055F : 0.445F, Math.min(v, 0.93F)), s * 0.05F, t, 0.02F, t);
            }
        // Pelo das bochechas e do queixo, jogado para trás.
        for (int s = -1; s <= 1; s += 2)
            for (int l2 = 0; l2 < 3; l2++)
                for (int i = 0; i < 6; i++) {
                    float u = s > 0 ? 0.99F - i * 0.035F + 0.12F : 0.51F + i * 0.035F - 0.12F, v = 0.36F - l2 * 0.09F;
                    Vector3f b = naPele(CARA, CIMA, 2.15F, FEICAO, (u + 1) % 1, v);
                    float t = a.entreAcaso(1.7F, 2.7F) * (1 - 0.08F * i);
                    a.lamina(cabeca, PELO, v(b.x - s * 0.2F, b.y, b.z), v(b.x + s * 0.5F * t, b.y - 0.5F * t + 0.12F * i, b.z - 0.85F * t), v(s, 0.1F, 0.35F).normalize(), 0.14F * t, 0.42F, 4, mecha(LARANJA, l2 == 0 ? CLARO : 0xE66A22));
                }
        for (int i = 0; i < 5; i++) {
            float x = (i - 2) * 0.32F;
            a.lamina(queixo, PELO, v(x, 12.6F, 11 + 0.2F * (i % 2)), v(x * 1.3F, 11.4F - 0.3F * (i % 2), 10.2F), v(0, -0.4F, 0.9F).normalize(), 0.2F, 0.4F, 4, mecha(LARANJA, CLARO));
        }
        orelha(orelhaD, -1);
        orelha(orelhaE, 1);
        // Topete entre as orelhas.
        for (int i = 0; i < 9; i++) {
            float x = (i - 4) * 0.27F, t = a.entreAcaso(1.1F, 1.8F);
            a.lamina(cabeca, PELO, v(x, 16.75F, 8.6F), v(x * 1.8F, 17.1F + 0.35F * t, 8 - 1.1F * t), v(0, 1, 0.3F).normalize(), 0.25F * t, 0.36F, 4, mecha(LARANJA, CLARO));
        }
    }

    /** Distância do ponto até o pedaço de reta entre a e b. */
    private static float reta(Vector3f p, float ax, float ay, float az, float bx, float by, float bz) {
        float dx = bx - ax, dy = by - ay, dz = bz - az, t = Math.clamp(((p.x - ax) * dx + (p.y - ay) * dy + (p.z - az) * dz) / (dx * dx + dy * dy + dz * dz), 0, 1);
        return p.distance(ax + dx * t, ay + dy * t, az + dz * t);
    }

    private void dente(Osso o, Vector3f b, float dx, float dy, float dz, float t) {
        a.tufo(o, PELE, b, v(b.x + dx, b.y + dy, b.z + dz), v(0, 0, 0.12F * t), 0.1F + 0.08F * t, 0.1F + 0.08F * t, 2, (u, v, p) -> misturar(0xD9C9A4, DENTE, v * 2));
    }

    private void olho(Vector3f o, int s) {
        // Vermelho aceso, com a pupila em pé, encaixado meio de lado e puxado para cima no canto de fora.
        Osso e = cabeca.filho(o.x, o.y, o.z);
        float larg = 0.92F, alt = 0.5F;
        Vector3f fora = v(s * 0.62F, 0.42F, 0.66F).normalize(), lado = v(0.66F, 0.3F * s, -s * 0.62F);
        lado.fma(-lado.dot(fora), fora).normalize();
        Vector3f alto = fora.cross(lado, new Vector3f()).normalize();
        Vector3f c = new Vector3f(o).fma(-0.16F, fora);
        a.folha(e, LUZ, 22, 14, (u, v) -> {
            float x = 1 - 2 * u, y = 1 - 2 * v, corta = (float) Math.sqrt(Math.max(0, 1 - x * x));
            float yy = y * corta * alt, xx = x * larg, z = 0.32F * (float) Math.sqrt(Math.max(0, 1 - x * x * 0.8F - y * y * 0.5F));
            return new Vector3f(c).fma(xx, lado).fma(yy, alto).fma(z, fora);
        }, 0.05F, (u, v, p) -> {
            float x = (1 - 2 * u) * larg, y = (1 - 2 * v) * alt * (float) Math.sqrt(Math.max(0, 1 - (2 * u - 1) * (2 * u - 1)));
            float r = (float) Math.hypot(x / 0.95F, y);
            if (Math.abs(x) < 0.1F * (1 - Math.abs(y) / 0.55F) + 0.015F) return 0x120204;
            if (Math.hypot(x + 0.2F, y - 0.2F) < 0.09F) return 0xFFE6D8;
            return misturar(0xFF4A1E, 0xB00A10, entre(0.12F, 0.6F, r));
        }, lisa(PRETO));
        // Sobrancelha pesada, descendo para o focinho.
        Vector3f dentro = new Vector3f(c).fma(-s * 1.12F, lado).fma(0.02F, alto).fma(0.42F, fora), fim = new Vector3f(c).fma(s * 1.15F, lado).fma(0.62F, alto).fma(0.16F, fora), meio = new Vector3f(dentro).lerp(fim, 0.5F).fma(0.18F, alto).fma(0.12F, fora);
        float[][] k = {{dentro.x, dentro.y, dentro.z, 0.05F, 0.05F}, {new Vector3f(dentro).lerp(meio, 0.5F).x, new Vector3f(dentro).lerp(meio, 0.5F).y, new Vector3f(dentro).lerp(meio, 0.5F).z, 0.3F, 0.2F}, {meio.x, meio.y, meio.z, 0.32F, 0.24F}, {fim.x, fim.y, fim.z, 0.05F, 0.05F}};
        a.tubo(cabeca, PELO, 10, 12, k, CIMA, 2, null, (u, v, p) -> misturar(PRETO, 0x40201C, mancha(p, 4, 9)));
    }

    private void orelha(Osso o, int s) {
        // Comprida, pontuda, com a concha virada para a frente e para fora.
        Vector3f base = v(s * 1.35F, 16.3F, 7.6F), ponta = v(s * 3.05F, 21.2F, 5.6F), eixo = new Vector3f(ponta).sub(base);
        Vector3f abre = v(1, 0.2F * -s, s * 0.35F).normalize(), fundo = eixo.cross(abre, new Vector3f()).normalize();
        if (fundo.z > 0) fundo.negate();
        Forma f = (u, v) -> {
            float x = 1 - 2 * u, l = 0.98F * (float) Math.pow(Math.sin(Math.PI * (0.2F + 0.8F * v)), 0.8) * (1 - 0.25F * v) + 0.02F;
            return new Vector3f(base).fma(v, eixo).fma(x * l, abre).fma((1 - x * x) * l * 0.75F + 0.35F * (float) Math.sin(v * Math.PI) * 0.6F, fundo);
        };
        a.folha(o, PELO, 12, 20, f, 0.16F, s > 0 ? dentro() : dentro(), (u, v, p) -> misturar(misturar(pelo(p), FUNDO, 0.2F), PRETO, entre(0.3F, 0.55F, v + 0.12F * mancha(p, 2, 3))));
        for (int i = 0; i < 6; i++) {
            float v = 0.05F + 0.09F * i, x = (i % 2 == 0 ? 0.4F : -0.4F);
            Vector3f b = f.em(0.5F - x * 0.6F, v);
            a.lamina(o, PELO, b, new Vector3f(b).fma(0.3F, eixo).fma(-0.3F, fundo).fma(-x * 0.6F, abre), new Vector3f(fundo).negate(), 0.12F, 0.26F, 3, mecha(FUNDO, CLARO));
        }
    }

    private static Tinta dentro() {
        return (u, v, p) -> u < 0.12F || u > 0.88F || v > 0.8F ? PRETO : misturar(0x5A1E1C, 0x2C1214, v);
    }

    private void membros(int i, float s) {
        Tinta t = (u, v, p) -> pelo(p);
        // Braço de gente numa peça só: ombro redondo, bíceps, cotovelo seco, antebraço grosso e pulso.
        float[][] b = {{s * 2.7F, 12, 2.7F, 1.4F, 1.7F}, {s * 4, 11, 2.6F, 2.05F, 2.25F}, {s * 4.85F, 9.1F, 2.1F, 1.7F, 1.95F}, {s * 5.1F, 7.6F, 1.6F, 1.3F, 1.4F}, {s * 5.1F, 6.4F, 1.4F, 1.15F, 1.2F},
                {s * 5.25F, 5.2F, 1.9F, 1.5F, 1.45F}, {s * 5.05F, 3.8F, 2.8F, 1.25F, 1.2F}, {s * 4.75F, 2.4F, 3.7F, 0.95F, 0.86F}, {s * 4.6F, 1.35F, 4.4F, 0.98F, 0.74F}};
        Relevo m = (u, v) -> 1 + 0.08F * morro(v, 0.27F, 0.13F) * (morro(u, 0.25F, 0.16F) + morro(u, 0.75F, 0.16F)) + 0.05F * morro(v, 0.62F, 0.13F) * (float) Math.sin(u * 25);
        a.membro(new Osso[]{braco[i], ante[i]}, new float[]{0.5F}, 0.14F, PELO, 26, 40, b, FRENTE, 2, m, (u, v, p) -> misturar(pelo(p), 0x6E2410, entre(0.8F, 1, v) * 0.75F));
        // Pelo solto no ombro e atrás do cotovelo.
        for (int j = 0; j < 12; j++) {
            float u = 0.5F + (j % 6) * 0.09F, v = 0.1F + 0.1F * (j / 6);
            if (s > 0) u = 0.5F - (j % 6) * 0.09F + 1;
            Vector3f p = naPele(b, FRENTE, 2, m, u % 1, v), c = centro(b, v), fora = new Vector3f(p).sub(c).normalize();
            float l = a.entreAcaso(1.2F, 1.8F);
            a.lamina(braco[i], PELO, p.fma(-0.15F, fora), new Vector3f(p).fma(0.4F * l, fora).add(0, -0.85F * l, -0.35F * l), fora, 0.2F * l, 0.5F, 4, mecha(LARANJA, CLARO));
        }
        for (int j = 0; j < 7; j++) {
            float l = a.entreAcaso(1.3F, 2.1F), y = 6.9F - 0.42F * j;
            a.lamina(ante[i], PELO, v(s * (5.1F + 0.16F * (j % 2)), y, 0.75F + 0.3F * j), v(s * (5.35F + 0.25F * (j % 3)), y + 0.1F * l, 0.2F + 0.3F * j - l * 0.95F), v(s * 0.8F, 0.6F, 0).normalize(), 0.1F, 0.42F, 4, mecha(FUNDO, CLARO));
        }
        a.bola(mao[i], PELO, s * 4.6F, 0.92F, 5, 1.2F, 0.72F, 1.25F, 22, 12, 2.2F, null, (u, v, p) -> misturar(0x6E2410, pelo(p), 0.35F));
        for (int d = 0; d < 4; d++) dedo(mao[i], s * 4.6F + (d - 1.5F) * 0.58F, 0.95F, 5.6F, (d - 1.5F) * 0.24F, d == 1 || d == 2 ? 2.4F : 2.05F, 0.4F);
        dedo(mao[i], s * 3.75F, 0.9F, 4.8F, -s * 1.05F, 1.6F, 0.36F);

        // Perna de raposa, também inteira: coxa, joelho para a frente, jarrete para trás.
        Vector3f eixo = v(1, 0, 0);
        float[][] c = {{s * 1.7F, 8.9F, -6.4F, 1.7F, 1.3F}, {s * 2.9F, 7.8F, -5.6F, 2.65F, 1.75F}, {s * 3.9F, 6.2F, -4.2F, 2.2F, 1.6F}, {s * 4.25F, 4.8F, -3.1F, 1.35F, 1.2F}, {s * 4.15F, 3.9F, -4.3F, 1.2F, 1.1F}, {s * 3.95F, 3.1F, -5.9F, 0.85F, 0.8F},
                {s * 3.9F, 2.5F, -7, 0.74F, 0.74F}, {s * 3.95F, 1.6F, -6.7F, 0.76F, 0.8F}, {s * 4.05F, 0.85F, -5.8F, 0.72F, 0.98F}, {s * 4.1F, 0.6F, -4.7F, 0.52F, 1.15F}};
        a.membro(new Osso[]{coxa[i], canela[i], pe[i]}, new float[]{1 / 3F, 2 / 3F}, 0.13F, PELO, 24, 45, c, eixo, 2, null, (u, v, p) -> misturar(pelo(p), 0x6E2410, entre(0.7F, 1, v) * 0.75F));
        for (int j = 0; j < 8; j++) {
            float l = a.entreAcaso(1.4F, 2.2F), v = 0.1F + 0.025F * j;
            Vector3f p = naPele(c, eixo, 2, null, (1 + (j % 3 - 1) * 0.07F) % 1, v);
            a.lamina(coxa[i], PELO, p.add(0, 0, 0.25F), v(p.x + s * 0.2F, p.y - 0.8F * l, p.z - 0.7F * l), v(s * 0.3F, 0.3F, -0.9F).normalize(), 0.2F * l, 0.5F, 4, mecha(LARANJA, CLARO));
        }
        for (int d = 0; d < 4; d++) dedo(pe[i], s * 4.1F + (d - 1.5F) * 0.54F, 0.7F, -4.6F, (d - 1.5F) * 0.2F, 1.5F, 0.38F);
    }

    private void dedo(Osso o, float x, float y, float z, float ang, float comp, float r) {
        float sx = (float) Math.sin(ang), cz = (float) Math.cos(ang);
        float[][] k = {{x - sx * 0.3F, y, z - cz * 0.3F, r, r}, {x + sx * comp * 0.42F, y + 0.32F, z + cz * comp * 0.42F, r * 1.05F, r * 1.05F}, {x + sx * comp * 0.75F, y - 0.2F, z + cz * comp * 0.75F, r * 0.9F, r * 0.9F}, {x + sx * comp, r * 0.75F, z + cz * comp, r * 0.72F, r * 0.65F}};
        a.tubo(o, PELO, 10, 9, k, CIMA, 2, (u, v) -> 1 + 0.12F * morro(v, 0.36F, 0.14F), (u, v, p) -> misturar(0x6E2410, 0x9A3A14, mancha(p, 3, 8)));
        a.tufo(o, PELE, v(x + sx * (comp - 0.1F), r * 0.85F, z + cz * (comp - 0.1F)), v(x + sx * (comp + 1.25F), 0.06F, z + cz * (comp + 1.25F)), v(0, 0.3F, 0), r * 0.62F, r * 0.72F, 4, (u, v, p) -> misturar(GARRA, 0x6A5A58, morro(u, 0.25F, 0.2F) * 0.6F + 0.2F * v));
    }

    private void caudas() {
        // Fina na raiz, gorda no meio e pontuda no fim; cada uma é uma peça só dobrando em sete juntas.
        float[] grossa = {0.6F, 0.82F, 1.08F, 1.36F, 1.55F, 1.55F, 1.2F, 0.02F};
        float[] juntas = new float[GOMOS - 1];
        for (int g = 1; g < GOMOS; g++) juntas[g - 1] = (float) g / GOMOS;
        for (int n = 0; n < 9; n++) {
            float x = (n - 4) * 0.34F, y = 8.7F - 0.1F * Math.abs(n - 4), z = -7.9F;
            float[][] k = new float[GOMOS + 1][];
            for (int g = 0; g <= GOMOS; g++) {
                if (g < GOMOS) cauda[n][g] = (g == 0 ? corpo : cauda[n][g - 1]).filho(x, y, z - g * GOMO);
                k[g] = new float[]{x, y, z - g * GOMO, grossa[g], grossa[g]};
            }
            int tom = n;
            a.membro(cauda[n], juntas, 0.5F / GOMOS, PELO, 14, GOMOS * 4, k, CIMA, 2, null, (u, v, p) -> {
                float f = mancha(v(p.x * 2.5F + tom * 7, p.y * 2.5F, p.z * 0.5F), 1, 40);
                return misturar(misturar(FUNDO, LARANJA, entre(0, 0.35F, v)), CLARO, entre(0.45F, 1, v) * 0.55F + entre(0.55F, 0.8F, f) * 0.35F);
            });
            // Pelo comprido deitado, engrossando a ponta como um pincel.
            for (int g = 1; g < GOMOS; g++) {
                int quantos = g < 4 ? 5 : 8;
                for (int i = 0; i < quantos; i++) {
                    float q = (i + g * 0.5F) * 6.283F / quantos + n, c = (float) Math.cos(q), s = (float) Math.sin(q), l = a.entreAcaso(2, 3) * (0.7F + 0.07F * g), w = grossa[g], onde = z - g * GOMO - a.entreAcaso(0, 1.4F);
                    a.lamina(cauda[n][g], PELO, v(x + c * w * 0.9F, y + s * w * 0.9F, onde), v(x + c * (w + 0.12F * l), y + s * (w + 0.12F * l), onde - l), v(c, s, 0), 0.05F * l, 0.4F, 3, mecha(LARANJA, CLARO));
                }
            }
        }
    }

    /**
     * @param golpe  0 a 1 durante a patada
     * @param esfera 0 a 1 enquanto junta a esfera na boca; -1 a 0 é o coice do tiro
     */
    public void posar(float t, float passo, float anda, float voo, float golpe, float esfera, float olhaLado, float olhaAlto) {
        raiz.parado();
        float respira = (float) Math.sin(t * 0.06F), p = passo * 0.3F;
        corpo.y = 0.12F * respira + 0.45F * anda * (float) Math.sin(p * 2);
        corpo.rx = 0.035F * anda * (float) Math.sin(p * 2 + 1) - 0.22F * voo;
        corpo.rz = 0.03F * anda * (float) Math.sin(p);
        cabeca.ry = olhaLado;
        cabeca.rx = 0.12F + olhaAlto + 0.03F * respira;
        queixo.rx = 0.16F + 0.05F * respira;
        orelhaD.rx = orelhaE.rx = -0.12F * anda - 0.35F * voo + 0.05F * (float) Math.sin(t * 0.05F);
        orelhaD.rz = Math.max(0, 1 - Math.abs(t % 110 - 5) / 4) * 0.25F;
        for (int i = 0; i < 2; i++) {
            float s = i == 0 ? -1 : 1, c = (float) Math.sin(p + (i == 0 ? 0 : Math.PI)), d = (float) Math.cos(p + (i == 0 ? 0 : Math.PI));
            braco[i].rx = -0.5F * c * anda - 1.1F * voo;
            ante[i].rx = -0.55F * Math.max(0, d) * anda + 0.1F * voo;
            mao[i].rx = -(braco[i].rx + ante[i].rx) * 0.85F;
            coxa[i].rx = 0.5F * c * anda + 0.75F * voo;
            canela[i].rx = 0.4F * Math.max(0, -d) * anda + 0.35F * voo;
            pe[i].rx = -(coxa[i].rx + canela[i].rx) * 0.8F + 0.8F * voo;
        }
        if (golpe > 0) {
            float sobe = entre(0, 0.32F, golpe), desce = entre(0.32F, 0.55F, golpe), f = 1 - entre(0.7F, 1, golpe);
            braco[0].rx = f * (-2.1F * sobe + 1.5F * desce);
            braco[0].rz = f * (-0.55F * sobe + 0.7F * desce);
            braco[0].ry = f * (0.2F * sobe + 0.6F * desce);
            ante[0].rx = f * (-0.8F * sobe + 0.6F * desce);
            mao[0].rx = f * (0.7F * sobe - 0.9F * desce);
            corpo.ry = f * (-0.22F * sobe + 0.5F * desce);
            corpo.rx += f * (-0.14F * sobe + 0.26F * desce);
            queixo.rx = Math.max(queixo.rx, 0.6F * f * sobe);
        }
        if (esfera > 0) {
            // Levanta a cabeça, abre a boca e trava o corpo no chão.
            float e = entre(0, 0.35F, esfera);
            corpo.rx -= 0.1F * e;
            cabeca.rx -= 0.05F * e;
            queixo.rx = 0.16F + 0.72F * e + 0.03F * (float) Math.sin(t * 1.7F) * e;
            orelhaD.rx = orelhaE.rx = -0.4F * e;
        } else if (esfera < 0) {
            corpo.rx += 0.2F * esfera;
            queixo.rx = 0.16F - 0.7F * esfera;
        }
        float junto = Math.max(Math.max(0, esfera), voo * 0.6F);
        for (int n = 0; n < 9; n++) {
            float lado = (n - 4) / 4F, q = t * 0.045F + n * 1.37F, par = n % 2;
            for (int g = 0; g < GOMOS; g++) {
                Osso o = cauda[n][g];
                float onda = (float) Math.sin(q - g * 0.55F), onda2 = (float) Math.cos(q * 0.8F - g * 0.5F + 1);
                if (g == 0) {
                    o.ry = -lado * (1.12F - 0.35F * junto) + 0.06F * onda;
                    o.rx = 0.5F + 0.42F * par + 0.1F * (1 - Math.abs(lado)) + 0.3F * junto + 0.05F * onda2;
                } else {
                    // Sobe em arco e a ponta dobra de volta.
                    o.rx = (g < 4 ? 0.17F : -0.3F + 0.05F * par) + 0.075F * onda2;
                    o.ry = 0.09F * onda + lado * (g < 4 ? 0.03F : 0.09F);
                }
            }
        }
    }
}
