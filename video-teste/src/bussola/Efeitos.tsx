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
