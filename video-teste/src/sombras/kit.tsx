// Kit dos planos do filme 2: tempos da voz nova, atores, câmera.
import React from "react";
import tempo from "./tempo.json";
import { Boneco2, Pose, ESCALA, Expr, cinzaU } from "./boneco";
import { elenco2 } from "./elenco";
import { ESC_K, LARG_K } from "./sombras";
import { clamp, lerp, smooth, smoother, V3, mix3, rng } from "../bussola/lib/util";
import type { Boca } from "../bussola/lib/rosto";
export { orbita, tremida, add, andar, ponta, LEMBRANCA, INSERT_G, along, dist } from "../bussola/filme/kit";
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
// boca mexendo enquanto o clipe toca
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
// piscar: olhos fechados por ~3 quadros a cada poucos segundos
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
  cinza?: string;
  cinzaV?: number; // 0..1
  limite?: number; // y (mundo) acima do qual fica cinza
  sombra?: boolean;
  s?: number; // tempo para piscar
};
const EXPR0: Expr = { olhos: "normal", boca: "reta", sob: "normal" };
export const Ator: React.FC<AtorProps> = ({ k, p, r = 0, pose, e, naMao, naMaoE, escala = 1, bob = 0, cinza, cinzaV = 1, limite = -999, sombra, s }) => {
  if (cinza) {
    const u = cinzaU(cinza);
    u.cinza.value = cinzaV;
    u.limite.value = limite;
  }
  const ex = { ...EXPR0, ...(e ?? {}) } as Expr;
  if (s !== undefined && pisca(s, k.length) && (ex.olhos === "normal" || ex.olhos === "determinado")) ex.olhos = "fechado";
  return <Boneco2 spec={elenco2()[k]} expr={ex} pose={pose} position={[p[0], p[1] + bob, p[2]]} rotY={r} escala={ESC_K(k) * escala} largura={LARG_K(k)} naMao={naMao} naMaoE={naMaoE} cinza={cinza} sombra={sombra} />;
};
export const CAB = 4.66 * ESCALA;
export const cabeca = (p: V3, k = "nara"): V3 => [p[0], p[1] + CAB * ESC_K(k), p[2]];
export const easeInOut = (t: number) => smoother(0, 1, t);
export const _k = { lerp, smooth, clamp };
