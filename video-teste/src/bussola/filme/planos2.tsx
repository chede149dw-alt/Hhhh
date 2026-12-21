// Planos 39–96: dentro da névoa, a mina do fole, o clímax, a cura e o gancho final.
import * as THREE from "three";
import React from "react";
import { Mundo } from "../Mundo";
import { Nevoa, Mina, Interior, abertura, ALAVANCA_GRANDE, COFRE, FOLE_L, BICO } from "./sets";
import { Povo, gerarPovo, EstadoPovo, PessoaPovo, CapaceteOco, ChapeuTiao, LampiaoMao } from "./personagens";
import { Bussola } from "../Bussola";
import { JANELA_POS, TORRE, TORRE_FRENTE, PORTAO } from "./vila";
import {
  INSERT_G, Plano, W, C, fala, andar, ponta, Ator, cabeca, CamF, orbita, tremida, add, visor, agulhaTreme, InsertBussola, BussolaNaMao, LEMBRANCA,
  clamp, lerp, smooth, smoother, mix3, V3, Expr, TOTAL, FPS,
} from "./kit";

const cam = (pos: V3, look: V3, fov = 35, o: Partial<CamF> = {}): CamF => ({ pos, look, fov, ...o });
const s30 = (f: number) => f / 30;

// ================= DENTRO DA NÉVOA =================
// trilha dos Ocos: reta em z = -6, eles andam para +x
const TEO_N: V3 = [0, 0, -1.6];
const TIAO_N: V3 = [-0.9, 0, -1.1];
const FILA = gerarPovo(70, 5);
const VEL_FILA = 1.05; // m/s
const filaEstado = (aparece: number, xmin = -60) => (i: number, t: number, _p: PessoaPovo): EstadoPovo => {
  const esp = 1.7;
  const x = xmin + i * esp + t * VEL_FILA - 40;
  const vis = i / FILA.length < aparece;
  return { x, y: 0, z: -6 + Math.sin(i * 1.7) * 0.25, rot: Math.PI / 2, passo: t * 5.5 + i, carrega: true, some: !vis || x < -45 || x > 45 };
};
const Fila: React.FC<{ t: number; aparece?: number }> = ({ t, aparece = 1 }) => <Povo pessoas={FILA} t={t} estado={filaEstado(aparece)} />;

// Téo e Tião agachados à beira da trilha
const Dupla: React.FC<{ s: number; teoE?: Expr; tiaoE?: Expr; teoPose?: object; tiaoPose?: object; luz?: number; v?: { texto: string; brilho: number } }> = ({ s, teoE, tiaoE, teoPose, tiaoPose, luz = 2.5, v }) => (
  <>
    <Ator
      k="teo"
      p={TEO_N}
      r={Math.PI + 0.3}
      pose={{ tronco: 0.25, bracoD: -1.25, bracoDz: -0.2, ...(teoPose ?? {}) }}
      e={teoE ?? { olhos: "bolinha", boca: "reta", sob: "alta" }}
      naMao={<BussolaNaMao texto={v?.texto ?? "640"} brilho={v?.brilho ?? 0.85} agulha={agulhaTreme(s)} luz={luz} />}
    />
    <Ator k="tiao" p={TIAO_N} r={Math.PI + 0.1} pose={{ tronco: 0.3, ...(tiaoPose ?? {}) }} e={tiaoE ?? { olhos: "bolinha", boca: "o", sob: "alta" }} />
  </>
);
const nevoa = (t: number, dens = 0.085) => <Nevoa t={t} densidade={dens} />;

// insert genérico num cenário qualquer
function insertEm(t0: number, valor: string, trava: number, antes: string | undefined, cenario: (f: number) => React.ReactNode, A: V3, dir: V3, o: { luz?: number; manga?: string; zoom?: number } = {}): Plano {
  const L = Math.hypot(...dir);
  const u: V3 = [dir[0] / L, dir[1] / L, dir[2] / L];
  const camP = (k: number): V3 => add(A, [u[0] * lerp(0.5, 0.4 / (o.zoom ?? 1), k), u[1] * lerp(0.5, 0.4, k), u[2] * lerp(0.5, 0.4 / (o.zoom ?? 1), k)]);
  return {
    t0,
    nome: `insert-${valor}`,
    grade: INSERT_G,
    cena: (f, d) => {
      const s = t0 + s30(f);
      const v = visor(s, trava, valor, antes);
      const k = smoother(0, 1, f / d);
      return (
        <>
          {cenario(f)}
          <InsertBussola A={A} cam={camP(k)} texto={v.texto} brilho={v.brilho} agulha={agulhaTreme(s)} luz={o.luz ?? 1.5} manga={o.manga} />
        </>
      );
    },
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      return cam(camP(k), A, 30, { foco: A, bokeh: 7, roll: 0.035 });
    },
  };
}
const A_N: V3 = [TEO_N[0] - 0.25, 0.95, TEO_N[2] - 0.45];

// ================= MINA =================
const MINA_OCOS = gerarPovo(46, 9);
// 0-11: alavancas laterais (6 alavancas, 2 por alavanca) | 12-27: fila de baldes até o cofre | 28-45: em volta
const minaEstado = (cura: number, tCura: number) => (i: number, t: number, p: PessoaPovo): EstadoPovo => {
  const queda = cura > 0 ? t - tCura - ((i * 0.137) % 1) * 0.9 : -1;
  const livre = queda > 0;
  const rosto = queda < 0.4 ? 0 : queda < 0.7 ? 1 : queda < 1.3 ? 2 : 3;
  if (i < 12) {
    const lev = Math.floor(i / 2);
    const s = lev < 3 ? -1 : 1;
    const z = -3 + (lev % 3) * 4 + (i % 2 ? 0.6 : -0.6);
    const ritmo = Math.sin(t * 1.6) * (lev % 2 ? -1 : 1) * s;
    return { x: s * 12.6, y: 0, z, rot: s < 0 ? Math.PI / 2 : -Math.PI / 2, empurra: livre ? 0 : 0.8 + 0.2 * ritmo, inclina: livre ? 0 : 0.35 + 0.15 * ritmo, queda, rosto, bracosCima: livre && rosto === 3 ? 1 : 0 };
  }
  if (i < 28) {
    const k = i - 12;
    if (livre) {
      const a = k * 0.9;
      return { x: COFRE.x - 6 + Math.cos(a) * 3, y: 0, z: COFRE.z + 8 + Math.sin(a) * 2.5, rot: Math.PI * 0.9, queda, rosto, bracosCima: rosto === 3 ? 1 : 0 };
    }
    const u = (((t * 0.06 + k / 16) % 1) + 1) % 1;
    const a: V3 = [12, 0, 32],
      b: V3 = [COFRE.x + 1.8, 0, COFRE.z + 1.4];
    const pos = mix3(a, b, u);
    return { x: pos[0], y: 0, z: pos[2], rot: Math.atan2(b[0] - a[0], b[2] - a[2]), passo: t * 5.5 + k, carrega: true, queda, rosto };
  }
  const k = i - 28;
  const ang = (k / 18) * Math.PI * 2;
  const zc = -2 + Math.sin(ang) * 12;
  const xc0 = Math.cos(ang) * 19;
  const xc = zc > 5 ? Math.sign(xc0 || 1) * Math.max(Math.abs(xc0), 10) : xc0;
  return { x: xc, y: 0, z: zc, rot: Math.atan2(-xc, -(zc + 2)), carrega: !livre && k % 2 === 0, queda, rosto, bracosCima: livre && rosto === 3 ? 1 : 0, passo: livre ? undefined : t * 2 + k };
};
const LIA_ALAV: V3 = [ALAVANCA_GRANDE.x, 0, ALAVANCA_GRANDE.z + 4.4];
const alavGrande = (t: number, reverso = 0) => lerp(0.12 + 0.1 * Math.sin(t * 1.6), -0.32, reverso);
const mina = (t: number, o: { reverso?: number; vortice?: number; nevoa?: number; ouro?: number; cura?: number; tCura?: number; semOcos?: boolean } = {}) => (
  <>
    <Mina t={t} ang={abertura(t, 1.6, o.reverso ?? 0)} alavanca={alavGrande(t, o.reverso ?? 0)} nevoa={o.nevoa ?? 1} vortice={o.vortice ?? 0} ouro={o.ouro ?? 0} />
    {!o.semOcos && <Povo pessoas={MINA_OCOS} t={t} estado={minaEstado(o.cura ?? 0, o.tCura ?? 0)} />}
  </>
);
// a Lia de capacete empurrando a alavanca grande
const LiaAlavanca: React.FC<{ t: number; reverso?: number; semCapacete?: boolean; e?: Expr; r?: number }> = ({ t, reverso = 0, semCapacete, e, r = Math.PI }) => {
  const a = alavGrande(t, reverso);
  return (
    <Ator
      k={semCapacete ? "lia" : "liaCap"}
      p={[LIA_ALAV[0], 0, LIA_ALAV[2] - 0.2]}
      r={r}
      pose={{ bracoE: -1.7 - a * 1.2, bracoD: -1.7 - a * 1.2, tronco: 0.2 + a * 0.5 }}
      e={e ?? { olhos: "semi", boca: "reta", sob: "nenhuma" }}
    />
  );
};
// onde Téo e Tião ficam na mina (atrás da Lia, vindos da trilha)
const TEO_M: V3 = [1.6, 0, LIA_ALAV[2] + 3.6];
const TIAO_M: V3 = [3.0, 0, LIA_ALAV[2] + 4.4];
const GUARD_M: V3 = [1.9, 0, LIA_ALAV[2] + 4.5];

// ================= CURA =================
const tCuraMina = () => W("n10", "capacetes") - 0.35;

export const PLANOS_2: Plano[] = [
  // P39 não dava pra ver a própria mão
  {
    t0: W("n06", "la") - 0.08,
    nome: "nevoa-mao",
    cena: (f, d) => {
      const s = s30(f);
      return (
        <>
          {nevoa(s, lerp(0.32, 0.22, f / d))}
          <Ator k="teo" p={[0, 0, 0]} r={Math.PI} pose={{ bracoD: -1.55, bracoDz: -0.15, bracoE: -0.2, cabecaX: 0.05 }} e={{ olhos: "bolinha", boca: "o", sob: "alta", olharX: -0.4 }} />
          <Ator k="tiao" p={[-0.9, 0, 0.5]} r={Math.PI + 0.2} pose={{ bracoE: -1.4, bracoD: -1.2 }} e={{ olhos: "fechado", boca: "tremida", sob: "triste" }} />
        </>
      );
    },
    cam: (f, d) => {
      const h = cabeca([0, 0, 0]);
      const k = smoother(0, 1, f / d);
      return cam([h[0] + 0.5, h[1] - 0.1, h[2] - lerp(2.0, 1.6, k)], [h[0] - 0.05, h[1] - 0.25, h[2]], 36, { foco: [0.1, 1.0, -0.6], bokeh: 4 });
    },
  },
  // P40 só a bússola brilhava (luz de baixo nos rostos)
  {
    t0: W("n06", "so", 2) - 0.06,
    nome: "nevoa-brilho",
    cena: (f) => {
      const s = s30(f);
      return (
        <>
          <Nevoa t={s + 2} densidade={0.2} luz={0.35} />
          <Ator k="teo" p={[0, 0, 0]} r={Math.PI + 0.25} pose={{ bracoD: -1.2, bracoDz: -0.25, cabecaX: 0.3 }} e={{ olhos: "normal", boca: "o", sob: "alta", olharY: 0.8 }} naMao={<BussolaNaMao texto="1000" brilho={0.9} agulha={agulhaTreme(s)} luz={4} />} />
          <Ator k="tiao" p={[-0.75, 0, -0.35]} r={Math.PI - 0.5} pose={{ cabecaX: 0.3, bracoE: -0.3 }} e={{ olhos: "bolinha", boca: "o", sob: "alta", olharY: 0.8, olharX: 0.6 }} />
        </>
      );
    },
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      const alvo: V3 = [-0.3, 1.25, -0.15];
      return cam(orbita(alvo, Math.PI + 0.25, lerp(1.9, 1.6, k), -0.35), alvo, 36, { foco: alvo, bokeh: 4 });
    },
  },
  // P41 INSERT 873 → 640
  {
    ...insertEm(W("n06", "oitocentos") - 0.2, "873", W("n06", "oitocentos") - 0.02, undefined, (f) => (
      <>
        {nevoa(s30(f) + 4, 0.14)}
        <Ator k="teo" p={TEO_N} r={Math.PI + 0.3} e={{ olhos: "determinado", boca: "reta", sob: "normal" }} />
      </>
    ), A_N, [0.15, 0.25, -1]),
    nome: "insert-873-640",
    cena: (f, d) => {
      const t0 = W("n06", "oitocentos") - 0.2;
      const s = t0 + s30(f);
      const t640 = W("n06", "seiscentos") - 0.02;
      const v = s < t640 - 0.3 ? visor(s, W("n06", "oitocentos") - 0.02, "873") : visor(s, t640, "640", "873");
      const k = smoother(0, 1, f / d);
      const L = Math.hypot(0.15, 0.25, 1);
      const camP = add(A_N, [(0.15 / L) * lerp(0.5, 0.4, k), (0.25 / L) * lerp(0.5, 0.4, k), (-1 / L) * lerp(0.5, 0.4, k)]);
      return (
        <>
          {nevoa(s30(f) + 4, 0.14)}
          <Ator k="teo" p={TEO_N} r={Math.PI + 0.3} e={{ olhos: "determinado", boca: "reta", sob: "normal" }} />
          <InsertBussola A={A_N} cam={camP} texto={v.texto} brilho={v.brilho} agulha={agulhaTreme(s)} luz={2} />
        </>
      );
    },
  },
  // P42 uma luz veio na nossa direção
  {
    t0: W("n06", "uma") - 0.14,
    nome: "nevoa-uma-luz",
    cena: (f) => {
      const s = s30(f);
      const x = -18 + f * 0.035;
      return (
        <>
          {nevoa(s + 8, 0.11)}
          <Dupla s={s} />
          <group position={[x, 0, -6]}>
            <Ator k="oco" p={[0, 0, 0]} r={Math.PI / 2} pose={{ ...andar(s * 5.5, 0.5), bracoD: -1.15, bracoE: -1.15 }} />
            <pointLight position={[0.9, 1.0, 0]} color="#3ab8ff" intensity={6} distance={6} decay={2} />
          </group>
        </>
      );
    },
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      return cam([1.6, 1.2, 1.8 - k * 0.3], [-10, 1.1, -5], 36, { foco: [-0.4, 1.1, -1.3], bokeh: 3 });
    },
  },
  // P43 depois outra… depois cem
  {
    t0: W("n06", "depois") - 0.12,
    nome: "nevoa-cem",
    mb: 6,
    cena: (f, d) => {
      const s = s30(f);
      const ap = smooth(0, 1, f / d);
      return (
        <>
          {nevoa(s + 10, 0.07)}
          <Dupla s={s} teoE={{ olhos: "bolinha", boca: "o", sob: "alta", suor: true }} tiaoE={{ olhos: "bolinha", boca: "aberta", sob: "alta" }} />
          <Povo pessoas={FILA} t={s + 8} estado={filaEstado(lerp(0.04, 1, Math.pow(ap, 1.6)))} />
        </>
      );
    },
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      return cam([lerp(2.2, 3.5, k), lerp(1.4, 2.6, k), lerp(3, 5, k)], [-6, 1.0, -6], lerp(38, 44, k), { foco: [-0.5, 1.1, -1.3], bokeh: 2 });
    },
  },
  // P44 gente de capacete em fila, carregando pedra brilhante (travelling)
  {
    t0: W("n06", "gente", 2) - 0.1,
    nome: "nevoa-fila",
    mb: 1,
    cena: (f) => {
      const s = s30(f);
      return (
        <>
          {nevoa(s + 14, 0.06)}
          <Fila t={s + 14} />
        </>
      );
    },
    cam: (f) => {
      const x = -4 + s30(f) * VEL_FILA * 0.8;
      return cam([x + 1.2, 1.0, -1.2], [x - 1.5, 1.3, -6], 34, { foco: [x - 0.8, 1.3, -6], bokeh: 3, roll: -0.03 });
    },
  },
  // P45 "Os Ocos." — capacete passando, contra-plongée
  {
    t0: W("n06", "os") - 0.12,
    nome: "nevoa-ocos",
    mb: 1,
    cena: (f) => {
      const s = s30(f);
      return (
        <>
          {nevoa(s + 18, 0.07)}
          <Fila t={s + 18} />
        </>
      );
    },
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      void k;
      const x = -4 + s30(f) * VEL_FILA * 0.8;
      return cam([x + 1.0, 0.55, -2.0], [x - 1.0, 1.6, -6], 36, { foco: [x - 0.8, 1.5, -6], bokeh: 3, roll: 0.05 });
    },
  },
  // P46 não atacavam: um Oco passa colado na câmera
  {
    t0: W("n06", "nao", 2) - 0.08,
    nome: "nevoa-passa-colado",
    mb: 10,
    cena: (f) => {
      const s = s30(f);
      const x = -2.4 + s * 1.6;
      return (
        <>
          {nevoa(s + 22, 0.09)}
          <Dupla s={s} teoE={{ olhos: "bolinha", boca: "reta", sob: "alta", suor: true }} />
          <Ator k="oco" p={[x, 0, -2.6]} r={Math.PI / 2} pose={{ ...andar(s * 5.5, 0.5), bracoD: -1.15, bracoE: -1.15 }} />
          <pointLight position={[x + 0.9, 1.0, -2.6]} color="#3ab8ff" intensity={5} distance={5} decay={2} />
          <group position={[x + 0.47, 0.8, -2.6]}>
            <mesh>
              <cylinderGeometry args={[0.16, 0.13, 0.24, 10]} />
              <meshStandardMaterial color="#7a5a3a" />
            </mesh>
          </group>
        </>
      );
    },
    cam: () => cam([2.8, 1.55, 1.0], [-0.6, 1.1, -2.6], 36, { foco: [-0.2, 1.15, -2.6], bokeh: 3 }),
  },
  // P47 o Téo prende a respiração
  {
    t0: W("n06", "so", 3) - 0.08,
    nome: "nevoa-respira",
    cena: (f) => {
      const s = s30(f);
      return (
        <>
          {nevoa(s + 25, 0.1)}
          <Dupla
            s={s}
            teoE={{ olhos: "fechado", boca: "reta", sob: "triste", suor: true, corado: true }}
            tiaoE={{ olhos: "bolinha", boca: "nenhuma", sob: "alta", suor: true }}
            tiaoPose={{ bracoE: -2.2, bracoD: -2.0, bracoEz: -0.4, bracoDz: -0.4 }}
          />
          <Fila t={s + 25} />
        </>
      );
    },
    cam: (f, d) => {
      const h = cabeca(TEO_N);
      const k = smoother(0, 1, f / d);
      return cam([h[0] - 0.55, h[1] - 0.25, h[2] - lerp(1.6, 1.35, k)], [h[0], h[1] - 0.15, h[2]], 34, { foco: [h[0], h[1] - 0.1, h[2]], bokeh: 5 });
    },
  },
  // P48 INSERT 500
  insertEm(W("n06", "quinhentos") - 0.15, "500", W("n06", "quinhentos") - 0.02, "640", (f) => (
    <>
      {nevoa(s30(f) + 28, 0.12)}
      <Fila t={s30(f) + 28} />
    </>
  ), A_N, [0.15, 0.25, -1]),
  // P49 o Tião reconheceu um
  {
    t0: W("n06", "reconheceu") - 0.4,
    nome: "tiao-aponta",
    cena: (f) => {
      const s = s30(f);
      return (
        <>
          {nevoa(s + 30, 0.1)}
          <Dupla s={s} tiaoE={{ olhos: "bolinha", boca: "aberta", sob: "alta", olharX: -0.7 }} tiaoPose={{ bracoD: -1.6, bracoDz: 0.3, tronco: 0.1 }} />
          <Fila t={s + 30} />
        </>
      );
    },
    cam: (f, d) => {
      const h = cabeca(TIAO_N);
      const k = smoother(0, 1, f / d);
      return cam([h[0] + 0.6, h[1] - 0.2, h[2] - lerp(1.8, 1.5, k)], [h[0], h[1] - 0.15, h[2]], 34, { foco: h, bokeh: 5 });
    },
  },
  // P50 "É o padeiro!" (cochichando alto)
  {
    t0: C("t1").ini - 0.05,
    nome: "tiao-padeiro",
    cena: (f) => {
      const s = C("t1").ini - 0.05 + s30(f);
      return (
        <>
          {nevoa(s30(f) + 32, 0.1)}
          <Dupla s={s} teoPose={{ cabecaY: 0.4 }} tiaoE={{ olhos: "bolinha", boca: fala(s, ["t1"], "o"), sob: "alta", suor: true }} tiaoPose={{ bracoD: -1.5, bracoDz: 0.2, cabecaY: -0.35 }} />
        </>
      );
    },
    cam: (f, d) => {
      const h = cabeca(TIAO_N);
      const k = smoother(0, 1, f / d);
      return cam([h[0] - 0.1, h[1] - 0.12, h[2] - lerp(1.3, 1.1, k)], [h[0], h[1] - 0.08, h[2]], 32, { foco: h, bokeh: 6, roll: 0.03 });
    },
  },
  // P51 o padeiro de capacete passa: "Sumiu no inverno!"
  {
    t0: W("t1", "sumiu") - 0.1,
    nome: "padeiro-oco",
    mb: 1,
    cena: (f) => {
      const s = s30(f);
      const x = -2.2 + s * 1.05;
      return (
        <>
          {nevoa(s + 35, 0.08)}
          <Ator k="padeiroOco" p={[x, 0, -6]} r={Math.PI / 2} pose={{ ...andar(s * 5.5, 0.5), bracoD: -1.15, bracoE: -1.15 }} />
          <pointLight position={[x + 0.9, 1.0, -6]} color="#3ab8ff" intensity={5} distance={5} decay={2} />
        </>
      );
    },
    cam: (f) => {
      const x = -2.2 + s30(f) * 1.05;
      return cam([x + 1.4, 1.2, -3.2], [x, 1.05, -6], 34, { foco: [x, 1.1, -6], bokeh: 4 });
    },
  },
  // P52 INSERT 312
  insertEm(W("n07", "trezentos") - 0.15, "312", W("n07", "trezentos") - 0.02, "500", (f) => (
    <>
      {nevoa(s30(f) + 38, 0.12)}
      <Fila t={s30(f) + 38} />
    </>
  ), A_N, [0.15, 0.25, -1]),
  // P53 todo capacete tinha a chave do Guardião gravada
  {
    t0: W("n07", "todo") - 0.12,
    nome: "capacete-chave",
    cena: (f) => {
      const s = s30(f);
      return (
        <>
          {nevoa(s + 40, 0.07)}
          <Ator k="oco" p={[0, 0, -6]} r={0.35} pose={{ bracoD: -1.15, bracoE: -1.15, cabecaX: -0.1 }} />
        </>
      );
    },
    cam: (f, d) => {
      const h: V3 = [0, cabeca([0, 0, -6])[1] + 0.1, -6];
      const k = smoother(0, 1, f / d);
      return cam(orbita(h, 0.35 + lerp(0.25, 0, k), lerp(1.4, 0.95, k), 0.12), h, 30, { foco: [h[0], h[1] + 0.03, h[2] + 0.2], bokeh: 6 });
    },
  },
  // P54 lembrança rápida: a chave no peito do Guardião
  {
    t0: W("n07", "gravada") - 0.05,
    nome: "chave-peito",
    grade: { sat: -0.2, vinheta: 0.6 },
    cena: (f) => (
      <>
        <Mundo frame={2400 + f} preset="noite" festa={false} multidao={false} alvoSombra={[80, 0, 0]} luzes={0.8} />
        <Ator k="guardiao" p={[PORTAO.x - 3.2, PORTAO.y, 0.2]} r={-Math.PI / 2} pose={{ bracoD: -1.2 }} naMao={<group position={[0, -0.3, 0]} scale={1 / 0.3}><LampiaoMao luz={2.2} /></group>} />
      </>
    ),
    cam: (f, d) => {
      const g: V3 = [PORTAO.x - 3.2, PORTAO.y + 0.75, 0.2];
      const k = smoother(0, 1, f / d);
      return cam([g[0] - lerp(1.2, 0.85, k), g[1] + 0.05, g[2]], g, 32, { foco: g, bokeh: 6 });
    },
  },
  // P55 INSERT 100
  insertEm(W("n07", "cem") - 0.14, "100", W("n07", "cem") - 0.02, "312", (f) => mina(s30(f) + 2, { semOcos: true }), [2.0, 1.0, 27], [0.1, 0.3, 1], { luz: 1 }),
  // P56 revelação: o fole gigante respirando
  {
    t0: W("n07", "no") - 0.08,
    nome: "fole-revela",
    mb: 6,
    cena: (f) => {
      const s = s30(f);
      return (
        <>
          {mina(s + 4)}
          <Ator k="teo" p={[1.4, 0, 27]} r={Math.PI} pose={{ bracoD: -0.4 }} e={{ olhos: "bolinha", boca: "o", sob: "alta" }} />
          <Ator k="tiao" p={[2.6, 0, 27.4]} r={Math.PI + 0.1} e={{ olhos: "bolinha", boca: "aberta", sob: "alta" }} />
        </>
      );
    },
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      const pos = mix3([2.0, 1.3, 29.5], [6, 12, 34], k);
      const look = mix3([1.8, 1.4, 25], [0, 4, 0], smoother(0, 0.7, f / d));
      return cam(pos, look, lerp(40, 50, k), { foco: k < 0.4 ? [2, 1.4, 27] : null, bokeh: 3 });
    },
  },
  // P57 o cano ia até a chaminé da torre dele
  {
    t0: W("n07", "cano", 2) - 0.3,
    nome: "cano-torre",
    mb: 6,
    cena: (f) => <Mundo frame={2500 + f} preset="noite" festa={false} multidao={false} cano fumacaChamine={1} janela={1} nevoaAvanca={0.5} luzes={0.6} alvoSombra={[-60, 0, -66]} />,
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      const pos = mix3([-22, 11, -14], [-30, 17, -26], k);
      const look = mix3([-52, 17, -62], [-54, 23, -62], k);
      return cam(pos, look, 40, { roll: lerp(-0.03, 0.02, k) });
    },
  },
  // P58 os Ocos empurrando as alavancas no ritmo
  {
    t0: W("n07", "protegia") - 0.6,
    nome: "alavancas",
    cena: (f) => mina(s30(f) + 10),
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      return cam([lerp(-17, -15.5, k), 0.7, lerp(9, 5, k)], [-11, 2.2, -1], 36, { foco: [-12.6, 1.6, 1], bokeh: 2.5, roll: 0.05 });
    },
  },
  // P59 o cofre com a chave, cheio de cristal
  {
    t0: W("n07", "quem") - 0.12,
    nome: "cofre",
    cena: (f) => mina(s30(f) + 14),
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      const c: V3 = [COFRE.x, 1.5, COFRE.z];
      return cam(add(c, [lerp(-4.6, -3.9, k), lerp(0.6, 0.3, k), lerp(6.6, 5.6, k)]), add(c, [0, 0.4, 0]), 38, { foco: c, bokeh: 2.5 });
    },
  },
  // P60 INSERT 37
  insertEm(W("n07", "trinta") - 0.14, "37", W("n07", "trinta") - 0.02, "100", (f) => mina(s30(f) + 18), [TEO_M[0] - 0.2, 1.0, TEO_M[2] - 0.45], [0.1, 0.3, 1], { luz: 1 }),
  // P61 quem empurrava a alavanca maior…
  {
    t0: W("n07", "quem", 2) - 0.15,
    nome: "alavanca-grande",
    cena: (f) => {
      const t = s30(f) + 20;
      return (
        <>
          {mina(t)}
          <LiaAlavanca t={t} />
        </>
      );
    },
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      return cam([lerp(3.6, 2.9, k), lerp(1.9, 1.7, k), LIA_ALAV[2] + lerp(3.2, 2.3, k)], [0, 1.75, LIA_ALAV[2] - 1.0], 38, { foco: [LIA_ALAV[0], 1.6, LIA_ALAV[2]], bokeh: 3 });
    },
  },
  // P62 …de capacete… (o lenço azul aparecendo)
  {
    t0: W("n07", "capacete", 2) - 0.2,
    nome: "lenco-azul",
    cena: (f) => {
      const t = s30(f) + 22;
      return (
        <>
          {mina(t)}
          <LiaAlavanca t={t} />
        </>
      );
    },
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      const n: V3 = [0.0, 1.3, LIA_ALAV[2] - 0.25];
      return cam([lerp(1.55, 1.35, k), 1.35, n[2] + 0.05], n, 32, { foco: n, bokeh: 6 });
    },
  },
  // P63 …era a Lia. (lágrima)
  {
    t0: W("n07", "lia") - 0.25,
    nome: "teo-lagrima",
    cena: (f) => {
      const t = s30(f) + 24;
      return (
        <>
          {mina(t)}
          <Ator k="teo" p={TEO_M} r={Math.PI} e={{ olhos: "normal", boca: "tremida", sob: "triste", lagrima: true }} pose={{ bracoD: -0.9 }} />
        </>
      );
    },
    cam: (f, d) => {
      const h = cabeca(TEO_M);
      const k = smoother(0, 1, f / d);
      return cam([h[0] + 0.1, h[1] - 0.1, h[2] - lerp(1.5, 1.25, k)], h, 30, { foco: h, bokeh: 7 });
    },
  },
  // P64 INSERT 3
  insertEm(W("n07", "tres") - 0.12, "3", W("n07", "tres") - 0.02, "37", (f) => mina(s30(f) + 26), [TEO_M[0] - 0.2, 1.0, TEO_M[2] - 0.45], [0.1, 0.3, 1], { luz: 1 }),
  // P65 uma mão me agarrou pelo ombro
  {
    t0: W("n07", "uma") - 0.1,
    nome: "mao-ombro",
    mb: 10,
    cena: (f, d) => {
      const t = s30(f) + 28;
      const k = smoother(0.1, 0.45, f / d);
      return (
        <>
          {mina(t)}
          <Ator k="teo" p={TEO_M} r={Math.PI} e={k > 0.6 ? { olhos: "bolinha", boca: "aberta", sob: "alta", suor: true } : { olhos: "normal", boca: "tremida", sob: "triste", lagrima: true }} pose={{ cabecaY: k * 0.4 }} />
          <Ator k="guardLuva" p={add(GUARD_M, [0, 0, 0.3 * (1 - k)])} r={Math.PI + 0.25} pose={{ bracoE: lerp(0, -1.45, k), bracoEz: lerp(0, 0.2, k), tronco: 0.12 }} e={{ olhos: "semi", boca: "sorriso", sob: "brava" }} />
        </>
      );
    },
    cam: (f, d) => {
      const sh: V3 = [TEO_M[0] - 0.35, 1.05, TEO_M[2]];
      const k = smoother(0, 1, f / d);
      const P: V3 = [sh[0] - 1.5, sh[1] + 0.5, sh[2] - lerp(1.7, 1.45, k)];
      return cam(add(P, tremida(f, f > 10 ? 0.01 : 0)), [sh[0] + 0.15, sh[1] + 0.2, sh[2] + 0.3], 36, { foco: sh, bokeh: 5 });
    },
  },
  // P66 "Mais um passo e sua vida acaba. Você viu o número." (sorriso torto)
  {
    t0: C("g4").ini - 0.05,
    nome: "guardiao-sorriso",
    cena: (f) => {
      const s = C("g4").ini - 0.05 + s30(f);
      return (
        <>
          {mina(s30(f) + 30)}
          <Ator k="teo" p={TEO_M} r={Math.PI} e={{ olhos: "bolinha", boca: "reta", sob: "alta", suor: true }} pose={{ bracoD: -1.2, cabecaY: 0.3 }} naMao={<BussolaNaMao texto="3" brilho={0.9} agulha={agulhaTreme(s)} luz={5} />} />
          <Ator k="guardLuva" p={GUARD_M} r={Math.PI + 0.25} pose={{ bracoE: -1.45, bracoEz: 0.2, tronco: 0.2, cabecaX: 0.3 }} e={{ olhos: "semi", boca: fala(s, ["g4"], "sorriso"), sob: "brava", olharY: 0.4 }} />
        </>
      );
    },
    cam: (f, d) => {
      const h = cabeca(GUARD_M);
      const k = smoother(0, 1, f / d);
      return cam([h[0] + 0.3, h[1] + 0.15, h[2] - lerp(1.75, 1.5, k)], [h[0], h[1] - 0.02, h[2]], 32, { foco: h, bokeh: 6, roll: -0.05 });
    },
  },
  // P67 o Tião pulou nas costas dele (chapéu voando)
  {
    t0: W("n08", "o") - 0.1,
    nome: "tiao-pula",
    mb: 12,
    cena: (f, d) => {
      const t = s30(f) + 34;
      const u = clamp(f / (d * 0.45));
      const pT: V3 = mix3(TIAO_M, [GUARD_M[0] + 0.05, 1.0, GUARD_M[2] + 0.45], u);
      pT[1] += Math.sin(u * Math.PI) * 0.7;
      const hat = Math.max(0, f - d * 0.35) / 30;
      const hp = add(cabeca(pT), [hat * 1.2, 0.1 + hat * 2.2 - 4.9 * hat * hat, hat * 0.6]);
      return (
        <>
          {mina(t)}
          <Ator k="guardLuva" p={GUARD_M} r={Math.PI + 0.25 + u * 0.4} pose={{ bracoE: -1.0 - u, bracoD: -0.5 - u, tronco: 0.15 + 0.2 * u * Math.sin(f * 0.6) }} e={u > 0.8 ? { olhos: "bolinha", boca: "aberta", sob: "brava", raiva: true } : { olhos: "semi", boca: "sorriso", sob: "brava" }} />
          <Ator k="tiaoSem" p={pT} r={Math.PI + 0.25} pose={{ bracoE: -2.1, bracoD: -2.1, pernaE: -0.8 * u, pernaD: -0.7 * u, tronco: 0.3 }} e={{ olhos: "determinado", boca: "aberta", sob: "brava" }} />
          <group position={hp} rotation={[hat * 4, hat * 3, hat * 2]} scale={0.3}>
            <ChapeuTiao />
          </group>
          <Ator k="teo" p={add(TEO_M, [-0.8, 0, -0.3])} r={Math.PI + 0.7} e={{ olhos: "bolinha", boca: "o", sob: "alta" }} />
        </>
      );
    },
    cam: (f) => cam(add([GUARD_M[0] - 4.6, 1.8, GUARD_M[2] - 2.6], tremida(f, 0.03)), [GUARD_M[0] + 0.3, 1.65, GUARD_M[2] + 0.3], 44, { foco: [GUARD_M[0], 1.5, GUARD_M[2]], bokeh: 2 }),
  },
  // P68 de dentro do capacete… (a Lia vira devagar)
  {
    t0: W("n08", "e") - 0.08,
    nome: "lia-vira",
    cena: (f, d) => {
      const t = s30(f) + 38;
      const k = smoother(0.15, 0.95, f / d);
      return (
        <>
          {mina(t)}
          <LiaAlavanca t={t * (1 - k * 0.98)} r={Math.PI + k * Math.PI * 0.95} />
        </>
      );
    },
    cam: (f, d) => {
      const h = cabeca([LIA_ALAV[0], 0, LIA_ALAV[2] - 0.2]);
      const k = smoother(0, 1, f / d);
      return cam([h[0] + 0.2, h[1] - 0.2, h[2] + lerp(2.4, 1.8, k)], h, 32, { foco: h, bokeh: 6 });
    },
  },
  // P69 "Dois…" (voz abafada)
  {
    t0: C("l1").ini - 0.05,
    nome: "lia-dois",
    cena: (f) => {
      const t = s30(f) + 41;
      return (
        <>
          {mina(t)}
          <Ator k="liaCap" p={[LIA_ALAV[0], 0, LIA_ALAV[2] - 0.2]} r={0.15} pose={{ cabecaX: 0.15 }} />
        </>
      );
    },
    cam: (f, d) => {
      const h = cabeca([LIA_ALAV[0], 0, LIA_ALAV[2] - 0.2]);
      const k = smoother(0, 1, f / d);
      return cam([h[0] + 0.1, h[1] + 0.02, h[2] + lerp(1.25, 1.0, k)], h, 30, { foco: [h[0], h[1], h[2] + 0.7], bokeh: 7 });
    },
  },
  // P70 INSERT 2
  insertEm(C("l1").fim - 0.25, "2", C("l1").fim - 0.15, "3", (f) => mina(s30(f) + 43), [TEO_M[0] - 0.2, 1.0, TEO_M[2] - 0.45], [0.1, 0.3, 1], { luz: 1 }),
  // P71 era a Lia, contando meus passos (frente a frente)
  {
    t0: W("n09", "era") - 0.05,
    nome: "frente-a-frente",
    cena: (f, d) => {
      const t = s30(f) + 45;
      const k = smoother(0, 0.6, f / d);
      return (
        <>
          {mina(t)}
          <Ator k="liaCap" p={[LIA_ALAV[0], 0, LIA_ALAV[2] + 0.4]} r={0} pose={{ bracoD: -1.3 * k, bracoDz: 0.1 }} />
          <Ator k="teo" p={[LIA_ALAV[0] + 0.2, 0, LIA_ALAV[2] + 2.0]} r={Math.PI} e={{ olhos: "normal", boca: "tremida", sob: "triste", lagrima: true }} pose={{ bracoE: -0.4 }} />
        </>
      );
    },
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      const mid: V3 = [LIA_ALAV[0] + 0.1, 1.25, LIA_ALAV[2] + 1.2];
      void mid;
      return cam([lerp(1.05, 0.95, k), 1.8, LIA_ALAV[2] + lerp(3.2, 3.0, k)], [0, 1.5, LIA_ALAV[2] + 0.4], 36, { foco: [0, 1.6, LIA_ALAV[2] + 0.4], bokeh: 3 });
    },
  },
  // P72 lembrança: igual quando eu tinha medo do escuro
  {
    t0: W("n09", "igual") - 0.1,
    nome: "lembra-quarto",
    grade: { ...LEMBRANCA, sat: -0.2 },
    cena: (f) => {
      const s = s30(f);
      return (
        <>
          <Interior t={s + 5} modo="quarto" />
          <Ator k="lia" p={[0.6, 0, -0.5]} r={-Math.PI / 2 + 0.3} pose={{ bracoD: 0.15, bracoDz: 0.3, cabecaX: 0.15 }} e={{ olhos: "feliz", boca: Math.sin(s * 14) > 0 ? "o" : "sorriso", sob: "alta", olharX: 0.5, olharY: 0.5 }} />
          <Ator k="teo" escala={0.68} p={[0.5, 0, 0.1]} r={-Math.PI / 2 - 0.4} pose={{ bracoE: 0.1, bracoEz: 0.35, cabecaX: -0.25 }} e={{ olhos: "normal", boca: "sorriso", sob: "alta", olharY: -0.6 }} />
        </>
      );
    },
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      return cam([lerp(-1.0, -0.6, k), 1.0, 2.0], [0.55, 0.95, -0.25], 36, { foco: [0.55, 1.0, -0.25], bokeh: 5 });
    },
  },
  // P73 "Um." — o último passo
  {
    t0: C("l2").ini - 0.1,
    nome: "ultimo-passo",
    cena: (f, d) => {
      const t = s30(f) + 48;
      const k = smoother(0.05, 0.75, f / d);
      const p0: V3 = [LIA_ALAV[0] + 0.2, 0, LIA_ALAV[2] + 2.0];
      return (
        <>
          {mina(t)}
          <Ator k="teo" p={[p0[0], 0, p0[2] - k * 0.45]} r={Math.PI} pose={{ pernaD: -Math.sin(k * Math.PI) * 0.5, pernaE: Math.sin(k * Math.PI) * 0.2 }} e={{ olhos: "determinado", boca: "reta", sob: "normal" }} />
          <Ator k="liaCap" p={[LIA_ALAV[0], 0, LIA_ALAV[2] + 0.4]} r={0} pose={{ bracoD: -1.3, bracoDz: 0.1 }} />
        </>
      );
    },
    cam: () => cam([LIA_ALAV[0] + 2.4, 0.8, LIA_ALAV[2] + 4.9], [LIA_ALAV[0] - 0.2, 1.05, LIA_ALAV[2] + 0.4], 34, { foco: [LIA_ALAV[0] + 0.2, 0.4, LIA_ALAV[2] + 1.5], bokeh: 4 }),
  },
  // P74 INSERT 1
  insertEm(C("l2").fim - 0.45, "1", C("l2").fim - 0.4, "2", (f) => mina(s30(f) + 50), [LIA_ALAV[0] - 0.05, 1.0, LIA_ALAV[2] + 1.1], [0.15, 0.3, 1], { luz: 1 }),
  // P75 INSERT 0 (o visor pisca)
  {
    ...insertEm(W("n10", "zero") - 0.08, "0", W("n10", "zero") - 0.02, "1", (f) => mina(s30(f) + 51), [LIA_ALAV[0] - 0.05, 1.0, LIA_ALAV[2] + 1.1], [0.15, 0.3, 1], { luz: 2.5 }),
    grade: { bloom: 0.8, contraste: 0.04 },
  },
  // P76 tira o capacete: ela pisca, olho de verdade
  {
    t0: W("n10", "zero") + 0.42,
    nome: "tira-capacete",
    mb: 10,
    cena: (f, d) => {
      const t = s30(f) + 52;
      const k = smoother(0, 0.35, f / d);
      const pl: V3 = [LIA_ALAV[0], 0, LIA_ALAV[2] + 0.4];
      const hc = cabeca(pl);
      const pisca = f / d > 0.55 && f / d < 0.65;
      return (
        <>
          {mina(t)}
          <Ator k="lia" p={pl} r={0} e={k < 0.95 ? { olhos: "semi", boca: "reta", sob: "nenhuma" } : { olhos: pisca ? "fechado" : "bolinha", boca: "o", sob: "alta" }} />
          <group position={[hc[0] + k * 0.25, hc[1] + 0.02 + k * 0.55, hc[2] + k * 0.35]} rotation={[k * 0.5, 0, k * 0.4]} scale={0.3}>
            <CapaceteOco olhos={1 - k} />
          </group>
          <Ator k="teo" p={[LIA_ALAV[0] + 0.25, 0, LIA_ALAV[2] + 1.55]} r={Math.PI} pose={{ bracoE: -2.2 + k * 0.6, bracoD: -2.2 + k * 0.6 }} e={{ olhos: "determinado", boca: "aberta", sob: "brava" }} />
        </>
      );
    },
    cam: (f, d) => {
      const h = cabeca([LIA_ALAV[0], 0, LIA_ALAV[2] + 0.4]);
      const k = smoother(0, 1, f / d);
      return cam([h[0] - 1.45, h[1] + 0.1, h[2] + lerp(2.0, 1.75, k)], [h[0], h[1] + 0.2, h[2]], 34, { foco: h, bokeh: 5 });
    },
  },
  // P77 ela olhou a alavanca que empurrou por dois anos
  {
    t0: W("n10", "empurrou") - 0.1,
    nome: "lia-olha-alavanca",
    cena: (f) => {
      const t = s30(f) + 54;
      return (
        <>
          {mina(t)}
          <Ator k="lia" p={[LIA_ALAV[0], 0, LIA_ALAV[2] + 0.4]} r={Math.PI - 0.3} pose={{ cabecaX: -0.2 }} e={{ olhos: "normal", boca: "fechadaTriste", sob: "triste", olharY: -0.4, lagrima: true }} />
        </>
      );
    },
    cam: (f, d) => {
      const h = cabeca([LIA_ALAV[0], 0, LIA_ALAV[2] + 0.4]);
      const k = smoother(0, 1, f / d);
      return cam([lerp(1.9, 1.7, k), 1.05, h[2] - lerp(1.9, 1.65, k)], [h[0], h[1] + 0.15, h[2]], 36, { foco: h, bokeh: 4 });
    },
  },
  // P78 e puxou pro outro lado (os dois juntos)
  {
    t0: W("n10", "e") - 0.1,
    nome: "puxam-alavanca",
    mb: 10,
    cena: (f, d) => {
      const r = smoother(0.1, 0.9, f / d);
      const t = s30(f) + 56;
      return (
        <>
          {mina(t, { reverso: r })}
          <LiaAlavanca t={t} reverso={r} semCapacete e={{ olhos: "determinado", boca: "aberta", sob: "brava" }} />
          <Ator k="teo" p={[LIA_ALAV[0] + 0.85, 0, LIA_ALAV[2] - 0.1]} r={Math.PI} pose={{ bracoE: -2.0 + r * 0.3, bracoD: -2.0 + r * 0.3, tronco: -0.2 * r }} e={{ olhos: "fechado", boca: "aberta", sob: "brava" }} />
        </>
      );
    },
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      return cam([lerp(3.6, 3.3, k), 1.0, LIA_ALAV[2] - lerp(3.0, 2.7, k)], [0.4, 1.65, LIA_ALAV[2] - 0.1], 40, { foco: [0.4, 1.4, LIA_ALAV[2]], bokeh: 3, roll: 0.05 });
    },
  },
  // P79 o fole respirou ao contrário
  {
    t0: W("n10", "o") - 0.12,
    nome: "fole-reverso",
    mb: 6,
    cena: (f, d) => {
      const t = s30(f) + 60;
      return mina(t, { reverso: 1, vortice: smooth(0.4, 1, f / d) * 0.5 });
    },
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      return cam([lerp(20, 24, k), lerp(6, 9, k), lerp(24, 28, k)], [0, 4, 0], 42, { pos: add([lerp(20, 24, k), lerp(6, 9, k), lerp(24, 28, k)], tremida(f, 0.06)) });
    },
  },
  // P80 a névoa inteira voltou pelo cano (redemoinho)
  {
    t0: W("n10", "inteira") - 0.35,
    nome: "vortice",
    mb: 8,
    cena: (f, d) => {
      const t = s30(f) + 64;
      return mina(t, { reverso: 1, vortice: 1, nevoa: 1 - f / d });
    },
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      const ang = lerp(0.6, -0.4, k);
      const P = orbita([0, 3, -4], ang, lerp(42, 36, k), lerp(14, 16, k));
      return cam(add(P, tremida(f, 0.05)), [0, 5, -8], 46, { roll: lerp(-0.1, 0.06, k) });
    },
  },
  // P81 pra dentro da torre do Guardião (janelas estouram de cinza)
  {
    t0: W("n10", "pra") - 0.05,
    nome: "torre-estoura",
    mb: 8,
    cena: (f, d) => {
      const est = f / 30 - (d / 30) * 0.4;
      return <Mundo frame={2700 + f} preset="noite" festa={false} multidao={false} cano janela={0} torreCinza={smooth(0, 0.4, f / d)} estouro={est} nevoa={1 - smooth(0.4, 1, f / d) * 0.7} alvoSombra={[-52, 0, -58]} />;
    },
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      const J: V3 = [TORRE.x, 18, TORRE.z];
      const pos: V3 = [TORRE.x + TORRE_FRENTE.x * lerp(34, 30, k) + 8, lerp(14, 16, k), TORRE.z + TORRE_FRENTE.z * lerp(34, 30, k) - 4];
      return cam(add(pos, tremida(f, f / d > 0.4 ? 0.12 : 0.02)), J, 40);
    },
  },
  // P82 o sol bate na vila pela primeira vez em dez anos
  {
    t0: W("n10", "pela") - 0.1,
    nome: "sol-vila",
    mb: 6,
    grade: { bloom: 1.35, sat: 0.05 },
    cena: (f) => <Mundo frame={2800 + f} preset="dourado" festa={false} multidao={false} nevoa={0} alvoSombra={[0, 0, 0]} />,
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      return cam([lerp(30, 18, k), lerp(4, 30, k), lerp(46, 64, k)], [lerp(-20, -10, k), lerp(8, 4, k), lerp(-30, -20, k)], lerp(42, 48, k));
    },
  },
  // P83 os capacetes caíram (em sequência)
  {
    t0: W("n10", "os") - 0.12,
    nome: "capacetes-caem",
    grade: { bloom: 1.2 },
    cena: (f) => {
      const t = W("n10", "os") - 0.12 + s30(f);
      return mina(t, { reverso: 1, nevoa: 0, ouro: 1, cura: 1, tCura: tCuraMina() });
    },
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      return cam([lerp(-22, -18, k), lerp(5, 4, k), lerp(16, 14, k)], [-8, 1.5, 2], 40);
    },
  },
  // P84 os Ocos piscaram (rostos de perto)
  {
    t0: W("n10", "os", 2) - 0.1,
    nome: "ocos-piscam",
    grade: { bloom: 1.2 },
    cena: (f) => {
      const t = W("n10", "os", 2) - 0.1 + s30(f);
      return mina(t, { reverso: 1, nevoa: 0, ouro: 1, cura: 1, tCura: tCuraMina() });
    },
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      const a: V3 = [-12.6, 1.45, -3.6];
      return cam([lerp(-8.2, -8.8, k), 1.6, lerp(-0.4, -0.9, k)], [a[0], a[1], a[2] + 0.6], 38, { foco: a, bokeh: 3 });
    },
  },
  // P85 e viraram gente
  {
    t0: W("n10", "viraram") - 0.12,
    nome: "viraram-gente",
    grade: { bloom: 1.2, sat: 0.08 },
    cena: (f) => {
      const t = W("n10", "viraram") - 0.12 + s30(f);
      return mina(t, { reverso: 1, nevoa: 0, ouro: 1, cura: 1, tCura: tCuraMina() - 1.2 });
    },
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      return cam([lerp(2, 5, k), lerp(2.0, 3.0, k), 26], [COFRE.x - 6, 1.6, COFRE.z + 8], 38);
    },
  },
  // P86 o padeiro
  {
    t0: W("n10", "padeiro") - 0.08,
    nome: "padeiro",
    grade: { bloom: 1.2 },
    cena: (f) => (
      <>
        {mina(s30(f) + 80, { reverso: 1, nevoa: 0, ouro: 1, semOcos: true })}
        <Ator k="padeiro" p={[-4, 0, 14]} r={0.3} pose={{ bracoE: -2.6, bracoD: -2.4 }} e={{ olhos: "feliz", boca: "aberta", sob: "alta" }} />
      </>
    ),
    cam: (f, d) => {
      const h = cabeca([-4, 0, 14]);
      const k = smoother(0, 1, f / d);
      return cam(orbita(h, 0.3, lerp(1.7, 1.4, k), -0.1), h, 32, { foco: h, bokeh: 5 });
    },
  },
  // P87 a costureira
  {
    t0: W("n10", "costureira") - 0.12,
    nome: "costureira",
    grade: { bloom: 1.2 },
    cena: (f) => (
      <>
        {mina(s30(f) + 82, { reverso: 1, nevoa: 0, ouro: 1, semOcos: true })}
        <Ator k="costureira" p={[3, 0, 15]} r={-0.4} pose={{ bracoE: -1.4, bracoD: -1.4, bracoEz: -0.4, bracoDz: -0.4 }} e={{ olhos: "fechado", boca: "sorriso", sob: "alta", lagrima: true }} />
      </>
    ),
    cam: (f, d) => {
      const h = cabeca([3, 0, 15]);
      const k = smoother(0, 1, f / d);
      return cam(orbita(h, -0.4, lerp(1.6, 1.35, k), -0.08), h, 32, { foco: h, bokeh: 5 });
    },
  },
  // P88 o pai do Tião (abraço, chapéu cai)
  {
    t0: W("n10", "pai") - 0.2,
    nome: "pai-tiao",
    grade: { bloom: 1.2 },
    cena: (f, d) => {
      const u = clamp(f / (d * 0.5));
      const pT: V3 = [lerp(-1.5, 0.15, u), 0, 16 + 0.7 - u * 0.7];
      const hat = Math.max(0, f - d * 0.3) / 30;
      const hp = add(cabeca(pT), [-1.6 * hat, 0.1 + hat * 2.2 - 4.9 * hat * hat, -0.5 * hat]);
      return (
        <>
          {mina(s30(f) + 84, { reverso: 1, nevoa: 0, ouro: 1, semOcos: true })}
          <Ator k="paiTiao" p={[0.85, 0, 16]} r={-Math.PI / 2} pose={{ bracoE: -1.6 * u, bracoD: -1.6 * u, bracoEz: -0.3 * u, bracoDz: -0.3 * u }} e={{ olhos: "feliz", boca: "aberta", sob: "alta", lagrima: true }} />
          <Ator k="tiaoSem" p={pT} r={Math.PI / 2} pose={u < 1 ? { ...andar(f * 0.5, 0.8), tronco: 0.2 } : { bracoE: -1.6, bracoD: -1.6, bracoEz: -0.3, bracoDz: -0.3 }} e={{ olhos: "feliz", boca: "aberta", sob: "alta", lagrima: true }} />
          <group position={[hp[0], Math.max(0.05, hp[1]), hp[2]]} rotation={[hat * 2, 0, hat * 3]} scale={0.3}>
            <ChapeuTiao />
          </group>
        </>
      );
    },
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      return cam([lerp(2.4, 2.2, k), 2.35, lerp(17.4, 17.2, k)], [lerp(-0.5, 0.1, k), 1.45, 16.25], 38, { foco: [0.15, 1.45, 16.25], bokeh: 3 });
    },
  },
  // P89 o Guardião trancado na torre, batendo na janela
  {
    t0: W("n10", "guardiao", 2) - 0.3,
    nome: "guardiao-trancado",
    cena: (f) => {
      const s = s30(f);
      const bate = Math.max(0, Math.sin(s * 9));
      const ang = Math.atan2(TORRE_FRENTE.x, TORRE_FRENTE.z);
      const fr = TORRE_FRENTE;
      const G = (d: number, y = 0): V3 => [JANELA_POS.x + fr.x * (0.16 + d), JANELA_POS.y + y, JANELA_POS.z + fr.z * (0.16 + d)];
      const pg: V3 = G(0.2, -1.6);
      return (
        <>
          <Mundo frame={2900 + f} preset="dourado" festa={false} multidao={false} nevoa={0} torreCinza={1} alvoSombra={[-52, 0, -58]} />
          <Ator k="guardiao" p={pg} r={ang} pose={{ bracoE: -2.0 - bate * 0.3, bracoD: -1.6 - Math.max(0, Math.sin(s * 9 + 1.5)) * 0.3 }} e={{ olhos: "bolinha", boca: "aberta", sob: "brava", raiva: true }} />
          {/* parapeito escondendo as pernas, vidro sujo na frente */}
          <mesh position={G(0.25, -1.35)} rotation={[0, ang, 0]}>
            <boxGeometry args={[1.7, 1.0, 0.55]} />
            <meshStandardMaterial color="#8d8a84" roughness={1} />
          </mesh>
          <mesh position={G(0.5)} rotation={[0, ang, 0]}>
            <planeGeometry args={[1.4, 1.75]} />
            <meshStandardMaterial color="#c8ccd4" transparent opacity={0.32} roughness={0.1} />
          </mesh>
          {[[-0.45, 0.4], [0.5, -0.1], [-0.3, -0.5]].map(([lx, ly], i) => (
            <mesh key={i} position={add(G(0.32, ly + Math.sin(s * 0.8 + i) * 0.08), [Math.cos(ang) * lx, 0, -Math.sin(ang) * lx])}>
              <sphereGeometry args={[0.22 + i * 0.04, 10, 8]} />
              <meshStandardMaterial color="#a8abb2" transparent opacity={0.4} roughness={1} />
            </mesh>
          ))}
        </>
      );
    },
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      const J: V3 = [JANELA_POS.x, JANELA_POS.y - 0.05, JANELA_POS.z];
      return cam(add(J, [TORRE_FRENTE.x * lerp(3.6, 2.8, k) + 0.4, lerp(-0.3, -0.15, k), TORRE_FRENTE.z * lerp(3.6, 2.8, k)]), add(J, [0, 0.1, 0]), 36, { foco: J, bokeh: 3 });
    },
  },
  // P90 a bússola marcou mil de novo, apontando pra casa
  insertCasa(W("n10", "bussola") - 0.15),
  // P91 Téo e Lia de mãos dadas voltando pra casa, a multidão atrás
  {
    t0: W("n10", "lia") - 0.3,
    nome: "volta-casa",
    mb: 1,
    grade: { bloom: 1.35 },
    cena: (f) => {
      const s = s30(f);
      const x = PORTAO.x + 4 - s * 1.0;
      return (
        <>
          <Mundo frame={3000 + f} preset="dourado" festa={false} multidao={false} nevoa={0} portaoAberto={1} alvoSombra={[x, 0, 0]} />
          <Ator k="teo" p={[x, PORTAO.y, -0.45]} r={-Math.PI / 2} pose={{ ...andar(s * 6, 0.45), bracoE: 0.1, bracoEz: 0.35 }} e={{ olhos: "feliz", boca: "sorriso", sob: "alta", olharX: 0.6 }} />
          <Ator k="lia" p={[x, PORTAO.y, 0.45]} r={-Math.PI / 2} pose={{ ...andar(s * 6 + 3, 0.45), bracoD: 0.1, bracoDz: 0.35 }} e={{ olhos: "feliz", boca: Math.sin(s * 12) > 0 ? "o" : "sorriso", sob: "alta", olharX: -0.6 }} />
          <Povo pessoas={VOLTA} t={s} estado={(i, t) => ({ x: PORTAO.x + 7 + (i % 6) * 1.1 + Math.floor(i / 6) * 1.6 - t, y: PORTAO.y, z: ((i % 6) - 2.5) * 0.9 + Math.sin(i) * 0.3, rot: -Math.PI / 2, passo: t * 6 + i, queda: 5, rosto: 3, bracosCima: i % 5 === 0 ? 1 : 0 })} />
        </>
      );
    },
    cam: (f) => {
      const x = PORTAO.x + 4 - s30(f) * 1.0;
      return cam([x - 4.5, 1.1, 1.4], [x, 1.25, 0], 36, { foco: [x, 1.2, 0], bokeh: 3 });
    },
  },
  // P92 em casa, a agulha girou sozinha
  {
    t0: W("n10", "casa", 2) - 0.3,
    nome: "cozinha-gira",
    grade: INSERT_G,
    cena: (f) => {
      const s = s30(f);
      return (
        <>
          <Interior t={s} modo="cozinha" />
          <group position={[0.35, 1.0, 0.3]} rotation={[-Math.PI / 2, 0, 0.4]}>
            <Bussola texto="1000" brilho={0.85} agulha={s * (4 + s * 5)} />
          </group>
          <Ator k="teo" p={[-0.9, 0, 0.2]} r={Math.PI / 2} pose={{ pernaE: -1.5, pernaD: -1.5, bracoE: -1.2, bracoD: -1.2 }} bob={-0.32} e={{ olhos: "bolinha", boca: "o", sob: "alta", olharY: 0.8 }} />
          <Ator k="lia" p={[2.1, 0, 0.2]} r={-Math.PI / 2} pose={{ pernaE: -1.5, pernaD: -1.5, bracoE: -1.2, bracoD: -1.2 }} bob={-0.32} e={{ olhos: "bolinha", boca: "o", sob: "alta", olharY: 0.8 }} />
        </>
      );
    },
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      const b: V3 = [0.35, 1.0, 0.3];
      return cam([b[0] + 0.1, b[1] + lerp(0.6, 0.45, k), b[2] + lerp(0.5, 0.35, k)], b, 34, { foco: b, bokeh: 6 });
    },
  },
  // P93 parou num número novo — os dois se olham
  {
    t0: W("n10", "parou") - 0.12,
    nome: "cozinha-olham",
    cena: (f) => {
      const s = s30(f);
      return (
        <>
          <Interior t={s + 2} modo="cozinha" />
          <group position={[0.35, 1.0, 0.3]} rotation={[-Math.PI / 2, 0, 0.4]}>
            <Bussola texto="1000" brilho={0.85} agulha={20} />
          </group>
          <Ator k="teo" p={[-0.9, 0, 0.2]} r={Math.PI / 2} pose={{ pernaE: -1.5, pernaD: -1.5, bracoE: -1.2, bracoD: -1.2, cabecaY: -0.2 }} bob={-0.32} e={{ olhos: "bolinha", boca: "reta", sob: "alta", olharX: 0.8 }} />
          <Ator k="lia" p={[2.1, 0, 0.2]} r={-Math.PI / 2} pose={{ pernaE: -1.5, pernaD: -1.5, bracoE: -1.2, bracoD: -1.2, cabecaY: 0.2 }} bob={-0.32} e={{ olhos: "bolinha", boca: "reta", sob: "alta", olharX: -0.8 }} />
        </>
      );
    },
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      return cam([lerp(-1.35, -1.2, k), 1.6, lerp(0.75, 0.65, k)], [1.6, 1.3, 0.2], 38, { foco: [1.9, 1.4, 0.2], bokeh: 2 });
    },
  },
  // P94 INSERT 1000000
  {
    t0: W("n10", "milhao") - 0.3,
    nome: "insert-milhao",
    grade: INSERT_G,
    cena: (f) => {
      const s = W("n10", "milhao") - 0.3 + s30(f);
      const v = visor(s, W("n10", "milhao") - 0.03, "1000000", "1000");
      return (
        <>
          <Interior t={s30(f) + 4} modo="cozinha" />
          <group position={[0.35, 1.0, 0.3]} rotation={[-Math.PI / 2, 0, 0.4]}>
            <Bussola texto={v.texto} brilho={v.brilho} agulha={20 + agulhaTreme(s)} />
          </group>
          <pointLight position={[0.35, 1.6, 0.6]} color="#5ff5ff" intensity={v.brilho * 0.5} distance={2} decay={2} />
        </>
      );
    },
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      const b: V3 = [0.35 + 0.04, 1.0, 0.3 + 0.07];
      return cam([b[0], b[1] + lerp(0.5, 0.42, k), b[2] + 0.08], b, 30, { foco: b, bokeh: 7, roll: 0.4 });
    },
  },
  // P95 e apontou pro céu (a agulha se levanta)
  {
    t0: W("n10", "apontou") - 0.2,
    nome: "agulha-ceu",
    grade: INSERT_G,
    cena: (f, d) => {
      const k = smoother(0, 0.6, f / d);
      return (
        <>
          <Interior t={s30(f) + 6} modo="cozinha" />
          <group position={[0.35, 1.0 + k * 0.08, 0.3]} rotation={[-Math.PI / 2 + k * (Math.PI / 2), 0, 0.4 * (1 - k)]}>
            <Bussola texto="1000000" brilho={0.9} agulha={k * 0} />
          </group>
        </>
      );
    },
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      const b: V3 = [0.35, 1.05, 0.3];
      return cam([b[0], b[1] + lerp(0.55, 0.15, k), b[2] + lerp(0.3, 0.55, k)], [b[0], b[1] + lerp(0, 0.15, k), b[2]], 34, { foco: b, bokeh: 5 });
    },
  },
  // P96 o céu, uma luz piscando entre as nuvens — corta pro preto
  {
    t0: W("n10", "ceu") + 0.08,
    nome: "ceu",
    mb: 1,
    cena: (f) => {
      const s = s30(f);
      const pisca = Math.pow(Math.max(0, Math.sin(s * 7)), 6);
      return (
        <>
          <Mundo frame={3100 + f} preset="noite" festa={false} multidao={false} nevoa={0} nuvens={false} alvoSombra={[0, 0, 0]} />
          <mesh position={[-20, 150, -120]}>
            <sphereGeometry args={[1.2, 12, 12]} />
            <meshBasicMaterial color={new THREE.Color(3, 3.2, 3.6).multiplyScalar(0.3 + pisca)} toneMapped={false} />
          </mesh>
        </>
      );
    },
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      return cam([0, 6, 38], [lerp(-14, -18, k), lerp(95, 140, k), lerp(-90, -110, k)], 50);
    },
  },
  // fim: preto até o final do áudio
  {
    t0: Math.min(TOTAL - 0.15, W("n10", "ceu") + 0.95),
    nome: "preto",
    grade: { preto: 1 },
    cena: () => <color attach="background" args={["#000"]} />,
    cam: () => cam([0, 0, 0], [0, 0, -1], 40),
  },
];

const VOLTA = gerarPovo(36, 17, true);

const Fumaca2: React.FC<{ s: number }> = ({ s }) => {
  const o = new THREE.Vector3(JANELA_POS.x - TORRE_FRENTE.x * 0.2, JANELA_POS.y, JANELA_POS.z - TORRE_FRENTE.z * 0.2);
  return (
    <group>
      {[0, 1, 2].map((i) => (
        <mesh key={i} position={[o.x + Math.sin(s * 0.7 + i * 2) * 0.3, o.y + Math.cos(s * 0.5 + i) * 0.4, o.z]}>
          <sphereGeometry args={[0.45 + i * 0.1, 10, 8]} />
          <meshStandardMaterial color="#a8abb2" transparent opacity={0.45} roughness={1} />
        </mesh>
      ))}
    </group>
  );
};

function insertCasa(t0: number): Plano {
  const A: V3 = [PORTAO.x + 2.5, 1.1, 0.4];
  const camP: V3 = [PORTAO.x + 3.2, 1.5, 0.6];
  return {
    t0,
    nome: "insert-1000-casa",
    grade: { bloom: 0.5, contraste: 0.04 },
    cena: (f, d) => {
      const s = t0 + s30(f);
      const v = visor(s, W("n10", "mil") - 0.02, "1000", "0");
      const k = smoother(0.25, 0.8, f / d);
      return (
        <>
          <Mundo frame={2950 + f} preset="dourado" festa={false} multidao={false} nevoa={0} portaoAberto={1} alvoSombra={[PORTAO.x - 5, 0, 0]} />
          <InsertBussola A={A} cam={camP} texto={v.texto} brilho={v.brilho} agulha={lerp(Math.PI * 0.9, 0, k) + agulhaTreme(s) * 0.5} />
        </>
      );
    },
    cam: (f, d) => {
      const k = smooth(0.6, 0.95, f / d);
      return cam(camP, add(A, [-0.3, -0.04, 0]), 36, { foco: mix3(A, [60, 3, 0], k), bokeh: 5 });
    },
  };
}

export const _p2 = { ponta, BICO, FOLE_L, FPS };
