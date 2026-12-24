// Estilo novo (referência 4, reaproveitado no filme 5): lente olho de peixe no pós-processo e legenda palavra por palavra.
import * as THREE from "three";
import React, { useEffect, useState } from "react";
import { Effect } from "postprocessing";
import { AbsoluteFill, continueRender, delayRender, staticFile, useCurrentFrame } from "remotion";
import tempo from "./tempo.json";

// ---------- olho de peixe (distorção de barril) ----------
export const LENTE = { k: 0.16 };
const fragBarril = /* glsl */ `
uniform float uK, uAsp;
void mainUv(inout vec2 uv) {
  vec2 c = uv - 0.5;
  c.x *= uAsp;
  float r2 = dot(c, c);
  float rmax = 0.25 * (uAsp * uAsp + 1.0);
  c *= (1.0 + uK * r2) / (1.0 + uK * rmax);
  c.x /= uAsp;
  uv = c + 0.5;
}`;
export class BarrilEffect extends Effect {
  constructor() {
    super("BarrilEffect", fragBarril, {
      uniforms: new Map<string, THREE.Uniform>([
        ["uK", new THREE.Uniform(0.16)],
        ["uAsp", new THREE.Uniform(9 / 16)],
      ]),
    });
  }
  sync(k: number, asp: number) {
    this.uniforms.get("uK")!.value = k;
    this.uniforms.get("uAsp")!.value = asp;
  }
}

// ---------- legenda palavra por palavra ----------
type Pal = { c: string; w: string; t: number };
const PAL = (tempo as { palavras: Pal[] }).palavras;
const limpa = (w: string) =>
  w
    .replace(/[.,!?:;…"“”—–]/g, "")
    .replace(/\.\.\./g, "")
    .toUpperCase();
export function palavraEm(s: number): { w: string; t0: number } | null {
  let atual: Pal | null = null;
  let prox: Pal | null = null;
  for (let i = 0; i < PAL.length; i++) {
    if (PAL[i].t <= s) {
      atual = PAL[i];
      prox = PAL[i + 1] ?? null;
    } else break;
  }
  if (!atual) return null;
  // some se a próxima palavra demora (pausa longa) ou se passou 0,9 s
  const fim = Math.min(prox ? prox.t : atual.t + 0.9, atual.t + 0.9);
  if (s > fim) return null;
  const w = limpa(atual.w);
  return w ? { w, t0: atual.t } : null;
}
let fonteOk = false;
export const Legenda: React.FC<{ ate?: number }> = ({ ate = 1e9 }) => {
  const frame = useCurrentFrame();
  const [h] = useState(() => (fonteOk ? null : delayRender("fonte da legenda")));
  useEffect(() => {
    if (fonteOk || h === null) return;
    const f = new FontFace("LegendaFonte", `url(${staticFile("fonts/InterDisplay-BlackItalic.otf")})`);
    f.load()
      .then((ff) => {
        (document.fonts as unknown as { add: (f: FontFace) => void }).add(ff);
        fonteOk = true;
        continueRender(h);
      })
      .catch(() => continueRender(h));
  }, [h]);
  const s = frame / 30;
  if (s > ate) return null;
  const p = palavraEm(s);
  if (!p) return null;
  const k = Math.min(1, (s - p.t0) / 0.1);
  const esc = 1.28 - 0.28 * (1 - Math.pow(1 - k, 3));
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div
        style={{
          position: "absolute",
          left: 0,
          right: 0,
          top: "71%",
          textAlign: "center",
          fontFamily: "LegendaFonte, sans-serif",
          fontSize: 78,
          letterSpacing: 1,
          color: "#ffe766",
          WebkitTextStroke: "7px #1c1206",
          paintOrder: "stroke fill",
          textShadow: "0 6px 0 rgba(0,0,0,0.35), 0 0 22px rgba(0,0,0,0.35)",
          transform: `scale(${esc})`,
          transformOrigin: "50% 50%",
        }}
      >
        {p.w}
      </div>
    </AbsoluteFill>
  );
};
