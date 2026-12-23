// Apartamento do filme 3: sala (Bia desenhando, TV), quarto do Davi e cozinha da manhã.
import * as THREE from "three";
import React, { useMemo } from "react";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";
import { canvasTex, plankTex } from "../bussola/lib/tex";
import { rng, V3 } from "../bussola/lib/util";
import { AmbienteCor, Luz } from "../sombras/interiores";
import { M } from "./cidade";

const rbc = new Map<string, THREE.BufferGeometry>();
const rb = (w: number, h: number, d: number, r = 0.06) => {
  const k = `${w},${h},${d},${r}`;
  if (!rbc.has(k)) rbc.set(k, new RoundedBoxGeometry(w, h, d, 3, r));
  return rbc.get(k)!;
};

// ---------- desenhos (texturas pintadas) ----------
function heroiDesenho(ctx: CanvasRenderingContext2D, x: number, y: number, s: number, capa: string, corpo: string, r: () => number) {
  ctx.save();
  ctx.translate(x, y);
  ctx.scale(s, s);
  ctx.lineWidth = 4;
  ctx.strokeStyle = "#222";
  // capa
  ctx.fillStyle = capa;
  ctx.beginPath();
  ctx.moveTo(-14, -30);
  ctx.lineTo(14, -30);
  ctx.lineTo(26 + r() * 6, 30);
  ctx.lineTo(-26 - r() * 6, 30);
  ctx.closePath();
  ctx.fill();
  ctx.stroke();
  // corpo
  ctx.fillStyle = corpo;
  ctx.fillRect(-12, -32, 24, 34);
  ctx.strokeRect(-12, -32, 24, 34);
  ctx.fillRect(-10, 2, 8, 24);
  ctx.fillRect(2, 2, 8, 24);
  ctx.strokeRect(-10, 2, 8, 24);
  ctx.strokeRect(2, 2, 8, 24);
  // braço para cima (voando)
  ctx.fillRect(10, -50, 7, 22);
  ctx.strokeRect(10, -50, 7, 22);
  ctx.fillRect(-17, -30, 7, 20);
  ctx.strokeRect(-17, -30, 7, 20);
  // cabeça
  ctx.fillStyle = "#c98a5e";
  ctx.beginPath();
  ctx.arc(0, -44, 11, 0, 7);
  ctx.fill();
  ctx.stroke();
  ctx.fillStyle = "#222";
  ctx.fillRect(-8, -47, 16, 4);
  // estrela no peito
  ctx.fillStyle = "#ffd23a";
  ctx.beginPath();
  for (let i = 0; i < 10; i++) {
    const a = -Math.PI / 2 + (i * Math.PI) / 5;
    const rr = i % 2 ? 3 : 7;
    ctx.lineTo(Math.cos(a) * rr, -18 + Math.sin(a) * rr);
  }
  ctx.fill();
  ctx.restore();
}
export function desenhoTex(seed: number) {
  return canvasTex(`h-des-${seed}`, 256, 320, (ctx, w, h) => {
    const r = rng(seed);
    ctx.fillStyle = "#fbf8ef";
    ctx.fillRect(0, 0, w, h);
    ctx.strokeStyle = "rgba(120,160,220,0.25)";
    ctx.lineWidth = 1;
    for (let y = 30; y < h; y += 18) {
      ctx.beginPath();
      ctx.moveTo(0, y);
      ctx.lineTo(w, y);
      ctx.stroke();
    }
    const cores = ["#e8433a", "#2f7fd8", "#3fae7a", "#ff8a3a", "#8a5ad8", "#ff5fa0"];
    // raios/estrelas de fundo
    ctx.strokeStyle = cores[Math.floor(r() * 6)];
    ctx.lineWidth = 3;
    for (let i = 0; i < 9; i++) {
      const a = (i / 9) * Math.PI * 2;
      ctx.beginPath();
      ctx.moveTo(w / 2 + Math.cos(a) * 60, h * 0.5 + Math.sin(a) * 60);
      ctx.lineTo(w / 2 + Math.cos(a) * 110, h * 0.5 + Math.sin(a) * 110);
      ctx.stroke();
    }
    heroiDesenho(ctx, w / 2, h * 0.56, 2.2, cores[Math.floor(r() * 6)], cores[Math.floor(r() * 6)], r);
    ctx.fillStyle = "#222";
    ctx.font = "900 30px sans-serif";
    ctx.textAlign = "center";
    ctx.fillText(["POW!", "ZAP!", "SUPER!", "WOW!"][seed % 4], w / 2, 40);
  });
}
export function gibiTex() {
  return canvasTex("h-gibi", 512, 720, (ctx, w, h) => {
    const r = rng(99);
    // céu de pôr do sol
    const g = ctx.createLinearGradient(0, 0, 0, h);
    g.addColorStop(0, "#5a82d2");
    g.addColorStop(0.45, "#ffb48a");
    g.addColorStop(0.62, "#ffd08a");
    g.addColorStop(0.63, "#3f9fc0");
    g.addColorStop(0.75, "#2f8fb0");
    g.addColorStop(0.76, "#f0dca8");
    g.addColorStop(1, "#e8cf96");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, w, h);
    ctx.fillStyle = "#fff2c0";
    ctx.beginPath();
    ctx.arc(w * 0.78, h * 0.5, 46, 0, 7);
    ctx.fill();
    // corrente de gente de mãos dadas
    const cores = ["#e8433a", "#2f7fd8", "#3fae7a", "#ff8a3a", "#8a5ad8", "#ff5fa0", "#f2c12e"];
    for (let i = 0; i < 11; i++) {
      const x = 30 + i * 45,
        y = h * 0.8 + (i % 2) * 6;
      ctx.strokeStyle = "#222";
      ctx.lineWidth = 3;
      ctx.fillStyle = cores[i % 7];
      ctx.fillRect(x - 9, y - 30, 18, 26);
      ctx.strokeRect(x - 9, y - 30, 18, 26);
      ctx.fillStyle = "#c98a5e";
      ctx.beginPath();
      ctx.arc(x, y - 40, 9, 0, 7);
      ctx.fill();
      ctx.stroke();
      ctx.beginPath();
      ctx.moveTo(x + 9, y - 22);
      ctx.lineTo(x + 36, y - 22);
      ctx.stroke();
      // bochechas cheias
      ctx.fillStyle = "#ff8a8a";
      ctx.beginPath();
      ctx.arc(x - 5, y - 37, 3.5, 0, 7);
      ctx.arc(x + 5, y - 37, 3.5, 0, 7);
      ctx.fill();
    }
    // os dois heróis na frente
    heroiDesenho(ctx, w * 0.36, h * 0.6, 2.6, "#e8433a", "#2f6fc4", r);
    heroiDesenho(ctx, w * 0.62, h * 0.63, 2.1, "#c9a4e8", "#4a7fc0", r);
    // título
    ctx.fillStyle = "#ffd23a";
    ctx.strokeStyle = "#1b1b2e";
    ctx.lineWidth = 12;
    ctx.textAlign = "center";
    ctx.font = "900 62px sans-serif";
    ctx.strokeText("OS HERÓIS", w / 2, 92);
    ctx.fillText("OS HERÓIS", w / 2, 92);
    ctx.font = "900 46px sans-serif";
    ctx.strokeText("DE 7 SEGUNDOS", w / 2, 150);
    ctx.fillText("DE 7 SEGUNDOS", w / 2, 150);
    ctx.fillStyle = "#e8433a";
    ctx.fillRect(18, 16, 70, 34);
    ctx.fillStyle = "#fff";
    ctx.font = "900 22px sans-serif";
    ctx.fillText("Nº 1", 53, 41);
    ctx.strokeStyle = "#1b1b2e";
    ctx.lineWidth = 10;
    ctx.strokeRect(5, 5, w - 10, h - 10);
  });
}
export function tvTex(k: number) {
  return canvasTex(`h-tv-${k}`, 640, 360, (ctx, w, h) => {
    // a reportagem: o herói de papelão caindo no lixo
    const g = ctx.createLinearGradient(0, 0, 0, h);
    g.addColorStop(0, "#8fbfea");
    g.addColorStop(1, "#d9ebf2");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, w, h);
    ctx.fillStyle = "#6f7f8f";
    ctx.fillRect(0, h * 0.62, w, h * 0.38);
    // lixeira com pernas para fora
    ctx.fillStyle = "#3fae7a";
    ctx.fillRect(w * 0.42, h * 0.38, w * 0.16, h * 0.3);
    ctx.fillStyle = "#2f8a5e";
    ctx.fillRect(w * 0.4, h * 0.34, w * 0.2, h * 0.05);
    ctx.fillStyle = "#b9a27a";
    ctx.save();
    ctx.translate(w * 0.47, h * 0.34);
    ctx.rotate(-0.4);
    ctx.fillRect(-8, -60, 14, 60);
    ctx.restore();
    ctx.save();
    ctx.translate(w * 0.53, h * 0.34);
    ctx.rotate(0.35);
    ctx.fillRect(-6, -58, 14, 58);
    ctx.restore();
    // a máscara de papelão voando
    ctx.fillStyle = "#c8a46a";
    ctx.save();
    ctx.translate(w * 0.7, h * 0.22);
    ctx.rotate(0.5);
    ctx.fillRect(-30, -14, 60, 28);
    ctx.fillStyle = "#222";
    ctx.fillRect(-20, -6, 12, 8);
    ctx.fillRect(8, -6, 12, 8);
    ctx.restore();
    // tarja de notícia
    ctx.fillStyle = "#c8201a";
    ctx.fillRect(0, h * 0.74, w, h * 0.16);
    ctx.fillStyle = "#ffffff";
    ctx.font = "900 40px sans-serif";
    ctx.textAlign = "left";
    ctx.fillText("HERÓI DE 7 SEGUNDOS?", 24, h * 0.86);
    ctx.fillStyle = "#1b1b2e";
    ctx.fillRect(0, h * 0.9, w, h * 0.1);
    ctx.fillStyle = "#ffd23a";
    ctx.font = "700 22px sans-serif";
    ctx.fillText("AO VIVO  •  VENTANIA LEVA CARRO-FORTE DO BANCO", 24, h * 0.97);
    ctx.fillStyle = "#c8201a";
    ctx.fillRect(w - 110, 16, 90, 34);
    ctx.fillStyle = "#fff";
    ctx.font = "900 22px sans-serif";
    ctx.fillText("AO VIVO", w - 102, 41);
  });
}
// máscara de papelão (com os furos dos olhos e o raio desenhado); presa no rosto (coordenadas da cabeça)
export const MascaraPapelao: React.FC<{ naCabeca?: boolean }> = ({ naCabeca = true }) => {
  const mat = useMemo(
    () =>
      new THREE.MeshStandardMaterial({
        roughness: 0.9,
        transparent: true,
        map: canvasTex("h-mascara", 256, 128, (ctx, w, h) => {
          ctx.clearRect(0, 0, w, h);
          ctx.fillStyle = "#c8a46a";
          ctx.beginPath();
          ctx.moveTo(8, 30);
          ctx.lineTo(w - 8, 30);
          ctx.lineTo(w - 20, h - 22);
          ctx.lineTo(w / 2 + 14, h - 30);
          ctx.lineTo(w / 2, h - 46);
          ctx.lineTo(w / 2 - 14, h - 30);
          ctx.lineTo(20, h - 22);
          ctx.closePath();
          ctx.fill();
          ctx.strokeStyle = "#8a6a3a";
          ctx.lineWidth = 4;
          ctx.stroke();
          ctx.globalCompositeOperation = "destination-out";
          ctx.beginPath();
          ctx.ellipse(w * 0.31, h * 0.52, 26, 18, 0, 0, 7);
          ctx.ellipse(w * 0.69, h * 0.52, 26, 18, 0, 0, 7);
          ctx.fill();
          ctx.globalCompositeOperation = "source-over";
          ctx.fillStyle = "#ffd23a";
          ctx.beginPath();
          ctx.moveTo(w * 0.53, 34);
          ctx.lineTo(w * 0.45, 62);
          ctx.lineTo(w * 0.52, 62);
          ctx.lineTo(w * 0.46, 84);
          ctx.lineTo(w * 0.58, 54);
          ctx.lineTo(w * 0.5, 54);
          ctx.closePath();
          ctx.fill();
        }),
      }),
    []
  );
  return (
    <mesh position={naCabeca ? [0, 0.08, 0.66] : [0, 0, 0]} material={mat}>
      <planeGeometry args={[1.36, 0.68]} />
    </mesh>
  );
};

// ---------- paredes ----------
function paredeTex(cor: string, k: string, listras = false) {
  return canvasTex(`h-par-${k}`, 512, 512, (ctx, w, h) => {
    ctx.fillStyle = cor;
    ctx.fillRect(0, 0, w, h);
    const r = rng(k.length * 7);
    if (listras) {
      ctx.fillStyle = "rgba(255,255,255,0.18)";
      for (let x = 0; x < w; x += 64) ctx.fillRect(x, 0, 28, h);
    }
    for (let i = 0; i < 900; i++) {
      ctx.fillStyle = `rgba(${r() > 0.5 ? 255 : 0},${r() > 0.5 ? 255 : 0},${r() > 0.5 ? 255 : 0},${0.025 * r()})`;
      ctx.fillRect(r() * w, r() * h, 4 + r() * 12, 4 + r() * 12);
    }
  });
}
type Sala = { w: number; d: number; h: number; parede: string; chao: "madeira" | "piso"; listras?: boolean; k: string };
const Caixa: React.FC<Sala & { janela?: { x: number; w: number; y: number; h: number; ceu: string } }> = ({ w, d, h, parede, chao, listras, k, janela }) => {
  const mats = useMemo(() => {
    const pt = paredeTex(parede, k, listras);
    const piso =
      chao === "madeira"
        ? plankTex([w / 2, d / 2], 36)
        : canvasTex(
            "h-piso",
            256,
            256,
            (ctx, cw, ch) => {
              ctx.fillStyle = "#e9e6de";
              ctx.fillRect(0, 0, cw, ch);
              ctx.strokeStyle = "#c9c4b8";
              ctx.lineWidth = 3;
              ctx.strokeRect(0, 0, cw, ch);
              ctx.fillStyle = "rgba(0,0,0,0.03)";
              ctx.fillRect(cw / 2, 0, cw / 2, ch / 2);
              ctx.fillRect(0, ch / 2, cw / 2, ch / 2);
            },
            { repeat: [w / 1.2, d / 1.2] }
          );
    return { par: new THREE.MeshStandardMaterial({ map: pt, roughness: 0.9 }), chao: new THREE.MeshStandardMaterial({ map: piso, roughness: 0.6 }), rodape: M("#ffffff", 0.6), teto: M("#f4f2ee", 0.9) };
  }, [w, d, parede, chao, listras, k]);
  const ceu = useMemo(() => {
    if (!janela) return null;
    return new THREE.MeshBasicMaterial({
      map: canvasTex(`h-jan-${janela.ceu}`, 256, 256, (ctx, cw, ch) => {
        const g = ctx.createLinearGradient(0, 0, 0, ch);
        g.addColorStop(0, janela.ceu);
        g.addColorStop(1, "#ffffff");
        ctx.fillStyle = g;
        ctx.fillRect(0, 0, cw, ch);
        const r = rng(3);
        for (let i = 0; i < 9; i++) {
          const bw = 18 + r() * 30,
            bh = 50 + r() * 140;
          const x = (i / 9) * cw + r() * 10;
          ctx.fillStyle = ["#cfd8e0", "#bcc8d4", "#dfe3e6", "#aebccb"][i % 4];
          ctx.fillRect(x, ch - bh, bw, bh);
          ctx.fillStyle = "rgba(60,80,110,0.35)";
          for (let y = ch - bh + 8; y < ch - 6; y += 12) for (let xx = x + 4; xx < x + bw - 4; xx += 8) ctx.fillRect(xx, y, 4, 6);
        }
      }),
      fog: false,
    });
  }, [janela]);
  const jw = janela;
  return (
    <group>
      <mesh rotation={[-Math.PI / 2, 0, 0]} material={mats.chao} receiveShadow>
        <planeGeometry args={[w, d]} />
      </mesh>
      <mesh rotation={[Math.PI / 2, 0, 0]} position={[0, h, 0]} material={mats.teto}>
        <planeGeometry args={[w, d]} />
      </mesh>
      {/* fundo (com recorte de janela) */}
      {jw ? (
        <group position={[0, 0, -d / 2]}>
          {/* parte esquerda, direita, de cima e de baixo da janela */}
          <mesh position={[(-w / 2 + (jw.x - jw.w / 2)) / 2, h / 2, 0]} material={mats.par} receiveShadow>
            <planeGeometry args={[jw.x - jw.w / 2 + w / 2, h]} />
          </mesh>
          <mesh position={[(w / 2 + (jw.x + jw.w / 2)) / 2, h / 2, 0]} material={mats.par} receiveShadow>
            <planeGeometry args={[w / 2 - (jw.x + jw.w / 2), h]} />
          </mesh>
          <mesh position={[jw.x, (jw.y + jw.h / 2 + h) / 2, 0]} material={mats.par} receiveShadow>
            <planeGeometry args={[jw.w, h - (jw.y + jw.h / 2)]} />
          </mesh>
          <mesh position={[jw.x, (jw.y - jw.h / 2) / 2, 0]} material={mats.par} receiveShadow>
            <planeGeometry args={[jw.w, jw.y - jw.h / 2]} />
          </mesh>
          {/* paisagem lá fora */}
          <mesh position={[jw.x, jw.y, -1.5]} material={ceu!}>
            <planeGeometry args={[jw.w * 2.4, jw.h * 2.4]} />
          </mesh>
          {/* moldura */}
          <mesh position={[jw.x, jw.y - jw.h / 2 - 0.04, 0.08]} material={mats.rodape} castShadow>
            <boxGeometry args={[jw.w + 0.2, 0.08, 0.2]} />
          </mesh>
          <mesh position={[jw.x, jw.y, 0.0]} material={mats.rodape}>
            <boxGeometry args={[0.06, jw.h, 0.06]} />
          </mesh>
          {[-1, 1].map((s) => (
            <mesh key={s} position={[jw.x + (s * jw.w) / 2, jw.y, 0.02]} material={mats.rodape}>
              <boxGeometry args={[0.08, jw.h + 0.08, 0.1]} />
            </mesh>
          ))}
          <mesh position={[jw.x, jw.y + jw.h / 2, 0.02]} material={mats.rodape}>
            <boxGeometry args={[jw.w + 0.08, 0.08, 0.1]} />
          </mesh>
        </group>
      ) : (
        <mesh position={[0, h / 2, -d / 2]} material={mats.par} receiveShadow>
          <planeGeometry args={[w, h]} />
        </mesh>
      )}
      <mesh position={[-w / 2, h / 2, 0]} rotation={[0, Math.PI / 2, 0]} material={mats.par} receiveShadow>
        <planeGeometry args={[d, h]} />
      </mesh>
      <mesh position={[w / 2, h / 2, 0]} rotation={[0, -Math.PI / 2, 0]} material={mats.par} receiveShadow>
        <planeGeometry args={[d, h]} />
      </mesh>
      {/* parede da frente (só aparece quando a câmera vira; ela fica atrás da câmera normalmente) */}
      <mesh position={[0, h / 2, d / 2]} rotation={[0, Math.PI, 0]} material={mats.par} receiveShadow>
        <planeGeometry args={[w, h]} />
      </mesh>
      {[
        [0, -d / 2 + 0.03, 0, w],
        [-w / 2 + 0.03, 0, Math.PI / 2, d],
        [w / 2 - 0.03, 0, Math.PI / 2, d],
      ].map(([x, z, r, L], i) => (
        <mesh key={i} position={[x, 0.06, z]} rotation={[0, r, 0]} material={mats.rodape}>
          <boxGeometry args={[L, 0.12, 0.04]} />
        </mesh>
      ))}
    </group>
  );
};
const Quadro: React.FC<{ p: V3; r?: number; tex: THREE.Texture; w?: number; h?: number }> = ({ p, r = 0, tex, w = 0.5, h = 0.62 }) => {
  const mat = useMemo(() => new THREE.MeshStandardMaterial({ map: tex, roughness: 0.8 }), [tex]);
  return (
    <group position={p} rotation={[0, r, 0]}>
      <mesh material={mat} position={[0, 0, 0.012]}>
        <planeGeometry args={[w, h]} />
      </mesh>
    </group>
  );
};

// ================= SALA =================
// origem no centro do chão; parede do fundo em z = -3; TV na parede esquerda; porta à direita.
export const SALA = { w: 7.4, d: 6.4, h: 2.9, tv: [-3.55, 1.25, 0.4] as V3, porta: [3.7, 0, 1.6] as V3, bia: [-0.4, 0, 0.6] as V3, sofa: [0.4, 0, -2.4] as V3 };
export const Sala: React.FC<{ t: number; tv?: number; papeis?: boolean }> = ({ t, tv = 0, papeis = true }) => {
  const tvMat = useMemo(() => new THREE.MeshBasicMaterial({ map: tvTex(0), toneMapped: true }), []);
  tvMat.color.setScalar(tv > 0 ? 1.15 : 0.06);
  const papelMats = useMemo(() => [0, 1, 2, 3, 4, 5].map((i) => new THREE.MeshStandardMaterial({ map: desenhoTex(i + 1), roughness: 0.9 })), []);
  const papelPos = useMemo(() => {
    const r = rng(21);
    return Array.from({ length: 9 }, (_, i) => ({ x: SALA.bia[0] + (r() - 0.5) * 2.4, z: SALA.bia[2] + 0.4 + (r() - 0.5) * 1.6, r: r() * 6, m: i % 6 }));
  }, []);
  void t;
  return (
    <group>
      <AmbienteCor cor="#fff2dc" forca={0.55} />
      <hemisphereLight args={["#fff6e8", "#a88a6a", 0.8]} />
      <Luz pos={[2.2, 4.5, -6]} alvo={[0, 0, 0.5]} cor="#ffe6c0" i={2.6} tam={5} />
      <pointLight position={[0, 2.6, 0.5]} color="#ffe2b8" intensity={6} distance={9} decay={2} />
      <Caixa w={SALA.w} d={SALA.d} h={SALA.h} parede="#f3d9b8" chao="madeira" k="sala" janela={{ x: 1.8, w: 2.2, y: 1.6, h: 1.4, ceu: "#8fbfea" }} />
      {/* tapete */}
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[-0.2, 0.005, 0.5]} receiveShadow>
        <circleGeometry args={[1.7, 40]} />
        <meshStandardMaterial color="#5fa8c8" roughness={1} />
      </mesh>
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[-0.2, 0.007, 0.5]} receiveShadow>
        <ringGeometry args={[1.35, 1.48, 40]} />
        <meshStandardMaterial color="#f4f2ec" roughness={1} />
      </mesh>
      {/* sofá */}
      <group position={SALA.sofa}>
        <mesh position={[0, 0.3, 0]} geometry={rb(2.6, 0.45, 0.95, 0.12)} material={M("#e86a4a", 0.9)} castShadow receiveShadow />
        <mesh position={[0, 0.75, -0.38]} geometry={rb(2.6, 0.7, 0.25, 0.12)} material={M("#e86a4a", 0.9)} castShadow />
        {[-1, 1].map((s) => (
          <mesh key={s} position={[s * 1.35, 0.5, 0]} geometry={rb(0.25, 0.65, 0.95, 0.1)} material={M("#d85a3a", 0.9)} castShadow />
        ))}
        <mesh position={[-0.7, 0.68, -0.15]} rotation={[-0.25, 0.2, 0.1]} geometry={rb(0.5, 0.45, 0.14, 0.08)} material={M("#ffd23a", 0.9)} castShadow />
        <mesh position={[0.75, 0.68, -0.15]} rotation={[-0.25, -0.2, -0.1]} geometry={rb(0.5, 0.45, 0.14, 0.08)} material={M("#5fa8c8", 0.9)} castShadow />
      </group>
      {/* rack e TV na parede esquerda */}
      <group position={[SALA.tv[0] + 0.3, 0, SALA.tv[2]]}>
        <mesh position={[0, 0.3, 0]} geometry={rb(0.5, 0.6, 2.2, 0.04)} material={M("#8a6a4a", 0.7)} castShadow receiveShadow />
        <mesh position={[-0.12, SALA.tv[1] - 0.0, 0]} geometry={rb(0.08, 0.9, 1.5, 0.03)} material={M("#1a1a1e", 0.3, 0.3)} castShadow />
        <mesh position={[-0.07, SALA.tv[1], 0]} rotation={[0, Math.PI / 2, 0]} material={tvMat}>
          <planeGeometry args={[1.4, 0.79]} />
        </mesh>
      </group>
      {/* mesinha de centro com lápis */}
      <group position={[0.9, 0, 0.2]}>
        <mesh position={[0, 0.35, 0]} geometry={rb(0.9, 0.06, 0.6, 0.02)} material={M("#c89a6a", 0.6)} castShadow receiveShadow />
        {[
          [-0.38, -0.24],
          [0.38, -0.24],
          [-0.38, 0.24],
          [0.38, 0.24],
        ].map(([x, z], i) => (
          <mesh key={i} position={[x, 0.17, z]} material={M("#8a6a4a", 0.7)}>
            <boxGeometry args={[0.05, 0.34, 0.05]} />
          </mesh>
        ))}
        <mesh position={[0, 0.42, 0]} material={M("#3fae7a", 0.6)}>
          <cylinderGeometry args={[0.07, 0.07, 0.12, 12]} />
        </mesh>
      </group>
      {/* desenhos espalhados no chão */}
      {papeis &&
        papelPos.map((p, i) => (
          <mesh key={i} rotation={[-Math.PI / 2, 0, p.r]} position={[p.x, 0.012 + i * 0.001, p.z]} material={papelMats[p.m]} receiveShadow>
            <planeGeometry args={[0.32, 0.4]} />
          </mesh>
        ))}
      {/* desenhos colados na parede */}
      {[0, 1, 2, 3].map((i) => (
        <Quadro key={i} p={[-1.8 + i * 0.62, 1.7 + (i % 2) * 0.12, -SALA.d / 2 + 0.01]} r={0} tex={desenhoTex(10 + i)} w={0.42} h={0.52} />
      ))}
      {/* planta */}
      <group position={[3.2, 0, -2.7]}>
        <mesh position={[0, 0.25, 0]} material={M("#d87a4a", 0.8)} castShadow>
          <cylinderGeometry args={[0.22, 0.17, 0.5, 14]} />
        </mesh>
        {[0, 1, 2, 3, 4, 5].map((k) => (
          <mesh key={k} position={[Math.cos(k) * 0.15, 0.8, Math.sin(k) * 0.15]} rotation={[Math.cos(k) * 0.4, k, Math.sin(k) * 0.4]} material={M("#3e9a4a", 0.7)} castShadow>
            <coneGeometry args={[0.12, 0.8, 6]} />
          </mesh>
        ))}
      </group>
      {/* batente da porta na parede direita */}
      <group position={[SALA.w / 2 - 0.01, 0, SALA.porta[2]]}>
        <mesh position={[0, 1.05, 0]} rotation={[0, -Math.PI / 2, 0]} material={M("#7a5a3a", 0.7)}>
          <planeGeometry args={[1.0, 2.1]} />
        </mesh>
        <mesh position={[-0.02, 1.05, 0]} rotation={[0, -Math.PI / 2, 0]} material={M("#3a2a20", 0.9)}>
          <planeGeometry args={[0.86, 2.02]} />
        </mesh>
      </group>
    </group>
  );
};

// ================= QUARTO DO DAVI =================
// cama na parede esquerda, escrivaninha no fundo com o caderno de testes, lixeira ao lado, pôster.
export const QUARTO = { w: 5.2, d: 5, h: 2.8, cama: [-1.7, 0, -0.6] as V3, mesa: [0.9, 0, -2.15] as V3, lixo: [2.0, 0, -2.0] as V3 };
export const Quarto3: React.FC<{ t: number; noite?: number; lixoMascara?: boolean }> = ({ noite = 0, lixoMascara = false }) => {
  const poster = useMemo(() => desenhoTex(30), []);
  const caderno = useMemo(
    () =>
      new THREE.MeshStandardMaterial({
        roughness: 0.9,
        map: canvasTex("h-caderno", 256, 192, (ctx, w, h) => {
          ctx.fillStyle = "#fbf8ef";
          ctx.fillRect(0, 0, w, h);
          ctx.strokeStyle = "rgba(120,160,220,0.4)";
          for (let y = 30; y < h; y += 16) {
            ctx.beginPath();
            ctx.moveTo(0, y);
            ctx.lineTo(w, y);
            ctx.stroke();
          }
          ctx.fillStyle = "#1b1b2e";
          ctx.font = "900 26px sans-serif";
          ctx.fillText("TESTES", 14, 26);
          ctx.font = "600 16px sans-serif";
          ["1. moeda  ✔", "2. bola  ✔", "3. ar = 7 s", "4. não falar!"].forEach((l, i) => ctx.fillText(l, 16, 58 + i * 26));
          ctx.fillStyle = "#e8433a";
          ctx.fillText("7", 200, 110);
        }),
      }),
    []
  );
  return (
    <group>
      <AmbienteCor cor={noite > 0.5 ? "#4a5a8a" : "#fff0dc"} forca={noite > 0.5 ? 0.35 : 0.5} />
      <hemisphereLight args={[noite > 0.5 ? "#8a9ad8" : "#fff6e8", "#8a7a6a", noite > 0.5 ? 0.5 : 0.75]} />
      <Luz pos={[-1.2, 4.5, -6]} alvo={[0, 0, 0]} cor={noite > 0.5 ? "#9fb0ff" : "#ffe2b8"} i={noite > 0.5 ? 1.0 : 2.4} tam={4} />
      <pointLight position={[QUARTO.mesa[0] - 0.4, 1.3, QUARTO.mesa[2] + 0.1]} color="#ffd9a0" intensity={noite > 0.5 ? 5 : 1.5} distance={5} decay={2} />
      <Caixa w={QUARTO.w} d={QUARTO.d} h={QUARTO.h} parede="#bcd6ee" chao="madeira" k="quarto" listras janela={{ x: -0.9, w: 1.5, y: 1.6, h: 1.2, ceu: noite > 0.5 ? "#2a3a6a" : "#8fbfea" }} />
      {/* cama */}
      <group position={QUARTO.cama}>
        <mesh position={[0, 0.22, 0]} geometry={rb(1.3, 0.44, 2.2, 0.05)} material={M("#8a6a4a", 0.7)} castShadow receiveShadow />
        <mesh position={[0, 0.5, 0.05]} geometry={rb(1.24, 0.2, 2.06, 0.08)} material={M("#f4f2ec", 0.9)} castShadow receiveShadow />
        <mesh position={[0, 0.76, 0.28]} geometry={rb(1.32, 0.34, 1.55, 0.14)} material={M("#e8433a", 0.9)} castShadow receiveShadow />
        <mesh position={[0, 0.935, 0.28]} rotation={[-Math.PI / 2, 0, 0]} material={M("#f2c12e", 0.9)}>
          <ringGeometry args={[0.12, 0.2, 5]} />
        </mesh>
        <mesh position={[0, 0.66, -0.8]} geometry={rb(0.8, 0.16, 0.38, 0.08)} material={M("#ffffff", 0.9)} castShadow />
        <mesh position={[0, 0.75, -1.08]} geometry={rb(1.3, 0.9, 0.08, 0.03)} material={M("#8a6a4a", 0.7)} castShadow />
      </group>
      {/* escrivaninha + cadeira + caderno + luminária */}
      <group position={QUARTO.mesa}>
        <mesh position={[0, 0.74, 0]} geometry={rb(1.4, 0.05, 0.6, 0.02)} material={M("#f2e2c8", 0.6)} castShadow receiveShadow />
        {[
          [-0.65, -0.25],
          [0.65, -0.25],
          [-0.65, 0.25],
          [0.65, 0.25],
        ].map(([x, z], i) => (
          <mesh key={i} position={[x, 0.37, z]} material={M("#ffffff", 0.6)}>
            <boxGeometry args={[0.05, 0.74, 0.05]} />
          </mesh>
        ))}
        <mesh position={[0.1, 0.772, 0.05]} rotation={[-Math.PI / 2, 0, 0.15]} material={caderno}>
          <planeGeometry args={[0.42, 0.32]} />
        </mesh>
        <group position={[-0.5, 0.77, -0.12]}>
          <mesh position={[0, 0.02, 0]} material={M("#2f7fd8", 0.5)}>
            <cylinderGeometry args={[0.1, 0.12, 0.04, 14]} />
          </mesh>
          <mesh position={[0, 0.25, 0]} material={M("#2f7fd8", 0.5)}>
            <cylinderGeometry args={[0.015, 0.015, 0.45, 6]} />
          </mesh>
          <mesh position={[0.08, 0.46, 0]} rotation={[0, 0, -0.9]} material={M("#2f7fd8", 0.5, 0, "#ffe2a0", noite > 0.5 ? 2 : 0.2)}>
            <coneGeometry args={[0.1, 0.16, 14, 1, true]} />
          </mesh>
        </group>
        {/* cadeira */}
        <group position={[0, 0, 0.55]}>
          <mesh position={[0, 0.45, 0]} geometry={rb(0.45, 0.05, 0.45, 0.02)} material={M("#e8433a", 0.6)} castShadow />
          <mesh position={[0, 0.75, 0.2]} geometry={rb(0.45, 0.5, 0.05, 0.02)} material={M("#e8433a", 0.6)} castShadow />
          <mesh position={[0, 0.22, 0]} material={M("#3a3a40", 0.4, 0.6)}>
            <cylinderGeometry args={[0.03, 0.03, 0.44, 6]} />
          </mesh>
        </group>
      </group>
      {/* lixeira */}
      <group position={QUARTO.lixo}>
        <mesh position={[0, 0.2, 0]} castShadow receiveShadow>
          <cylinderGeometry args={[0.2, 0.16, 0.4, 16, 1, true]} />
          <meshStandardMaterial attach="material" color="#3fae7a" roughness={0.6} side={THREE.DoubleSide} />
        </mesh>
        <mesh position={[0, 0.01, 0]} material={M("#2f8a5e", 0.6)}>
          <cylinderGeometry args={[0.16, 0.16, 0.02, 16]} />
        </mesh>
        {lixoMascara && (
          <group position={[0.02, 0.36, 0.02]} rotation={[-1.1, 0.4, 0.2]} scale={0.3}>
            <MascaraPapelao naCabeca={false} />
          </group>
        )}
      </group>
      <Quadro p={[1.0, 1.75, -QUARTO.d / 2 + 0.01]} tex={poster} w={0.7} h={0.88} />
      <group position={[QUARTO.w / 2 - 0.01, 0, -0.9]}>
        <mesh position={[0, 1.05, 0]} rotation={[0, -Math.PI / 2, 0]} material={M("#7a5a3a", 0.7)}>
          <planeGeometry args={[1.0, 2.1]} />
        </mesh>
        <mesh position={[-0.02, 1.05, 0]} rotation={[0, -Math.PI / 2, 0]} material={M("#3a2a20", 0.9)}>
          <planeGeometry args={[0.86, 2.02]} />
        </mesh>
      </group>
      <Quadro p={[QUARTO.w / 2 - 0.01, 1.6, 0.9]} r={-Math.PI / 2} tex={desenhoTex(31)} w={0.5} h={0.62} />
      {/* bola no chão */}
      <mesh position={[1.5, 0.16, 0.6]} material={M("#ff8a3a", 0.6)} castShadow>
        <sphereGeometry args={[0.16, 18, 12]} />
      </mesh>
    </group>
  );
};

// ================= COZINHA =================
export const COZINHA = { w: 6, d: 5.4, h: 2.8, mesa: [0, 0, 0.3] as V3, balcao: -2.35 };
export const Cozinha3: React.FC<{ t: number }> = () => (
  <group>
    <AmbienteCor cor="#ffffff" forca={0.7} />
    <hemisphereLight args={["#ffffff", "#c8bca8", 0.95]} />
    <Luz pos={[1.5, 4.5, -6]} alvo={[0, 0, 0.3]} cor="#fff6e6" i={2.8} tam={5} />
    <Caixa w={COZINHA.w} d={COZINHA.d} h={COZINHA.h} parede="#f6f4ee" chao="piso" k="coz" janela={{ x: 1.2, w: 1.6, y: 1.75, h: 1.0, ceu: "#bfe0ff" }} />
    {/* azulejo verde-água atrás do balcão */}
    <mesh position={[-0.9, 1.25, -COZINHA.d / 2 + 0.012]} material={M("#9fd8c8", 0.4)}>
      <planeGeometry args={[3.6, 0.6]} />
    </mesh>
    {/* balcão e armários */}
    <mesh position={[-0.9, 0.45, COZINHA.balcao]} geometry={rb(3.6, 0.9, 0.6, 0.03)} material={M("#ffffff", 0.6)} castShadow receiveShadow />
    <mesh position={[-0.9, 0.92, COZINHA.balcao]} geometry={rb(3.7, 0.05, 0.66, 0.02)} material={M("#d8c8b0", 0.4)} castShadow receiveShadow />
    {[0, 1, 2, 3, 4].map((i) => (
      <mesh key={i} position={[-2.5 + i * 0.8, 2.15, -COZINHA.d / 2 + 0.2]} geometry={rb(0.75, 0.7, 0.36, 0.03)} material={M("#ffffff", 0.6)} castShadow />
    ))}
    {/* geladeira */}
    <mesh position={[2.45, 0.95, -2.2]} geometry={rb(0.8, 1.9, 0.7, 0.08)} material={M("#e8eef2", 0.3, 0.2)} castShadow receiveShadow />
    {/* cafeteira */}
    <mesh position={[-2.2, 1.08, COZINHA.balcao]} material={M("#2a2a30", 0.4)} castShadow>
      <boxGeometry args={[0.25, 0.3, 0.25]} />
    </mesh>
    {/* mesa com tigelas e caixa de cereal */}
    <group position={COZINHA.mesa}>
      <mesh position={[0, 0.74, 0]} geometry={rb(1.6, 0.06, 1.0, 0.03)} material={M("#e8c89a", 0.6)} castShadow receiveShadow />
      {[
        [-0.7, -0.4],
        [0.7, -0.4],
        [-0.7, 0.4],
        [0.7, 0.4],
      ].map(([x, z], i) => (
        <mesh key={i} position={[x, 0.37, z]} material={M("#a87a4a", 0.7)}>
          <boxGeometry args={[0.06, 0.74, 0.06]} />
        </mesh>
      ))}
      <mesh position={[-0.62, 0.92, -0.32]} geometry={rb(0.26, 0.32, 0.1, 0.02)} material={M("#ffd23a", 0.6)} castShadow />
    </group>
  </group>
);
// tigela de cereal (com leite)
export const Tigela: React.FC = () => (
  <group>
    <mesh position={[0, 0.05, 0]} castShadow>
      <cylinderGeometry args={[0.11, 0.07, 0.1, 18, 1, true]} />
      <meshStandardMaterial attach="material" color="#ff8ab0" roughness={0.4} side={THREE.DoubleSide} />
    </mesh>
    <mesh position={[0, 0.085, 0]} material={M("#fffaf0", 0.3)}>
      <cylinderGeometry args={[0.1, 0.1, 0.01, 18]} />
    </mesh>
    {[0, 1, 2, 3, 4, 5].map((k) => (
      <mesh key={k} position={[Math.cos(k * 1.1) * 0.05, 0.095, Math.sin(k * 1.1) * 0.05]} material={M("#e8a83a", 0.7)}>
        <torusGeometry args={[0.018, 0.008, 6, 10]} />
      </mesh>
    ))}
  </group>
);
// cadeira simples
export const Cadeira: React.FC<{ cor?: string }> = ({ cor = "#a87a4a" }) => (
  <group>
    <mesh position={[0, 0.45, 0]} geometry={rb(0.45, 0.05, 0.45, 0.02)} material={M(cor, 0.6)} castShadow receiveShadow />
    <mesh position={[0, 0.75, -0.2]} geometry={rb(0.45, 0.55, 0.05, 0.02)} material={M(cor, 0.6)} castShadow />
    {[
      [-0.19, -0.19],
      [0.19, -0.19],
      [-0.19, 0.19],
      [0.19, 0.19],
    ].map(([x, z], i) => (
      <mesh key={i} position={[x, 0.22, z]} material={M(cor, 0.6)}>
        <boxGeometry args={[0.04, 0.44, 0.04]} />
      </mesh>
    ))}
  </group>
);
