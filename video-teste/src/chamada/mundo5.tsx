// Linha do tempo do mundo do filme 5: em qualquer segundo s, onde está cada um, como está a sala, o quadro,
// os nomes escritos e o Apagador. Os planos só escolhem a câmera (e um ou outro detalhe).
import * as THREE from "three";
import React from "react";
import { Ator, AtorProps, W, V3, Pose, Expr, clamp, lerp, smooth, smoother, mix3, fala, chaves, rng } from "./kit5";
import { PI, add } from "./cams5";
import { Sala5, SalaP, Clima, DIA, APAGADA, ASSOMBRADA, TERROR, mixClima, posAluno, Carteira, CADEIRA_CAIO, QD, S5, PORTA, CORES_GIZ, Quadro5 } from "./sala";
import { Apagador, ApagadorP } from "./apagador";
import { Escrita, Estouro, Some, Giz, Graos, sorteio } from "./giz";
import { Mochila, TURMA } from "./elenco5";
import { canvasTex } from "../bussola/lib/tex";

export const T = {
  vira1: 3.45,
  cala: W("n02", "ninguém"),
  presente: 18.3,
  giz: 19.95,
  arrasta: W("n03", "arrastou") - 0.15,
  apaga: 28.28,
  volta: W("n04", "voltou"),
  onda: W("n05", "quadro") - 0.1,
  racha: W("n05", "Rachou"),
  boca: W("n05", "virou") - 0.1,
  sai: W("n05", "dentro") + 0.2,
  nome: W("n05", "Apagador"),
  toca: W("n05", "primeira"),
  busca: W("n06", "veio"),
  corre: W("n06", "Todo"),
  fica: W("n06", "Eu"),
  pega: W("n06", "Peguei"),
  esc1: 66.75,
  ap1: W("n06", "apagou") - 0.12,
  esc2: W("n06", "Escrevi"),
  ap2: W("n06", "apagou", 2) - 0.1,
  malu: W("n07", "Malu"),
  prof: W("n07", "professor"),
  turma: W("n07", "turma"),
  engasga: W("n07", "engasgou"),
  incha: W("n07", "inchou"),
  explode: W("n07", "explodiu"),
  voltam: W("n08", "alunos"),
  carne: W("n08", "voltou") - 0.3,
  sexta: W("n08", "Até") - 0.03,
  fim: 104.45,
};
export const INF = 1e9;
export const quem = (i: number) => (i === 5 ? "teo" : i === 6 ? "malu" : `al${i < 5 ? i : i - 2}`);
export const YS = -0.09;
export const assento = (i: number): V3 => {
  const q = posAluno(i);
  return [q[0], YS, q[2]];
};
export const cabSent = (i: number): V3 => add(posAluno(i), [0, 1.2, 0]);
export const TEO_S = assento(5);
export const MALU_S = assento(6);
export const SENTADO: Pose = { pernaE: -PI / 2, pernaD: -PI / 2, bracoE: -1.12, bracoD: -1.08 };
export const SUSTO: Partial<Expr> = { olhos: "bolinha", boca: "o", sob: "alta" };
export const MEDO: Partial<Expr> = { olhos: "bolinha", boca: "tremida", sob: "triste", suor: true };
export const FELIZ: Partial<Expr> = { olhos: "feliz", boca: "aberta", sob: "alta" };
export const olhaPara = (p: V3, r: number, alvo: V3, max = 1.25): number => {
  let a = Math.atan2(alvo[0] - p[0], alvo[2] - p[2]) - r;
  while (a > PI) a -= 2 * PI;
  while (a < -PI) a += 2 * PI;
  return clamp(a, -max, max);
};
const fr = (v: number) => v - Math.floor(v);
// caminhada por pontos com velocidade constante: posição, direção e fase da perna
export function trilha(pts: V3[], u: number): { p: V3; r: number } {
  const L = pts.slice(1).map((q, i) => Math.hypot(q[0] - pts[i][0], q[2] - pts[i][2]));
  const tot = L.reduce((a, b) => a + b, 0);
  let d = clamp(u) * tot;
  for (let i = 0; i < L.length; i++) {
    if (d <= L[i] || i === L.length - 1) return { p: mix3(pts[i], pts[i + 1], L[i] ? Math.min(1, d / L[i]) : 0), r: Math.atan2(pts[i + 1][0] - pts[i][0], pts[i + 1][2] - pts[i][2]) };
    d -= L[i];
  }
  return { p: pts[pts.length - 1], r: 0 };
}
export const corre = (s: number, i = 0): Pose => {
  const a = Math.sin(s * 17 + i * 1.7);
  return { pernaE: a * 0.95, pernaD: -a * 0.95, bracoE: -a * 1.1 - 0.3, bracoD: a * 1.1 - 0.3, pitch: 0.16 };
};

// ---------- carteira do Caio ----------
export const velhaEm = (s: number): { p: V3; r: number } => {
  if (s < T.arrasta || s >= T.fim) return { p: CADEIRA_CAIO, r: 0 };
  const u = smooth(T.arrasta, T.arrasta + 0.85, s);
  const tr = u > 0 && u < 1 ? Math.sin(s * 90) * 0.012 : 0;
  return { p: [0.05 * u + tr, 0, lerp(CADEIRA_CAIO[2], 3.35, u)], r: 0.1 * u + tr };
};
// ---------- clima ----------
export const climaEm = (s: number): Clima => {
  if (s < T.apaga) return s > 19.6 ? mixClima(DIA, { ...DIA, sol: 0.72, lamp: 0.4 }, smooth(19.6, 21, s)) : DIA;
  if (s < T.volta) return mixClima({ ...DIA, sol: 0.55 }, APAGADA, smooth(T.apaga, T.apaga + 0.6, s));
  if (s < T.explode) {
    const fl = s < T.volta + 0.5 ? (Math.sin(s * 61) > -0.2 ? 1 : 0.12) : Math.sin(s * 23) + Math.sin(s * 37) > 1.75 ? 0.25 : 1;
    const c = mixClima(ASSOMBRADA, TERROR, smooth(T.onda, T.boca + 0.6, s));
    return { ...c, lamp: c.lamp * fl, magia: c.magia * (0.85 + 0.15 * Math.sin(s * 9)) };
  }
  return mixClima({ ...DIA, sol: 1.15, lamp: 0.7 }, DIA, smooth(T.explode, T.explode + 2, s));
};
const lampadasEm = (s: number): [number, number, number, number] | undefined =>
  s >= T.apaga - 0.1 && s < T.volta ? ([0, 1, 2, 3].map((i) => (s < T.apaga + i * 0.2 ? 0.55 : s < T.apaga + i * 0.2 + 0.05 ? 1.2 : 0)) as [number, number, number, number]) : undefined;
export const quadroEm = (s: number): Quadro5 => {
  if (s < T.onda || s >= T.sexta) return {};
  if (s >= 65) return { racha: 1, cicatriz: 1 };
  return {
    onda: smooth(T.onda, T.onda + 0.5, s) * (1 - smooth(T.sai + 0.4, 47, s)),
    racha: smoother(T.racha, T.boca, s),
    abre: smooth(T.boca, T.boca + 0.6, s) * (0.86 + 0.06 * Math.sin(s * 7)) * (1 - smooth(47.6, 49.4, s) * 0.8),
  };
};

// ---------- Apagador ----------
type Mon = { p: V3; r: number; k: number; a: ApagadorP };
export const monstroEm = (s: number): Mon | null => {
  if (s < T.sai - 0.45 || s >= T.explode + 0.04) return null;
  const sai = smoother(T.sai, T.sai + 1.05, s);
  let z = lerp(-6.1, -3.2, sai),
    x = -0.15,
    y = lerp(-0.1, 0, sai);
  const av = smoother(T.busca, T.busca + 1.3, s);
  z = lerp(z, -1.55, av);
  let r = 0;
  if (s > 67) r = lerp(0, PI, smoother(68.15, T.ap1 + 0.05, s));
  if (s > 74) r = chaves(s, [[74.2, PI], [74.9, PI * 1.9], [76.0, PI * 2], [76.6, PI * 2.45], [77.3, PI * 2.45], [77.8, PI * 1.6], [78.4, PI * 1.6], [78.9, PI * 1.02], [79.7, PI * 1.02], [80.3, PI * 1.9], [80.9, PI * 2]]);
  const k = lerp(0.72, 1.06, sai);
  const p: V3 = [x, y, z];
  const loc = (w: V3): V3 => {
    const dx = (w[0] - p[0]) / k,
      dy = (w[1] - p[1]) / k,
      dz = (w[2] - p[2]) / k;
    const c = Math.cos(r),
      q = Math.sin(r);
    return [dx * c - dz * q, dy, dx * q + dz * c];
  };
  const idle = (l: number): V3 => [l * (1.42 + 0.08 * Math.sin(s * 1.7 + l)), 0.85 + 0.1 * Math.sin(s * 2.1 + l * 2), 0.75];
  const A: ApagadorP = { t: s, boca: 0.16 + 0.06 * Math.sin(s * 3), dobraE: 0.55, dobraD: 0.55, maoE: idle(-1), maoD: idle(1) };
  if (s < T.sai + 1.0) {
    // agarra a borda da boca e se puxa para fora
    const g = smooth(T.sai - 0.4, T.sai - 0.1, s);
    const solta = smooth(T.sai + 0.55, T.sai + 1.0, s);
    const h = (l: number): V3 => {
      const borda: V3 = [l * 1.25, 1.42, -4.02 - (1 - g) * 1.6];
      return mix3(loc(borda), idle(l), solta);
    };
    A.maoE = h(-1);
    A.maoD = h(1);
    if (solta < 0.5) A.rotE = A.rotD = [-1.0, PI, 0];
    A.dobraE = A.dobraD = lerp(0.1, 0.95, g);
    A.semPo = s < T.sai + 0.2;
    A.boca = 0.5;
  } else if (s < T.toca - 0.4) {
    const ruge = smooth(T.nome - 0.2, T.nome + 0.15, s) * (1 - smooth(46.9, 47.5, s));
    A.maoE = mix3(idle(-1), [-1.75, 2.35, 0.7], ruge);
    A.maoD = mix3(idle(1), [1.75, 2.35, 0.7], ruge);
    if (ruge > 0.5) A.rotE = [0.1, 0, PI - 0.35];
    if (ruge > 0.5) A.rotD = [0.1, 0, PI + 0.35];
    A.boca = Math.max(A.boca!, ruge * (0.95 + 0.05 * Math.sin(s * 40)));
    A.tomba = Math.sin(s * 28) * 0.03 * ruge;
    if (s > 47.6 && s < 48.9) A.boca = 0.35 + 0.6 * smooth(48.0, 48.45, s);
    if (s > 48.8) {
      const m = smooth(48.8, 49.05, s);
      A.maoD = mix3(idle(1), [0.7, 1.75, 1.55], m);
      A.rotD = [0.12, -0.15, PI];
      A.dobraD = 0.15 + 0.5 * Math.max(0, Math.sin((s - 49) * 7));
    }
  } else if (s < 54.9) {
    // passa o apagador na primeira fileira, da esquerda para a direita
    const u = smoother(T.toca + 0.2, 52.62, s);
    const chega = smooth(T.toca - 0.4, T.toca + 0.1, s);
    const v = smoother(54.05, 54.45, s);
    const xw = s < 53.6 ? lerp(-3.0, 1.35, u) : lerp(1.35, 2.35, v);
    const w: V3 = [xw, 1.15 + 0.12 * Math.sin(s * 14), -1.5];
    A.maoD = mix3(idle(1), loc(w), chega);
    A.rotD = [0.15, 0, Math.sin(s * 14) * 0.2];
    A.dobraD = 0.15;
    A.sujaD = u;
    A.boca = 0.3;
    A.olha = [clamp((xw - x) * 0.25, -0.5, 0.5), 0.28];
  } else if (s < T.busca) {
    A.olha = [0.05 * Math.sin(s * 1.5), lerp(0.1, 0.16, Math.sin(s))];
    const f = fala(s, ["m1"], "nenhuma");
    A.boca = s > 57.35 && s < 60.05 ? (f === "aberta" ? 0.8 : f === "o" ? 0.5 : 0.22) : 0.15;
    A.tomba = 0.16 * smooth(56.2, 57, s);
  } else if (s < 67) {
    const m = smooth(T.busca, T.busca + 0.7, s);
    A.maoD = mix3(idle(1), loc([0.35, 1.35 + 0.05 * Math.sin(s * 5), lerp(0.6, 1.65, smooth(T.busca + 0.3, T.busca + 1.5, s))]), m);
    A.rotD = [-1.35, PI, 0];
    A.dobraD = 0.3 + 0.3 * Math.sin(s * 6);
    A.maoE = [-1.5, 1.3, 0.9];
    A.boca = 0.55;
    A.olha = [0.05, 0.12];
  } else if (s < 74.2) {
    const varre = (t0: number, d: number): [V3, number] => {
      const u = smoother(t0, t0 + d, s);
      const on = smooth(t0 - 0.25, t0, s) * (1 - smooth(t0 + d + 0.1, t0 + d + 0.35, s));
      return [[lerp(-2.1, 1.7, u), QD.y + 0.25 * Math.sin(u * PI * 3), -4.1], on];
    };
    const [w1, o1] = varre(T.ap1, 0.55),
      [w2, o2] = varre(T.ap2, 0.32);
    const [w, o] = o2 > o1 ? [w2, o2] : [w1, o1];
    // virado para o quadro, a mão esquerda dele fica do lado +x do mundo
    A.maoE = mix3(idle(-1), loc(w), o);
    if (o > 0.4) A.rotE = [0, 0, PI];
    A.dobraE = 0.12;
    A.sujaE = smooth(T.ap1, T.ap1 + 0.4, s);
    A.boca = 0.35 + 0.4 * smooth(71.0, 71.3, s) * Math.abs(Math.sin(s * 5));
    A.olha = [0, 0.25];
  } else {
    const g = Math.sin(s * 5.2);
    A.maoE = [-1.35 + 0.3 * g, 1.7 + 0.5 * Math.cos(s * 6.1), 0.95];
    A.maoD = [1.35 + 0.3 * g, 1.7 + 0.5 * Math.sin(s * 5.7), 0.95];
    A.olha = [0.4 * Math.sin(s * 4.3), 0.1];
    A.boca = 0.45 + 0.3 * Math.sin(s * 11);
    if (s > T.engasga - 0.2) {
      const m = smooth(T.engasga - 0.2, T.engasga + 0.15, s);
      A.maoE = mix3(A.maoE, [-0.75, 1.12, 1.0], m);
      A.maoD = mix3(A.maoD, [0.75, 1.12, 1.0], m);
      A.olha = [0, -0.12 * m];
      A.boca = lerp(0.3, 0.12, m);
      A.tomba = 0.05 * Math.sin(s * 34);
      A.nomes = smooth(T.engasga - 0.1, T.incha + 0.3, s);
      A.incha = smooth(T.incha - 0.25, T.explode, s) * 1.35 + (s > T.incha ? 0.05 * Math.sin(s * 40) : 0);
      const ab = smooth(T.incha, T.explode, s);
      A.maoE = mix3(A.maoE, [-2.2, 1.9, 0.5], ab);
      A.maoD = mix3(A.maoD, [2.2, 1.9, 0.5], ab);
      A.boca = lerp(A.boca!, 1, ab);
    }
  }
  return { p, r, k, a: A };
};
export const cabMon = (s: number): V3 => {
  const m = monstroEm(s);
  if (!m) return [0, 2.2, -2.6];
  return [m.p[0] + Math.sin(m.r) * 0.5 * m.k, m.p[1] + 2.12 * m.k, m.p[2] + Math.cos(m.r) * 0.5 * m.k];
};

// ---------- nomes ----------
type Nome = { t: number; d: number; x: string; p: V3; r: V3; alt: number; cor: string; ap?: number };
const ZQ = QD.z + 0.035;
const NOMES: Nome[] = (() => {
  const l: Nome[] = [
    { t: 72.7, d: 0.7, x: "Malu", p: [1.35, 2.12, ZQ], r: [0, 0, 0.06], alt: 0.62, cor: "#ff8ac0" },
    { t: 73.95, d: 0.5, x: "Abel", p: [1.75, 1.42, ZQ], r: [0, 0, -0.05], alt: 0.5, cor: "#9dff9a" },
    { t: 72.9, d: 0.9, x: "Caio Luz", p: [-0.75, 1.75, ZQ], r: [0, 0, 0.02], alt: 0.92, cor: "#ffffff" },
    // parede direita
    { t: 76.75, d: 0.35, x: "Lia", p: [S5.x - 0.02, 1.2, 2.75], r: [0, -PI / 2, 0.05], alt: 0.62, cor: "#9dff9a" },
    { t: 76.9, d: 0.4, x: "Sol", p: [S5.x - 0.02, 1.15, -0.9], r: [0, -PI / 2, -0.06], alt: 0.72, cor: "#ffb05a" },
    { t: 76.7, d: 0.4, x: "Nina", p: [S5.x - 0.02, 1.98, -1.75], r: [0, -PI / 2, 0.04], alt: 0.8, cor: "#ffe15a" },
    // chão
    { t: 77.45, d: 0.45, x: "Beto", p: [0, 0.02, 1.2], r: [-PI / 2, 0, PI + 0.12], alt: 0.72, cor: "#7fd8ff" },
    // teto
    { t: 78.05, d: 0.4, x: "Davi", p: [-0.55, S5.h - 0.02, 1.35], r: [PI / 2, 0, PI + 0.1], alt: 0.85, cor: "#ffe15a" },
    { t: 78.2, d: 0.4, x: "Igor", p: [-0.4, S5.h - 0.02, 2.35], r: [PI / 2, 0, PI - 0.1], alt: 0.7, cor: "#ff8ac0" },
    // o que ele apaga
    { t: 76.0, d: 0.35, x: "Rafa", p: [-1.6, 1.24, ZQ], r: [0, 0, 0.08], alt: 0.5, cor: "#7fd8ff", ap: 79.3 },
  ];
  const r = rng(515);
  const pool = ["Duda", "Rafa", "Bia", "Juca", "Lia", "Davi", "Nina", "Igor", "Sol", "Beto", "Malu", "Caio Luz", "Ana", "Zeca", "Rui", "Caio"];
  const add1 = (p: V3, rot: V3, alt: number) => l.push({ t: 79.9 + r() * 1.15, d: 0.18, x: pool[Math.floor(r() * pool.length)], p, r: [rot[0], rot[1], rot[2] + (r() - 0.5) * 0.35], alt: alt * (0.8 + r() * 0.5), cor: CORES_GIZ[Math.floor(r() * 7)] });
  for (let i = 0; i < 10; i++) add1([-2.0 + (i % 5) * 1.0, i < 5 ? 2.36 : 1.2, ZQ + 0.004], [0, 0, 0], 0.32);
  for (let i = 0; i < 12; i++) add1([S5.x - 0.018, 0.55 + (i % 3) * 1.12 - (i % 3 === 1 ? 0.35 : 0), -3.6 + Math.floor(i / 3) * 1.75 + (i % 3) * 0.25], [0, -PI / 2, 0], 0.6);
  for (let i = 0; i < 9; i++) add1([-S5.x + 0.02, 0.56, -3.7 + i * 1.05], [0, PI / 2, 0], 0.55);
  for (let i = 0; i < 6; i++) add1([-S5.x + 0.02, 3.02, -3.4 + i * 1.5], [0, PI / 2, 0], 0.42);
  for (let i = 0; i < 12; i++) add1([-2.9 + (i % 4) * 1.9, S5.h - 0.02, -3.3 + Math.floor(i / 4) * 2.6], [PI / 2, 0, 0], 0.72);
  for (let i = 0; i < 12; i++) add1([-3.1 + (i % 4) * 2.05, 0.018, -3.5 + Math.floor(i / 4) * 1.35 + (i % 2) * 0.3], [-PI / 2, 0, 0], 0.62);
  for (let i = 0; i < 9; i++) add1([-3.2 + (i % 5) * 1.15, i < 5 ? 2.95 : 0.7, S5.zt - 0.03], [0, PI, 0], 0.5);
  return l;
})();
export const NomesVivos: React.FC<{ s: number }> = ({ s }) => {
  if (s < 66 || s >= T.sexta) return null;
  const esc: React.ReactNode[] = [];
  const grande = (k: string, t0: number, d: number, ap: number, da: number) =>
    s >= t0 && s < ap + da + 0.5 ? <Escrita key={k} texto="CAIO LUZ" p={[-0.05, QD.y, ZQ]} alt={1.12} u={clamp((s - t0) / d)} apaga={smoother(ap, ap + da, s) } brilho={1.7} /> : null;
  esc.push(grande("g1", T.esc1, 1.75, T.ap1, 0.55), grande("g2", T.esc2, 0.75, T.ap2, 0.32));
  const pulsa = 1.5 + 0.35 * Math.sin(s * 8);
  NOMES.forEach((n, i) => {
    if (s < n.t) return;
    const ap = n.ap ? smooth(n.ap, n.ap + 0.35, s) : 0;
    if (ap >= 1) return;
    esc.push(<Escrita key={i} texto={n.x} p={n.p} r={n.r} alt={n.alt} cor={n.cor} u={clamp((s - n.t) / n.d)} apaga={ap} brilho={s < T.explode ? pulsa : 1.25} />);
  });
  return <>{esc}</>;
};

// ---------- fileira apagada ----------
const SUME = [
  { a: 51.95, c: 53.12, m: 52.05 },
  { a: 52.2, c: 52.28, m: 52.3 },
  { a: 52.42, c: 52.5, m: 52.5 },
  { a: 54.42, c: 54.6, m: 53.74 },
];
const uSume = (s: number, t: number, i: number, d = 0.34) => (s < t ? 0 : s < T.voltam ? smooth(t, t + d, s) : 1 - smooth(T.voltam - 0.02 + i * 0.13, T.voltam + 0.42 + i * 0.13, s));

// ---------- turma ----------
const saida = (i: number): V3[] => {
  const q = posAluno(i);
  const c = q[0] + 0.8;
  return [q, [c, 0, q[2] + 0.35], [c, 0, 3.0], [PORTA[0] - 0.4, 0, PORTA[2]], [PORTA[0] + 1.2, 0, PORTA[2]]];
};
const POSTO: Record<string, { p: V3; r: number; via: V3[]; pose: Pose }> = {
  al2: { p: [3.2, 0, 2.75], r: PI / 2, via: [], pose: {} },
  al4: { p: [3.3, 0, 2.75], r: PI / 2, via: [], pose: {} },
  al8: { p: [3.3, 0, -0.9], r: PI / 2, via: [[3.25, 0, 3.0]], pose: {} },
  al6: { p: [3.3, 0, -1.75], r: PI / 2, via: [[3.2, 0, 3.0]], pose: {} },
  al9: { p: [0, 0, 1.95], r: PI, via: [[1.6, 0, 3.0]], pose: { pitch: 0.75, bracoD: -1.3, bracoE: -0.9, pernaE: -0.75, pernaD: -0.75, cabecaX: -0.2 } },
  al7: { p: [-0.55, 0, 2.95], r: PI, via: [[1.0, 0, 3.1]], pose: { bracoE: -2.6, bracoD: -2.6 } },
  al5: { p: [-0.55, 1.02, 2.9], r: PI, via: [[1.0, 0, 3.15]], pose: { pernaE: -1.35, pernaD: -1.35, bracoD: -3.0, bracoE: -2.7, cabecaX: -0.4 } },
};
export type EstadoAtor = AtorProps & { some?: number };
const alvoTurma = (s: number, i: number): { alvo: V3; e: Partial<Expr>; max: number; u: number } | null => {
  const CA: V3 = [0, 1.1, 4];
  const v = (t: number) => smooth(t + (i % 5) * 0.035, t + 0.16 + (i % 5) * 0.035, s);
  if (s >= T.vira1 && s < 4.75) return { alvo: CA, e: { olhos: "normal", boca: "reta", sob: "triste" }, max: 1.45, u: v(T.vira1) };
  if (s >= T.fim + 2.9 && s < T.fim + 4.05) return { alvo: CA, e: { olhos: "normal", boca: "reta", sob: "triste" }, max: 1.45, u: v(T.fim + 3.0) };
  if (s >= T.presente + 0.35 && s < 22.7) return { alvo: [TEO_S[0], 1.2, TEO_S[2]], e: SUSTO, max: 1.4, u: v(T.presente + 0.35) };
  if (s >= 22.7 && s < T.onda + 0.25) return { alvo: CA, e: MEDO, max: 1.4, u: v(22.7) };
  if (s >= T.onda + 0.25 && s < T.corre) return { alvo: [0, 2, -4], e: s > T.boca ? { ...MEDO, boca: s > T.sai && s < 47 ? "aberta" : "tremida" } : SUSTO, max: 1.2, u: 1 };
  return null;
};
export const alunoEm = (s: number, i: number): EstadoAtor | null => {
  const k = quem(i);
  const n = Number(k.slice(2));
  const S = assento(i);
  const base: EstadoAtor = { k, p: S, r: PI, pose: { ...SENTADO, cabecaZ: Math.sin(s * 0.7 + i) * 0.03, cabecaX: 0.05 + 0.04 * Math.sin(s * 0.9 + i * 2) }, e: { olhos: "normal", boca: "reta", sob: "normal" }, s: s + i * 0.6 };
  if (s >= T.corre && s < T.voltam && i >= 4) {
    if (s < T.turma - 0.15) {
      const u = (s - T.corre - (i % 4) * 0.1) / 1.75;
      if (u >= 1) return null;
      if (u <= 0) return { ...base, e: { ...SUSTO, boca: "aberta" } };
      const t = trilha(saida(i), u);
      return { ...base, p: t.p, r: t.r, pose: corre(s, i), e: { olhos: "bolinha", boca: "aberta", sob: "triste" }, bob: Math.abs(Math.sin(s * 17 + i)) * 0.06 };
    }
    const P = POSTO[k];
    if (!P) return null;
    const pts: V3[] = [[PORTA[0] + 1.4, 0, PORTA[2]], [PORTA[0] - 0.7, 0, PORTA[2] - 0.35], ...P.via, [P.p[0], 0, P.p[2]]];
    const u = (s - (T.turma - 0.15) - (n % 6) * 0.13) / 1.25;
    if (u < 0) return null;
    if (u < 1) {
      const t = trilha(pts, u);
      return { ...base, p: [t.p[0], lerp(0, P.p[1], smooth(0.92, 1, u)), t.p[2]], r: t.r, pose: { ...corre(s, i), bracoD: -2.7 }, e: { olhos: "determinado", boca: "aberta", sob: "brava" }, naMao: <GizMao cor={CORES_GIZ[(n % 6) + 1]} />, bob: Math.abs(Math.sin(s * 17 + i)) * 0.06 };
    }
    const w = Math.sin(s * 19 + i);
    return { ...base, p: P.p, r: P.r, pose: { bracoD: -1.75 + 0.22 * w, bracoDz: 0.12 * Math.cos(s * 13 + i), bracoE: -0.4, ...P.pose, ...(k === "al5" ? { bracoD: -3.0 + 0.15 * w } : {}) }, e: { olhos: "determinado", boca: Math.sin(s * 7 + i) > 0 ? "aberta" : "sorriso", sob: "brava" }, naMao: <GizMao cor={CORES_GIZ[(n % 6) + 1]} /> };
  }
  if (s >= T.voltam && s < T.sexta) {
    const some = i < 4 ? uSume(s, SUME[i].a, i) : 0;
    const pulo = s > 88.3 ? Math.abs(Math.sin(s * 8 + i * 1.3)) : 0;
    if (i < 4) {
      const pasmo = s < T.voltam + 1.5 + i * 0.1;
      return { ...base, some, e: pasmo ? SUSTO : FELIZ, pose: { ...SENTADO, bracoE: pasmo ? -1.1 : -2.8 + 0.3 * pulo, bracoD: pasmo ? -1.5 : -2.8, cabecaX: pasmo ? 0.35 : -0.1 } };
    }
    // comemoração em roda perto do Caio
    const a = [0, 0, 0, 0, -1.9, 0, 0, 1.9, -2.5, -1.2, 1.2, 2.5][i] ?? 0;
    const p: V3 = [Math.sin(a) * 1.75, 0, 3.15 + Math.cos(a) * 1.35];
    return { ...base, p, r: Math.atan2(-p[0], 3.0 - p[2]), pose: { bracoE: -2.7 + 0.3 * pulo, bracoD: -2.7 - 0.3 * pulo, bracoEz: 0.25, bracoDz: 0.25, pernaE: 0.25 * pulo, pernaD: -0.25 * pulo }, bob: pulo * 0.22, e: FELIZ };
  }
  if (i < 4 && s >= SUME[i].a && s < T.voltam) {
    const some = uSume(s, SUME[i].a, i);
    if (some >= 1) return null;
    return { ...base, some, e: { olhos: "bolinha", boca: "aberta", sob: "triste" }, pose: { ...SENTADO, bracoE: -1.5, bracoD: -1.5 } };
  }
  if (s >= T.sexta && s < T.fim) base.e = { olhos: "normal", boca: "sorriso", sob: "normal" };
  // tapa a boca
  if (s > T.cala - 0.05 && s < 13.0) {
    const u = smooth(T.cala + (i % 4) * 0.04, T.cala + 0.16 + (i % 4) * 0.04, s);
    return { ...base, pose: { ...SENTADO, bracoE: lerp(-1.12, -1.68, u), bracoD: lerp(-1.08, -1.68, u), bracoEz: -0.74 * u, bracoDz: -0.74 * u, cabecaX: 0.12 }, e: { olhos: "bolinha", boca: "nenhuma", sob: "alta", olharX: Math.sin(s * 5 + i) * 0.8 } };
  }
  const a = alvoTurma(s, i);
  if (a) {
    const y = olhaPara(S, PI, a.alvo, a.max) * a.u;
    const tr = a.e.boca === "tremida" ? Math.sin(s * 50 + i) * 0.012 : 0;
    return { ...base, r: PI + y * 0.3, pose: { ...SENTADO, cabecaY: y * 0.72 + tr, cabecaX: s > T.sai ? -0.12 : 0 }, e: a.u > 0.4 ? a.e : base.e };
  }
  return base;
};

const GizMao: React.FC<{ cor?: string }> = ({ cor }) => (
  <group position={[0, -0.12, 0.42]} rotation={[0.9, PI / 2, 0]} scale={3.6}>
    <Giz cor={cor} />
  </group>
);
export { GizMao };

// ---------- protagonistas ----------
export const teoEm = (s: number): EstadoAtor | null => {
  const S = TEO_S;
  const b: EstadoAtor = { k: "teo", p: S, r: PI, pose: { ...SENTADO }, e: { olhos: "normal", boca: "reta", sob: "normal" }, s };
  if (s < 14.6) {
    if (s > 7.1 && s < 8.6) return { ...b, pose: { ...SENTADO, bracoD: -1.9, bracoDz: 0.1, cabecaX: 0.05 }, e: { olhos: "normal", boca: fala(s, ["n02"], "reta"), sob: "alta" } };
    const a = alunoEm(s, 5)!;
    return { ...a, k: "teo" };
  }
  if (s < 17.45) {
    // cochilando: a cabeça pesca e bate no caderno
    const cai = smooth(15.75, 15.98, s);
    const pesca = 0.22 + 0.2 * Math.max(0, Math.sin((s - 14.6) * 3.4)) * (1 - cai);
    return { ...b, pose: { ...SENTADO, bracoE: -1.35, bracoD: -1.35, bracoEz: -0.25, bracoDz: -0.25, cabecaX: lerp(pesca, 0.85, cai), cabecaZ: 0.12, tronco: 0.5 * cai }, e: { olhos: s < 15.6 && Math.sin((s - 14.6) * 3.4) > 0.55 ? "semi" : "fechado", boca: "o", sob: "triste" }, s: undefined };
  }
  if (s < T.presente + 1.0) {
    const sobe = smooth(17.45, 17.75, s);
    const grito = s >= T.presente && s < T.presente + 0.72;
    const est = smooth(17.55, 18.0, s) * (1 - smooth(T.presente + 0.55, T.presente + 0.85, s));
    return {
      ...b,
      pose: { ...SENTADO, bracoE: lerp(-1.3, -2.95, est), bracoD: lerp(-1.3, -2.95, est), bracoEz: 0.4 * est, bracoDz: 0.4 * est, cabecaX: lerp(0.7, -0.3, sobe) + (grito ? 0.18 : 0), tronco: lerp(0.45, -0.12, sobe) },
      e: { olhos: s < T.presente + 0.75 ? "fechado" : "bolinha", boca: s < 17.7 ? "o" : s < T.presente + 0.75 ? "aberta" : "o", sob: s < T.presente + 0.75 ? "triste" : "alta" },
      s: undefined,
    };
  }
  if (s < 22.7) return { ...b, pose: { ...SENTADO, bracoE: -1.6, bracoD: -1.6, bracoEz: -0.72, bracoDz: -0.72, cabecaY: s > 21.4 ? Math.sin((s - 21.4) * 3) * 0.5 : 0 }, e: { olhos: "bolinha", boca: "nenhuma", sob: "alta", suor: true }, s: undefined };
  if (s < T.corre + 0.35) {
    const a = alvoTurma(s, 6);
    const y = a && !(s > 26.1 && s < 28.2) ? olhaPara(S, PI, a.alvo, 1.4) * a.u : 0;
    const trem = Math.sin(s * 47) * 0.014;
    return { ...b, r: PI + y * 0.35, pose: { ...SENTADO, bracoE: -1.3, bracoD: -1.3, cabecaY: y * 0.7 + trem, cabecaX: s > T.sai ? -0.1 : 0 }, e: s > 26.1 && s < 28.2 ? { ...MEDO, boca: "reta" } : MEDO, s: undefined };
  }
  if (s < T.pega - 0.95) {
    // em pé no corredor, sozinho
    const lev = smooth(T.corre + 0.35, T.fica - 0.05, s);
    const ideia = smooth(64.05, 64.3, s);
    return { ...b, p: [lerp(S[0], 0.0, lev), lerp(YS, 0, lev), lerp(S[2], 0.95, lev)], pose: { bracoE: -0.12 - 0.15 * (1 - ideia), bracoD: lerp(-0.12, -0.3, ideia), cabecaX: -0.18, pernaE: 0.06, pernaD: -0.06 }, e: ideia > 0.5 ? { olhos: "determinado", boca: fala(s, ["n06"], "reta"), sob: "brava" } : { olhos: "bolinha", boca: "tremida", sob: "triste", suor: true } };
  }
  if (s < T.pega + 0.1) {
    const u = (s - (T.pega - 0.95)) / 1.05;
    const t = trilha([[0, 0, 0.95], [-1.6, 0, 0.3], [-2.35, 0, -1.6], [-1.9, 0, -3.5], [-1.45, 0, -3.72]], u);
    return { ...b, p: t.p, r: t.r, pose: corre(s, 1), e: { olhos: "determinado", boca: "aberta", sob: "brava" }, bob: Math.abs(Math.sin(s * 17)) * 0.06 };
  }
  if (s < T.explode) {
    const giz = <GizMao cor="#ffffff" />;
    const esc = (t0: number, d: number) => {
      const u = clamp((s - t0) / d);
      const w = Math.sin(s * 24);
      return { p: [lerp(-1.75, 1.35, u), 0, -3.74] as V3, pose: { bracoD: -1.95 + 0.3 * w, bracoDz: 0.1 * Math.cos(s * 17), bracoE: -0.5, cabecaX: -0.2, cabecaY: -0.1, pernaE: 0.2 * Math.sin(s * 9), pernaD: -0.2 * Math.sin(s * 9) } as Pose };
    };
    const D: Partial<Expr> = { olhos: "determinado", boca: "aberta", sob: "brava" };
    if (s < T.esc1) return { ...b, p: [-1.45, 0, -3.72], pose: { bracoD: -0.95, bracoE: -0.3, cabecaX: 0.25 }, e: { ...D, boca: "reta" }, naMao: s > T.pega + 0.3 ? giz : undefined };
    if (s < T.ap1) return { ...b, ...esc(T.esc1, 1.75), e: D, naMao: giz };
    if (s < T.esc2) return { ...b, p: [1.35, 0, -3.55], r: PI + 0.6, pose: { bracoD: -0.6, bracoE: -0.6, cabecaX: -0.35 }, e: { olhos: "bolinha", boca: "aberta", sob: "alta" }, naMao: giz };
    if (s < T.ap2 - 0.05) return { ...b, ...esc(T.esc2, 0.75), e: D, naMao: giz };
    if (s < 72.1) {
      const q = smooth(T.ap2, T.ap2 + 0.35, s);
      return { ...b, p: [1.0, -0.42 * q, lerp(-3.7, -3.3, q)], r: lerp(PI, 0.1, q), pose: { pernaE: -1.4 * q, pernaD: -1.4 * q, bracoE: 0.5, bracoD: 0.5, cabecaX: -0.4, pitch: -0.12 * q }, e: { olhos: "bolinha", boca: "tremida", sob: "triste", suor: true }, naMao: giz };
    }
    const w = Math.sin(s * 22);
    return { ...b, p: [-1.25, 0, -3.74], r: s > 79.8 ? 0.25 : PI, pose: s > 79.8 ? { bracoE: -2.6 + 0.2 * w, bracoD: -2.6, bracoEz: 0.2, bracoDz: 0.2 } : { bracoD: -1.95 + 0.28 * w, bracoE: -0.5, cabecaX: -0.15 }, e: s > 79.8 ? FELIZ : D, naMao: giz };
  }
  if (s < T.sexta) {
    const pulo = s > 88.3 ? Math.abs(Math.sin(s * 8)) : 0;
    const q = s < 85.9;
    return { ...b, p: q ? [-1.0, 0, -3.3] : [-1.2, 0, 2.15], r: q ? 0.1 : 0.62, pose: { bracoE: s > 88.3 ? -2.8 : -0.3, bracoD: s > 88.3 ? -2.8 : -0.4, bracoEz: 0.2, bracoDz: 0.2, cabecaX: -0.05 }, bob: pulo * 0.24, e: s > 86.8 || q ? FELIZ : { olhos: "bolinha", boca: "o", sob: "alta" } };
  }
  if (s < 94.3) return { ...b, e: { olhos: "feliz", boca: "sorriso", sob: "alta" } };
  if (s < T.fim) {
    if (s < 95.55) return { ...b, pose: { ...SENTADO, bracoD: lerp(-1.1, -3.0, smooth(94.45, 94.65, s)), cabecaX: -0.12 }, e: { olhos: "feliz", boca: fala(s, ["n09"], "sorriso"), sob: "alta" } };
    if (s < 96.45) return { ...b, p: [S[0], 0, S[2] + 0.32], pose: { bracoD: -2.95, bracoE: -2.95, bracoDz: 0.35 + 0.35 * Math.sin(s * 15), bracoEz: 0.35 - 0.35 * Math.sin(s * 15), cabecaX: -0.12 }, bob: 0.07 * Math.abs(Math.sin(s * 9)), e: { olhos: "bolinha", boca: "aberta", sob: "alta" } };
    return { ...b, p: [S[0], 0, S[2] + 0.32], pose: { bracoD: -0.5, bracoE: -0.5, cabecaX: 0.05 }, e: { olhos: "bolinha", boca: "o", sob: "triste" } };
  }
  return null;
};
// Téo de giz na carteira do fundo
export const teoGizEm = (s: number): EstadoAtor | null => {
  if (s < T.fim) return null;
  const fala1 = s >= 108.45;
  return { k: "teoGiz", p: [CADEIRA_CAIO[0], YS + 0.01, CADEIRA_CAIO[2]], r: PI, pose: { ...SENTADO, bracoE: -1.05, bracoD: fala1 ? lerp(-1.05, -2.9, smooth(111.3, 111.55, s)) : lerp(-1.05, -2.6, smooth(106.9, 107.2, s) * (1 - smooth(107.95, 108.4, s))), cabecaX: fala1 ? 0 : 0.08, cabecaZ: fala1 ? 0.08 * Math.sin(s * 1.6) : 0 }, e: { olhos: "branco", boca: fala1 ? fala(s, ["n10"], "reta") : "fechadaTriste", sob: "triste" }, some: smooth(111.95, 112.75, s), s: undefined };
};
export const maluEm = (s: number): EstadoAtor | null => {
  const b: EstadoAtor = { k: "malu", p: MALU_S, r: PI, pose: { ...SENTADO }, e: { olhos: "normal", boca: "reta", sob: "normal" }, s: s + 1 };
  if (s > 8.4 && s < T.cala - 0.1) return { ...b, pose: { ...SENTADO, bracoD: lerp(-1.1, -1.62, smooth(8.45, 8.65, s)), bracoDz: -0.66 * smooth(8.45, 8.65, s) }, e: { olhos: "determinado", boca: "o", sob: "brava" } };
  if (s > 17.7 && s < T.presente + 0.35) return { ...b, r: PI + 0.35, pose: { ...SENTADO, cabecaY: 0.7, bracoE: -1.6 }, e: { olhos: "bolinha", boca: "aberta", sob: "alta" } };
  if (s >= T.corre && s < T.malu - 0.45) {
    const f = alunoEm(s, 6);
    return f ? { ...f, k: "malu" } : null;
  }
  if (s >= T.malu - 0.45 && s < T.explode) {
    const giz = <GizMao cor="#ff8ac0" />;
    const w = Math.sin(s * 21 + 2);
    if (s < T.malu + 0.75) {
      const u = smooth(T.malu - 0.45, T.malu + 0.1, s);
      return { ...b, p: [lerp(3.0, 1.75, u), 0, lerp(-2.0, -3.62, u)], r: PI, pose: u < 1 ? corre(s, 3) : { bracoD: -0.95, bracoE: -0.3, cabecaX: 0.15 }, e: { olhos: "determinado", boca: "reta", sob: "brava" }, naMao: s > T.malu + 0.3 ? giz : undefined };
    }
    return { ...b, p: [1.15, 0, -3.74], r: PI, pose: { bracoD: -2.05 + 0.25 * w, bracoE: -0.4, cabecaX: -0.2 }, e: { olhos: "determinado", boca: "aberta", sob: "brava" }, naMao: giz };
  }
  if (s >= T.explode && s < T.sexta) {
    const pulo = s > 88.3 ? Math.abs(Math.sin(s * 8 + 1)) : 0;
    const q = s < 85.9;
    return { ...b, p: q ? [0.9, 0, -3.3] : [1.2, 0, 2.15], r: q ? -0.1 : -0.62, pose: { bracoE: s > 88.3 ? -2.8 : -0.3, bracoD: s > 88.3 ? -2.8 : -0.3, bracoEz: 0.2, bracoDz: 0.2 }, bob: pulo * 0.24, e: s > 86.9 || q ? FELIZ : SUSTO };
  }
  const a = alunoEm(s, 6);
  return a ? { ...a, k: "malu" } : null;
};
export const PROF_P: V3 = [0.75, 0, -3.35];
export const profEm = (s: number): EstadoAtor | null => {
  const livro = <LivroMao />;
  const b: EstadoAtor = { k: "prof", p: PROF_P, r: 0, pose: { bracoE: -1.15, bracoEz: -0.2, bracoD: -0.12, cabecaX: 0.12 }, e: { olhos: "normal", boca: "reta", sob: "normal" }, s: s + 2, naMaoE: livro };
  const chama = (t0: number, t1: number) => s >= t0 - 0.12 && s < t1 + 0.35;
  if (chama(4.77, 5.69) || chama(16.39, 17.31) || chama(91.47, 92.2) || chama(93.33, 94.17) || chama(107.26, 108.17)) return { ...b, pose: { ...b.pose, cabecaX: -0.04, bracoD: -0.6 }, e: { olhos: "normal", boca: fala(s, ["p1", "p2", "p4", "p5", "p6"], "reta"), sob: "alta" } };
  if (s >= T.presente + 0.1 && s < T.apaga + 0.3) {
    const u = smooth(22, 23.6, s);
    const p = mix3(PROF_P, [-0.05, 0, -2.75], u);
    const cx = s > 22.7 && s < 26 ? { alvo: [0, 1, 4] as V3 } : { alvo: [TEO_S[0], 1.2, TEO_S[2]] as V3 };
    return { ...b, p, pose: { bracoE: lerp(-1.15, -0.25, smooth(18.5, 18.9, s)), bracoD: s < T.giz ? -0.95 : -0.35, cabecaY: olhaPara(p, 0, cx.alvo), cabecaX: 0.08, tronco: s > 26 ? 0.1 : 0 }, e: s > 26.1 ? { olhos: "bolinha", boca: fala(s, ["p3"], "reta"), sob: "triste", suor: true } : SUSTO, naMaoE: livro };
  }
  if (s >= T.apaga + 0.3 && s < T.corre) {
    const u = smooth(T.boca, T.sai + 0.3, s);
    const p = mix3([-0.05, 0, -2.75], [3.35, 0, -1.9], u);
    const olhaQ = s > T.onda;
    return { ...b, p, r: olhaQ ? lerp(0, -PI * 0.7, smooth(T.onda, T.onda + 0.3, s)) : 0, pose: u > 0 && u < 1 ? { ...corre(s), pitch: -0.1 } : { bracoE: -0.9, bracoD: -0.9, cabecaX: 0.05, cabecaZ: Math.sin(s * 45) * 0.012 }, e: MEDO, naMaoE: undefined };
  }
  if (s >= T.corre && s < T.prof - 0.1) {
    const u = (s - T.corre) / 1.6;
    if (u >= 1) return null;
    const t = trilha([[3.35, 0, -1.9], [3.35, 0, 3.4], [PORTA[0] + 1.2, 0, PORTA[2]]], u);
    return { ...b, p: t.p, r: t.r, pose: corre(s, 7), e: { olhos: "bolinha", boca: "aberta", sob: "triste" }, naMaoE: undefined };
  }
  if (s >= T.prof - 0.1 && s < T.explode) {
    const w = Math.sin(s * 20 + 4);
    const posto: V3 = [2.05, 0, -3.72];
    if (s < 73.95) return { ...b, p: posto, r: 0.35, pose: { bracoD: lerp(-0.4, -2.3, smooth(T.prof + 0.35, T.prof + 0.6, s)), bracoE: -0.3, cabecaX: 0.02 }, e: { olhos: "determinado", boca: "reta", sob: "brava" }, naMao: <GizMao cor="#9dff9a" />, naMaoE: undefined };
    return { ...b, p: posto, r: PI, pose: { bracoD: -1.8 + 0.25 * w, bracoE: -0.3 }, e: { olhos: "determinado", boca: "aberta", sob: "brava" }, naMao: <GizMao cor="#9dff9a" />, naMaoE: undefined };
  }
  if (s >= T.explode && s < T.sexta) {
    const pulo = s > 88.3 ? Math.abs(Math.sin(s * 7 + 2)) : 0;
    return { ...b, p: s < 85.9 ? [2.2, 0, -3.2] : [1.9, 0, 1.55], r: s < 85.9 ? -0.2 : -0.75, pose: { bracoE: s > 88.3 ? -2.7 : -0.3, bracoD: s > 88.3 ? -2.7 : -0.3 }, bob: pulo * 0.12, e: FELIZ, naMaoE: undefined };
  }
  // olha a carteira vazia do Téo e vira a página
  if (s >= 96.3 && s < 98.9) return { ...b, pose: { ...b.pose, cabecaY: olhaPara(PROF_P, 0, TEO_S) * (1 - smooth(97.6, 97.9, s)), cabecaX: s > 97.6 ? 0.2 : 0, bracoD: s > 97.7 ? -1.1 : -0.12, bracoDz: s > 97.7 ? -0.35 : 0 }, e: { olhos: "normal", boca: "fechadaTriste", sob: "triste" } };
  return b;
};
export const caioEm = (s: number): EstadoAtor | null => {
  if (s < T.volta) return null;
  const v = velhaEm(s);
  const sent: V3 = [v.p[0], YS + 0.01, v.p[2]];
  const b: EstadoAtor = { k: "caioGiz", p: sent, r: PI + v.r, pose: { ...SENTADO, bracoE: -1.05, bracoD: -1.05 }, e: { olhos: "branco", boca: "reta", sob: "nenhuma" }, s: undefined };
  if (s < T.busca) return { ...b, pose: { ...b.pose, cabecaZ: 0.2 * smooth(37.8, 38.6, s) * (1 - smooth(40, 40.4, s)), cabecaX: s < 31 ? 0.35 * (1 - smooth(30.4, 30.8, s)) : 0 }, e: { ...b.e, boca: s > 39.45 && s < 40 ? "sorriso" : fala(s, ["k1"], s > T.boca ? "fechadaTriste" : "reta"), sob: s > T.boca ? "triste" : "nenhuma" } };
  if (s < T.explode + 1.2) return { ...b, pose: { ...b.pose, bracoE: -1.9, bracoD: -1.9, bracoEz: -0.35, bracoDz: -0.35, cabecaX: 0.15, cabecaZ: Math.sin(s * 44) * 0.02 }, e: { olhos: "branco", boca: "tremida", sob: "triste" } };
  if (s < T.sexta) {
    const pulo = s > 88.3 ? Math.abs(Math.sin(s * 8 + 2)) : 0;
    const m = smooth(T.carne + 1.1, T.carne + 1.4, s);
    return { ...b, k: "caioGiz", p: [0.0, 0, 2.65], r: PI, pose: { bracoE: lerp(-1.25, s > 88.3 ? -2.8 : -0.5, m), bracoD: lerp(-1.25, s > 88.3 ? -2.8 : -0.5, m), cabecaX: lerp(0.35, -0.05, m) }, bob: pulo * 0.22, e: m > 0.5 ? FELIZ : { olhos: s < T.carne + 0.9 ? "branco" : "bolinha", boca: "o", sob: "alta" } };
  }
  if (s < T.fim) {
    const lev = smooth(92.2, 92.38, s) * (1 - smooth(93.3, 93.7, s));
    return { ...b, k: "caioNovo", pose: { ...SENTADO, bracoD: lerp(-1.08, -3.0, lev), cabecaX: -0.05 * lev }, e: { olhos: lev > 0.5 ? "feliz" : "normal", boca: fala(s, ["k2"], "sorriso"), sob: "alta" }, s };
  }
  // no fim, o Caio ocupa a carteira que era do Téo
  const a = alunoEm(s, 5)!;
  return { ...a, k: "caioNovo" };
};

// ---------- livro de chamada ----------
export const paginaTex = (fim: boolean, lado: 0 | 1) =>
  canvasTex(`chamada-${fim}-${lado}`, 512, 700, (ctx, w, h) => {
    ctx.fillStyle = "#f4ead0";
    ctx.fillRect(0, 0, w, h);
    const r = rng(lado + 4);
    for (let i = 0; i < 30; i++) {
      ctx.fillStyle = `rgba(150,110,50,${0.03 + r() * 0.05})`;
      ctx.beginPath();
      ctx.arc(r() * w, r() * h, 20 + r() * 60, 0, 7);
      ctx.fill();
    }
    ctx.fillStyle = "#7a3a2a";
    ctx.font = "44px GizForma";
    ctx.textAlign = "center";
    ctx.fillText(lado ? "CHAMADA" : "TURMA 6B", w / 2, 60);
    ctx.textAlign = "left";
    const L = lado ? (fim ? ["Beto", "Bia", "Caio Luz", "Davi", "Duda", "Igor", "Malu", "Téo Andrade"] : ["Beto", "Bia", "Davi", "Caio Luz", "Duda", "Igor", "Malu", "Téo Andrade"]) : ["Ana", "Juca", "Lia", "Nina", "Rafa", "Rui", "Sol", "Zeca"];
    L.forEach((n, i) => {
      const y = 128 + i * 70;
      ctx.strokeStyle = "rgba(60,90,150,0.4)";
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(20, y + 16);
      ctx.lineTo(w - 20, y + 16);
      ctx.stroke();
      const esp = fim ? n === "Téo Andrade" : n === "Caio Luz";
      ctx.font = "50px Giz";
      ctx.fillStyle = esp ? (fim ? "rgba(150,150,150,0.55)" : "#a02018") : "#24407a";
      ctx.fillText(n, 36, y);
      ctx.strokeStyle = "#24407a";
      ctx.lineWidth = 4;
      for (let k = 0; k < 4; k++) {
        const x = 330 + k * 40;
        ctx.beginPath();
        if (esp) {
          ctx.strokeStyle = "#a02018";
          ctx.arc(x + 9, y - 10, 9, 0, 7);
        } else {
          ctx.moveTo(x, y - 10);
          ctx.lineTo(x + 7, y - 2);
          ctx.lineTo(x + 20, y - 24);
        }
        ctx.stroke();
      }
    });
  });
export const Livro: React.FC<{ fim?: boolean; circ?: number; vira?: number }> = ({ fim = false, circ = 0, vira = 0 }) => (
  <group>
    <mesh position={[0, -0.012, 0]} castShadow receiveShadow>
      <boxGeometry args={[0.66, 0.02, 0.44]} />
      <meshStandardMaterial color="#1f3a5a" roughness={0.6} />
    </mesh>
    {([-1, 1] as const).map((l) => (
      <mesh key={l} position={[l * 0.158, 0.006, 0]} rotation={[-PI / 2, l * 0.05, 0]} receiveShadow>
        <planeGeometry args={[0.31, 0.42]} />
        <meshStandardMaterial map={paginaTex(fim, l > 0 ? 1 : 0)} roughness={0.9} />
      </mesh>
    ))}
    {vira > 0 && vira < 1 && (
      <group rotation={[0, 0, vira * PI]}>
        <mesh position={[0.158, 0.012, 0]} rotation={[-PI / 2, 0, 0]} castShadow>
          <planeGeometry args={[0.31, 0.42]} />
          <meshStandardMaterial map={paginaTex(fim, 1)} side={THREE.DoubleSide} roughness={0.9} />
        </mesh>
      </group>
    )}
    {circ > 0 && (
      <mesh position={[0.105, 0.016, fim ? 0.155 : -0.012]} rotation={[-PI / 2, 0, 0.04]} scale={[1.75, 0.55, 1]}>
        <ringGeometry args={[0.048, 0.053, 48, 1, 0.4, circ * 6.6]} />
        <meshBasicMaterial color="#d8241e" toneMapped={false} />
      </mesh>
    )}
  </group>
);
const LivroMao: React.FC = () => (
  <group position={[0.25, -0.08, 0.35]} rotation={[1.15 + PI / 2 - 0.3, 0, 0]} scale={2.6}>
    <Livro />
  </group>
);

// ---------- giz do professor caindo ----------
export const GizCai: React.FC<{ s: number }> = ({ s }) => {
  if (s < 19.4 || s > 24) return null;
  const x0: V3 = [1.4, 1.15, -2.8];
  const u = (s - 19.4) / (T.giz - 19.4);
  if (u < 1) return <group position={[x0[0], lerp(x0[1], 0.03, u * u), x0[2]]} rotation={[s * 9, 0.4, s * 5]}><Giz esc={1.5} /></group>;
  const d = s - T.giz;
  const f = 1 - Math.exp(-d * 5);
  return (
    <>
      {[-1, 0.2, 1].map((l, i) => (
        <group key={i} position={[x0[0] + l * 0.16 * f, 0.026 + Math.abs(Math.sin(d * 14 + i)) * 0.09 * Math.exp(-d * 6), x0[2] + (i - 1) * 0.1 * f]} rotation={[0, l * 2 + f * 3, d < 0.5 ? d * 9 * l : 4.5 * l]}>
          <Giz esc={1.5} quebrado />
        </group>
      ))}
      <Estouro c={[x0[0], 0.05, x0[2]]} dt={d} tam={[0.05, 0.02, 0.05]} forca={0.3} n={26} dura={1.0} op={0.3} grao={0.28} />
    </>
  );
};
// montinhos de pó onde ficava a fileira
const MontesPo: React.FC<{ s: number }> = ({ s }) => {
  if (s < 52 || s >= T.voltam + 0.6) return null;
  const S = sorteio(90, 77);
  return (
    <>
      {[0, 1, 2, 3].map((i) => {
        const u = smooth(SUME[i].a + 0.1, SUME[i].a + 0.8, s) * (1 - smooth(T.voltam + 0.1, T.voltam + 0.6, s));
        const q = posAluno(i);
        if (u <= 0) return null;
        return <Graos key={i} n={90} luz={0.8} f={(j) => { const a = S[j][0] * 6.28, d = Math.sqrt(S[j][1]) * 0.42; return { p: [q[0] + Math.cos(a) * d, 0.012 + (0.42 - d) * 0.14, q[2] + Math.sin(a) * d * 0.8], tam: 0.16 + S[j][2] * 0.14, a: 0.8 * u, cor: S[j][3] > 0.5 ? "#e8eef0" : "#cfd8dc" }; }} />;
      })}
    </>
  );
};

// ---------- o mundo ----------
export type MundoP = {
  s: number;
  sem?: string[]; // "teo", "malu", "prof", "caio", "turma", "monstro", "al3", "mochilas"
  over?: Record<string, Partial<EstadoAtor>>;
  sala?: Partial<SalaP>;
  clima?: Clima;
  monstro?: Partial<ApagadorP>;
  extra?: React.ReactNode;
};
const Pessoa: React.FC<{ a: EstadoAtor; o?: Partial<EstadoAtor> }> = ({ a, o }) => {
  const m = { ...a, ...o, pose: { ...a.pose, ...(o?.pose ?? {}) }, e: { ...a.e, ...(o?.e ?? {}) } };
  const { some = 0, ...resto } = m;
  if (some >= 1) return null;
  if (some <= 0.001) return <Ator {...resto} />;
  return (
    <Some k={`p-${m.k}`} u={some} y0={m.p[1]} h={1.7}>
      <Ator {...resto} />
    </Some>
  );
};
export const Mundo5: React.FC<MundoP> = ({ s, sem = [], over = {}, sala = {}, clima, monstro, extra }) => {
  const fora = (k: string) => sem.includes(k) || (k.startsWith("al") && sem.includes("turma"));
  const v = velhaEm(s);
  const m = sem.includes("monstro") ? null : monstroEm(s);
  const T1 = teoEm(s),
    TG = teoGizEm(s),
    ML = maluEm(s),
    PR = profEm(s),
    CA = caioEm(s);
  const carne = s >= T.carne && s < T.sexta;
  const uc = smooth(T.carne, T.carne + 1.1, s);
  const pX = T.explode;
  return (
    <group>
      <Sala5
        t={s}
        clima={clima ?? climaEm(s)}
        lampadas={lampadasEm(s)}
        quadro={quadroEm(s)}
        velha={v}
        cabecalho={s < T.boca || s >= T.sexta}
        porta={s > T.corre && s < T.sexta ? smooth(T.corre + 0.2, T.corre + 0.5, s) * (s > 66 && s < T.turma + 0.02 ? 0 : 1) : 0}
        semCarteiras={[0, 1, 2, 3]}
        {...sala}
      />
      {[0, 1, 2, 3].map((i) => {
        const uc1 = uSume(s, SUME[i].c, i),
          um = uSume(s, SUME[i].m, i);
        const q = posAluno(i);
        return (
          <group key={i}>
            {!sala.semCarteiras?.includes(i) && uc1 < 1 && (
              <group position={q}>
                {uc1 > 0.001 ? (
                  <Some k={`c-${i}`} u={uc1} h={0.95}>
                    <Carteira k={i} />
                  </Some>
                ) : (
                  <Carteira k={i} />
                )}
              </group>
            )}
            {!sem.includes("mochilas") && um < 1 && (
              <group position={[q[0] + 0.5, 0, q[2] + 0.05]} rotation={[0, 0.5 + i, 0]}>
                {um > 0.001 ? (
                  <Some k={`m-${i}`} u={um} h={0.5}>
                    <Mochila cor={TURMA[i].mochila} />
                  </Some>
                ) : (
                  <Mochila cor={TURMA[i].mochila} />
                )}
              </group>
            )}
          </group>
        );
      })}
      {!sem.includes("mochilas") &&
        Array.from({ length: 8 }, (_, j) => {
          const i = j + 4,
            q = posAluno(i);
          return (
            <group key={i} position={[q[0] + 0.5, 0, q[2] + 0.05]} rotation={[0, 0.4 + i * 1.3, 0]}>
              <Mochila cor={i === 5 ? "#e8433a" : i === 6 ? "#ff8ac0" : TURMA[i < 5 ? i : i - 2].mochila} />
            </group>
          );
        })}
      {Array.from({ length: 12 }, (_, i) => {
        if (i === 5 || i === 6 || fora(quem(i))) return null;
        const a = alunoEm(s, i);
        return a ? <Pessoa key={i} a={a} o={over[a.k]} /> : null;
      })}
      {T1 && !fora("teo") && <Pessoa a={T1} o={over.teo} />}
      {TG && !fora("teoGiz") && <Pessoa a={TG} o={over.teoGiz} />}
      {ML && !fora("malu") && <Pessoa a={ML} o={over.malu} />}
      {PR && !fora("prof") && <Pessoa a={PR} o={over.prof} />}
      {CA && !fora("caio") && (carne ? (
        <>
          <Pessoa a={{ ...CA, some: uc }} o={over.caio} />
          {uc > 0 && (
            <Some k="caio-carne" u={uc} inv y0={CA.p[1]} h={1.7}>
              <Ator {...{ ...CA, some: undefined, k: "caio", e: { ...CA.e, ...(CA.e?.olhos === "branco" ? { olhos: "bolinha" as const } : {}) } }} />
            </Some>
          )}
        </>
      ) : <Pessoa a={CA} o={over.caio} />)}
      {m && (
        <group position={m.p} rotation={[0, m.r, 0]} scale={m.k}>
          <Apagador {...m.a} {...monstro} />
        </group>
      )}
      <NomesVivos s={s} />
      <GizCai s={s} />
      <MontesPo s={s} />
      {/* estouros de pó da fileira */}
      {s > 51.5 && s < 56.5 && [0, 1, 2, 3].map((i) => <Estouro key={i} c={add(posAluno(i), [0, 0.75, 0])} dt={s - SUME[i].a} tam={[0.3, 0.6, 0.25]} forca={0.9} dura={1.5} n={40} seed={i + 3} op={0.3} grao={0.7} dir={[0.5, 0, 0.1]} />)}
      {s > 53 && s < 55 && <Estouro c={add(posAluno(0), [0, 0.45, -0.2])} dt={s - SUME[0].c} tam={[0.3, 0.35, 0.3]} forca={0.6} dura={1.3} n={30} seed={21} op={0.2} grao={0.5} />}
      {s > 53 && s < 55.4 && <Estouro c={add(posAluno(3), [0.5, 0.22, 0.05])} dt={s - SUME[3].m} tam={[0.15, 0.2, 0.12]} forca={0.45} dura={1.2} n={24} seed={22} op={0.2} grao={0.4} />}
      {/* pó do quadro apagado */}
      {s > T.ap1 && s < 72.6 && [T.ap1 + 0.2, T.ap2 + 0.1].map((t, i) => <Estouro key={i} c={[0.1, QD.y, -4.1]} dt={s - t} tam={[1.6, 0.35, 0.1]} forca={0.7} dura={1.5} n={50} seed={31 + i} op={0.32} dir={[0.6, -0.3, 0.7]} />)}
      {/* a explosão colorida */}
      {s > pX && s < pX + 6 && (
        <>
          <Estouro c={[-0.15, 1.5, -1.55]} dt={s - pX} tam={[0.9, 0.9, 0.7]} forca={4.6} dura={5.6} n={210} cores={CORES_GIZ.slice(1)} seed={41} op={0.62} luz={1.15} />
          <Estouro c={[-0.15, 1.5, -1.55]} dt={s - pX - 0.08} tam={[0.6, 0.6, 0.5]} forca={2.4} dura={3.4} n={90} cores={["#ffffff", "#ffe15a", "#ff8ac0"]} seed={43} op={0.6} luz={1.3} />
        </>
      )}
      {/* luz fria em cima do menino de giz e luz de rosto nos dois amigos */}
      <pointLight position={[0.5, 1.9, 2.0]} color="#eef6ff" intensity={s > T.volta && s < T.explode ? 2.2 : 0} distance={5} />
      <pointLight position={[0.3, 2.3, -0.7]} color="#fff4ea" intensity={s > T.volta && s < T.explode ? 2.0 : 0} distance={5} />
      {/* luz colorida da festa */}
      {/* luz de rosto: na porta durante a fuga e perto do quadro quando a turma escreve */}
      <pointLight position={s < 63 ? [0, 1.7, 3.7] : [2.0, 1.75, -2.3]} color="#fff4ea" intensity={(s > T.corre && s < 63) || (s > 71.7 && s < T.explode) ? 2.6 : 0} distance={3.6} />
      <pointLight position={[-1.5, 2.2, 1.5]} color="#ff8ac0" intensity={s > pX && s < T.sexta ? 5 : 0} distance={7} />
      <pointLight position={[1.8, 2.2, 0.2]} color="#7fd8ff" intensity={s > pX && s < T.sexta ? 5 : 0} distance={7} />
      {extra}
    </group>
  );
};
void fr;
void APAGADA;
export type { Clima };
void THREE;
