// Objetos do filme 3: gaivota, bola, gato, cachorro, vaso, sorvete, caixa de pizza, capacete,
// sacos de lixo, barco de pesca com rede, jato de leite.
import * as THREE from "three";
import React, { useMemo } from "react";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";
import { canvasTex } from "../bussola/lib/tex";
import { V3 } from "../bussola/lib/util";
import { M } from "./cidade";

const rbc = new Map<string, THREE.BufferGeometry>();
const rb = (w: number, h: number, d: number, r = 0.05) => {
  const k = `${w},${h},${d},${r}`;
  if (!rbc.has(k)) rbc.set(k, new RoundedBoxGeometry(w, h, d, 3, r));
  return rbc.get(k)!;
};

// gaivota (asas batendo com "bate" em rad); frente = +x
export const Gaivota: React.FC<{ bate: number }> = ({ bate }) => (
  <group>
    <mesh scale={[0.32, 0.12, 0.12]} material={M("#f4f4f2", 0.6)} castShadow>
      <sphereGeometry args={[1, 12, 8]} />
    </mesh>
    <mesh position={[0.3, 0.05, 0]} scale={0.08} material={M("#f4f4f2", 0.6)}>
      <sphereGeometry args={[1, 10, 8]} />
    </mesh>
    <mesh position={[0.4, 0.04, 0]} rotation={[0, 0, -Math.PI / 2]} material={M("#ffb02a", 0.5)}>
      <coneGeometry args={[0.025, 0.1, 6]} />
    </mesh>
    {[-1, 1].map((s) => (
      <group key={s} position={[0, 0.04, s * 0.08]} rotation={[s * bate, 0, 0]}>
        <mesh position={[0, 0, s * 0.3]} material={M("#d8dce2", 0.6)} castShadow>
          <boxGeometry args={[0.22, 0.015, 0.6]} />
        </mesh>
        <mesh position={[-0.04, 0, s * 0.56]} material={M("#3a3a40", 0.6)}>
          <boxGeometry args={[0.16, 0.016, 0.14]} />
        </mesh>
      </group>
    ))}
  </group>
);
// bola de vôlei (gomos)
export const Bola: React.FC<{ r?: number; cor?: string }> = ({ r = 0.11, cor = "#ffd23a" }) => {
  const mat = useMemo(
    () =>
      new THREE.MeshStandardMaterial({
        roughness: 0.5,
        map: canvasTex(`h-bola-${cor}`, 256, 128, (ctx, w, h) => {
          ctx.fillStyle = "#ffffff";
          ctx.fillRect(0, 0, w, h);
          ctx.fillStyle = cor;
          for (let i = 0; i < 3; i++) ctx.fillRect((i * w) / 3, 0, w / 6, h);
          ctx.fillStyle = "#2f7fd8";
          ctx.fillRect(0, h * 0.45, w, h * 0.1);
        }),
      }),
    [cor]
  );
  return (
    <mesh material={mat} castShadow>
      <sphereGeometry args={[r, 20, 14]} />
    </mesh>
  );
};
// gato malhado laranja sentado (frente = +z)
export const Gato: React.FC<{ susto?: number; rabo?: number }> = ({ susto = 0, rabo = 0 }) => {
  const pelo = M("#f2a24a", 0.8);
  const branco = M("#fff6ea", 0.8);
  return (
    <group scale={1 + susto * 0.1}>
      <mesh position={[0, 0.16, 0]} scale={[0.13, 0.15, 0.2]} material={pelo} castShadow>
        <sphereGeometry args={[1, 12, 10]} />
      </mesh>
      <mesh position={[0, 0.34 + susto * 0.04, 0.12]} scale={[0.12, 0.11, 0.11]} material={pelo} castShadow>
        <sphereGeometry args={[1, 12, 10]} />
      </mesh>
      <mesh position={[0, 0.31, 0.21]} scale={[0.06, 0.045, 0.04]} material={branco}>
        <sphereGeometry args={[1, 10, 8]} />
      </mesh>
      {[-1, 1].map((s) => (
        <group key={s}>
          <mesh position={[s * 0.07, 0.45 + susto * 0.05, 0.11]} rotation={[0, 0, -s * 0.3]} material={pelo} castShadow>
            <coneGeometry args={[0.04, 0.09, 4]} />
          </mesh>
          <mesh position={[s * 0.045, 0.36 + susto * 0.04, 0.225]} scale={[0.022, 0.03 + susto * 0.01, 0.01]} material={M("#1b1b1b", 0.3)}>
            <sphereGeometry args={[1, 8, 6]} />
          </mesh>
          <mesh position={[s * 0.06, 0.03, 0.14]} scale={[0.04, 0.03, 0.06]} material={branco}>
            <sphereGeometry args={[1, 8, 6]} />
          </mesh>
        </group>
      ))}
      <mesh position={[0, 0.2, -0.24]} rotation={[0.9 + rabo * 0.5, 0, 0]} material={pelo} castShadow>
        <cylinderGeometry args={[0.025, 0.02, 0.32, 6]} />
      </mesh>
    </group>
  );
};
// cachorro caramelo (frente = +z); pernas abrem com "voa"
export const Cachorro: React.FC<{ voa?: number; abana?: number }> = ({ voa = 0, abana = 0 }) => {
  const pelo = M("#c98a4a", 0.8);
  const esc = M("#8a5a2a", 0.8);
  return (
    <group>
      <mesh position={[0, 0.32, 0]} scale={[0.17, 0.16, 0.32]} material={pelo} castShadow>
        <sphereGeometry args={[1, 12, 10]} />
      </mesh>
      <mesh position={[0, 0.5, 0.3]} scale={[0.14, 0.13, 0.15]} material={pelo} castShadow>
        <sphereGeometry args={[1, 12, 10]} />
      </mesh>
      <mesh position={[0, 0.46, 0.44]} scale={[0.07, 0.06, 0.08]} material={pelo}>
        <sphereGeometry args={[1, 10, 8]} />
      </mesh>
      <mesh position={[0, 0.48, 0.52]} scale={0.03} material={M("#1b1b1b", 0.3)}>
        <sphereGeometry args={[1, 8, 6]} />
      </mesh>
      {[-1, 1].map((s) => (
        <group key={s}>
          <mesh position={[s * 0.12, 0.58, 0.27]} rotation={[0.3, 0, s * (0.6 + voa * 0.8)]} scale={[0.05, 0.11, 0.03]} material={esc} castShadow>
            <sphereGeometry args={[1, 8, 6]} />
          </mesh>
          <mesh position={[s * 0.06, 0.54, 0.42]} scale={0.022} material={M("#1b1b1b", 0.3)}>
            <sphereGeometry args={[1, 8, 6]} />
          </mesh>
          {[0.18, -0.18].map((z) => (
            <mesh key={z} position={[s * 0.1, 0.13, z]} rotation={[voa * (z > 0 ? -0.9 : 0.9), 0, s * voa * 0.4]} material={pelo} castShadow>
              <cylinderGeometry args={[0.035, 0.03, 0.26, 6]} />
            </mesh>
          ))}
        </group>
      ))}
      <mesh position={[0, 0.42, -0.34]} rotation={[-0.8, abana, 0]} material={pelo} castShadow>
        <cylinderGeometry args={[0.025, 0.015, 0.24, 6]} />
      </mesh>
      <mesh position={[0, 0.43, 0.22]} rotation={[Math.PI / 2, 0, 0]} material={M("#e8433a", 0.6)}>
        <torusGeometry args={[0.1, 0.018, 6, 14]} />
      </mesh>
    </group>
  );
};
// vaso de flores
export const Vaso: React.FC = () => (
  <group>
    <mesh position={[0, 0.12, 0]} material={M("#c8643a", 0.8)} castShadow>
      <cylinderGeometry args={[0.13, 0.1, 0.24, 14]} />
    </mesh>
    {[0, 1, 2, 3, 4].map((k) => (
      <group key={k} position={[Math.cos(k * 1.3) * 0.06, 0.24, Math.sin(k * 1.3) * 0.06]} rotation={[Math.cos(k) * 0.3, 0, Math.sin(k) * 0.3]}>
        <mesh position={[0, 0.12, 0]} material={M("#3e9a4a", 0.7)}>
          <cylinderGeometry args={[0.008, 0.008, 0.24, 4]} />
        </mesh>
        <mesh position={[0, 0.25, 0]} material={M(["#ff5fa0", "#ffd23a", "#e8433a", "#ffffff", "#8a5ad8"][k], 0.6)} castShadow>
          <sphereGeometry args={[0.045, 8, 6]} />
        </mesh>
      </group>
    ))}
  </group>
);
// casquinha (cone) e bola de sorvete separadas
export const Casquinha: React.FC = () => (
  <mesh position={[0, -0.07, 0]} rotation={[Math.PI, 0, 0]} material={M("#d89a4a", 0.8)} castShadow>
    <coneGeometry args={[0.045, 0.16, 12]} />
  </mesh>
);
export const BolaSorvete: React.FC<{ cor?: string }> = ({ cor = "#ff8ab0" }) => (
  <group>
    <mesh scale={[0.06, 0.055, 0.06]} material={M(cor, 0.5)} castShadow>
      <sphereGeometry args={[1, 14, 10]} />
    </mesh>
    <mesh position={[0.015, 0.05, 0.01]} scale={0.012} material={M("#e8433a", 0.4)}>
      <sphereGeometry args={[1, 8, 6]} />
    </mesh>
  </group>
);
// caixa de pizza fechada
export const CaixaPizza: React.FC<{ n?: number }> = ({ n = 1 }) => {
  const tampa = useMemo(
    () =>
      new THREE.MeshStandardMaterial({
        roughness: 0.9,
        map: canvasTex("h-cxpizza", 256, 256, (ctx, w, h) => {
          ctx.fillStyle = "#d8b27a";
          ctx.fillRect(0, 0, w, h);
          ctx.fillStyle = "#c8201a";
          ctx.beginPath();
          ctx.arc(w / 2, h / 2, w * 0.3, 0, 7);
          ctx.fill();
          ctx.fillStyle = "#fff";
          ctx.font = "900 44px sans-serif";
          ctx.textAlign = "center";
          ctx.fillText("PIZZA", w / 2, h / 2 + 15);
        }),
      }),
    []
  );
  const lado = M("#d8b27a", 0.9);
  return (
    <group>
      {Array.from({ length: n }, (_, i) => (
        <mesh key={i} position={[0, 0.03 + i * 0.065, 0]} material={[lado, lado, tampa, lado, lado, lado]} castShadow>
          <boxGeometry args={[0.42, 0.06, 0.42]} />
        </mesh>
      ))}
    </group>
  );
};
// capacete de ciclista (coordenadas da cabeça do boneco)
export const Capacete: React.FC = () => (
  <group position={[0, 0.42, -0.02]}>
    <mesh scale={[0.78, 0.5, 0.86]} material={M("#6ad84a", 0.35, 0.1)} castShadow>
      <sphereGeometry args={[1, 22, 12, 0, Math.PI * 2, 0, Math.PI / 2]} />
    </mesh>
    {[-0.3, 0, 0.3].map((x) => (
      <mesh key={x} position={[x, 0.38, 0.05]} scale={[0.08, 0.06, 0.5]} material={M("#1b1b1e", 0.5)}>
        <sphereGeometry args={[1, 8, 6]} />
      </mesh>
    ))}
    <mesh position={[0, 0.02, 0.8]} rotation={[0.25, 0, 0]} material={M("#1b1b1e", 0.4)}>
      <boxGeometry args={[0.7, 0.04, 0.18]} />
    </mesh>
  </group>
);
// pilha de sacos de lixo + caçamba
export const SacosLixo: React.FC<{ amassa?: number }> = ({ amassa = 0 }) => (
  <group>
    {[
      [0, 0.3, 0, 0.42],
      [0.6, 0.28, 0.2, 0.38],
      [-0.55, 0.26, 0.15, 0.36],
      [0.2, 0.62, 0.05, 0.32],
      [-0.2, 0.25, 0.55, 0.3],
    ].map(([x, y, z, r], i) => (
      <mesh key={i} position={[x, y * (1 - amassa * 0.3), z]} scale={[r, r * (0.85 - amassa * 0.25), r]} material={M("#1f2228", 0.25, 0.1)} castShadow receiveShadow>
        <sphereGeometry args={[1, 12, 10]} />
      </mesh>
    ))}
    <mesh position={[0, 0.75, -1.0]} geometry={rb(2.4, 1.5, 1.2, 0.06)} material={M("#3fae7a", 0.6, 0.2)} castShadow receiveShadow />
  </group>
);
// barco de pesca (frente = +x) com mastro e rede pendurada
export const Barco: React.FC<{ rede?: number; balanco?: number }> = ({ rede = 0, balanco = 0 }) => {
  const redeMat = useMemo(
    () =>
      new THREE.MeshStandardMaterial({
        side: THREE.DoubleSide,
        transparent: true,
        alphaTest: 0.3,
        roughness: 0.9,
        map: canvasTex("h-rede", 256, 256, (ctx, w, h) => {
          ctx.clearRect(0, 0, w, h);
          ctx.strokeStyle = "#e8e0c8";
          ctx.lineWidth = 4;
          for (let i = -w; i < w * 2; i += 26) {
            ctx.beginPath();
            ctx.moveTo(i, 0);
            ctx.lineTo(i + h, h);
            ctx.stroke();
            ctx.beginPath();
            ctx.moveTo(i, h);
            ctx.lineTo(i + h, 0);
            ctx.stroke();
          }
        }),
      }),
    []
  );
  return (
    <group rotation={[balanco * 0.04, 0, balanco * 0.03]}>
      <mesh position={[0, 0.5, 0]} scale={[1, 1, 1]} geometry={rb(7, 1.2, 2.6, 0.5)} material={M("#2f7fd8", 0.6)} castShadow receiveShadow />
      <mesh position={[0, 1.12, 0]} geometry={rb(7.05, 0.12, 2.65, 0.05)} material={M("#ffffff", 0.6)} castShadow />
      <mesh position={[3.2, 0.7, 0]} rotation={[0, 0, -0.35]} geometry={rb(1.5, 0.9, 2.2, 0.4)} material={M("#2f7fd8", 0.6)} castShadow />
      <mesh position={[-1.6, 1.8, 0]} geometry={rb(1.8, 1.3, 1.8, 0.1)} material={M("#f4f2ec", 0.6)} castShadow />
      <mesh position={[-1.6, 2.5, 0]} geometry={rb(2.0, 0.12, 2.0, 0.05)} material={M("#e8433a", 0.6)} castShadow />
      <mesh position={[0.8, 3.0, 0]} material={M("#8a6a4a", 0.7)} castShadow>
        <cylinderGeometry args={[0.07, 0.08, 4.4, 8]} />
      </mesh>
      {/* lança com a rede */}
      <mesh position={[1.9, 4.6, 0]} rotation={[0, 0, -1.1]} material={M("#8a6a4a", 0.7)}>
        <cylinderGeometry args={[0.05, 0.05, 2.8, 6]} />
      </mesh>
      <group position={[3.1, 5.1 - rede * 1.6, 0]}>
        <mesh material={redeMat} scale={[1, 1 + rede * 0.4, 1]} castShadow>
          <sphereGeometry args={[1.0, 16, 12, 0, Math.PI * 2, Math.PI * 0.35, Math.PI * 0.65]} />
        </mesh>
      </group>
      {/* boias */}
      {[-2.6, -0.6, 1.4].map((x) => (
        <mesh key={x} position={[x, 0.75, 1.36]} rotation={[0, 0, 0]} material={M("#ff8a3a", 0.5)}>
          <torusGeometry args={[0.2, 0.07, 8, 14]} />
        </mesh>
      ))}
    </group>
  );
};
// jato de leite saindo da caixinha (comprimento L, de cima para baixo)
export const JatoLeite: React.FC<{ L: number }> = ({ L }) => (
  <mesh position={[0, -L / 2, 0]} material={M("#fffaf0", 0.2)}>
    <cylinderGeometry args={[0.018, 0.022, L, 8]} />
  </mesh>
);
export const CaixaLeite: React.FC = () => (
  <group>
    <mesh position={[0, 0.12, 0]} geometry={rb(0.1, 0.24, 0.1, 0.01)} material={M("#f4f8ff", 0.6)} castShadow />
    <mesh position={[0, 0.11, 0.051]} material={M("#2f7fd8", 0.6)}>
      <planeGeometry args={[0.08, 0.09]} />
    </mesh>
  </group>
);
// gotinhas paradas no ar (espirro, leite, cereal)
export const Gotinhas: React.FC<{ c: V3; n?: number; cor?: string; raio?: number; seed?: number; tam?: number }> = ({ c, n = 14, cor = "#dff2ff", raio = 0.25, seed = 1, tam = 0.012 }) => {
  const pts = useMemo(() => {
    let s = seed * 9301 + 49297;
    const r = () => ((s = (s * 9301 + 49297) % 233280), s / 233280);
    return Array.from({ length: n }, () => [(r() - 0.5) * raio * 2, (r() - 0.5) * raio, (r() - 0.2) * raio * 1.4, 0.6 + r() * 0.8] as const);
  }, [n, raio, seed]);
  return (
    <group position={c}>
      {pts.map((p, i) => (
        <mesh key={i} position={[p[0], p[1], p[2]]} scale={tam * p[3]} material={M(cor, 0.1)}>
          <sphereGeometry args={[1, 6, 5]} />
        </mesh>
      ))}
    </group>
  );
};
