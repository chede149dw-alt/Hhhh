// Planos do filme 3, parte B: o ataque na praia, a corrente de gente, o fim e o espirro da Bia.
import * as THREE from "three";
import React, { useMemo } from "react";
import { Plano, CamF, FPS, W, C, Ator, fala, andar, cabeca, clamp, lerp, smooth, smoother, mix3, orbita, tremida, add, V3, tela, tm, prende, TOTAL } from "./kit3";
import { Praia, Carro, GuardaSol, PRAIA } from "./cidade";
import { Sala, Cozinha3, Tigela, Cadeira, SALA, COZINHA, gibiTex } from "./casa";
import { Cachorro, Barco, CaixaLeite, JatoLeite, Gotinhas, Bola } from "./objetos3";
import { tempoParado, Tornado, noTornado, Vento, Bolhas, TORNADO } from "./fx";
import { TURBINA } from "./elenco3";
import { Multidao, SENTADO, ySentado } from "./comum3";
import { canvasTex } from "../bussola/lib/tex";

const sec = (t0: number, f: number) => t0 + f / FPS;
const PI = Math.PI;

// ---------------- praia: posições e tempos ----------------
const TORN: V3 = [10, 0, -8];
const D0: V3 = [-1.0, 0, 2.2];
const B0: V3 = [-0.3, 0, 2.2];
const R_KIDS = PI + 0.55; // de frente para o tornado
const VB: V3 = [5.2, 3.2, -3.2];
const TB_PARA = W("n07", "mundo") + 0.05;
const TB_SOLTA = W("n09", "soltou") + 0.05;
// o relógio do tornado: anda, para no congelamento e volta depois de soltarem o ar
const ttB = (s: number) => tm(s, [[TB_PARA, TB_SOLTA]]);
// objetos levados pelo vento: [fase, altura inicial]
const LEVADOS = { carro: [0.4, 9] as const, gs1: [2.2, 13] as const, gs2: [4.3, 6] as const, cao: [3.3, 4.5] as const, bola: [5.4, 15] as const, gs3: [1.2, 18] as const };
const escTorn = (s: number) => clamp(0.12 + smooth(81.3, 84.5, s) * 0.88, 0, 1);
const Levados: React.FC<{ tt: number; s: number; sem?: string[]; desce?: Record<string, number> }> = ({ tt, s, sem = [], desce = {} }) => {
  const e = escTorn(Math.min(s, TB_PARA));
  const sobe = (k: keyof typeof LEVADOS, chegada: number) => smooth(chegada, chegada + 1.2, s);
  const pos = (k: keyof typeof LEVADOS, chao: V3, chegada: number): V3 => {
    const [f0, h0] = LEVADOS[k];
    const p = noTornado(TORN, f0, h0 * e, tt * (0.5 + e * 0.5), 0.15);
    const q = mix3(chao, p, sobe(k, chegada));
    return mix3(q, chao, desce[k] ?? 0);
  };
  const gira = (k: number) => [tt * 1.3 + k, tt * 0.9 + k * 2, tt * 0.7] as [number, number, number];
  return (
    <group>
      {!sem.includes("carro") && (
        <group position={pos("carro", [3.5, 0, -1.6], 82.9)} rotation={desce.carro ? [0, 0.4, 0] : gira(1)}>
          <Carro cor="#f2c12e" />
        </group>
      )}
      {!sem.includes("gs1") && (
        <group position={pos("gs1", [TORN[0] - 3, 0, -4], 82.0)} rotation={desce.gs1 ? [0, 0, 0] : gira(2)}>
          <GuardaSol cor={["#e8433a", "#ffffff"]} sem />
        </group>
      )}
      {!sem.includes("gs2") && (
        <group position={pos("gs2", [TORN[0] + 4, 0, -6], 81.6)} rotation={gira(3)}>
          <GuardaSol cor={["#2f7fd8", "#ffffff"]} sem />
        </group>
      )}
      {!sem.includes("gs3") && (
        <group position={pos("gs3", [TORN[0] + 1, 0, -10], 81.8)} rotation={gira(5)}>
          <GuardaSol cor={["#f2c12e", "#e8433a"]} sem />
        </group>
      )}
      {!sem.includes("cao") && (
        <group position={pos("cao", [TORN[0] - 4.5, 0, -2], 83.6)} rotation={desce.cao ? [0, 0.5, 0] : gira(4)}>
          <Cachorro voa={desce.cao ? 0 : 1} abana={Math.sin(s * 20) * 0.4} />
        </group>
      )}
      {!sem.includes("bola") && (
        <group position={pos("bola", [TORN[0] + 2, 0.3, -3], 82.4)}>
          <Bola r={0.3} cor="#e8433a" />
        </group>
      )}
    </group>
  );
};
// a Ventania pairando perto do tornado, comandando o vento
const VentaniaAr: React.FC<{ s: number; p?: V3; vivo?: boolean; pose?: object; e?: object }> = ({ s, p = VB, pose, e }) => (
  <Ator k="ventania" p={p} r={-0.6} pose={{ pernaE: 0.3, pernaD: -0.2, bracoE: -2.4, bracoD: -2.5, bracoEz: 0.45, bracoDz: 0.45, ...(pose ?? {}) }} e={{ olhos: "determinado", boca: "sorriso", sob: "brava", ...(e ?? {}) }} s={s} />
);
// a corrente de gente: arco na areia, de mãos dadas
type Elo = { k: string; p: V3; r: number };
const CORRENTE: Elo[] = (() => {
  const nomes = ["salva", "banhista0", "vovo", "banhista1", "sorveteiro", "banhista2", "banhista3", "surfista", "banhista4", "banhista5", "pescador", "banhista6", "banhista7", "banhista8", "banhista9", "banhista2", "banhista5", "banhista0"];
  const out: Elo[] = [];
  const n = nomes.length;
  for (let i = 0; i < n; i++) {
    const u = i / (n - 1);
    const a = lerp(-1.15, 1.15, u);
    const R = 15;
    const x = TORN[0] - 1 + Math.sin(a) * R * 1.35;
    const z = TORN[2] + Math.cos(a) * R * 0.62;
    const r = Math.atan2(TORN[0] - x, TORN[2] - z);
    out.push({ k: nomes[i], p: [x, 0, z], r });
  }
  return out;
})();
const MAOS_DADAS = { bracoEz: 1.25, bracoDz: 1.25, bracoE: -0.15, bracoD: -0.15 };
const bochOnda = (s: number, i: number) => 0.55 + 0.35 * Math.sin(s * 3.2 - i * 0.7);
const Corrente: React.FC<{ s: number; vivo?: boolean; boch?: (i: number) => number; aplaude?: boolean; ate?: number; olhos?: string }> = ({ s, vivo = true, boch, aplaude, ate = 99 }) => (
  <group>
    {CORRENTE.slice(0, ate).map((c, i) => (
      <Ator
        key={i}
        k={c.k}
        p={c.p}
        r={aplaude ? c.r + PI : c.r}
        pose={aplaude ? { bracoE: -1.4 + Math.sin(s * 16 + i) * 0.25, bracoD: -1.4 - Math.sin(s * 16 + i) * 0.25, bracoEz: -0.35 + Math.sin(s * 16 + i) * 0.2, bracoDz: -0.35 + Math.sin(s * 16 + i) * 0.2 } : MAOS_DADAS}
        e={{ olhos: aplaude ? "feliz" : "determinado", boca: aplaude ? "aberta" : "reta", sob: "alta" }}
        boch={boch ? boch(i) : 0}
        s={s + i}
        vivo={vivo}
      />
    ))}
  </group>
);

// ===================== O ATAQUE NA PRAIA =====================
const B1_T0 = 80.0;
const B1: Plano = {
  t0: B1_T0,
  nome: "praia-ataque",
  cena: (f) => {
    const s = sec(B1_T0, f);
    TURBINA.ang = s * 34;
    TURBINA.vira = 0;
    const u = smoother(80.0, 81.6, s);
    const pv: V3 = mix3([-18, 14, -40], VB, u);
    return (
      <>
        <Praia t={s} alvoSombra={[2, 0, -2]} tamSombra={26} barracas={false} vento={0.5} />
        <Multidao n={40} seed={11} t={s} area={[-25, 25, -12, 4]} modo="parada" />
        <Multidao n={24} seed={12} t={s} area={[-40, 40, 6.8, 13.4]} y={0.15} />
        <Levados tt={s} s={s} />
        <Tornado base={TORN} tt={s} escala={escTorn(s)} op={smooth(80.6, 81.4, s)} />
        <VentaniaAr s={s} p={pv} pose={u < 1 ? { pitch: 0.9 * (1 - u), bracoE: -2.9, bracoD: -2.9 } : {}} />
      </>
    );
  },
  cam: (f) => {
    const s = sec(B1_T0, f);
    const u = smoother(B1_T0, 82.75, s);
    return { pos: [lerp(-12, -10, u), lerp(6.5, 5.2, u), lerp(15, 14, u)], look: [lerp(3, 6, u), lerp(5.5, 8, u), -8], fov: 60 };
  },
};
const B2_T0 = 82.75;
const B2: Plano = {
  t0: B2_T0,
  nome: "tornado",
  mb: 3,
  cena: (f) => {
    const s = sec(B2_T0, f);
    TURBINA.ang = s * 34;
    return (
      <>
        <Praia t={s} alvoSombra={TORN} tamSombra={30} barracas={false} vento={1} />
        <Multidao n={40} seed={11} t={s - B2_T0} area={[-25, 25, -12, 4]} modo="corre" foge={TORN} />
        <Levados tt={s} s={s} />
        <Tornado base={TORN} tt={s} escala={escTorn(s)} />
        <VentaniaAr s={s} />
        <Vento c={[TORN[0] - 8, 0.5, TORN[2] + 6]} tam={[22, 4, 10]} t={s} n={50} op={0.45} vel={20} dir={0.6} />
      </>
    );
  },
  cam: (f) => {
    const s = sec(B2_T0, f);
    const u = smoother(B2_T0, 86.3, s);
    return { pos: add([lerp(-8, -5, u), 1.1, lerp(9, 7, u)], tremida(s * 30, 0.02)), look: [TORN[0] - 2, lerp(5, 11, u), TORN[2]], fov: 60 };
  },
};
// "Eu peguei a mão da Bia."
const B3_T0 = 86.3;
const B3: Plano = {
  t0: B3_T0,
  nome: "pega-mao",
  cena: (f) => {
    const s = sec(B3_T0, f);
    TURBINA.ang = s * 34;
    const pega = smooth(W("n07", "peguei") - 0.1, W("n07", "mao"), s);
    return (
      <>
        <Praia t={s} alvoSombra={D0} tamSombra={8} barracas={false} vento={1} />
        <Tornado base={TORN} tt={s} escala={1} n={900} />
        <Levados tt={s} s={s} />
        <Ator k="davi" p={D0} r={R_KIDS - 0.35} pose={{ bracoE: -0.2 - pega * 0.55, bracoEz: -0.05 - pega * 0.3 }} e={{ olhos: "determinado", boca: "reta", sob: "brava" }} s={s} />
        <Ator k="bia" p={B0} r={R_KIDS + 0.35} pose={{ bracoD: -0.25 - pega * 0.5, bracoDz: -0.05 - pega * 0.32 }} e={{ olhos: "bolinha", boca: "o", sob: "alta" }} s={s} />
        <Vento c={[0, 0.3, 2]} tam={[12, 2.5, 6]} t={s} n={30} op={0.4} vel={20} dir={0.6} />
      </>
    );
  },
  cam: (f) => {
    const s = sec(B3_T0, f);
    const m: V3 = [(D0[0] + B0[0]) / 2, 0.62, D0[2] - 0.2];
    const u = smoother(B3_T0, 87.7, s);
    return { pos: [m[0] + 0.35, lerp(0.85, 0.8, u), m[2] + lerp(1.45, 1.15, u)], look: [m[0] - 0.1, 0.72, m[2] - 0.6], fov: 46, foco: m, bokeh: 1.8 };
  },
};
// "Ela prendeu o ar."
const B4_T0 = 87.7;
const B4: Plano = {
  t0: B4_T0,
  nome: "bia-prende",
  cena: (f) => {
    const s = sec(B4_T0, f);
    TURBINA.ang = s * 34;
    return (
      <>
        <Praia t={s} alvoSombra={B0} tamSombra={8} barracas={false} vento={1} />
        <Tornado base={TORN} tt={s} escala={1} n={900} />
        <Levados tt={s} s={s} />
        <Ator k="davi" p={D0} r={R_KIDS - 0.35} pose={{ bracoE: -0.75, bracoEz: -0.35 }} e={{ olhos: "determinado", boca: "reta", sob: "brava" }} s={s} />
        <Ator k="bia" p={B0} r={R_KIDS + 0.35} pose={{ bracoD: -0.75, bracoDz: -0.37, cabecaX: -0.1 }} e={{ olhos: "determinado", boca: "reta", sob: "brava" }} boch={prende(s, W("n07", "prendeu"), 99, 0.85)} s={s} />
      </>
    );
  },
  cam: (f) => {
    const s = sec(B4_T0, f);
    const h = cabeca(B0, "bia");
    const u = smoother(B4_T0, 89, s);
    return { pos: [h[0] - 0.55, h[1] + 0.02, h[2] - lerp(1.1, 0.85, u)], look: [h[0], h[1] - 0.03, h[2]], fov: 36 };
  },
};
// "O mundo parou." — a onda azul corre a praia; o tornado congela com tudo dentro
const B5_T0 = 89.0;
const camB5 = (s: number): CamF => {
  const u = smoother(B5_T0, 90.25, s);
  return { pos: [lerp(-3.4, -3.8, u), lerp(1.3, 1.9, u), lerp(5.6, 6.6, u)], look: [lerp(3, 4, u), lerp(5.5, 7.5, u), -8], fov: 58 };
};
const B5: Plano = {
  t0: B5_T0,
  nome: "praia-congela",
  cena: (f) => {
    const s = sec(B5_T0, f);
    const c = camB5(s);
    tempoParado(s, TB_PARA, 1e9, tela(c, cabeca(B0, "bia")), 0.75);
    const tt = ttB(s);
    TURBINA.ang = tt * 34;
    return (
      <>
        <Praia t={tt} alvoSombra={[2, 0, -2]} tamSombra={26} barracas={false} />
        <Multidao n={40} seed={11} t={tt - B2_T0} area={[-25, 25, -12, 4]} modo="corre" foge={TORN} />
        <Levados tt={tt} s={tt} />
        <Tornado base={TORN} tt={tt} escala={1} />
        <VentaniaAr s={tt} />
        <Ator k="davi" p={D0} r={R_KIDS} pose={{ bracoE: -0.75, bracoEz: -0.35 }} e={{ olhos: "determinado", boca: "reta", sob: "brava" }} s={s} vivo />
        <Ator k="bia" p={B0} r={R_KIDS} pose={{ bracoD: -0.75, bracoDz: -0.37 }} e={{ olhos: "determinado", boca: "reta", sob: "brava" }} boch={0.85} s={s} vivo />
      </>
    );
  },
  cam: (f) => camB5(sec(B5_T0, f)),
};
// revezando o fôlego (perfil a dois)
const reveza = (s: number, troca: number, quem: "bia" | "davi") => {
  // quem segura até "troca" e solta; o outro enche em seguida
  return quem === "bia" ? prende(s, 0, troca, 1.0) : prende(s, troca - 0.08, 99, 0.85);
};
const camPerfil = (s: number, t0: number, t1: number, lado: number): CamF => {
  const m: V3 = [(D0[0] + B0[0]) / 2, 1.08, D0[2]];
  const u = smoother(t0, t1, s);
  return { pos: [m[0] + lado * 0.2, m[1] + 0.05, m[2] + lerp(2.1, 1.8, u)], look: [m[0], m[1] - 0.05, m[2]], fov: 40 };
};
const B6_T0 = 90.25;
const TROCA1 = W("n08", "eu", 1) - 0.1;
const TROCA2 = W("n08", "ela", 2) - 0.1;
const CongeladoAtras: React.FC<{ s: number }> = () => (
  <>
    <Praia t={TB_PARA} alvoSombra={D0} tamSombra={10} barracas={false} />
    <Levados tt={TB_PARA} s={TB_PARA} />
    <Tornado base={TORN} tt={TB_PARA} escala={1} />
    <VentaniaAr s={TB_PARA} />
  </>
);
const B6: Plano = {
  t0: B6_T0,
  nome: "reveza-1",
  cena: (f) => {
    const s = sec(B6_T0, f);
    tempoParado(s, 0, 1e9);
    TURBINA.ang = TB_PARA * 34;
    return (
      <>
        <CongeladoAtras s={s} />
        <Ator k="davi" p={D0} r={0.35} pose={{ bracoE: -0.6, bracoEz: -0.3 }} e={{ olhos: "determinado", boca: "reta", sob: "alta" }} boch={reveza(s, TROCA1, "davi")} s={s} vivo />
        <Ator k="bia" p={B0} r={-0.35} pose={{ bracoD: -0.6, bracoDz: -0.32 }} e={{ olhos: s < TROCA1 ? "fechado" : "normal", boca: s > TROCA1 && s < TROCA1 + 0.4 ? "o" : "reta", sob: "alta", corado: s < TROCA1 + 0.2, suor: s < TROCA1 }} boch={reveza(s, TROCA1, "bia")} s={s} vivo />
        <Bolhas c={add(cabeca(s < TROCA1 ? B0 : D0, s < TROCA1 ? "bia" : "davi"), [0, 0.6, 0])} resta={s < TROCA1 ? 1.2 - (s - B6_T0) * 0.5 : 7} tam={0.8} />
      </>
    );
  },
  cam: (f) => camPerfil(sec(B6_T0, f), B6_T0, 92.45, 1),
};
const B7_T0 = 92.45;
const B7: Plano = {
  t0: B7_T0,
  nome: "reveza-2",
  cena: (f) => {
    const s = sec(B7_T0, f);
    tempoParado(s, 0, 1e9);
    TURBINA.ang = TB_PARA * 34;
    const el = clamp((s - B7_T0) / (TROCA2 - B7_T0));
    return (
      <>
        <CongeladoAtras s={s} />
        <Ator k="davi" p={D0} r={0.35} pose={{ bracoE: -0.6, bracoEz: -0.3 }} e={{ olhos: s < TROCA2 ? "fechado" : "normal", boca: s > TROCA2 && s < TROCA2 + 0.4 ? "o" : "reta", sob: "alta", corado: s < TROCA2 + 0.2, suor: s < TROCA2 }} boch={s < TROCA2 ? 1.0 : prende(s, 0, TROCA2, 1.0)} s={s} vivo />
        <Ator k="bia" p={B0} r={-0.35} pose={{ bracoD: -0.6, bracoDz: -0.32 }} e={{ olhos: "determinado", boca: "reta", sob: "alta" }} boch={prende(s, TROCA2 - 0.08, 99, 0.85)} s={s} vivo />
        <Bolhas c={add(cabeca(s < TROCA2 ? D0 : B0, s < TROCA2 ? "davi" : "bia"), [0, 0.6, 0])} resta={s < TROCA2 ? lerp(2, 0.6, el) : 7} tam={0.8} />
      </>
    );
  },
  cam: (f) => camPerfil(sec(B7_T0, f), B7_T0, 94.8, -1),
};
// "Mas o tornado era grande demais pra nós dois." — contra-plongée enorme
const B8_T0 = 94.8;
const B8: Plano = {
  t0: B8_T0,
  nome: "tornado-gigante",
  cena: (f) => {
    const s = sec(B8_T0, f);
    tempoParado(s, 0, 1e9);
    TURBINA.ang = TB_PARA * 34;
    return (
      <>
        <CongeladoAtras s={s} />
        <Multidao n={40} seed={11} t={TB_PARA - B2_T0} area={[-25, 25, -12, 4]} modo="corre" foge={TORN} />
        <Ator k="davi" p={[D0[0] + 3, 0, D0[2] - 4]} r={R_KIDS} pose={{ bracoE: -0.6, bracoEz: -0.3, cabecaX: -0.4 }} e={{ olhos: "bolinha", boca: "reta", sob: "alta" }} boch={0.8} s={s} vivo />
        <Ator k="bia" p={[B0[0] + 3, 0, B0[2] - 4]} r={R_KIDS} pose={{ bracoD: -0.6, bracoDz: -0.32, cabecaX: -0.4 }} e={{ olhos: "bolinha", boca: "reta", sob: "alta" }} s={s} vivo />
      </>
    );
  },
  cam: (f) => {
    const s = sec(B8_T0, f);
    const u = smoother(B8_T0, 97.6, s);
    return { pos: [D0[0] + 1.2, 0.35, D0[2] + 1.0], look: [TORN[0] - 1, lerp(6, 20, u), TORN[2]], fov: 66 };
  },
};
// "E cada pessoa que a gente tocava acordava dentro do tempo parado."
const B9_T0 = 97.6;
const SALVA9: V3 = [2.5, 0, -2.0];
const VOVO9: V3 = [4.3, 0, -1.4];
const B9: Plano = {
  t0: B9_T0,
  nome: "toca-acorda",
  cena: (f) => {
    const s = sec(B9_T0, f);
    tempoParado(s, 0, 1e9);
    TURBINA.ang = TB_PARA * 34;
    const tocaS = W("n08", "tocava");
    const tocaV = W("n08", "acordava") + 0.15;
    const sv = s > tocaS;
    const vv = s > tocaV;
    return (
      <>
        <CongeladoAtras s={s} />
        <Ator k="salva" p={SALVA9} r={PI * 0.85} pose={sv ? { bracoE: -0.3, bracoD: -0.5, cabecaY: 0.4 } : { ...andar(1.2, 0.8, 1), tronco: 0.2 }} e={{ olhos: "bolinha", boca: sv ? "o" : "aberta", sob: "alta" }} s={s} vivo={sv} />
        <Ator k="vovo" p={VOVO9} r={PI * 0.9} pose={vv ? { bracoE: -0.4, bracoD: -0.2, cabecaY: -0.3 } : { ...andar(2.0, 0.5, 0.8) }} e={{ olhos: "bolinha", boca: vv ? "sorriso" : "o", sob: "alta" }} s={s} vivo={vv} />
        <Ator k="davi" p={[SALVA9[0] - 0.75, 0, SALVA9[2] + 0.45]} r={1.9} pose={{ bracoD: s > tocaS - 0.3 ? -1.5 : -0.3, bracoE: -0.75, bracoEz: -0.4 }} e={{ olhos: "determinado", boca: "reta", sob: "alta" }} boch={0.8} s={s} vivo />
        <Ator k="bia" p={[VOVO9[0] - 0.65, 0, VOVO9[2] + 0.5]} r={1.6} pose={{ bracoD: s > tocaV - 0.3 ? -1.45 : -0.3, bracoE: -0.75, bracoEz: -0.4 }} e={{ olhos: "determinado", boca: "reta", sob: "alta" }} s={s} vivo />
      </>
    );
  },
  cam: (f) => {
    const s = sec(B9_T0, f);
    const u = smoother(B9_T0, 101.25, s);
    return { pos: [lerp(1.2, 2.2, u), 1.4, lerp(3.3, 3.0, u)], look: [lerp(2.4, 3.7, u), 1.05, -1.6], fov: 50 };
  },
};
// a corrente de gente na praia inteira, as bochechas enchendo em onda (grua)
const B10_T0 = 101.25;
const B10: Plano = {
  t0: B10_T0,
  nome: "corrente",
  mb: 1,
  cena: (f) => {
    const s = sec(B10_T0, f);
    tempoParado(s, 0, 1e9);
    TURBINA.ang = TB_PARA * 34;
    const ate = Math.round(lerp(8, CORRENTE.length, smooth(101.3, 103.5, s)));
    return (
      <>
        <CongeladoAtras s={s} />
        <Corrente s={s} ate={ate} boch={(i) => bochOnda(s, i)} />
        <Multidao n={30} seed={13} t={TB_PARA - B2_T0} area={[-30, 30, -14, 3]} modo="corre" foge={TORN} />
      </>
    );
  },
  cam: (f) => {
    const s = sec(B10_T0, f);
    const u = smoother(B10_T0, 106.95, s);
    const c = CORRENTE[3].p;
    return { pos: [lerp(c[0] - 2, -6, u), lerp(1.6, 16, u), lerp(c[2] + 4, 20, u)], look: [lerp(c[0] + 3, TORN[0] - 1, u), lerp(1.2, 3.5, u), lerp(c[2] - 2, TORN[2] + 2, u)], fov: lerp(52, 56, u) };
  },
};
// desceram cada carro, cada barraca, cada cachorro
const B11_T0 = 106.95;
const SURF11: V3 = [1.0, 0, 1.2];
const B11: Plano = {
  t0: B11_T0,
  nome: "descem",
  cena: (f) => {
    const s = sec(B11_T0, f);
    tempoParado(s, 0, 1e9);
    TURBINA.ang = TB_PARA * 34;
    const dc = smoother(107.2, 108.6, s);
    const dg = smoother(108.6, 109.9, s);
    const dcao = smoother(109.7, 110.9, s);
    const caoNoColo = dcao >= 1;
    return (
      <>
        <Praia t={TB_PARA} alvoSombra={[5, 0, 0]} tamSombra={14} barracas={false} />
        <Tornado base={TORN} tt={TB_PARA} escala={1} />
        <VentaniaAr s={TB_PARA} />
        <Levados tt={TB_PARA} s={TB_PARA} sem={caoNoColo ? ["cao"] : []} desce={{ carro: dc, gs1: dg, cao: dcao }} />
        <Ator k="salva" p={[2.0, 0, -0.4]} r={0.6} pose={{ bracoE: -2.7 + dc * 1.2, bracoD: -2.7 + dc * 1.2 }} e={{ olhos: "determinado", boca: "reta", sob: "alta" }} boch={bochOnda(s, 0)} s={s} vivo />
        <Ator k="banhista1" p={[5.0, 0, -0.3]} r={-0.6} pose={{ bracoE: -2.7 + dc * 1.2, bracoD: -2.7 + dc * 1.2 }} e={{ olhos: "determinado", boca: "reta", sob: "alta" }} boch={bochOnda(s, 3)} s={s} vivo />
        <Ator k="vovo" p={[TORN[0] - 2.4, 0, -2.6]} r={0.4} pose={{ bracoD: -2.4 + dg * 1.0, bracoE: -2.2 + dg * 1.0 }} e={{ olhos: "feliz", boca: "reta", sob: "alta" }} boch={bochOnda(s, 1)} s={s} vivo />
        <Ator
          k="surfista"
          p={SURF11}
          r={2.2}
          pose={{ bracoE: caoNoColo ? -1.2 : -2.6, bracoD: caoNoColo ? -1.2 : -2.6, bracoEz: caoNoColo ? -0.2 : 0.2, bracoDz: caoNoColo ? -0.2 : 0.2 }}
          e={{ olhos: caoNoColo ? "feliz" : "determinado", boca: caoNoColo ? "sorriso" : "reta", sob: "alta" }}
          boch={caoNoColo ? 0.4 : bochOnda(s, 7)}
          s={s}
          vivo
          naMao={
            caoNoColo ? (
              <group position={[-0.9, 0.3, 0.6]} rotation={[PI / 2 - 0.3, 0, 0]} scale={3.3}>
                <Cachorro abana={Math.sin(s * 22) * 0.5} />
              </group>
            ) : undefined
          }
        />
        <Ator k="davi" p={[-1.2, 0, 2.6]} r={0.9} pose={{ bracoE: -0.7, bracoEz: -0.3 }} e={{ olhos: "feliz", boca: "reta", sob: "alta" }} boch={0.8} s={s} vivo />
        <Ator k="bia" p={[-0.5, 0, 2.9]} r={0.9} pose={{ bracoD: -0.7, bracoDz: -0.3 }} e={{ olhos: "feliz", boca: "reta", sob: "alta" }} s={s} vivo />
      </>
    );
  },
  cam: (f) => {
    const s = sec(B11_T0, f);
    const u = smoother(B11_T0, 111.2, s);
    return { pos: [lerp(-4.5, -3.8, u), lerp(2.4, 2.0, u), lerp(8.0, 7.2, u)], look: [lerp(3.4, 3.0, u), lerp(2.2, 1.4, u), lerp(-1.4, -0.6, u)], fov: 56 };
  },
};
// viram as turbinas dela de trás pra frente
const B12_T0 = 111.2;
const VB12: V3 = [3.2, 0.25, -2.6];
const B12: Plano = {
  t0: B12_T0,
  nome: "vira-turbinas",
  cena: (f) => {
    const s = sec(B12_T0, f);
    tempoParado(s, 0, 1e9);
    TURBINA.ang = TB_PARA * 34;
    TURBINA.vira = smoother(W("n09", "virou"), W("n09", "frente"), s);
    const v = TURBINA.vira;
    return (
      <>
        <Praia t={TB_PARA} alvoSombra={VB12} tamSombra={8} barracas={false} />
        <Tornado base={TORN} tt={TB_PARA} escala={1} n={900} />
        <Ator k="ventania" p={VB12} r={-0.9} pose={{ pernaE: 0.3, pernaD: -0.2, bracoE: -2.4, bracoD: -2.5, bracoEz: 0.45, bracoDz: 0.45, tronco: 0.2 }} e={{ olhos: "determinado", boca: "sorriso", sob: "brava" }} />
        <Ator k="davi" p={[VB12[0] + 0.15, 0, VB12[2] + 1.0]} r={PI - 0.3} pose={{ bracoE: -2.3 - v * 0.2, bracoD: -2.1 + v * 0.3, bracoEz: 0.15, cabecaX: -0.35 }} e={{ olhos: "determinado", boca: "reta", sob: "alta" }} boch={0.8} s={s} vivo />
        <Ator k="bia" p={[VB12[0] + 1.0, 0, VB12[2] + 0.5]} r={-PI / 2 - 0.4} pose={{ bracoE: -2.6 + v * 0.3, bracoD: -2.5, cabecaX: -0.45 }} e={{ olhos: "determinado", boca: "reta", sob: "alta" }} s={s} vivo />
      </>
    );
  },
  cam: (f) => {
    const s = sec(B12_T0, f);
    const u = smoother(B12_T0, 113.8, s);
    return { pos: [VB12[0] + lerp(3.6, 3.2, u), 1.55, VB12[2] + lerp(3.4, 3.0, u)], look: [VB12[0] + 0.2, 1.1, VB12[2] + 0.1], fov: 48 };
  },
};
// "Aí todo mundo soltou o ar ao mesmo tempo." — a onda de cor volta do meio da corrente
const B13_T0 = 113.8;
const camB13 = (s: number): CamF => {
  const u = smoother(B13_T0, 116.5, s);
  return { pos: [lerp(-10, -12, u), lerp(9, 11, u), lerp(17, 19, u)], look: [TORN[0] - 2, lerp(2.5, 4, u), TORN[2] + 3], fov: 58 };
};
const B13: Plano = {
  t0: B13_T0,
  nome: "soltam-juntos",
  cena: (f) => {
    const s = sec(B13_T0, f);
    const c = camB13(s);
    tempoParado(s, 0, TB_SOLTA, [0.5, 0.5], 0.75, tela(c, CORRENTE[9].p));
    const tt = ttB(s);
    TURBINA.ang = tt * 34;
    TURBINA.vira = 1;
    const soltou = s > TB_SOLTA;
    return (
      <>
        <Praia t={tt} alvoSombra={[2, 0, -2]} tamSombra={26} barracas={false} />
        <Tornado base={TORN} tt={tt} escala={1} desfaz={smooth(TB_SOLTA + 0.4, 118.6, s) * 0.3} />
        <Ator k="ventania" p={VB12} r={-0.9} pose={{ pernaE: 0.3, pernaD: -0.2, bracoE: -2.4, bracoD: -2.5, bracoEz: 0.45, bracoDz: 0.45, tronco: 0.2 }} e={{ olhos: soltou ? "bolinha" : "determinado", boca: soltou ? "o" : "sorriso", sob: soltou ? "alta" : "brava" }} s={s} />
        <Corrente s={s} boch={(i) => (soltou ? prende(s, 0, TB_SOLTA + i * 0.01, 0.9) : 0.9)} vivo={!soltou} />
        <Ator k="davi" p={[CORRENTE[8].p[0] + 0.7, 0, CORRENTE[8].p[2] + 0.6]} r={CORRENTE[8].r} pose={MAOS_DADAS} e={{ olhos: "determinado", boca: soltou ? "o" : "reta", sob: "alta" }} boch={prende(s, 0, TB_SOLTA, 0.9)} s={s} vivo={!soltou} />
        <Ator k="bia" p={[CORRENTE[9].p[0] + 0.7, 0, CORRENTE[9].p[2] + 0.6]} r={CORRENTE[9].r} pose={MAOS_DADAS} e={{ olhos: "determinado", boca: soltou ? "o" : "reta", sob: "alta" }} boch={prende(s, 0, TB_SOLTA, 0.9)} s={s} vivo={!soltou} />
      </>
    );
  },
  cam: (f) => camB13(sec(B13_T0, f)),
};
// "O tornado se desfez em brisa."
const B14_T0 = 116.5;
const B14: Plano = {
  t0: B14_T0,
  nome: "brisa",
  cena: (f) => {
    const s = sec(B14_T0, f);
    const tt = ttB(s);
    TURBINA.ang = tt * 34;
    TURBINA.vira = 1;
    const dz = smooth(116.4, 118.6, s);
    return (
      <>
        <Praia t={tt} alvoSombra={[0, 0, 0]} tamSombra={20} barracas={false} vento={0.3} />
        <Tornado base={TORN} tt={tt} escala={1} desfaz={0.3 + dz * 0.7} op={1 - dz * 0.6} />
        <Corrente s={s} aplaude={false} />
        <Vento c={[TORN[0] - 6, 1, TORN[2] + 6]} tam={[20, 6, 10]} t={s * 0.4} n={24} op={0.25} vel={6} dir={0.6} />
      </>
    );
  },
  cam: (f) => {
    const s = sec(B14_T0, f);
    const u = smoother(B14_T0, 118.8, s);
    return { pos: [CORRENTE[6].p[0] - 2.5, lerp(1.8, 1.5, u), CORRENTE[6].p[2] + 6.5], look: [TORN[0] - 2, lerp(9, 4, u), TORN[2]], fov: 60 };
  },
};
// a Ventania sai voando com o próprio vento (de costas, girando, rumo ao mar)
const B15_T0 = 118.8;
const ventVoo = (s: number): V3 => {
  const u = clamp((s - 118.9) / 2.6);
  return [VB12[0] - u * 6, VB12[1] + Math.sin(u * PI) * 9 + u * 2, VB12[2] - u * 46];
};
const B15: Plano = {
  t0: B15_T0,
  nome: "ventania-voa",
  mb: 1,
  cena: (f) => {
    const s = sec(B15_T0, f);
    TURBINA.ang = s * 60;
    TURBINA.vira = 1;
    const p = ventVoo(s);
    return (
      <>
        <Praia t={s} alvoSombra={[0, 0, -10]} tamSombra={30} barracas={false} />
        <Ator k="ventania" p={p} r={-0.9 + s * 4} pose={{ pitch: -0.9, pernaE: -0.6, pernaD: 0.4, bracoE: -2.8, bracoD: -2.6, bracoEz: 0.6, bracoDz: 0.6 }} e={{ olhos: "bolinha", boca: "aberta", sob: "alta" }} s={s} />
        <Vento c={[p[0], p[1], p[2] + 3]} tam={[3, 3, 8]} t={s} n={24} op={0.5} vel={14} dir={PI / 2} seed={6} />
      </>
    );
  },
  cam: (f) => {
    const s = sec(B15_T0, f);
    const p = ventVoo(s);
    return { pos: [VB12[0] + 6, 2.5, VB12[2] + 10], look: [p[0], p[1] + 0.8, p[2]], fov: lerp(40, 22, smooth(B15_T0, 121.6, s)) };
  },
};
// direto pra rede de um barco de pesca
const B16_T0 = 121.6;
const BARCO: V3 = [-2, -0.3, -52];
const B16: Plano = {
  t0: B16_T0,
  nome: "rede",
  cena: (f) => {
    const s = sec(B16_T0, f);
    TURBINA.ang = s * 20;
    TURBINA.vira = 1;
    const cai = clamp((s - 121.65) / 0.75);
    const rede: V3 = [BARCO[0] + 3.1, BARCO[1] + 5.1 - 1.0, BARCO[2]];
    const pv: V3 = cai < 1 ? mix3([BARCO[0] + 9, 9, BARCO[2] + 12], rede, cai * cai) : [rede[0], rede[1] - 0.5 + smooth(122.5, 123.6, s) * 0.6, rede[2]];
    return (
      <>
        <Praia t={s} preset="dia" alvoSombra={BARCO} tamSombra={10} barracas={false} />
        <group position={BARCO} rotation={[0, 0.3, 0]}>
          <Barco rede={cai >= 1 ? 0.4 : 0} balanco={Math.sin(s * 1.5)} />
          <Ator k="pescador" p={[-2.8, 1.18, 0.4]} r={1.2} pose={{ bracoE: -1.6, bracoD: s > 122.6 ? -2.4 : -1.4 }} e={{ olhos: s > 122.6 ? "feliz" : "bolinha", boca: s > 122.6 ? "aberta" : "o", sob: "alta" }} s={s} />
          <Ator k="pescador" p={[-0.4, 1.18, -0.5]} r={1.6} pose={{ bracoE: -2.2, bracoD: -2.4 }} e={{ olhos: s > 122.8 ? "feliz" : "bolinha", boca: s > 122.8 ? "sorriso" : "o", sob: "alta" }} escala={0.95} s={s + 1} />
        </group>
        <Ator k="ventania" p={[pv[0], pv[1] - 1.3, pv[2]]} r={cai < 1 ? s * 5 : 0.6} pose={cai < 1 ? { pitch: -0.9, bracoE: -2.8, bracoD: -2.6, bracoEz: 0.6, bracoDz: 0.6 } : { ...SENTADO, bracoE: -1.0, bracoD: -2.5, bracoEz: 0.6, cabecaZ: 0.3 }} e={{ olhos: cai < 1 ? "bolinha" : "fechado", boca: cai < 1 ? "aberta" : "tremida", sob: "triste" }} s={s} />
      </>
    );
  },
  cam: (f) => {
    const s = sec(B16_T0, f);
    const u = smoother(B16_T0, 123.8, s);
    return { pos: [BARCO[0] + lerp(10, 8.5, u), lerp(3.4, 3.0, u), BARCO[2] + lerp(11, 9.5, u)], look: [BARCO[0] + 2.5, lerp(5, 3.5, u), BARCO[2]], fov: 46 };
  },
};
// a praia inteira aplaudiu
const B17_T0 = 123.8;
const B17: Plano = {
  t0: B17_T0,
  nome: "aplausos",
  cena: (f) => {
    const s = sec(B17_T0, f);
    return (
      <>
        <Praia t={s} alvoSombra={[2, 0, 0]} tamSombra={18} barracas={false} />
        <Multidao n={46} seed={21} t={s} area={[-18, 22, -10, 3]} modo="aplaude" />
        <Corrente s={s} aplaude />
        <Ator k="davi" p={[3.2, 0, 4.2]} r={0.3} pose={{ bracoE: -2.7, bracoD: -2.7, bracoEz: 0.3, bracoDz: 0.3 }} e={{ olhos: "feliz", boca: "aberta", sob: "alta" }} bob={Math.abs(Math.sin(s * 8)) * 0.08} s={s} />
        <Ator k="bia" p={[4.0, 0, 4.0]} r={-0.2} pose={{ bracoE: -2.8, bracoD: -2.8, bracoEz: 0.35, bracoDz: 0.35 }} e={{ olhos: "feliz", boca: "aberta", sob: "alta" }} bob={Math.abs(Math.sin(s * 8 + 1)) * 0.1} s={s} />
      </>
    );
  },
  cam: (f) => {
    const s = sec(B17_T0, f);
    const u = smoother(B17_T0, 125.9, s);
    return { pos: [lerp(3.4, 3.8, u), 1.25, lerp(8.4, 7.8, u)], look: [lerp(3.6, 4.0, u), 1.5, -2], fov: 56 };
  },
};
// "Não um herói. Todo mundo." — a câmera passa pela corrente
const B18_T0 = 125.9;
const B18: Plano = {
  t0: B18_T0,
  nome: "todo-mundo",
  mb: 1,
  cena: (f) => {
    const s = sec(B18_T0, f);
    const aponta = smooth(W("n10", "Todo") - 0.2, W("n10", "Todo") + 0.2, s);
    return (
      <>
        <Praia t={s} alvoSombra={[4, 0, 0]} tamSombra={18} barracas={false} />
        <Corrente s={s} aplaude />
        <Ator k="davi" p={[3.2, 0, 4.2]} r={PI + 0.3 - aponta * 0.6} pose={{ bracoD: lerp(-0.3, -1.6, aponta), bracoDz: aponta * 0.6, bracoE: -0.2 }} e={{ olhos: "feliz", boca: "sorriso", sob: "alta" }} s={s} />
        <Ator k="bia" p={[4.0, 0, 4.0]} r={PI - 0.2} pose={{ bracoE: -1.3 + Math.sin(s * 16) * 0.25, bracoD: -1.3 - Math.sin(s * 16) * 0.25, bracoEz: -0.3, bracoDz: -0.3 }} e={{ olhos: "feliz", boca: "aberta", sob: "alta" }} s={s} />
      </>
    );
  },
  cam: (f) => {
    const s = sec(B18_T0, f);
    const u = smoother(B18_T0, 127.9, s);
    const a = CORRENTE[4].p,
      b = CORRENTE[13].p;
    const alvo = mix3(a, b, u);
    return { pos: [alvo[0], 1.5, alvo[2] - 4.2], look: [alvo[0], 1.2, alvo[2]], fov: 50 };
  },
};
// pôr do sol: todo mundo de mãos dadas na beira do mar; Davi e Bia sentados na areia
const B19_T0 = 127.9;
const B19: Plano = {
  t0: B19_T0,
  nome: "por-do-sol",
  cena: (f) => {
    const s = sec(B19_T0, f);
    return (
      <>
        <Praia t={s} preset="dourado" alvoSombra={[0, 0, -8]} tamSombra={24} barracas={false} />
        {CORRENTE.map((c, i) => (
          <Ator key={i} k={c.k} p={[-14 + i * 1.55, 0, -14.5]} r={PI} pose={MAOS_DADAS} e={{ olhos: "feliz", boca: "sorriso", sob: "normal" }} s={s + i} />
        ))}
        <Ator k="davi" p={[-0.5, ySentado(0.0, 0.94) + 0.04, -4]} r={PI} pose={{ ...SENTADO, bracoE: 0.3, bracoD: 0.3, cabecaY: s > 129.6 ? -0.4 : 0 }} e={{ olhos: "feliz", boca: "sorriso", sob: "normal" }} s={s} />
        <Ator k="bia" p={[0.25, ySentado(0.0, 0.8) + 0.04, -4]} r={PI} pose={{ ...SENTADO, bracoE: 0.3, bracoD: 0.3, cabecaY: s > 129.6 ? 0.4 : 0, cabecaZ: s > 129.8 ? 0.2 : 0 }} e={{ olhos: "feliz", boca: "sorriso", sob: "normal" }} s={s} />
      </>
    );
  },
  cam: (f) => {
    const s = sec(B19_T0, f);
    const u = smoother(B19_T0, 131.7, s);
    return { pos: [lerp(-0.1, 0, u), lerp(1.0, 1.6, u), lerp(-1.6, 1.4, u)], look: [0, lerp(0.9, 1.6, u), -20], fov: 54 };
  },
};

// ===================== O GIBI NOVO =====================
const B20_T0 = 131.7;
const BIA_MESA: V3 = [0.9, 0, -0.35];
const Gibi: React.FC = () => {
  const mat = useMemo(() => new THREE.MeshStandardMaterial({ map: gibiTex(), roughness: 0.8 }), []);
  return (
    <group>
      <mesh material={mat}>
        <planeGeometry args={[0.32, 0.45]} />
      </mesh>
      <mesh position={[0, 0, -0.004]}>
        <planeGeometry args={[0.32, 0.45]} />
        <meshStandardMaterial color="#f4f2ec" />
      </mesh>
    </group>
  );
};
const B20: Plano = {
  t0: B20_T0,
  nome: "gibi-novo",
  cena: (f) => {
    const s = sec(B20_T0, f);
    const entrega = smooth(133.2, 133.9, s);
    return (
      <>
        <Sala t={s} papeis />
        <Ator k="bia" p={[BIA_MESA[0], -0.3, BIA_MESA[2] - 0.2]} r={0.1} pose={{ pernaE: -1.4, pernaD: -1.4, bracoD: lerp(-1.3, -1.6, entrega) + (entrega < 0.1 ? Math.sin(s * 12) * 0.08 : 0), bracoE: -1.1, cabecaX: lerp(0.45, -0.1, entrega) }} e={{ olhos: entrega > 0.5 ? "feliz" : "baixo", boca: "sorriso", sob: "alta" }} s={s} />
        <group position={mix3([BIA_MESA[0] + 0.05, 0.41, BIA_MESA[2] + 0.45], [BIA_MESA[0] + 0.15, 0.85, BIA_MESA[2] + 0.75], entrega)} rotation={[lerp(-PI / 2, -0.25, entrega), 0, lerp(0.2, 0, entrega)]}>
          <Gibi />
        </group>
      </>
    );
  },
  cam: (f) => {
    const s = sec(B20_T0, f);
    const u = smoother(B20_T0, 134.2, s);
    return { pos: [BIA_MESA[0] + lerp(-0.6, -0.4, u), lerp(1.15, 1.0, u), BIA_MESA[2] + lerp(1.9, 1.6, u)], look: [BIA_MESA[0] + 0.05, lerp(0.55, 0.75, u), BIA_MESA[2] + 0.3], fov: 46 };
  },
};
// a capa: Os Heróis de Sete Segundos, com a praia inteira desenhada
const B21_T0 = 134.2;
const GIBI21: V3 = [0, 1.0, 0];
const B21: Plano = {
  t0: B21_T0,
  nome: "capa-gibi",
  cena: (f) => {
    const s = sec(B21_T0, f);
    return (
      <>
        <Sala t={s} papeis={false} />
        <group position={GIBI21} rotation={[-0.12, 0.06 + Math.sin(s * 0.8) * 0.02, 0.02]}>
          <Gibi />
          {[-1, 1].map((k) => (
            <mesh key={k} position={[k * 0.17, -0.05, 0.02]} scale={[0.05, 0.12, 0.05]}>
              <sphereGeometry args={[1, 10, 8]} />
              <meshStandardMaterial color="#c98a5e" roughness={0.6} />
            </mesh>
          ))}
        </group>
      </>
    );
  },
  cam: (f) => {
    const s = sec(B21_T0, f);
    const u = smoother(B21_T0, 138.6, s);
    return { pos: [GIBI21[0] + lerp(0.05, 0.0, u), GIBI21[1] + lerp(0.05, 0.02, u), GIBI21[2] + lerp(0.95, 0.62, u)], look: [GIBI21[0], GIBI21[1] - 0.005, 0], fov: 44 };
  },
};

// ===================== O ESPIRRO =====================
const BIA_COZ: V3 = [-0.15, ySentado(0.47, 0.8), COZINHA.mesa[2] - 0.68];
const DAVI_COZ: V3 = [0.95, 0, COZINHA.mesa[2] - 0.2];
const MAE_COZ: V3 = [-1.7, 0, COZINHA.balcao + 0.55];
const T_ATCHIM = C("b2").ini + 0.25;
const TK_PARA = T_ATCHIM + 0.12;
const TIGELA: V3 = [0.55, 0.77, COZINHA.mesa[2] - 0.05];
const Cozinha: React.FC<{ s: number; parado: boolean; vivoDavi?: boolean }> = ({ s, parado }) => {
  const tw = parado ? Math.min(s, TK_PARA) : s;
  const despeja = clamp((tw - 139.4) / 1.6);
  const leite: V3 = [DAVI_COZ[0] - 0.42, 1.1, DAVI_COZ[2] - 0.05];
  return (
    <>
      <Cozinha3 t={s} />
      <group position={[-0.7, 0, COZINHA.mesa[2] - 0.75]} rotation={[0, 0, 0]}>
        <Cadeira />
      </group>
      <group position={[COZINHA.mesa[0] - 0.15, 0.77, COZINHA.mesa[2] - 0.12]}>
        <Tigela />
      </group>
      <group position={TIGELA}>
        <Tigela />
      </group>
      <Ator k="mae" p={MAE_COZ} r={PI + 0.5} pose={{ bracoD: -1.2, bracoE: -0.9, cabecaX: 0.3 }} e={{ olhos: "baixo", boca: "sorriso", sob: "normal" }} s={tw} />
      <Ator
        k="daviCasa"
        p={DAVI_COZ}
        r={-PI / 2 + 0.25}
        pose={{ bracoD: -1.25, bracoE: -0.2, cabecaX: -0.2 }}
        e={{ olhos: "fechado", boca: tw > 139.9 ? "aberta" : "reta", sob: "normal" }}
        s={tw}
        naMao={
          <group rotation={[1.25, 0, 0]} scale={1 / 0.282}>
            <group position={[0, 0.02, 0.05]} rotation={[0, 0, despeja > 0 ? 1.9 : 0.2]}>
              <CaixaLeite />
            </group>
          </group>
        }
      />
      {despeja > 0 && (
        <group position={[leite[0] + 0.12, leite[1] - 0.05, leite[2] + 0.06]}>
          <JatoLeite L={0.28} />
        </group>
      )}
    </>
  );
};
const B22_T0 = 138.6;
const camB22 = (s: number): CamF => {
  const h = cabeca(BIA_COZ, "bia");
  const u = smoother(B22_T0, 141.25, s);
  return { pos: [h[0] + lerp(0.6, 0.35, u), h[1] + 0.12, h[2] + lerp(2.4, 1.6, u)], look: [h[0] + lerp(0.4, 0.1, u), h[1] - 0.2, h[2]], fov: 48 };
};
const B22: Plano = {
  t0: B22_T0,
  nome: "espirro",
  cena: (f) => {
    const s = sec(B22_T0, f);
    const c = camB22(s);
    if (s > TK_PARA) tempoParado(s, TK_PARA, 1e9, tela(c, cabeca(BIA_COZ, "bia")), 0.5);
    const puxa = smooth(T_ATCHIM - 0.7, T_ATCHIM - 0.05, s);
    const atchim = s > T_ATCHIM;
    return (
      <>
        <Cozinha s={s} parado={s > TK_PARA} />
        <Ator k="bia" p={BIA_COZ} r={0} pose={{ ...SENTADO, cabecaX: atchim ? 0.35 : -0.3 * puxa, tronco: atchim ? 0.2 : -0.1 * puxa, bracoD: -1.25, bracoE: -1.1 }} e={{ olhos: atchim ? "fechado" : puxa > 0.3 ? "semi" : "normal", boca: atchim ? "aberta" : puxa > 0.3 ? "o" : "sorriso", sob: puxa > 0.2 ? "alta" : "normal" }} s={s} vivo />
        {atchim && <Gotinhas c={add(cabeca(BIA_COZ, "bia"), [0, -0.12, 0.35])} n={18} raio={0.28} seed={3} />}
      </>
    );
  },
  cam: (f) => camB22(sec(B22_T0, f)),
};
// "e o mundo parou." — o leite parado no ar, a mãe parada, os cereais no ar; a Bia colorida olha em volta
const B23_T0 = 141.25;
const B23: Plano = {
  t0: B23_T0,
  nome: "cozinha-parada",
  cena: (f) => {
    const s = sec(B23_T0, f);
    tempoParado(s, 0, 1e9);
    const olha = Math.sin((s - B23_T0) * 3);
    return (
      <>
        <Cozinha s={s} parado />
        <Gotinhas c={add(cabeca(BIA_COZ, "bia"), [0, -0.12, 0.4])} n={18} raio={0.3} seed={3} />
        <Gotinhas c={[TIGELA[0], TIGELA[1] + 0.2, TIGELA[2]]} n={10} raio={0.15} seed={5} cor="#e8a83a" tam={0.018} />
        <Ator k="bia" p={BIA_COZ} r={0} pose={{ ...SENTADO, bracoD: -1.25, bracoE: -1.1, cabecaY: olha * 0.55 }} e={{ olhos: "bolinha", boca: "o", sob: "alta", olharX: olha * 0.5 }} s={s} vivo />
      </>
    );
  },
  cam: (f) => {
    const s = sec(B23_T0, f);
    const u = smoother(B23_T0, 142.6, s);
    return { pos: [lerp(-1.8, -1.6, u), 1.45, lerp(2.5, 2.2, u)], look: [0.25, 0.95, COZINHA.mesa[2] - 0.25], fov: 54 };
  },
};
// "Só que eu não tava encostado nela." — o Davi congelado no meio do bocejo
const B24_T0 = 142.6;
const B24: Plano = {
  t0: B24_T0,
  nome: "davi-congelado",
  cena: (f) => {
    const s = sec(B24_T0, f);
    tempoParado(s, 0, 1e9);
    const vira = smooth(143.6, 144.1, s);
    return (
      <>
        <Cozinha s={s} parado />
        <Gotinhas c={[TIGELA[0], TIGELA[1] + 0.2, TIGELA[2]]} n={10} raio={0.15} seed={5} cor="#e8a83a" tam={0.018} />
        <Ator k="bia" p={BIA_COZ} r={0} pose={{ ...SENTADO, bracoD: -1.25, bracoE: -1.1, cabecaY: lerp(0.7, 0.0, vira) }} e={{ olhos: vira > 0.5 ? "semi" : "bolinha", boca: vira > 0.5 ? "sorriso" : "o", sob: "alta", olharX: lerp(0.6, 0, vira) }} s={s} vivo />
      </>
    );
  },
  cam: (f) => {
    const s = sec(B24_T0, f);
    const u = smoother(B24_T0, 144.9, s);
    const h = cabeca(DAVI_COZ, "davi");
    const b = cabeca(BIA_COZ, "bia");
    return { pos: [lerp(h[0] - 1.4, b[0] - 0.2, u), lerp(h[1] + 0.05, b[1] + 0.1, u), lerp(h[2] + 0.9, b[2] + 1.7, u)], look: mix3([h[0], h[1] - 0.15, h[2]], [b[0], b[1] - 0.1, b[2]], u), fov: 44 };
  },
};
// a pergunta final: a Bia olha pra câmera, bochechas cheias, e pisca
const B25_T0 = 144.9;
const T_PRETO = Math.min(TOTAL - 0.25, W("n13", "comenta") + 1.0);
const B25: Plano = {
  t0: B25_T0,
  nome: "pergunta",
  cena: (f) => {
    const s = sec(B25_T0, f);
    tempoParado(s, 0, 1e9);
    const pisca = s > W("n13", "comenta") - 0.05 && s < W("n13", "comenta") + 0.45;
    return (
      <>
        <Cozinha s={s} parado />
        <Gotinhas c={[TIGELA[0], TIGELA[1] + 0.2, TIGELA[2]]} n={10} raio={0.15} seed={5} cor="#e8a83a" tam={0.018} />
        <Ator k="bia" p={BIA_COZ} r={0} pose={{ ...SENTADO, bracoD: -1.25, bracoE: -1.1, cabecaX: -0.05 }} e={{ olhos: "normal", boca: "reta", sob: "alta", pisca }} boch={prende(s, W("n13", "voce") - 0.1, 99, 0.85)} s={s} vivo />
        <Bolhas c={add(cabeca(BIA_COZ, "bia"), [0, 0.52, 0])} resta={7 - ((s - B25_T0) / (T_PRETO - B25_T0)) * 7} op={smooth(B25_T0 + 0.3, B25_T0 + 0.6, s)} tam={0.75} />
      </>
    );
  },
  cam: (f) => {
    const s = sec(B25_T0, f);
    const u = smoother(B25_T0, T_PRETO, s);
    const h = cabeca(BIA_COZ, "bia");
    return { pos: [h[0] + 0.05, h[1] + 0.06, h[2] + lerp(1.45, 0.85, u)], look: [h[0], h[1] + 0.05, h[2]], fov: 40 };
  },
};
// corte seco para o preto
const B26: Plano = {
  t0: T_PRETO,
  nome: "preto",
  cena: () => <color attach="background" args={["#000000"]} />,
  cam: () => ({ pos: [0, 0, 5], look: [0, 0, 0], fov: 40 }),
};

export const PLANOS_B: Plano[] = [B1, B2, B3, B4, B5, B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26];
void canvasTex;
void orbita;
void fala;
void PRAIA;
void TORNADO;
void lerp;
