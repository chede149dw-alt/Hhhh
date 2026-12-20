// Respingo do mergulho, anéis na água e gotas caindo.
import * as THREE from "three";
import React, { useLayoutEffect, useMemo } from "react";
import { rng, clamp } from "./lib/util";

const G = 9.8;

export const Respingo: React.FC<{ t: number; at: [number, number, number] }> = ({ t, at }) => {
  // t = segundos desde a entrada na água (negativo = ainda não)
  const N = 260;
  const data = useMemo(() => {
    const r = rng(17);
    return Array.from({ length: N }, (_, i) => {
      const crown = i < 150; // coroa: sai para os lados
      const a = r() * Math.PI * 2;
      const sp = crown ? 1.3 + r() * 1.6 : 0.15 + r() * 0.6;
      const up = crown ? 1.8 + r() * 2.4 : 4.0 + r() * 3.5;
      const rad = crown ? 0.25 + r() * 0.2 : r() * 0.15;
      return { a, rad, vx: Math.cos(a) * sp, vz: Math.sin(a) * sp, vy: up, s: crown ? 0.018 + r() * 0.03 : 0.025 + r() * 0.04, d: r() * 0.1 };
    });
  }, []);
  const im = useMemo(() => {
    const m = new THREE.MeshStandardMaterial({ color: "#f2fdff", roughness: 0.1, emissive: new THREE.Color("#bdeff3"), emissiveIntensity: 0.35 });
    const x = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1, 1), m, N);
    x.frustumCulled = false;
    return x;
  }, []);
  useLayoutEffect(() => {
    const M = new THREE.Matrix4();
    const up = new THREE.Vector3(0, 1, 0);
    data.forEach((p, i) => {
      const tt = t - p.d;
      if (tt < 0 || tt > 1.5) {
        M.makeScale(0, 0, 0);
      } else {
        const vy = p.vy - G * tt;
        const y = at[1] + p.vy * tt - 0.5 * G * tt * tt;
        const s = p.s * (1 - 0.6 * clamp(tt / 1.5)) * (y < 0 ? 0 : 1);
        const vel = new THREE.Vector3(p.vx, vy, p.vz);
        const sp = vel.length();
        const q = new THREE.Quaternion().setFromUnitVectors(up, vel.normalize());
        M.compose(
          new THREE.Vector3(at[0] + Math.cos(p.a) * p.rad + p.vx * tt, Math.max(y, -1), at[2] + Math.sin(p.a) * p.rad + p.vz * tt),
          q,
          new THREE.Vector3(s, s * (1 + sp * 0.35), s)
        );
      }
      im.setMatrixAt(i, M);
    });
    im.instanceMatrix.needsUpdate = true;
  }, [t, at, data, im]);
  const col = clamp(t / 0.2) * (1 - clamp((t - 0.3) / 0.45));
  const foam = clamp(t / 0.15) * (1 - clamp((t - 0.4) / 0.9));
  return (
    <group>
      <primitive object={im} />
      {t > 0 && col > 0.01 && (
        <mesh position={[at[0], at[1] + col * 1.1, at[2]]} scale={[0.35 + t * 0.3, col * 2.2, 0.35 + t * 0.3]}>
          <cylinderGeometry args={[0.18, 0.5, 1, 20, 1, true]} />
          <meshStandardMaterial color="#f3fdff" transparent opacity={0.45 * col} roughness={0.1} side={THREE.DoubleSide} depthWrite={false} />
        </mesh>
      )}
      {t > 0 && foam > 0.01 && (
        <mesh position={[at[0], 0.015, at[2]]} rotation={[-Math.PI / 2, 0, 0]}>
          <circleGeometry args={[0.55 + t * 0.9, 40]} />
          <meshBasicMaterial color="#e9fbff" transparent opacity={0.55 * foam} depthWrite={false} />
        </mesh>
      )}
      <Aneis t={t} at={at} n={4} />
    </group>
  );
};

export const Aneis: React.FC<{ t: number; at: [number, number, number]; n?: number; periodo?: number }> = ({ t, at, n = 3, periodo }) => {
  const rings = [];
  for (let i = 0; i < n; i++) {
    let tt = t - i * 0.35;
    if (periodo) tt = ((tt % periodo) + periodo) % periodo;
    if (tt < 0 || tt > 2.2) continue;
    const r = 0.35 + tt * 1.25;
    const o = (1 - tt / 2.2) * 0.7;
    rings.push(
      <mesh key={i} position={[at[0], 0.02, at[2]]} rotation={[-Math.PI / 2, 0, 0]}>
        <ringGeometry args={[r, r + 0.035 + tt * 0.02, 64]} />
        <meshBasicMaterial color="#e8fbff" transparent opacity={o * 0.55} depthWrite={false} />
      </mesh>
    );
  }
  return <>{rings}</>;
};

export const Gotas: React.FC<{ t: number; at: [number, number, number] }> = ({ t, at }) => {
  const N = 16;
  const data = useMemo(() => {
    const r = rng(23);
    return Array.from({ length: N }, () => ({ x: (r() - 0.5) * 0.42, z: (r() - 0.5) * 0.3, d: r() * 1.2, s: 0.012 + r() * 0.01 }));
  }, []);
  return (
    <group>
      {data.map((p, i) => {
        const per = 0.55;
        const tt = (t - p.d) % per;
        if (t - p.d < 0 || t > 3.5) return null;
        const y = at[1] - 0.5 * G * tt * tt;
        if (y < 0) return null;
        return (
          <mesh key={i} position={[at[0] + p.x, y, at[2] + p.z]} scale={[p.s, p.s * 1.8, p.s]}>
            <sphereGeometry args={[1, 8, 6]} />
            <meshStandardMaterial color="#dff8ff" roughness={0.05} transparent opacity={0.85} />
          </mesh>
        );
      })}
    </group>
  );
};

// Partículas de luz flutuando no ar (poeira dourada / pólen), sempre presentes como na referência.
let _spr: THREE.Texture | null = null;
function sprite() {
  if (_spr) return _spr;
  const c = document.createElement("canvas");
  c.width = c.height = 64;
  const g = c.getContext("2d")!;
  const gr = g.createRadialGradient(32, 32, 0, 32, 32, 32);
  gr.addColorStop(0, "rgba(255,255,255,1)");
  gr.addColorStop(0.25, "rgba(255,240,220,0.8)");
  gr.addColorStop(1, "rgba(255,200,150,0)");
  g.fillStyle = gr;
  g.fillRect(0, 0, 64, 64);
  _spr = new THREE.CanvasTexture(c);
  _spr.colorSpace = THREE.SRGBColorSpace;
  return _spr;
}

export const Particulas: React.FC<{
  frame: number;
  centro: [number, number, number];
  tam?: [number, number, number];
  n?: number;
  tamanho?: number;
  cor?: string;
  seed?: number;
}> = ({ frame, centro, tam = [16, 7, 16], n = 450, tamanho = 0.07, cor = "#ffd3a0", seed = 9 }) => {
  const { geo, base } = useMemo(() => {
    const r = rng(seed);
    const base = Array.from({ length: n }, () => ({ x: r(), y: r(), z: r(), ph: r() * 6.28, sp: 0.15 + r() * 0.35, w: 0.3 + r() * 0.7 }));
    const geo = new THREE.BufferGeometry();
    geo.setAttribute("position", new THREE.BufferAttribute(new Float32Array(n * 3), 3));
    return { geo, base };
  }, [n, seed]);
  const mat = useMemo(
    () =>
      new THREE.PointsMaterial({
        size: tamanho,
        map: sprite(),
        color: cor,
        transparent: true,
        depthWrite: false,
        blending: THREE.AdditiveBlending,
        sizeAttenuation: true,
        fog: false,
      }),
    [tamanho, cor]
  );
  const t = frame / 30;
  const pos = geo.getAttribute("position") as THREE.BufferAttribute;
  base.forEach((b, i) => {
    const y = (b.y + t * b.sp * 0.08) % 1;
    pos.setXYZ(
      i,
      centro[0] + (b.x - 0.5) * tam[0] + Math.sin(t * b.w + b.ph) * 0.25,
      centro[1] + y * tam[1],
      centro[2] + (b.z - 0.5) * tam[2] + Math.cos(t * b.w * 0.8 + b.ph) * 0.25
    );
  });
  pos.needsUpdate = true;
  return <points geometry={geo} material={mat} frustumCulled={false} />;
};
