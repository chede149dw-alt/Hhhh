// Planos do filme 5 "A Chamada": tudo acontece no Mundo5; aqui fica a decupagem (câmera, lente e detalhes).
import React from "react";
import { Plano, CamF, W, cabeca, clamp, lerp, smooth, smoother, V3 } from "./kit5";
import { PI, vai, snap, add, mao, orb } from "./cams5";
import { plano } from "../ovo/planosA4";
import { GizMao, Mundo5, MundoP, T, cabSent, cabMon, monstroEm, Livro, PROF_P, velhaEm, TEO_S } from "./mundo5";
import { Estouro, Escrita, Graos, sorteio } from "./giz";
import { Relogio, FOTO5, QD, S5, Sala5, DIA } from "./sala";
import { MaoApagador } from "./apagador";
import { Choque, RaiosLuz } from "../ovo/fx4";
import { Ator } from "./kit5";

const M = (p: Omit<MundoP, "s"> = {}) => (s: number) => <Mundo5 s={s} {...p} />;
const HT = cabSent(5),
  HM = cabSent(6);
const HP = cabeca(PROF_P, "prof");
const HP2: V3 = [-0.05, 1.58, -2.75];
const CAD: V3 = [0, 1.18, 3.95];
const HC: V3 = [0.05, 1.18, 3.35];
// tremor de impacto
const treme = (c: CamF, s: number, t0: number, a = 0.08, d = 5): CamF => {
  if (s < t0) return c;
  const k = a * Math.exp(-(s - t0) * d);
  return { ...c, pos: add(c.pos, [Math.sin(s * 71) * k, Math.cos(s * 83) * k, 0]), look: add(c.look, [Math.sin(s * 77 + 1) * k, Math.cos(s * 67) * k, 0]), roll: (c.roll ?? 0) + Math.sin(s * 61) * k * 0.4 };
};
const tremeSempre = (c: CamF, s: number, a = 0.02): CamF => ({ ...c, pos: add(c.pos, [Math.sin(s * 43) * a, Math.cos(s * 51) * a, 0]), roll: (c.roll ?? 0) + Math.sin(s * 37) * a * 0.5 });
// câmera do primeiro e do último quadro (o filme emenda)
const LOOP = (u: number): CamF => ({ pos: [lerp(0.95, 0.7, u), lerp(1.62, 1.5, u), lerp(5.12, 4.98, u)], look: [lerp(0.02, 0.05, u), lerp(0.9, 0.95, u), 1.2], fov: lerp(62, 58, u) });
const ESCURO = { contraste: 0.04, vinheta: 0.55, sat: 0.04 };
const FRIO = { contraste: 0.0, vinheta: 0.45, sat: -0.06, brilho: 0.02 };
const LEMB = { sat: -0.3, contraste: -0.02, brilho: 0.0, vinheta: 0.75, bloom: 1.0 };

// ================= A: o gancho e a regra =================
const mesaLivro = (fim: boolean, circ: number, vira = 0) => (
  <group position={[2.6, 0.815, -2.98]} rotation={[0, 0.06, 0]} scale={1.15}>
    <Livro fim={fim} circ={circ} vira={vira} />
  </group>
);
const camLivro = (s: number, t0: number, t1: number, fim: boolean): CamF => {
  const z = fim ? 0.13 : -0.02;
  return vai(s, t0, t1, [2.75, 1.62, -2.5], [2.75, 1.27, -2.72 + z], [2.67, 0.81, -3.0], [2.71, 0.81, -2.99 + z], 42, 38, 0.12, 0.02);
};
const A: Plano[] = [
  plano(0, "carteira vazia", M(), (s) => LOOP(smooth(0, 1.3, s))),
  plano(1.25, "professor chama", M(), (s) => vai(s, 1.25, 2.1, [0.1, 1.55, -1.5], [0.35, 1.58, -1.8], add(HP, [0, -0.08, 0]), add(HP, [0, -0.08, 0]), 42, 38), { mb: 1 }),
  plano(2.05, "livro: Caio Luz", (s) => <Mundo5 s={s} extra={mesaLivro(false, smooth(2.35, 2.95, s))} />, (s) => camLivro(s, 2.05, 3.3, false), { mb: 1 }),
  plano(3.36, "a turma vira", M(), (s) => vai(s, 3.36, 4.0, [0.0, 1.95, -3.2], [0, 1.85, -2.7], [0, 0.95, 2.2], [0, 0.95, 2.2], 62, 58)),
  plano(3.98, "ninguém responde", M({ sem: ["al7", "al8", "teo", "malu"] }), (s) => snap(s, 3.98, [0, 0.72, 3.9], [0.12, 0.35, -1], 3.6, 2.35, 46)),
  plano(4.76, "Caio Luz?", M(), (s) => snap(s, 4.76, add(HP, [0, -0.06, 0]), [-0.25, -0.05, 1], 2.2, 1.5, 38)),
  plano(5.72, "silêncio: cartaz", M({ sem: ["al7", "al8"] }), (s) => snap(s, 6.2, [0.35, 2.28, 5.38], [0.15, -0.12, -1], 4.0, 2.9, 40)),
  plano(7.1, "Téo conta", M({ sem: ["al1", "al2"] }), (s) => vai(s, 7.1, 8.5, [-1.0, 1.35, -1.15], [-0.9, 1.3, -0.85], HT, HT, 40, 38)),
  plano(8.5, "Malu: shh", M({ sem: ["al1", "al2"] }), (s) => snap(s, 8.52, add(HM, [0, -0.02, 0]), [0.12, 0.03, -1], 1.9, 1.35, 38)),
  plano(9.3, "quando chamarem", M(), (s) => vai(s, 9.3, 10.6, [2.2, 0.95, -2.0], [1.7, 0.95, -2.1], [0.75, 1.35, -3.35], [0.75, 1.4, -3.35], 44, 42, -0.08, -0.03)),
  plano(10.66, "tapam a boca", M({ sem: ["prof"] }), (s) => vai(s, 10.66, 11.85, [-1.2, 1.55, -3.75], [1.45, 1.5, -3.75], [-1.3, 1.02, -1.2], [1.75, 1.0, -1.2], 46, 46), { mb: 1 }),
  plano(11.86, "a foto de 1986", M({ sem: ["al4", "al7"] }), (s) => vai(s, 11.86, 13.0, [-1.3, 1.9, 4.2], [-1.62, 1.88, 4.92], [FOTO5[0], FOTO5[1], FOTO5[2]], [-1.6, 1.885, FOTO5[2]], 46, 36, 0.05, -0.02)),
  plano(13.08, "o sol caindo", M(), (s) => vai(s, 13.08, 14.6, [0.6, 1.75, 1.5], [-0.3, 1.85, 1.2], [-3.9, 1.9, 0.5], [-3.9, 1.95, 0.4], 56, 50)),
  plano(14.6, "morrendo de sono", M({ sem: ["al1", "al2"] }), (s) => vai(s, 14.6, 15.7, [-1.15, 1.15, -0.75], [-1.05, 1.12, -0.62], [-0.8, 1.12, 0.2], [-0.8, 1.1, 0.15], 42, 38, 0.06, 0.1)),
  plano(15.7, "a cabeça cai", M({ sem: ["al0", "al1", "al4"] }), (s) => treme(vai(s, 15.7, 16.4, [-0.35, 1.08, -1.25], [-0.42, 1.0, -1.15], [-0.8, 1.05, 0.1], [-0.8, 0.98, 0.0], 44, 42), s, 15.98, 0.04), { mb: 1 }),
  plano(16.4, "Caio Luz? (de novo)", M({ sem: ["al1", "al2"] }), (s) => vai(s, 16.4, 17.4, [1.5, 1.05, -1.5], [1.35, 1.15, -1.8], [0.7, 1.45, -3.35], [0.75, 1.5, -3.35], 44, 38, -0.08, -0.03)),
  plano(17.4, "o bocejo", M({ sem: ["al1", "al2"] }), (s) => vai(s, 17.4, 18.25, [-0.5, 1.3, -1.5], [-0.65, 1.3, -1.1], [-0.45, 1.25, 0.35], [-0.7, 1.28, 0.35], 54, 48)),
  plano(18.25, "PRESENTE!", M({ sem: ["al1", "al2"] }), (s) => treme(snap(s, 18.27, add(HT, [0, -0.03, 0]), [0.12, -0.1, -1], 1.8, 1.05, 46), s, 18.3, 0.05), { mb: 1 }),
  plano(19.02, "Malu gela", M({ sem: ["al1", "al2"], over: { malu: { e: { olhos: "bolinha", boca: "o", sob: "alta", suor: true }, pose: { cabecaY: 0.55 } } } }), (s) => snap(s, 19.02, HM, [-0.35, 0.05, -1], 1.7, 1.2, 38)),
];
// ================= B: o giz cai, a carteira anda, o menino de giz =================
const B: Plano[] = [
  plano(19.5, "o giz caindo", M(), (s) => ({ pos: [1.75, 0.3, -1.75], look: [1.35, lerp(0.95, 0.08, smooth(19.5, 19.95, s)), -2.8], fov: 40 }), { mb: 1 }),
  plano(19.93, "o giz quebra", M(), (s) => treme(vai(s, 19.93, 20.5, [1.6, 0.22, -1.95], [1.52, 0.19, -2.1], [1.4, 0.05, -2.8], [1.4, 0.05, -2.8], 36, 34), s, 19.95, 0.03), { mb: 1 }),
  plano(20.52, "a sala para de respirar", M({ sem: ["teo", "al4", "al7", "al8"] }), (s) => vai(s, 20.52, 21.6, [-0.75, 1.3, 0.55], [-0.78, 1.34, 0.3], [0.05, 1.22, -3.2], [0.0, 1.22, -3.2], 74, 66, 0.03, -0.02)),
  plano(21.6, "o que eu falei?", M({ sem: ["al1", "al2"] }), (s) => vai(s, 21.6, 22.65, [-0.95, 1.22, -1.1], [-0.86, 1.2, -0.85], HT, HT, 44, 38)),
  plano(22.66, "lá no fundo", M({ sem: ["al7", "al8"] }), (s) => {
    const u = smoother(22.66, 23.05, s);
    return { pos: add([-0.05, 1.45, lerp(0.4, 1.35, smooth(23.0, 24.1, s))], mao(s, 0.012)), look: [lerp(-3.2, 0, u), 0.95, lerp(-1.5, 3.95, u)], fov: 50 };
  }, { mb: 3 }),
  plano(24.12, "a carteira vazia", M({ sem: ["al7", "al8", "mochilas"] }), (s) => vai(s, 24.12, 24.82, [-0.75, 0.2, 2.15], [-0.65, 0.22, 2.3], [0, 0.42, 3.6], [0, 0.42, 3.6], 48, 46, 0.05, 0.03)),
  plano(24.82, "arrasta sozinha", M({ sem: ["al7", "al8", "mochilas"], extra: null }), (s) => tremeSempre(vai(s, 24.82, 25.6, [0.3, 0.16, 1.9], [0.22, 0.15, 1.45], [0, 0.42, 3.4], [0, 0.44, 2.8], 54, 58), s, s > T.arrasta && s < 25.7 ? 0.012 : 0)),
  plano(25.6, "Téo e Malu viram", M({ sem: ["al1", "al2", "prof"], over: { teo: { pose: { cabecaY: 0.4 }, r: PI + 0.1 }, malu: { pose: { cabecaY: -0.4 }, r: PI - 0.1 } } }), (s) => snap(s, 25.6, [0, 1.1, 0.35], [0, 0.12, -1], 3.0, 2.5, 60)),
  plano(26.2, "o que foi que você fez?", M({ sem: ["al1", "al2"] }), (s) => vai(s, 26.2, 27.3, [-0.45, 1.4, -1.05], [-0.3, 1.45, -1.4], HP2, HP2, 42, 37, 0.04, 0.08)),
  plano(27.3, "eu?", M({ sem: ["al1", "al2"] }), (s) => vai(s, 27.3, 28.2, [-0.75, 1.2, -1.0], [-0.78, 1.2, -0.7], HT, HT, 38, 34)),
  plano(28.2, "as lâmpadas morrem", M({ sem: ["prof"] }), (s) => vai(s, 28.2, 29.1, [0.0, 1.3, -3.6], [0, 1.35, -3.4], [0, 2.25, 1.2], [0, 1.7, 2], 66, 62), { grade: ESCURO }),
  plano(29.08, "breu", M({ sem: ["al1", "al2"] }), (s) => vai(s, 29.08, 29.5, [-0.5, 1.25, -1.3], [-0.6, 1.25, -1.15], [-0.5, 1.2, 0.35], [-0.5, 1.2, 0.35], 46, 44), { grade: ESCURO }),
  plano(29.48, "tinha um menino", M({ sem: ["al7", "al8", "al9", "al6"] }), (s) => vai(s, 29.48, 30.55, [0.0, 1.5, -0.55], [0.02, 1.35, 0.55], [0, 1.0, 3.4], [0.02, 1.02, 3.4], 58, 50, 0.0, 0.03), { grade: FRIO }),
  plano(30.55, "ele levanta a cabeça", M({ sem: ["al7", "al8", "mochilas"] }), (s) => snap(s, 30.6, [0.05, 1.1, 3.35], [0.3, 0.12, -1], 2.5, 1.55, 42), { grade: FRIO }),
  plano(31.92, "uniforme antigo", M({ sem: ["al7", "al8", "mochilas", "al10"] }), (s) => vai(s, 31.92, 33.05, [0.55, 1.0, 2.0], [0.4, 1.2, 2.15], [0.05, 0.75, 3.3], [0.05, 1.02, 3.3], 40, 38, -0.05, 0.03), { grade: FRIO }),
  plano(33.08, "olho branco", M({ sem: ["al7", "al8"] }), (s) => snap(s, 33.12, add(HC, [0, 0.02, -0.2]), [0.05, 0.0, -1], 1.2, 0.68, 36), { grade: { ...FRIO, bloom: 1.2 } }),
  plano(34.08, "todo feito de giz", (s) => (
    <Mundo5
      s={s}
      sem={["al7", "al8", "mochilas"]}
      extra={<Graos n={60} duro cor="#ffffff" f={(i) => { const q = sorteio(60, 5)[i]; const y = (q[1] + s * 0.9) % 1; return { p: [0.33 + (q[0] - 0.5) * 0.22, 1.0 - y * y * 0.95, 2.82 + (q[2] - 0.5) * 0.2], tam: 0.005 + q[3] * 0.007, a: 0.9 * (1 - y * 0.6) }; }} />}
    />
  ), (s) => vai(s, 34.08, 35.0, [1.05, 1.15, 2.15], [0.85, 1.08, 2.25], [0.2, 0.88, 3.0], [0.2, 0.9, 3.0], 38, 34), { grade: FRIO }),
  plano(35.0, "Téo engole seco", M({ sem: ["al1", "al2", "prof"], over: { teo: { r: PI, pose: { cabecaY: 0.35 } } } }), (s) => snap(s, 35.0, HT, [0.35, 0.02, -1], 1.6, 1.15, 38), { grade: FRIO }),
  plano(35.6, "obrigado", M({ sem: ["al7", "al8"] }), (s) => vai(s, 35.6, 36.7, [-0.35, 1.15, 2.15], [-0.2, 1.18, 2.4], [0.05, 1.12, 3.3], [0.05, 1.14, 3.3], 40, 36, -0.03, 0.02), { grade: FRIO }),
  plano(36.72, "quarenta anos riscados", M({ sem: ["al7", "al8"], over: { caio: { pose: { bracoE: -0.55, bracoD: -0.55 } } } }), (s) => vai(s, 36.72, 37.95, [-0.5, 1.5, 2.35], [0.35, 1.35, 2.4], [-0.12, 0.72, 2.72], [0.18, 0.72, 2.76], 40, 36, 0.12, -0.06), { mb: 1, grade: FRIO }),
  plano(37.95, "alguém", M({ sem: ["al7", "al8", "al10"] }), (s) => orb(s, 37.95, 38.85, add(HC, [0, -0.05, 0]), PI + 0.75, PI + 0.3, 1.5, 0.05, 38, 1.2, 0.02), { grade: FRIO }),
  plano(38.85, "responder", M({ sem: ["al7", "al8"] }), (s) => vai(s, 38.85, 39.8, [0.05, 1.12, 2.05], [0.05, 1.14, 2.28], HC, HC, 38, 35, 0, 0.05), { grade: FRIO }),
];
// ================= C: o Apagador =================
const C1: Plano[] = [
  plano(39.84, "o quadro mexe", M({ sem: ["prof"], sala: { cabecalho: true } }), (s) => vai(s, 39.84, 40.9, [-0.1, 1.5, 1.9], [-0.05, 1.5, 1.2], [0, 1.6, -4.3], [0, 1.65, -4.3], 56, 52), { grade: FRIO }),
  plano(40.88, "ondas na lousa", M({ sem: ["prof", "al1", "al2"] }), (s) => tremeSempre(vai(s, 40.88, 41.55, [-1.5, 1.35, -3.05], [-1.1, 1.35, -3.0], [0.3, 1.65, -4.35], [0.5, 1.65, -4.35], 58, 56, 0.05, 0.02), s, 0.012), { grade: FRIO }),
  plano(41.55, "racha no meio", M({ sem: ["prof", "al1", "al2"] }), (s) => treme(vai(s, 41.55, 42.4, [-1.4, 1.7, -2.9], [1.2, 1.7, -2.9], [-1.2, 1.78, -4.35], [1.2, 1.78, -4.35], 44, 44), s, T.racha, 0.05, 2), { mb: 1, grade: FRIO }),
  plano(42.42, "virou uma boca", M({ sem: ["prof"] }), (s) => tremeSempre(vai(s, 42.42, 43.65, [0, 1.35, -0.9], [0, 1.45, -1.9], [0, 1.72, -4.35], [0, 1.75, -4.35], 60, 62, -0.03, 0.03), s, 0.02), { grade: { ...FRIO, bloom: 1.1 } }),
  plano(43.62, "gritaria", M({ sem: ["prof"], over: { teo: { e: { boca: "aberta" } }, malu: { e: { boca: "aberta" } } } }), (s) => tremeSempre(vai(s, 43.62, 44.1, [0.3, 1.7, -3.0], [0.1, 1.6, -2.7], [0, 1.0, 1.2], [0, 1.0, 1.2], 58, 56), s, 0.015), { grade: FRIO }),
  plano(44.08, "as mãos", M({ sem: ["prof", "al1", "al2"] }), (s) => treme(vai(s, 44.08, 44.62, [0.1, 1.75, -1.5], [0.05, 1.75, -1.75], [0, 1.65, -4.1], [0, 1.68, -4.1], 58, 58, 0.06, 0.02), s, T.sai - 0.1, 0.05), { mb: 1, grade: FRIO }),
  plano(44.62, "saiu", M({ sem: ["prof", "al1", "al2"] }), (s) => tremeSempre(vai(s, 44.62, 45.2, [0.5, 0.8, -1.2], [0.6, 0.75, -0.85], [-0.1, 1.7, -4], [-0.1, 1.8, -3.2], 62, 62, 0.06, 0.02), s, 0.02), { mb: 1, grade: FRIO }),
  plano(45.18, "o APAGADOR", M({ sem: ["prof", "al1", "al2"] }), (s) => treme(snap(s, 45.2, [-0.12, 1.95, -2.9], [0.12, -0.35, 1], 3.2, 2.15, 60), s, 45.25, 0.09, 2.5), { mb: 1, grade: { ...FRIO, bloom: 1 } }),
  plano(46.08, "do tamanho da sala", M({ sem: ["prof"] }), (s) => tremeSempre(vai(s, 46.08, 47.35, [0.15, 1.35, 2.75], [0.05, 1.15, 2.0], [-0.05, 1.55, -3], [-0.05, 1.6, -3], 60, 62), s, 0.012), { grade: FRIO }),
  plano(47.35, "de baixo", M({ sem: ["prof", "al0", "al1", "al2"] }), (s) => vai(s, 47.35, 47.95, [0.1, 0.3, -0.75], [0.05, 0.3, -0.95], [-0.15, 1.75, -3.1], [-0.15, 1.85, -3.1], 64, 62, 0.12, 0.06), { grade: FRIO }),
  plano(47.93, "dente de giz", M({ sem: ["prof", "al1", "al2"] }), (s) => snap(s, 47.95, add(cabMon(s), [0, -0.15, 0.2]), [0.3, 0.02, 1], 3.0, 2.45, 40), { mb: 1, grade: FRIO }),
  plano(48.83, "a mão que apaga", M({ sem: ["prof", "al1", "al2"] }), (s) => vai(s, 48.83, 49.75, [0.95, 1.75, 1.0], [0.8, 1.9, 0.55], [0.45, 2.1, -2], [0.45, 2.15, -2], 48, 44), { grade: FRIO }),
  plano(49.75, "olho de espiral", M({ sem: ["prof", "al1", "al2"], monstro: { maoD: [1.6, 0.7, 0.4] } }), (s) => snap(s, 49.75, add(cabMon(s), [0.15, 0.1, 0.35]), [0.2, 0.0, 1], 2.6, 1.95, 34), { mb: 1, grade: { ...FRIO, bloom: 1.1 } }),
  plano(50.42, "encostou na fileira", M({ sem: ["prof"] }), (s) => vai(s, 50.42, 51.5, [2.7, 1.75, -0.35], [2.4, 1.6, -0.5], [-0.8, 1.15, -2.0], [-1.2, 1.1, -1.7], 58, 56), { grade: FRIO }),
  plano(51.5, "a mão passa", M({ sem: ["prof", "teo", "malu"] }), (s) => vai(s, 51.5, 52.45, [-1.6, 1.45, 1.05], [0.0, 1.5, 1.05], [-1.7, 1.05, -1.5], [0.5, 1.05, -1.5], 62, 62), { mb: 1, grade: FRIO }),
  plano(52.45, "a fileira sumiu", M({ sem: ["prof", "monstro"] }), (s) => vai(s, 52.45, 53.08, [-0.6, 3.1, -3.4], [-0.5, 3.15, -3.2], [0, 0.4, -0.9], [0, 0.4, -0.9], 58, 56, 0.1, 0.05), { grade: FRIO }),
  plano(53.08, "cadeira", M({ sem: ["prof", "monstro", "al4"] }), (s) => vai(s, 53.08, 53.7, [-1.75, 0.95, -3.1], [-1.85, 0.95, -3.0], [-2.4, 0.45, -1.4], [-2.4, 0.45, -1.4], 46, 44, 0.05, 0.08), { grade: FRIO }),
  plano(53.7, "mochila", M({ sem: ["prof", "monstro"], over: { al3: { p: [2.4, -0.09, -1.35] } } }), (s) => vai(s, 53.7, 54.1, [3.4, 0.62, -2.35], [3.35, 0.55, -2.2], [2.9, 0.24, -1.3], [2.9, 0.24, -1.3], 42, 40, -0.04, -0.06), { grade: FRIO }),
  plano(54.1, "aluno", M({ sem: ["prof", "monstro"], over: { al3: { pose: { bracoE: -1.6, bracoD: -1.6 } } } }), (s) => snap(s, 54.1, [2.4, 1.05, -1.4], [-0.3, 0.06, -1], 2.1, 1.6, 44), { mb: 1, grade: FRIO }),
  plano(54.95, "só sobrou o pó", M({ sem: ["prof", "monstro"], over: { teo: { e: { boca: "tremida" } } } }), (s) => vai(s, 54.95, 56.2, [-0.2, 0.32, -3.3], [-0.2, 0.42, -2.9], [-0.2, 0.75, 0.3], [-0.2, 0.85, 0.3], 58, 54), { grade: FRIO }),
  plano(56.2, "ele olha para nós", M({ sem: ["prof"] }), (s) => vai(s, 56.2, 57.35, [-0.75, 1.55, 1.75], [-0.6, 1.5, 1.55], [-0.15, 1.65, -3], [-0.15, 1.7, -3], 56, 54, 0.02, -0.03), { grade: FRIO }),
  plano(57.35, "FALTA", M({ sem: ["prof", "al1", "al2"] }), (s) => tremeSempre(vai(s, 57.35, 58.68, [0.6, 1.5, 0.1], [0.45, 1.65, -0.35], cabMon(s), cabMon(s), 50, 46, 0.05, 0), s, 0.01), { grade: FRIO }),
  plano(58.68, "UM", M({ sem: ["al7", "al8"], over: { caio: { e: { boca: "tremida", sob: "triste" }, pose: { cabecaZ: 0 } } } }), (s) => snap(s, 58.68, HC, [-0.2, 0.05, -1], 1.8, 1.25, 38), { grade: FRIO }),
  plano(59.4, "ALUNO", M({ sem: ["prof", "al1", "al2"] }), (s) => tremeSempre(snap(s, 59.42, add(cabMon(s), [0, -0.08, 0.2]), [-0.12, -0.08, 1], 2.6, 1.8, 44), s, 0.012), { mb: 1, grade: { ...FRIO, bloom: 1.1 } }),
];
// ================= D: escrever =================
const D: Plano[] = [
  plano(60.32, "ele veio buscar", M({ sem: ["al7", "al8", "teo", "malu", "prof"] }), (s) => vai(s, 60.32, 61.4, [0.75, 1.75, 4.75], [0.65, 1.7, 4.6], [-0.05, 1.45, -1], [-0.05, 1.5, -0.5], 60, 60, 0, 0.04), { grade: FRIO }),
  plano(61.38, "Caio se encolhe", M({ sem: ["al7", "al8"] }), (s) => vai(s, 61.38, 62.0, [-0.5, 1.6, 1.8], [-0.4, 1.5, 1.95], [0.05, 1.05, 3.35], [0.05, 1.08, 3.35], 46, 42, 0.06, 0.03), { grade: FRIO }),
  plano(61.98, "todo mundo corre", M({ sem: ["caio", "prof"] }), (s) => tremeSempre(vai(s, 61.98, 62.95, [2.6, 0.75, 4.75], [2.45, 0.8, 4.8], [0.6, 1.0, 0.8], [1.6, 1.0, 1.6], 66, 64, 0.05, -0.03), s, 0.018), { mb: 1, grade: FRIO }),
  plano(62.93, "eu não", M({ sem: ["prof", "al4", "al7", "al8", "al9", "malu"] }), (s) => vai(s, 62.93, 64.0, [0.35, 0.65, -0.55], [0.25, 0.75, -0.35], [0, 1.05, 0.95], [0, 1.1, 0.95], 52, 48, 0.08, 0.02), { grade: FRIO }),
  plano(64.0, "a ideia", M({ sem: ["prof", "malu", "monstro"], over: { teo: { r: PI } } }), (s) => snap(s, 64.12, [0, 1.3, 0.95], [-0.12, 0.0, -1], 1.7, 1.1, 40), { grade: FRIO }),
  plano(65.0, "a gente escreve!", M({ sem: ["prof"] }), (s) => tremeSempre({ pos: add([-2.9, 0.75, lerp(-3.7, -3.95, smooth(65, 66.1, s))], mao(s, 0.01)), look: [-1.9, 1.0, lerp(0.4, -2.2, smooth(65.2, 66.0, s))], fov: 66 }, s, 0.015), { mb: 1, grade: FRIO }),
  plano(66.1, "pega o giz", M({ sem: ["monstro"], over: { teo: { r: 0.3, pose: { bracoD: -2.75, bracoDz: 0.25, bracoE: -0.35, cabecaX: -0.08 }, e: { olhos: "determinado", boca: "sorriso", sob: "brava" } } } }), (s) => snap(s, 66.3, [-1.27, 1.45, -3.6], [0.35, -0.05, 1], 2.6, 2.2, 50), { grade: FRIO }),
  plano(66.72, "bem grande", M({ sem: ["monstro"] }), (s) => vai(s, 66.72, 67.75, [-0.4, 1.35, -0.7], [-0.15, 1.45, -1.0], [-0.4, 1.6, -4.3], [-0.1, 1.65, -4.3], 56, 54), { grade: FRIO }),
  plano(67.75, "Caio Luz", M({ sem: ["monstro"] }), (s) => vai(s, 67.75, 68.35, [1.9, 1.5, -3.55], [1.95, 1.5, -3.5], [0.35, 1.5, -4.0], [0.6, 1.5, -4.0], 54, 52, -0.05, 0), { mb: 1, grade: FRIO }),
  plano(68.35, "ele percebe", M(), (s) => snap(s, 68.6, add(cabMon(s), [0, -0.05, 0]), [0.22, -0.08, -1], 2.05, 1.8, 62), { mb: 1, grade: FRIO }),
  plano(68.85, "ele apagou", M({ monstro: { semPo: true } }), (s) => vai(s, 68.85, 69.6, [2.35, 2.4, -2.65], [2.25, 2.3, -2.6], [-0.1, 1.55, -4.2], [0.1, 1.55, -4.2], 62, 60, 0.05, 0.02), { mb: 1, grade: FRIO }),
  plano(69.6, "escrevi de novo", M({ sem: ["monstro"] }), (s) => vai(s, 69.6, 70.5, [0.3, 1.25, -1.4], [0.15, 1.35, -1.75], [-0.1, 1.65, -4.3], [0, 1.68, -4.3], 56, 52, -0.06, 0.03), { grade: FRIO }),
  plano(70.5, "mais rápido", M({ monstro: { semPo: true } }), (s) => treme(vai(s, 70.5, 71.1, [-2.6, 1.7, -2.5], [-2.5, 1.6, -2.6], [0.2, 1.6, -4.2], [0.3, 1.5, -4.0], 60, 58, -0.06, -0.02), s, T.ap2, 0.05), { mb: 1, grade: FRIO }),
  plano(71.1, "encurralado", M({ sem: ["monstro"] }), (s) => tremeSempre(vai(s, 71.1, 71.8, [0.55, 1.95, -1.55], [0.65, 1.8, -1.8], [1.0, 0.8, -3.35], [1.0, 0.78, -3.35], 46, 42, 0.1, 0.05), s, 0.01), { grade: FRIO }),
  plano(71.8, "a Malu pega um giz", (s) => M({ sem: ["monstro", "teo"], over: s > 72.0 ? { malu: { r: lerp(PI, 0.35, smooth(72.0, 72.22, s)), pose: { bracoD: lerp(-0.95, -2.75, smooth(72.1, 72.32, s)), bracoDz: 0.25, bracoE: -0.35, cabecaX: -0.06 }, e: { olhos: "determinado", boca: "sorriso", sob: "brava" } } } : {} })(s), (s) => vai(s, 71.8, 72.65, [2.75, 1.45, -1.35], [2.45, 1.4, -1.75], [1.95, 1.15, -3.6], [1.98, 1.35, -3.6], 54, 54), { mb: 1, grade: FRIO }),
  plano(72.65, "e escreve", M({ sem: ["monstro"] }), (s) => vai(s, 72.65, 73.05, [0.1, 1.55, -2.35], [0.15, 1.6, -2.45], [0.7, 1.75, -4.3], [0.7, 1.75, -4.3], 52, 50), { grade: FRIO }),
  plano(73.03, "o professor também", (s) => M({ sem: ["monstro", "malu", "teo"], over: { prof: { r: 0.3, naMao: <GizMao cor="#9dff9a" />, pose: { bracoD: lerp(-0.6, -2.7, smooth(73.25, 73.5, s)), bracoDz: 0.25, bracoE: -0.35, cabecaX: -0.04 }, e: { olhos: "determinado", boca: s > 73.3 ? "sorriso" : "reta", sob: "brava" } } } })(s), (s) => vai(s, 73.03, 74.2, [2.75, 1.5, -1.3], [2.6, 1.5, -1.65], [2.25, 1.55, -3.72], [2.32, 1.65, -3.72], 52, 52, 0.06, 0), { grade: FRIO }),
  plano(74.2, "a turma voltou!", M({ sem: ["caio", "monstro"] }), (s) => tremeSempre(vai(s, 74.2, 75.3, [1.1, 1.55, 1.5], [0.7, 1.6, 0.9], [3.9, 1.1, 4.0], [3.0, 1.05, 3.4], 58, 58, 0.05, 0), s, 0.015), { mb: 1, grade: FRIO }),
  plano(75.3, "correria", M({ sem: ["monstro"] }), (s) => tremeSempre(vai(s, 75.3, 75.95, [1.6, 0.5, -0.4], [1.6, 0.5, -0.7], [1.9, 1.0, 3.4], [1.7, 1.05, 3.2], 64, 64, -0.08, -0.04), s, 0.02), { mb: 1, grade: FRIO }),
  plano(75.95, "nome no quadro", M({ sem: ["monstro"] }), (s) => vai(s, 75.95, 76.68, [-0.55, 1.7, -0.6], [-0.6, 1.75, -0.8], [-0.78, 1.7, -4.3], [-0.78, 1.7, -4.3], 64, 62), { grade: FRIO }),
  plano(76.68, "nome na parede", M({ sem: ["monstro"] }), (s) => vai(s, 76.68, 77.4, [0.7, 1.6, -0.5], [0.95, 1.6, -0.8], [3.8, 1.5, -1.35], [3.8, 1.55, -1.45], 58, 56), { mb: 1, grade: FRIO }),
  plano(77.4, "nome no chão", M({ sem: ["monstro", "al5", "al7"] }), (s) => vai(s, 77.4, 78.0, [-0.25, 2.1, 0.0], [-0.15, 2.0, 0.1], [0, 0.3, 1.45], [0, 0.3, 1.4], 56, 52, 0.12, 0.05), { mb: 1, grade: FRIO }),
  plano(78.0, "nome no teto!", M({ sem: ["monstro", "al9"] }), (s) => vai(s, 78.0, 78.98, [0.1, 0.75, 0.2], [0.05, 0.85, 0.45], [-0.45, 2.35, 2.6], [-0.45, 2.45, 2.5], 64, 60, -0.06, -0.02), { mb: 1, grade: FRIO }),
  plano(78.98, "ele apagava um", M({ sem: ["prof"] }), (s) => vai(s, 78.98, 79.85, [-2.9, 1.5, -2.4], [-2.8, 1.45, -2.5], [-1.0, 1.5, -3.6], [-0.9, 1.5, -3.6], 62, 60), { mb: 1, grade: FRIO }),
  plano(79.85, "nasciam dez!", M({ sem: ["caio", "al5", "al7"] }), (s) => {
    const u = smoother(79.85, 81.0, s);
    const a = lerp(-0.7, 0.75, u);
    return { pos: add([Math.sin(a) * 2.7, lerp(1.9, 2.5, u), 2.1 + Math.cos(a) * 0.9], mao(s, 0.01)), look: [0, 1.5, -2.2], fov: 74, roll: lerp(0.06, -0.06, u) };
  }, { mb: 2, grade: { ...FRIO, bloom: 1.0 } }),
  plano(80.98, "engasgou", M({ sem: ["prof", "teo", "malu", "al9"] }), (s) => tremeSempre(vai(s, 80.98, 82.3, [0.4, 1.75, 1.7], [0.3, 1.85, 1.1], [-0.15, 1.95, -1.2], [-0.15, 2.0, -1.2], 50, 48, 0.04, -0.04), s, 0.012), { grade: FRIO }),
  plano(82.3, "inchou", M({ sem: ["prof", "al9"] }), (s) => tremeSempre(vai(s, 82.3, 83.24, [0.0, 0.55, 2.2], [0.0, 0.6, 2.0], [-0.15, 1.65, -1.5], [-0.15, 1.7, -1.5], 62, 72, -0.06, 0.05), s, 0.01 + 0.03 * smooth(82.4, 83.2, s)), { mb: 1, grade: { ...FRIO, bloom: 1.2 } }),
  plano(83.24, "EXPLODIU", (s) => (
    <Mundo5
      s={s}
      sem={["al9", "al5", "al7"]}
      extra={
        <>
          <Choque c={[-0.15, 1.5, -1.5]} u={clamp((s - 83.29) / 0.6)} raio={7} cor="#ffe9b0" rot={[0, 0, 0]} />
          <RaiosLuz c={[-0.15, 1.5, -1.6]} u={smooth(83.28, 83.4, s) * (1 - smooth(83.5, 84.0, s))} n={18} comp={6} cor="#fff0c0" />
          {s < 83.45 && s > 83.27 && <pointLight position={[-0.1, 1.6, -0.6]} intensity={60} color="#fff4d8" distance={9} />}
        </>
      }
    />
  ), (s) => treme(vai(s, 83.24, 84.1, [0.2, 1.5, 2.9], [0.15, 1.45, 3.05], [-0.1, 1.55, -2], [-0.1, 1.55, -2], 62, 66), s, 83.28, 0.14, 3), { mb: 1, grade: { bloom: 1.2, sat: 0.12 } }),
  plano(84.08, "chuva de cor", M({ sem: ["prof", "teo"] }), (s) => vai(s, 84.08, 84.85, [-0.35, 1.35, -0.6], [-0.45, 1.4, -0.8], [-0.75, 1.4, -3.6], [-0.75, 1.42, -3.6], 62, 60, 0.04, 0), { grade: { sat: 0.12 } }),
];
// ================= E: a volta e a virada =================
const E: Plano[] = [
  plano(84.8, "os alunos voltam", M({ sem: ["teo", "malu", "prof", "al4", "al5", "al6", "al7", "al8", "al9", "caio"] }), (s) => vai(s, 84.8, 86.15, [-1.3, 1.65, -4.0], [1.0, 1.6, -4.0], [-0.9, 0.95, -1.2], [0.7, 0.95, -1.2], 62, 60), { mb: 1, grade: { sat: 0.1 } }),
  plano(86.15, "o Caio volta", M({ sem: ["al4", "al5", "al6", "al7", "al8", "al9"] }), (s) => vai(s, 86.15, 87.75, [0.45, 0.7, 0.75], [0.25, 1.25, 0.95], [0, 0.6, 2.65], [0, 1.15, 2.65], 50, 44), { grade: { sat: 0.08, bloom: 1.1 } }),
  plano(87.75, "de carne e osso", M({ sem: ["al4", "al5", "al6", "al7", "al8", "al9"] }), (s) => snap(s, 87.8, [0, 1.24, 2.6], [0.18, 0.02, -1], 1.7, 1.25, 40), { grade: { sat: 0.1 } }),
  plano(88.45, "a gente venceu!", M(), (s) => tremeSempre(vai(s, 88.45, 89.7, [0.5, 0.95, 0.35], [-0.4, 1.0, 0.25], [0, 1.2, 2.9], [0, 1.25, 2.9], 66, 64, 0.06, -0.05), s, 0.01), { mb: 1, grade: { sat: 0.12 } }),
  plano(89.7, "até a sexta seguinte", M({ sem: ["prof"] }), (s) => vai(s, 89.7, 90.55, [-0.9, 1.95, -2.2], [-1.3, 2.15, -2.8], [-1.35, 2.25, -4.4], [-1.52, 2.35, -4.4], 50, 46)),
  plano(90.55, "tudo normal", M(), (s) => vai(s, 90.55, 91.45, [-2.7, 2.3, 4.6], [-2.5, 2.2, 4.3], [0.4, 0.9, -1.2], [0.4, 0.9, -1.4], 60, 58)),
  plano(91.45, "Caio Luz?", M(), (s) => snap(s, 91.45, add(HP, [0, -0.06, 0]), [0.25, -0.03, 1], 2.2, 1.55, 40)),
  plano(92.24, "presente!", M({ sem: ["al7", "al8"] }), (s) => snap(s, 92.26, [0, 1.2, 3.95], [0.1, 0.02, -1], 2.3, 1.55, 46)),
  plano(93.2, "Téo Andrade?", M(), (s) => vai(s, 93.2, 94.35, [0.15, 1.5, -1.6], [0.35, 1.52, -1.8], add(HP, [0, -0.06, 0]), add(HP, [0, -0.06, 0]), 40, 37)),
  plano(94.35, "presente, professor", M({ sem: ["al1", "al2"] }), (s) => vai(s, 94.35, 95.6, [-0.65, 1.35, -1.35], [-0.7, 1.35, -1.15], [-0.8, 1.28, 0.35], [-0.8, 1.28, 0.35], 50, 46)),
  plano(95.6, "PRESENTE!", M({ sem: ["al1", "al2"] }), (s) => vai(s, 95.6, 96.45, [-0.5, 0.95, -1.35], [-0.55, 0.95, -1.2], [-0.8, 1.4, 0.65], [-0.8, 1.42, 0.65], 58, 56, 0.05, -0.03)),
  plano(96.45, "ele olha a carteira", M({ sem: ["teo", "al1", "al9"] }), (s) => vai(s, 96.45, 97.9, [-0.45, 1.75, -1.9], [-0.7, 1.55, -1.05], [-0.8, 0.72, 0.3], [-0.8, 0.68, 0.25], 50, 44)),
  plano(97.9, "vira a página", (s) => <Mundo5 s={s} extra={mesaLivro(true, 0, smoother(98.0, 98.6, s))} />, (s) => vai(s, 97.9, 98.9, [2.95, 1.65, -2.4], [2.85, 1.55, -2.45], [2.62, 0.82, -3.0], [2.6, 0.84, -3.0], 42, 40, 0.08, 0.03)),
  plano(98.9, "foi aí que eu lembrei", M({ sem: ["al1", "al2"] }), (s) => {
    // zoom contrário: a câmera chega e a lente abre
    const u = smoother(98.9, 100.0, s);
    const d = lerp(2.5, 0.75, u);
    return { pos: add([-0.8, 1.42, 0.67 - d], mao(s, 0.006)), look: [-0.8, 1.34, 0.67], fov: lerp(24, 68, u) };
  }),
  plano(100.0, "naquele dia", (s) => <Mundo5 s={77.6 + (s - 100)} sem={["monstro"]} clima={{ ...DIA, sol: 0.55, lamp: 0.25 }} />, (s) => vai(s, 100, 101.0, [0.5, 1.5, -1.7], [0.6, 1.55, -1.85], [1.38, 1.75, -4.3], [1.4, 1.8, -4.3], 50, 47), { grade: LEMB }),
  plano(101.0, "todo mundo escreveu", (s) => <Mundo5 s={77.2 + (s - 101)} sem={["monstro"]} clima={{ ...DIA, sol: 0.55, lamp: 0.25 }} />, (s) => vai(s, 101, 101.8, [1.3, 1.5, -0.3], [1.4, 1.5, -0.6], [3.8, 1.5, -1.2], [3.8, 1.55, -1.4], 56, 54), { grade: LEMB }),
  plano(101.8, "o próprio nome", (s) => <Mundo5 s={78.3 + (s - 101.8)} sem={["monstro", "al5", "al7"]} clima={{ ...DIA, sol: 0.55, lamp: 0.25 }} />, (s) => vai(s, 101.8, 102.6, [-0.4, 1.9, 0.25], [-0.3, 1.8, 0.3], [0, 0.3, 1.5], [0, 0.3, 1.45], 54, 50, 0.1, 0.05), { grade: LEMB }),
  plano(102.6, "e eu… só o do Caio", (s) => <Mundo5 s={75.6 + (s - 102.6)} sem={["monstro", "malu", "prof"]} clima={{ ...DIA, sol: 0.55, lamp: 0.25 }} />, (s) => vai(s, 102.6, 103.65, [-0.65, 1.55, -0.6], [-0.7, 1.65, -0.85], [-0.78, 1.65, -4.3], [-0.78, 1.72, -4.3], 62, 60), { grade: LEMB }),
  plano(103.62, "a mão vira giz", (s) => (
    <Mundo5
      s={s}
      sem={["teo", "al1", "al2"]}
      extra={
        <Ator2 s={s} />
      }
    />
  ), (s) => vai(s, 103.62, 104.45, [-0.35, 1.42, -0.85], [-0.42, 1.4, -0.75], [-0.75, 1.1, 0.3], [-0.75, 1.12, 0.3], 50, 46), { grade: { sat: -0.05, vinheta: 0.55 } }),
  plano(T.fim, "o mesmo começo", M(), (s) => LOOP(smooth(T.fim, 106.1, s)), { grade: { vinheta: 0.5 } }),
  plano(106.1, "ele chama o meu nome", M(), (s) => vai(s, 106.1, 107.0, [0.1, 1.55, -1.5], [0.35, 1.58, -1.8], add(HP, [0, -0.08, 0]), add(HP, [0, -0.08, 0]), 42, 38), { mb: 1 }),
  plano(107.0, "Téo Andrade, apagado", (s) => <Mundo5 s={s} extra={mesaLivro(true, smooth(107.05, 107.4, s))} />, (s) => camLivro(s, 106.6, 107.6, true), { mb: 1 }),
  plano(107.5, "ninguém responde", M({ sem: ["al7", "al8"] }), (s) => vai(s, 107.5, 108.45, [0.35, 1.45, 1.55], [0.25, 1.35, 1.95], [0, 1.02, 3.95], [0, 1.08, 3.95], 50, 46), { grade: { vinheta: 0.5 } }),
  plano(108.45, "e você?", M({ sem: ["al7", "al8"] }), (s) => vai(s, 108.45, 110.15, [-0.15, 1.3, 2.35], [-0.05, 1.25, 2.75], [0, 1.18, 3.9], [0, 1.18, 3.9], 44, 38), { grade: { vinheta: 0.5, bloom: 1 } }),
  plano(110.15, "segue e comenta", M({ sem: ["al7", "al8"] }), (s) => vai(s, 110.15, 111.9, [0.35, 1.2, 2.35], [0.2, 1.22, 2.45], [0, 1.18, 3.9], [0, 1.2, 3.9], 48, 46, 0.03, -0.02), { grade: { vinheta: 0.5, bloom: 1 } }),
  plano(111.9, "a carteira vazia (emenda)", (s) => <Mundo5 s={s} sala={{ velha: velhaEm(0) }} extra={<Estouro c={[0, 0.8, 3.95]} dt={s - 111.98} tam={[0.35, 0.6, 0.25]} forca={0.7} dura={1.2} n={50} seed={61} op={0.3} grao={0.7} />} />, (s) => LOOP(0.0 * s)),
];
import { Some } from "./giz";
import { teoEm } from "./mundo5";
// Téo olha a própria mão virando giz
const Ator2: React.FC<{ s: number }> = ({ s }) => {
  const u = smooth(103.65, 104.4, s) * 0.8;
  const a = teoEm(100)!;
  const p = { ...a, some: undefined, pose: { bracoD: -1.75, bracoDz: -0.25, bracoE: -0.4, cabecaX: 0.32, cabecaY: -0.25 }, e: { olhos: "bolinha", boca: "tremida", sob: "triste" } as const, s: undefined };
  return (
    <>
      <Some k="t-carne" u={u} y0={0} h={1.75}>
        <Ator {...p} />
      </Some>
      <Some k="t-giz" u={u} inv y0={0} h={1.75}>
        <Ator {...p} k="teoGiz" />
      </Some>
      <Estouro c={[-0.55, 1.1, 0.1]} dt={s - 103.7} tam={[0.12, 0.12, 0.12]} forca={0.4} dura={1.4} n={24} seed={71} op={0.12} grao={0.35} />
    </>
  );
};
export const PLANOS5: Plano[] = [...A, ...B, ...C1, ...D, ...E];
void W; void Relogio; void QD; void S5; void Sala5; void MaoApagador; void Escrita; void CAD; void monstroEm; void TEO_S;
