// Peças comuns aos planos do filme 3: multidão da praia, câmera, poses.
import React, { useMemo } from "react";
import { Povo, gerarPessoas, Estado } from "../sombras/povo";
import { rng, V3, Pose } from "./kit3";

// multidão instanciada (passeando / correndo / parada); "vivo" pinta todos como dentro do tempo
export const Multidao: React.FC<{ n: number; seed: number; t: number; area: [number, number, number, number]; modo?: "passeia" | "corre" | "parada" | "aplaude"; foge?: V3; vivo?: boolean; y?: number }> = ({ n, seed, t, area, modo = "passeia", foge, vivo = false, y = 0 }) => {
  const pessoas = useMemo(() => gerarPessoas(n, seed), [n, seed]);
  const base = useMemo(() => {
    const r = rng(seed + 1);
    return Array.from({ length: n }, () => ({ x: area[0] + r() * (area[1] - area[0]), z: area[2] + r() * (area[3] - area[2]), dir: r() > 0.5 ? 1 : -1, v: 0.8 + r() * 0.6, ph: r() * 6 }));
  }, [n, seed, area]);
  const estado = (i: number, tt: number): Estado => {
    const b = base[i];
    if (modo === "parada") return { x: b.x, y, z: b.z, rot: b.dir * 1.2 + b.ph, cor: 1, rosto: 2 };
    if (modo === "aplaude") return { x: b.x, y, z: b.z, rot: Math.sin(b.ph) * 0.5, cor: 1, rosto: 2, bracosCima: 0.55 + 0.1 * Math.sin(tt * 14 + b.ph), passo: undefined };
    if (modo === "corre" && foge) {
      const dx = b.x - foge[0],
        dz = b.z - foge[2];
      const L = Math.hypot(dx, dz) || 1;
      return { x: b.x + (dx / L) * tt * 3.2 * b.v, y, z: b.z + (dz / L) * tt * 3.2 * b.v, rot: Math.atan2(dx, dz), passo: tt * 13 + b.ph, cor: 1, rosto: 1, bracosCima: 0.8 };
    }
    const x = area[0] + ((((b.x - area[0] + b.dir * tt * 1.1 * b.v) % (area[1] - area[0])) + (area[1] - area[0])) % (area[1] - area[0]));
    return { x, y, z: b.z, rot: (b.dir * Math.PI) / 2, passo: tt * 7 * b.v + b.ph, cor: 1, rosto: 2 };
  };
  return (
    <group userData={{ vivo }}>
      <Povo pessoas={pessoas} t={t} estado={(i, tt) => estado(i, tt)} sombra />
    </group>
  );
};
export const SENTADO: Pose = { pernaE: -1.5, pernaD: -1.5 };
export const MAOS_CINTURA: Pose = { bracoE: 0.15, bracoD: 0.15, bracoEz: 0.55, bracoDz: 0.55 };
// altura dos pés para sentar numa superfície de altura h (boneco de escala e)
export const ySentado = (h: number, e: number) => h - 2 * 0.3 * e + 0.05;
// deitado de bruços (pitch) — y do chão
export const yBrucos = (e: number) => -(2.6 - 0.5) * 0.3 * e;
