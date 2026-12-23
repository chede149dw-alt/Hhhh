// Feras e ovos do filme 4: ursinho de gelo, lobo de raio, morsa, Devorador de Inverno, passarinho, fênix, ovos.
import * as THREE from "three";
import React, { useLayoutEffect, useMemo, useRef } from "react";
import { canvasTex } from "../bussola/lib/tex";
import { rng, V3, clamp } from "../bussola/lib/util";

const mc = new Map<string, THREE.MeshStandardMaterial>();
export const M = (c: string, r = 0.7, e?: string, ei = 1, metal = 0) => {
  const k = `${c}|${r}|${e}|${ei}|${metal}`;
  if (!mc.has(k)) mc.set(k, new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: metal, emissive: new THREE.Color(e ?? "#000"), emissiveIntensity: e ? ei : 0 }));
  return mc.get(k)!;
};
const Esf: React.FC<{ p?: V3; s: V3 | number; m: THREE.Material; r?: V3; seg?: number }> = ({ p = [0, 0, 0], s, m, r, seg = 16 }) => (
  <mesh position={p} scale={typeof s === "number" ? [s, s, s] : s} rotation={r} material={m} castShadow receiveShadow>
    <sphereGeometry args={[1, seg, Math.round(seg * 0.7)]} />
  </mesh>
);
// pelagem: tufos instanciados espalhados sobre um elipsoide (dá textura fofa)
const Pelo: React.FC<{ c: V3; raio: V3; n?: number; cor: string; tam?: number; seed?: number; meia?: boolean }> = ({ c, raio, n = 140, cor, tam = 0.06, seed = 1, meia }) => {
  const ref = useRef<THREE.InstancedMesh>(null);
  useLayoutEffect(() => {
    const im = ref.current!;
    const r = rng(seed);
    const m = new THREE.Matrix4(),
      q = new THREE.Quaternion(),
      e = new THREE.Euler(),
      p = new THREE.Vector3(),
      s = new THREE.Vector3();
    for (let i = 0; i < n; i++) {
      const u = r() * 2 - 1,
        th = r() * Math.PI * 2;
      const sq = Math.sqrt(1 - u * u);
      const nx = sq * Math.cos(th),
        ny = meia ? Math.abs(u) : u,
        nz = sq * Math.sin(th);
      p.set(c[0] + nx * raio[0], c[1] + ny * raio[1], c[2] + nz * raio[2]);
      e.set(r() * 6, r() * 6, r() * 6);
      q.setFromEuler(e);
      const k = tam * (0.7 + r() * 0.6);
      s.set(k, k, k);
      m.compose(p, q, s);
      im.setMatrixAt(i, m);
    }
    im.instanceMatrix.needsUpdate = true;
  }, [c, raio, n, seed, tam, meia]);
  return (
    <instancedMesh ref={ref} args={[undefined, M(cor, 1), n]}>
      <icosahedronGeometry args={[1, 1]} />
    </instancedMesh>
  );
};
const olho = () => M("#0e0e14", 0.15);
const brilhoOlho = () => M("#ffffff", 0.2, "#ffffff", 1);
const Olho: React.FC<{ p: V3; r?: number; sono?: number }> = ({ p, r = 0.05, sono = 0 }) => (
  <group position={p}>
    <Esf s={r} m={olho()} />
    <Esf p={[-r * 0.3, r * 0.35, r * 0.75]} s={r * 0.3} m={brilhoOlho()} seg={8} />
    {sono > 0 && <Esf p={[0, r * (1.15 - sono * 0.9), r * 0.15]} s={[r * 1.15, r * 1.05 * sono + 0.001, r * 1.1]} m={M("#eaf4ff", 0.8)} seg={10} />}
  </group>
);

export { Ursinho, Lobo, Morsa, Devorador, Passarinho, Fenix } from "./bichos";

// ================= OVOS =================
const tVeios = () =>
  canvasTex("o-veios", 512, 256, (ctx, w, h) => {
    ctx.fillStyle = "#000";
    ctx.fillRect(0, 0, w, h);
    const r = rng(21);
    ctx.strokeStyle = "#ffffff";
    ctx.lineCap = "round";
    for (let i = 0; i < 14; i++) {
      ctx.lineWidth = 2 + r() * 3;
      ctx.beginPath();
      let x = r() * w,
        y = r() * h;
      ctx.moveTo(x, y);
      for (let k = 0; k < 8; k++) {
        x += (r() - 0.5) * 70;
        y += (r() - 0.3) * 40;
        ctx.lineTo(x, y);
      }
      ctx.stroke();
    }
  });
const tPedra = () =>
  canvasTex("o-pedra", 512, 256, (ctx, w, h) => {
    ctx.fillStyle = "#7a7c84";
    ctx.fillRect(0, 0, w, h);
    const r = rng(22);
    for (let i = 0; i < 2600; i++) {
      const v = r();
      ctx.fillStyle = v > 0.5 ? `rgba(255,255,255,${0.12 * r()})` : `rgba(0,0,0,${0.2 * r()})`;
      ctx.fillRect(r() * w, r() * h, 2 + r() * 8, 2 + r() * 8);
    }
  });
const tRachas = (n: number) =>
  canvasTex(`o-rachas${n}`, 512, 256, (ctx, w, h) => {
    ctx.fillStyle = "#000";
    ctx.fillRect(0, 0, w, h);
    const r = rng(31);
    ctx.strokeStyle = "#ffffff";
    for (let i = 0; i < n; i++) {
      ctx.lineWidth = 3 + r() * 3;
      ctx.beginPath();
      let x = r() * w,
        y = h * 0.5 + (r() - 0.5) * h * 0.6;
      ctx.moveTo(x, y);
      for (let k = 0; k < 6; k++) {
        x += (r() - 0.5) * 80;
        y += (r() - 0.5) * 60;
        ctx.lineTo(x, y);
      }
      ctx.stroke();
    }
  });
// ovo de pedra do Kai: veios dourados (0..1), rachaduras (0, 1, 2, 3 = poucas → muitas)
export const OvoPedra: React.FC<{ veios?: number; rachas?: number; escala?: number }> = ({ veios = 0, rachas = 0, escala = 1 }) => {
  const mats = useMemo(() => {
    const base = new THREE.MeshStandardMaterial({ map: tPedra(), roughness: 0.95, emissive: new THREE.Color("#ffc23a"), emissiveMap: tVeios(), emissiveIntensity: 0 });
    const rach = [6, 18, 50].map((n) => new THREE.MeshBasicMaterial({ color: new THREE.Color(2.4, 1.9, 1.0), alphaMap: tRachas(n), transparent: true, depthWrite: false, toneMapped: false }));
    return { base, rach };
  }, []);
  mats.base.emissiveIntensity = veios * 2.5;
  const nR = Math.min(3, Math.floor(rachas));
  return (
    <group scale={escala}>
      <mesh scale={[0.25, 0.32, 0.25]} position={[0, 0.3, 0]} material={mats.base} castShadow receiveShadow>
        <sphereGeometry args={[1, 28, 20]} />
      </mesh>
      {nR > 0 && (
        <mesh scale={[0.252, 0.322, 0.252]} position={[0, 0.3, 0]} material={mats.rach[nR - 1]}>
          <sphereGeometry args={[1, 28, 20]} />
        </mesh>
      )}
      {veios > 0.05 && <pointLight position={[0, 0.3, 0.5]} color="#ffc86a" intensity={veios * 3 + rachas * 2.5} distance={4} decay={2} />}
    </group>
  );
};
// ovo de cristal (brilha por dentro)
export const OvoCristal: React.FC<{ cor: string; brilho?: number }> = ({ cor, brilho = 1 }) => (
  <group>
    <mesh scale={[0.2, 0.26, 0.2]} position={[0, 0.25, 0]} castShadow>
      <sphereGeometry args={[1, 20, 14]} />
      <meshStandardMaterial color={cor} roughness={0.05} metalness={0.1} emissive={cor} emissiveIntensity={0.45 * brilho} transparent opacity={0.85} />
    </mesh>
    <mesh scale={[0.1, 0.14, 0.1]} position={[0, 0.25, 0]}>
      <sphereGeometry args={[1, 12, 8]} />
      <meshBasicMaterial color={new THREE.Color(cor).multiplyScalar(1.3 * brilho)} toneMapped={false} />
    </mesh>
  </group>
);
// cacos de casca voando (u: 0..1 explosão)
export const Cacos: React.FC<{ u: number; cor?: string; n?: number; seed?: number }> = ({ u, cor = "#7a7c84", n = 18, seed = 4 }) => {
  const d = useMemo(() => {
    const r = rng(seed);
    return Array.from({ length: n }, () => ({ v: new THREE.Vector3(r() - 0.5, r() * 0.8 + 0.2, r() - 0.5).normalize(), rot: [r() * 6, r() * 6, r() * 6] as V3, s: 0.04 + r() * 0.05 }));
  }, [n, seed]);
  if (u <= 0) return null;
  return (
    <group>
      {d.map((c, i) => {
        const k = u * 1.6;
        return (
          <mesh key={i} position={[c.v.x * k, 0.3 + c.v.y * k - u * u * 0.8, c.v.z * k]} rotation={[c.rot[0] + u * 8, c.rot[1] + u * 6, c.rot[2]]} scale={c.s} material={M(cor, 0.9)}>
            <tetrahedronGeometry args={[1, 0]} />
          </mesh>
        );
      })}
    </group>
  );
};
export const clampF = clamp;
