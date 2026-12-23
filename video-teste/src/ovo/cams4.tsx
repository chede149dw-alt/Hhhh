// Câmeras e peças comuns dos planos rápidos do filme 4.
import React from "react";
import { CamF, V3, lerp, smoother, smooth, clamp, mix3 } from "./kit4";
import { Faiscas } from "../heroi/fx";
import { Cacos } from "./feras";

export const PI = Math.PI;
export const sec = (t0: number, f: number) => t0 + f / 30;
// câmera na mão (tremor leve e contínuo)
export const mao = (s: number, a = 0.012, seed = 1): V3 => [Math.sin(s * 2.1 + seed) * a + Math.sin(s * 5.3 + seed * 2) * a * 0.4, Math.cos(s * 1.7 + seed * 3) * a * 0.8, Math.sin(s * 1.3 + seed) * a * 0.5];
export const add = (a: V3, b: V3): V3 => [a[0] + b[0], a[1] + b[1], a[2] + b[2]];
// movimento contínuo entre dois enquadramentos (com aceleração suave)
export function vai(s: number, t0: number, t1: number, p0: V3, p1: V3, l0: V3, l1: V3, fov0: number, fov1 = fov0, roll0 = 0, roll1 = roll0, tremor = 0.01): CamF {
  const u = smoother(t0, t1, s);
  return { pos: add(mix3(p0, p1, u), mao(s, tremor)), look: mix3(l0, l1, u), fov: lerp(fov0, fov1, u), roll: lerp(roll0, roll1, u) };
}
// órbita em volta de um alvo
export function orb(s: number, t0: number, t1: number, alvo: V3, a0: number, a1: number, dist: number, alt: number, fov: number, dist1 = dist, alt1 = alt): CamF {
  const u = smoother(t0, t1, s);
  const a = lerp(a0, a1, u),
    d = lerp(dist, dist1, u),
    h = lerp(alt, alt1, u);
  return { pos: add([alvo[0] + Math.sin(a) * d, alvo[1] + h, alvo[2] + Math.cos(a) * d], mao(s, 0.008)), look: alvo, fov };
}
// "snap zoom": aproxima rápido nos primeiros 0,18 s e segura tremendo (reações)
export function snap(s: number, t0: number, alvo: V3, dir: V3, d0: number, d1: number, fov = 34, tremor = 0.012): CamF {
  const u = 1 - Math.pow(1 - clamp((s - t0) / 0.18), 3);
  const d = lerp(d0, d1, u);
  const L = Math.hypot(dir[0], dir[1], dir[2]) || 1;
  return { pos: add([alvo[0] + (dir[0] / L) * d, alvo[1] + (dir[1] / L) * d, alvo[2] + (dir[2] / L) * d], mao(s, tremor, 3)), look: alvo, fov };
}
// pop de escala com "overshoot" (fera saindo do ovo)
export const pop = (s: number, t0: number, dur = 0.35) => {
  const u = clamp((s - t0) / dur);
  if (u <= 0) return 0;
  return 1 + Math.sin(u * PI) * 0.25 * (1 - u) - (1 - u) * (1 - u) * 1;
};
// ovo chocando: casca explode + faíscas + flash
export const Choca: React.FC<{ s: number; t0: number; p: V3; cor: string; escala?: number }> = ({ s, t0, p, cor, escala = 1 }) => {
  const u = clamp((s - t0) / 0.9);
  if (s < t0 - 0.05 || u >= 1) return null;
  return (
    <group position={p} scale={escala}>
      <Cacos u={u} cor={cor} n={16} seed={Math.round(t0 * 7)} />
      <Faiscas c={[0, 0.3, 0]} u={u} n={50} raio={1.4} cor={cor} />
      <pointLight position={[0, 0.6, 0.3]} color={cor} intensity={20 * (1 - u)} distance={5} decay={2} />
      <mesh position={[0, 0.3, 0]} scale={0.3 + u * 1.4}>
        <sphereGeometry args={[1, 16, 12]} />
        <meshBasicMaterial color={cor} transparent opacity={(1 - u) * 0.3} depthWrite={false} toneMapped={false} />
      </mesh>
    </group>
  );
};
export const _u = { smooth };
