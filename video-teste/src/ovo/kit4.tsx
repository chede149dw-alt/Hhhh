// Kit dos planos do filme 4: tempos da voz, atores, câmera (herdado do filme 3).
import React from "react";
import tempo from "./tempo.json";
import { Boneco2, Pose, ESCALA, Expr } from "../sombras/boneco";
import { elenco4 as elenco3, ESC4 as ESC3, LARG4 as LARG3 } from "./elenco4";
import { clamp, lerp, smooth, smoother, V3, mix3, rng } from "../bussola/lib/util";
import type { Boca } from "../bussola/lib/rosto";
export { orbita, tremida, add, andar, ponta, along, dist } from "../bussola/filme/kit";
export type { CamF, Grade, Plano } from "../bussola/filme/kit";

export const FPS = 30;
export { clamp, lerp, smooth, smoother, mix3, rng };
export type { V3, Pose, Expr };

type Pal = { c: string; i: number; w: string; t: number };
const PAL = (tempo as { palavras: Pal[] }).palavras;
const CLI = (tempo as { clipes: { id: string; ini: number; fim: number }[] }).clipes;
export const TOTAL = (tempo as { total: number }).total;
const norm = (s: string) =>
  s
    .toLowerCase()
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .replace(/[^a-z0-9]/g, "");
export function W(clip: string, palavra: string, n = 1): number {
  const alvo = norm(palavra);
  let k = 0;
  for (const p of PAL) {
    if (p.c !== clip) continue;
    if (norm(p.w) === alvo && ++k === n) return p.t;
  }
  throw new Error(`palavra não achada: ${clip} ${palavra} ${n}`);
}
export function C(clip: string) {
  const c = CLI.find((x) => x.id === clip);
  if (!c) throw new Error(`clipe ${clip}`);
  return c;
}
export function fala(s: number, clips: string[], base: Boca = "reta"): Boca {
  for (const id of clips) {
    const c = C(id);
    if (s >= c.ini + 0.05 && s <= c.fim - 0.1) {
      const k = Math.sin(s * 2 * Math.PI * 4.3) + 0.6 * Math.sin(s * 2 * Math.PI * 7.1 + 1);
      return k > 0.55 ? "aberta" : k > -0.3 ? "o" : "reta";
    }
  }
  return base;
}
export function pisca(s: number, seed = 0): boolean {
  const per = 3.1 + (seed % 3) * 0.7;
  const u = (s + seed * 1.37) % per;
  return u < 0.1;
}
export type AtorProps = {
  k: string;
  p: V3;
  r?: number;
  pose?: Pose;
  e?: Partial<Expr>;
  naMao?: React.ReactNode;
  naMaoE?: React.ReactNode;
  escala?: number;
  bob?: number;
  boch?: number;
  vivo?: boolean;
  sombra?: boolean;
  s?: number; // tempo para piscar
  cabeloNo?: React.ReactNode;
};
const EXPR0: Expr = { olhos: "normal", boca: "reta", sob: "normal" };
export const Ator: React.FC<AtorProps> = ({ k, p, r = 0, pose, e, naMao, naMaoE, escala = 1, bob = 0, boch = 0, vivo = false, sombra, s, cabeloNo }) => {
  const ex = { ...EXPR0, ...(e ?? {}) } as Expr;
  if (s !== undefined && pisca(s, k.length) && (ex.olhos === "normal" || ex.olhos === "determinado")) ex.olhos = "fechado";
  if (boch > 0.3 && ex.boca !== "nenhuma") ex.boca = "reta";
  return (
    <group userData={{ vivo }}>
      <Boneco2 spec={elenco3()[k]} expr={ex} pose={pose} position={[p[0], p[1] + bob, p[2]]} rotY={r} escala={ESC3(k) * escala} largura={LARG3(k)} naMao={naMao} naMaoE={naMaoE} sombra={sombra} bochecha={boch} cabeloNo={cabeloNo} />
    </group>
  );
};
export const CAB = 4.66 * ESCALA;
export const cabeca = (p: V3, k = "kai"): V3 => [p[0], p[1] + CAB * ESC3(k), p[2]];
export const easeInOut = (t: number) => smoother(0, 1, t);
// bochecha ao prender o ar: enche em 0,25 s a partir de t0, esvazia em 0,2 s a partir de t1
export const prende = (s: number, t0: number, t1 = 1e9, max = 0.85) => (s < t1 ? smooth(t0, t0 + 0.25, s) * max : (1 - smooth(t1, t1 + 0.2, s)) * max);
// posição na tela (uv, origem embaixo à esquerda) de um ponto visto pela câmera c (para centrar a onda do tempo)
import * as THREE from "three";
import type { CamF } from "../bussola/filme/kit";
const _cam = new THREE.PerspectiveCamera(40, 9 / 16, 0.05, 1000);
export function tela(c: CamF, p: V3): [number, number] {
  _cam.fov = c.fov;
  _cam.position.set(...c.pos);
  _cam.up.set(0, 1, 0);
  _cam.lookAt(new THREE.Vector3(...c.look));
  _cam.rotateZ(c.roll ?? 0);
  _cam.updateProjectionMatrix();
  _cam.updateMatrixWorld(true);
  const v = new THREE.Vector3(...p).project(_cam);
  return [(v.x + 1) / 2, (v.y + 1) / 2];
}
// tempo do mundo: o relógio para dentro dos intervalos congelados [ini, fim)
export function tm(s: number, paradas: [number, number][]): number {
  let t = s;
  for (const [a, b] of paradas) {
    if (s <= a) continue;
    t -= Math.min(s, b) - a;
  }
  return t;
}
// interpolação por pontos-chave [[t, v], ...]
export function chaves(s: number, k: [number, number][]): number {
  if (s <= k[0][0]) return k[0][1];
  for (let i = 1; i < k.length; i++) if (s <= k[i][0]) return lerp(k[i - 1][1], k[i][1], (s - k[i - 1][0]) / (k[i][0] - k[i - 1][0]));
  return k[k.length - 1][1];
}
