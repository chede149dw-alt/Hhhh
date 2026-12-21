// Planos 1–38: gancho no lago, a semana no carrinho, a névoa, a Lia, a noite, a virada e a fuga.
import * as THREE from "three";
import React from "react";
import { Mundo, DECK_Y, PIER_FIM } from "../Mundo";
import { Respingo, Aneis, Gotas, Particulas } from "../Efeitos";
import { teo as teoAb, guardiao as guardAb, TEO_PIER, TEO_AGUA, MERGULHO, GUARD_POS } from "../CenaAbertura";
import { Interior } from "./sets";
import { Carrinho, LampiaoMao, ChapeuTiao } from "./personagens";
import { Fumaca } from "../lib/fumaca";
import { PORTAO, JANELA_POS, TORRE } from "./vila";
import {
  INSERT_G, Plano, W, C, fala, andar, ponta, Ator, cabeca, CamF, orbita, tremida, add, visor, agulhaTreme, InsertBussola, LEMBRANCA,
  clamp, lerp, smooth, smoother, mix3, V3, Pose, Expr,
} from "./kit";

const cam = (pos: V3, look: V3, fov = 35, o: Partial<CamF> = {}): CamF => ({ pos, look, fov, ...o });
const s30 = (f: number) => f / 30;

// ---------- lago ao amanhecer ----------
const lago = (f: number, extra: Partial<React.ComponentProps<typeof Mundo>> = {}) => <Mundo frame={f} preset="aurora" {...extra} />;
const Elenco0: React.FC<{ fo: number; semTeo?: boolean; maeE?: Expr; tiaoE?: Expr; guardE?: Expr; guardPele?: string }> = ({ fo, semTeo, maeE, tiaoE, guardE, guardPele }) => {
  const T = teoAb(fo);
  const G = guardAb(fo);
  const sec = fo / 30;
  return (
    <>
      {!semTeo && T.visivel && <Ator k="teo" p={T.pos} r={Math.PI} pose={{ ...T.pose, pitch: T.pitch }} e={T.expr} />}
      <Ator k="guardiao" p={GUARD_POS} r={Math.PI - 0.1} pose={G.pose} e={guardE ?? G.expr} pele={guardPele} />
      <Ator k="mae" p={[-0.95, DECK_Y, PIER_FIM + 2.9]} r={Math.PI + 0.15} pose={{ bracoE: -0.4, bracoD: -0.4, bracoEz: -0.2, bracoDz: -0.2 }} e={maeE ?? { olhos: fo > 120 ? "bolinha" : "normal", boca: fo > 120 ? "o" : "sorriso", sob: "alta" }} />
      <Ator
        k="tiao"
        p={[-0.35, DECK_Y, PIER_FIM + 4.4]}
        r={Math.PI - 0.1}
        pose={{ bracoE: fo < 111 ? -2.7 + Math.sin(sec * 8) * 0.2 : -0.6, bracoD: fo < 111 ? -2.6 + Math.sin(sec * 8 + 1) * 0.2 : -0.6 }}
        e={tiaoE ?? { olhos: fo > 115 ? "bolinha" : "feliz", boca: fo > 115 ? "aberta" : "sorriso", sob: "alta" }}
      />
      <Particulas frame={fo} centro={[0, DECK_Y - 1.2, PIER_FIM + 1]} tam={[16, 7, 16]} n={520} tamanho={0.06} />
      <Particulas frame={fo} centro={[0, 0, 8]} tam={[80, 26, 80]} n={700} tamanho={0.28} seed={21} cor="#ffc79a" />
    </>
  );
};
const headTeo = (fo: number): V3 => {
  const T = teoAb(fo);
  return [T.pos[0], T.pos[1] + 1.416, T.pos[2]];
};
const HG: V3 = [GUARD_POS[0], GUARD_POS[1] + 1.39, GUARD_POS[2]];

// ---------- rua da vila (margem calçada) ----------
const R_RUA = 31.6;
const rua = (th: number, dr = 0): V3 => [Math.cos(th) * (R_RUA + dr), 0.61, Math.sin(th) * (R_RUA + dr)];
const rumo = (th: number) => Math.atan2(-Math.sin(th), Math.cos(th)); // rotY andando no sentido de th crescente
// carrinho com o Téo sentado e o Tião empurrando
const Comboio: React.FC<{ th: number; fase: number; teoE?: Expr; tiaoE?: Expr; tombo?: number; voo?: V3 | null; vooRot?: number }> = ({ th, fase, teoE, tiaoE, tombo = 0, voo = null, vooRot = 0 }) => {
  const p = rua(th);
  const r = rumo(th);
  const dir: V3 = [Math.sin(r), 0, Math.cos(r)];
  const atras: V3 = [p[0] - dir[0] * 1.45, p[1], p[2] - dir[2] * 1.45];
  return (
    <>
      <group position={p} rotation={[0, r, 0]}>
        <group position={[0, 0, 0.62]} rotation={[tombo, 0, 0]}>
          <group position={[0, 0, -0.62]}>
            <Carrinho roda={fase * 1.3} />
            {!voo && (
              <group position={[0, 0.06, -0.05]}>
                <Ator k="teo" p={[0, 0, 0]} r={0} pose={{ pernaE: -1.45, pernaD: -1.35, bracoE: -1.15, bracoD: -1.15, bracoEz: -0.55, bracoDz: -0.55, tronco: -0.05 }} e={teoE ?? { olhos: "semi", boca: "fechadaTriste", sob: "normal" }} />
              </group>
            )}
          </group>
        </group>
      </group>
      {voo && <Ator k="teo" p={voo} r={r} pose={{ pitch: vooRot, bracoE: -2.6, bracoD: -2.4, pernaE: 0.4, pernaD: -0.5 }} e={{ olhos: "bolinha", boca: "aberta", sob: "alta" }} />}
      <Ator k="tiao" p={atras} r={r} pose={{ ...andar(fase, 0.55, 0), bracoE: -1.05, bracoD: -1.05, tronco: 0.25 }} e={tiaoE ?? { olhos: "fechado", boca: "aberta", sob: "brava", suor: true }} />
    </>
  );
};
const dia = (f: number, extra: Partial<React.ComponentProps<typeof Mundo>> = {}) => <Mundo frame={f} preset="dia" festa={false} multidao={false} {...extra} />;
const noite = (f: number, extra: Partial<React.ComponentProps<typeof Mundo>> = {}) => <Mundo frame={f} preset="noite" festa={false} multidao={false} {...extra} />;

// ---------- portão ----------
const PG: V3 = [PORTAO.x, PORTAO.y, PORTAO.z];
const guardPortao: V3 = [PG[0] - 3.2, PG[1], 0.2];

// boca contando (Lia) sem clipe de voz
const contando = (s: number) => (Math.sin(s * 2 * Math.PI * 2.2) > 0.1 ? "o" : "sorriso");

const RUA_VIRA = -1.3; // ponto da rua onde o carrinho vira

export const PLANOS_1: Plano[] = [
  // P1 mergulho aéreo sobre a vila em festa
  {
    t0: 0,
    nome: "aereo",
    mb: 12,
    cena: (f) => (
      <>
        {lago(f)}
        <Elenco0 fo={Math.min(f, 74)} />
      </>
    ),
    cam: (f) => {
      const fo = (f * 75) / 69;
      const u = clamp(fo / 48);
      const k = 1 - Math.pow(1 - u, 3) * 0.86 - 0.14 * (1 - u);
      const k2 = smoother(48, 75, fo);
      const ang = lerp(-3.4, -1.82, k) + 0.1 * k2;
      const rad = lerp(46, 10, k) - 1.5 * k2;
      const pos: V3 = [Math.cos(ang) * rad, lerp(30, 4.6, k) - 0.4 * k2, TEO_PIER[2] + Math.sin(ang) * rad];
      const look = mix3([0, 0, 20], [0, 2.0, TEO_PIER[2]], smoother(0, 1, Math.min(1, u * 1.15)));
      return cam(pos, look, lerp(58, 36, k), { roll: lerp(-0.28, 0.03, k), foco: k > 0.7 ? [0, 2, TEO_PIER[2]] : null, bokeh: 2.5 * smooth(0.7, 1, k) });
    },
  },
  // P2 o pulo
  {
    t0: 2.3,
    nome: "pulo",
    mb: 1,
    cena: (f) => {
      const fo = 75 + (f * 36) / 34.5;
      return (
        <>
          {lago(fo)}
          <Elenco0 fo={fo} />
        </>
      );
    },
    cam: (f) => {
      const fo = 75 + (f * 36) / 34.5;
      const tt = teoAb(fo);
      const drift = (fo - 75) * 0.004;
      const look: V3 = [0, tt.pos[1] + 1.0, tt.pos[2]];
      return cam([0.85 - drift, 0.42, 10.6 + drift], look, 40, { roll: -0.07, foco: look, bokeh: 2.5 });
    },
  },
  // P3 respingo
  {
    t0: 3.45,
    nome: "respingo",
    cena: (f) => {
      const fo = 111 + f;
      return (
        <>
          {lago(fo)}
          <Elenco0 fo={fo} />
          <Respingo t={(fo - 119) / 30} at={MERGULHO} />
        </>
      );
    },
    cam: (f) => {
      const fo = 111 + f;
      const t = fo - 119;
      const e = t >= 0 && t <= 7 ? (1 - t / 7) * 0.09 : 0;
      return cam([4.6 + Math.sin(t * 2.9) * e, 0.6 + Math.cos(t * 3.7) * e, 13.2], [0, 0.7, 12.4], 42, { roll: 0.03, foco: MERGULHO, bokeh: 2 });
    },
  },
  // P4 sai da água com a bússola
  {
    t0: 4.2,
    nome: "sai-agua",
    cena: (f) => {
      const fo = 135 + f;
      const T = teoAb(fo);
      return (
        <>
          {lago(fo)}
          <Elenco0 fo={fo} />
          <Aneis t={(fo - 137) / 30} at={TEO_AGUA} n={3} periodo={1.05} />
          {fo >= 140 && <Gotas t={(fo - 140) / 30} at={[T.pos[0], T.pos[1] + 1.25, T.pos[2] + 0.05]} />}
        </>
      );
    },
    cam: (f, d) => {
      const fo = 135 + f;
      const t = f / d;
      const k = smoother(0, 1, t);
      const h = headTeo(fo);
      return cam([lerp(0.45, 0.3, k), lerp(0.55, 0.62, k), lerp(8.0, 8.6, k)], [h[0] * 0.6, lerp(0.15, h[1] - 0.22, smooth(0, 0.35, t)), h[2]], 30, { roll: 0.02, foco: h, bokeh: 4 });
    },
  },
  // P5 close: olhos arregalados
  {
    t0: 6.3,
    nome: "close-teo",
    cena: (f) => {
      const fo = 198 + f;
      return (
        <>
          {lago(fo)}
          <Elenco0 fo={fo} />
          <Aneis t={(fo - 137) / 30} at={TEO_AGUA} n={3} periodo={1.05} />
          <Gotas t={(fo - 140) / 30} at={[TEO_AGUA[0], -0.92 + 1.25, TEO_AGUA[2] + 0.05]} />
        </>
      );
    },
    cam: (f, d) => {
      const h = headTeo(198 + f);
      const k = smoother(0, 1, f / d);
      return cam([h[0] + 0.1, h[1] - 0.12, h[2] - lerp(2.0, 1.7, k)], [h[0], h[1] - 0.06, h[2]], 30, { roll: lerp(0, -0.04, k), foco: h, bokeh: 6 });
    },
  },
  // P6 INSERT 1000 (termina com chicote para o Guardião)
  {
    t0: 7.75,
    nome: "insert-1000",
    mb: 14,
    grade: INSERT_G,
    cena: (f, d) => {
      const s = 7.75 + s30(f);
      const v = visor(s, W("n02", "mil") - 0.03, "1000");
      const A: V3 = [TEO_AGUA[0] + 0.02, 0.32, TEO_AGUA[2] - 0.5];
      const k = smoother(0, 1, f / d);
      const camP: V3 = [A[0] + 0.01, A[1] + 0.06, A[2] - lerp(0.5, 0.41, k)];
      return (
        <>
          {lago(240 + f)}
          <Elenco0 fo={Math.min(260, 232 + f)} />
          <Aneis t={(240 + f - 137) / 30} at={TEO_AGUA} n={3} periodo={1.05} />
          <InsertBussola A={A} cam={camP} texto={v.texto} brilho={v.brilho} agulha={agulhaTreme(s)} luz={v.brilho * 1.2} />
        </>
      );
    },
    cam: (f, d) => {
      const A: V3 = [TEO_AGUA[0] + 0.02, 0.32, TEO_AGUA[2] - 0.5];
      const k = smoother(0, 1, f / d);
      const chicote = Math.pow(smooth(d - 7, d, f), 2) * 1.1;
      return cam([A[0] + 0.01, A[1] + 0.06, A[2] - lerp(0.5, 0.41, k)], [A[0], A[1] + 0.01, A[2]], 30, { roll: 0.035, foco: A, bokeh: 6, yaw: -chicote });
    },
  },
  // P7 Guardião lê e fica branco
  {
    t0: 8.6,
    nome: "guardiao-branco",
    mb: 14,
    cena: (f) => {
      const s = 8.6 + s30(f);
      const pal = smooth(W("n02", "branco") - 0.4, W("n02", "branco") + 0.3, s);
      const e: Expr = s < W("n02", "leu") + 0.1 ? { olhos: "normal", boca: "reta", sob: "normal" } : { olhos: "bolinha", boca: "o", sob: "alta", suor: pal > 0.5 };
      return (
        <>
          {lago(270 + f)}
          <Elenco0 fo={270 + Math.min(f, 12)} guardE={e} guardPele={new THREE.Color("#dca274").lerp(new THREE.Color("#f4f1ea"), pal * 0.85).getStyle()} />
        </>
      );
    },
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      const chicote = Math.pow(1 - smooth(0, 7, f), 2) * 1.1;
      return cam([HG[0] - 0.25, HG[1] - 0.15, HG[2] - lerp(2.1, 1.75, k)], [HG[0], HG[1] - 0.1, HG[2]], 32, { roll: 0.03, foco: HG, bokeh: 5, yaw: chicote });
    },
  },
  // P8 "São os passos que te restam."
  {
    t0: C("g1").ini - 0.02,
    nome: "guardiao-fala",
    cena: (f) => {
      const s = C("g1").ini - 0.02 + s30(f);
      return (
        <>
          {lago(330 + f)}
          <Elenco0 fo={290} guardE={{ olhos: "semi", boca: fala(s, ["g1"], "fechadaTriste"), sob: "brava", olharY: 0.35 }} guardPele="#e9ddd0" />
        </>
      );
    },
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      return cam([HG[0] + 0.35, HG[1] - 0.55, HG[2] - lerp(2.0, 1.45, k)], [HG[0], HG[1] - 0.05, HG[2]], 34, { roll: -0.05, foco: HG, bokeh: 5 });
    },
  },
  // P9 mãe chorou
  {
    t0: W("n03", "minha") - 0.15,
    nome: "mae-chora",
    cena: (f) => (
      <>
        {lago(400 + f)}
        <Elenco0 fo={290} maeE={{ olhos: "fechado", boca: "tremida", sob: "triste", lagrima: true }} />
      </>
    ),
    cam: (f, d) => {
      const hm = cabeca([-0.95, DECK_Y, PIER_FIM + 2.9]);
      const k = smoother(0, 1, f / d);
      return cam([hm[0] - 0.2, hm[1] - 0.05, hm[2] - lerp(1.6, 1.35, k)], hm, 32, { foco: hm, bokeh: 6, roll: 0.03 });
    },
  },
  // P10 eu parei de andar (congelado com o pé no ar)
  {
    t0: W("n03", "eu") - 0.05,
    nome: "congelado",
    cena: (f) => {
      const p: V3 = [0.1, DECK_Y, PIER_FIM + 3.6];
      return (
        <>
          {lago(440 + f)}
          <Ator k="teo" p={p} r={0.15} pose={{ pernaE: -0.75, pernaD: 0.1, bracoE: 0.5, bracoD: -0.6, tronco: -0.05, cabecaX: 0.25 }} e={{ olhos: "bolinha", boca: "reta", sob: "alta", suor: true, olharY: 0.8 }} />
          <Ator k="mae" p={[-1.0, DECK_Y, PIER_FIM + 5.2]} r={2.6} e={{ olhos: "normal", boca: "o", sob: "triste" }} />
          <Ator k="tiao" p={[1.1, DECK_Y, PIER_FIM + 5.4]} r={-2.7} e={{ olhos: "bolinha", boca: "o", sob: "alta" }} pose={{ bracoD: -0.5 }} />
          <Ator k="guardiao" p={[1.3, DECK_Y, PIER_FIM + 1.9]} r={-0.5} e={{ olhos: "semi", boca: "fechadaTriste", sob: "brava" }} />
        </>
      );
    },
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      const alvo: V3 = [0.1, DECK_Y + 0.75, PIER_FIM + 3.6];
      return cam([lerp(2.3, 2.1, k), DECK_Y + 0.95, lerp(19.15, 19.05, k)], [0.15, DECK_Y + 1.05, PIER_FIM + 3.6], 42, { foco: alvo, bokeh: 3 });
    },
  },
  // P11 uma semana no carrinho (travelling lateral)
  {
    t0: W("n03", "por") - 0.05,
    nome: "carrinho-1",
    mb: 1,
    cena: (f) => {
      const th = -2.1 + f * 0.0042;
      return (
        <>
          {dia(500 + f)}
          <Comboio th={th} fase={f * 0.32} />
        </>
      );
    },
    cam: (f) => {
      const th = -2.1 + f * 0.0042;
      const p = rua(th + 0.17, -2.0);
      const alvo = rua(th - 0.02);
      return cam([p[0], 1.45, p[2]], [alvo[0], 0.9, alvo[2]], 32, { foco: [alvo[0], 0.9, alvo[2]], bokeh: 1.6 });
    },
  },
  // P12 vindo para a câmera
  {
    t0: W("n03", "carrinho"),
    nome: "carrinho-2",
    mb: 10,
    cena: (f) => {
      const th = -1.86 + f * 0.0055;
      return (
        <>
          {dia(560 + f)}
          <Comboio th={th} fase={f * 0.38} teoE={{ olhos: "semi", boca: "reta", sob: "brava" }} />
        </>
      );
    },
    cam: () => {
      const p = rua(-1.66, 0);
      const alvo = rua(-1.8, 0);
      return cam([p[0], 0.45, p[2]], [alvo[0], 1.0, alvo[2]], 40, { roll: 0.04, foco: [alvo[0], 0.9, alvo[2]], bokeh: 1.5 });
    },
  },
  // P13 ladeira abaixo (perseguição com câmera tombada)
  {
    t0: W("n03", "pra"),
    nome: "carrinho-3",
    mb: 1,
    cena: (f) => {
      const th = -1.6 + f * 0.011;
      return (
        <>
          {dia(600 + f)}
          <Comboio th={th} fase={f * 0.7} teoE={{ olhos: "bolinha", boca: "aberta", sob: "alta" }} tiaoE={{ olhos: "feliz", boca: "aberta", sob: "alta" }} />
        </>
      );
    },
    cam: (f) => {
      const th = -1.6 + f * 0.011;
      const p = rua(th + 0.16, -1.8);
      const alvo = rua(th - 0.02);
      return cam([p[0], 1.3, p[2]], [alvo[0], 0.9, alvo[2]], 40, { roll: -0.15 + Math.sin(f * 0.3) * 0.04, foco: [alvo[0], 0.9, alvo[2]], bokeh: 1 });
    },
  },
  // P14 aérea: a vila cercada pela parede de névoa
  {
    t0: W("n03", "em") - 0.05,
    nome: "parede-aerea",
    mb: 6,
    cena: (f) => dia(700 + f, { alvoSombra: [0, 0, 0], nuvens: false }),
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      return cam([lerp(10, -10, k), lerp(14, 150, k), lerp(52, 175, k)], [0, lerp(8, 0, k), lerp(10, -10, k)], lerp(45, 52, k), { roll: lerp(0.04, 0, k) });
    },
  },
  // P15 "Quem entra, não volta." — a parede de pé, atrás do portão
  {
    t0: W("n03", "quem"),
    nome: "parede-portao",
    cena: (f) => dia(780 + f, { alvoSombra: [80, 0, 0] }),
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      return cam([lerp(52, 58, k), 1.4, lerp(7, 5, k)], [PG[0], lerp(13, 10, k), 0], 42, { roll: 0.02 });
    },
  },
  // P16 lembrança: a Lia acena no portão
  {
    t0: W("n03", "foi") - 0.15,
    nome: "lia-acena",
    grade: LEMBRANCA,
    cena: (f) => {
      const s = s30(f);
      return (
        <>
          {dia(830 + f, { alvoSombra: [80, 0, 0], portaoAberto: 1 })}
          <Ator k="lia" p={[PG[0] - 3.6, PG[1], 0]} r={-Math.PI / 2 + 0.25} pose={{ bracoD: -2.75, bracoDz: 0.25 + Math.sin(s * 9) * 0.3, bracoE: 0.1, cabecaZ: Math.sin(s * 4.5) * 0.05 }} e={{ olhos: "feliz", boca: "sorriso", sob: "alta" }} />
        </>
      );
    },
    cam: (f, d) => {
      const h = cabeca([PG[0] - 3.6, PG[1], 0]);
      const k = smoother(0, 1, f / d);
      return cam([h[0] - lerp(3.2, 2.6, k), h[1] - 0.25, h[2] + 0.9], [h[0], h[1] - 0.2, h[2]], 34, { foco: h, bokeh: 5 });
    },
  },
  // P17 lembrança: a Lia entra na névoa
  {
    t0: W("n03", "faz") - 0.2,
    nome: "lia-some",
    grade: LEMBRANCA,
    cena: (f) => {
      const x = PG[0] - 2.8 + f * 0.13;
      return (
        <>
          {dia(880 + f, { alvoSombra: [80, 0, 0], portaoAberto: 1 })}
          <Ator k="lia" p={[x, PG[1], 0.1]} r={Math.PI / 2} pose={andar(f * 0.28, 0.5)} e={{ olhos: "normal", boca: "reta", sob: "normal" }} />
        </>
      );
    },
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      return cam([PG[0] - 11 + k * 1.2, 1.7, 2.4], [PG[0] + 1, 2.1, 0], 36, { foco: [PG[0] + 1, 1.5, 0], bokeh: 2 });
    },
  },
  // P18 lembrança: o quarto escuro, a Lia levando o Téo pequeno pela mão
  {
    t0: W("n03", "quando") - 0.12,
    nome: "quarto-1",
    grade: { ...LEMBRANCA, sat: -0.15 },
    cena: (f) => {
      const s = s30(f);
      const x = 2.4 - f * 0.024;
      const fase = f * 0.24;
      return (
        <>
          <Interior t={s} modo="quarto" />
          <Ator k="lia" p={[x, 0, -0.5]} r={-Math.PI / 2} pose={{ ...andar(fase, 0.4), bracoD: 0.15, bracoDz: 0.3 }} e={{ olhos: "feliz", boca: contando(s), sob: "alta", olharX: 0.6, olharY: 0.4 }} />
          <Ator k="teo" escala={0.68} p={[x - 0.1, 0, 0.05]} r={-Math.PI / 2} pose={{ ...andar(fase + 1, 0.35), bracoE: 0.1, bracoEz: 0.35, bracoD: -0.9, bracoDz: -0.3 }} e={{ olhos: "bolinha", boca: "tremida", sob: "triste", olharX: -0.5 }} />
        </>
      );
    },
    cam: (f) => {
      const x = 2.4 - f * 0.024;
      return cam([x - 2.7, 1.15, 2.7], [x - 0.15, 0.85, -0.25], 40, { foco: [x, 0.9, -0.2], bokeh: 3 });
    },
  },
  // P19 close da Lia contando
  {
    t0: W("n03", "contava"),
    nome: "quarto-2",
    grade: { ...LEMBRANCA, sat: -0.15 },
    cena: (f) => {
      const s = s30(f);
      const x = 1.2 - f * 0.012;
      return (
        <>
          <Interior t={s + 2} modo="quarto" />
          <Ator k="lia" p={[x, 0, -0.5]} r={-Math.PI / 2 + 0.5} pose={{ ...andar(f * 0.2, 0.3), bracoD: 0.15, bracoDz: 0.3, cabecaX: 0.15 }} e={{ olhos: "feliz", boca: contando(s), sob: "alta", olharX: 0.5, olharY: 0.5 }} />
          <Ator k="teo" escala={0.68} p={[x - 0.15, 0, 0.1]} r={-Math.PI / 2 - 0.3} pose={{ bracoE: 0.1, bracoEz: 0.35, cabecaX: -0.25 }} e={{ olhos: "normal", boca: "sorriso", sob: "alta", olharY: -0.6 }} />
        </>
      );
    },
    cam: (f, d) => {
      const x = 1.2 - f * 0.012;
      const h = cabeca([x, 0, -0.5]);
      const k = smoother(0, 1, f / d);
      return cam([h[0] - 1.1, h[1] - 0.1, h[2] + lerp(1.4, 1.2, k)], [h[0], h[1] - 0.1, h[2]], 32, { foco: h, bokeh: 6 });
    },
  },
  // P20 de noite, luzes dentro da névoa
  {
    t0: W("n03", "noite") - 0.25,
    nome: "luzes-nevoa",
    cena: (f) => noite(1000 + f, { luzes: 1, alvoSombra: [55, 0, 0] }),
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      return cam([lerp(72, 76, k), 3.2, lerp(10, 7, k)], [96, 3.6, -5], 38, { roll: -0.02 });
    },
  },
  // P21 Guardião de lampião, de costas: "Não olha"
  {
    t0: C("g2a").ini - 0.1,
    nome: "guardiao-costas",
    cena: (f) => {
      const s = C("g2a").ini - 0.1 + s30(f);
      const vira = smooth(C("g2a").ini, C("g2a").ini + 0.4, s);
      return (
        <>
          {noite(1080 + f, { luzes: 1, alvoSombra: [80, 0, 0] })}
          <Ator k="guardiao" p={[80, 0.6, 0.3]} r={Math.PI / 2} pose={{ bracoD: -0.35, cabecaY: vira * 1.0 }} naMao={<group position={[0, -0.3, 0]} scale={1 / 0.3}><LampiaoMao luz={1.6} tremor={Math.sin(s * 11)} /></group>} e={{ olhos: "semi", boca: fala(s, ["g2a"]), sob: "brava", olharX: -0.8 }} />
        </>
      );
    },
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      return cam([lerp(76.4, 76.9, k), 1.75, 1.7], [83, 2.0, -0.2], 38, { foco: [80, 1.9, 0.3], bokeh: 2.5 });
    },
  },
  // P22 close: "Elas te puxam."
  {
    t0: C("g2b").ini - 0.12,
    nome: "guardiao-puxam",
    cena: (f) => {
      const s = C("g2b").ini - 0.12 + s30(f);
      return (
        <>
          {noite(1140 + f, { luzes: 1, alvoSombra: [80, 0, 0] })}
          <Ator k="guardiao" p={[80, 0.6, 0.3]} r={-Math.PI / 2 + 0.35} pose={{ bracoD: -1.25, bracoDz: -0.25 }} naMao={<group position={[0, -0.3, 0]} scale={1 / 0.3}><LampiaoMao luz={0.9} tremor={Math.sin(s * 11)} /></group>} e={{ olhos: "semi", boca: fala(s, ["g2b"], "fechadaTriste"), sob: "brava", olharX: 0.3 }} />
        </>
      );
    },
    cam: (f, d) => {
      const h = cabeca([80, 0.6, 0.3]);
      const k = smoother(0, 1, f / d);
      return cam([h[0] - lerp(1.7, 1.45, k), h[1] - 0.32, h[2] + 0.55], [h[0], h[1] - 0.08, h[2]], 32, { foco: h, bokeh: 6, roll: 0.04 });
    },
  },
  // P23 a névoa engrossa sobre a vila
  {
    t0: W("n05", "toda") - 0.12,
    nome: "nevoa-engrossa",
    mb: 6,
    cena: (f, d) => noite(1200 + f, { luzes: 0.6, nevoaAvanca: lerp(0.15, 0.75, f / d), janela: 1, alvoSombra: [0, 0, 0] }),
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      return cam([lerp(24, 18, k), lerp(16, 20, k), lerp(52, 46, k)], [-10, 6, -20], 44);
    },
  },
  // P24 só a janela da torre acesa
  {
    t0: W("n05", "so") - 0.06,
    nome: "torre-janela",
    cena: (f) => noite(1270 + f, { luzes: 0.6, nevoaAvanca: 0.78, janela: 1, alvoSombra: [-40, 0, -45] }),
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      const J: V3 = [JANELA_POS.x, JANELA_POS.y, JANELA_POS.z];
      const pos = mix3([TORRE.x + 34, 9, TORRE.z + 40], [TORRE.x + 22, 13, TORRE.z + 27], k * 0.6);
      return cam(pos, J, lerp(30, 22, k), { foco: J, bokeh: 1.5 });
    },
  },
  // P25 o carrinho bate na pedra e vira
  {
    t0: W("n05", "um") - 0.1,
    nome: "carrinho-vira",
    mb: 10,
    cena: (f) => {
      const BATE = 22;
      const th = RUA_VIRA - (BATE - Math.min(f, BATE)) * 0.0075;
      const tombo = f < BATE ? 0 : Math.min(1.25, Math.pow((f - BATE) / 8, 1.5) * 1.25);
      const p = rua(RUA_VIRA);
      const r = rumo(RUA_VIRA);
      const u = Math.max(0, f - BATE) / 30;
      const voo: V3 | null = f < BATE ? null : [p[0] + Math.sin(r) * u * 3.2, p[1] + 0.55 + u * 6 - 9.8 * u * u * 0.6, p[2] + Math.cos(r) * u * 3.2];
      return (
        <>
          {dia(1340 + f, { alvoSombra: [p[0], 0, p[2]] })}
          <Comboio th={th} fase={f * 0.5} tombo={tombo} voo={voo} vooRot={u * 6} teoE={{ olhos: "normal", boca: "reta", sob: "normal" }} tiaoE={{ olhos: f < BATE ? "feliz" : "bolinha", boca: "aberta", sob: "alta" }} />
          <mesh position={add(p, [Math.sin(r) * 0.95, 0.12, Math.cos(r) * 0.95])}>
            <dodecahedronGeometry args={[0.26, 0]} />
            <meshStandardMaterial color="#8a8278" roughness={0.9} flatShading />
          </mesh>
        </>
      );
    },
    cam: (f) => {
      const p = rua(RUA_VIRA);
      const out = rua(RUA_VIRA + 0.06, -10.5);
      const alvo = add(p, [0, 1.2 + Math.max(0, f - 22) * 0.035, 0]);
      return cam(add([out[0], 1.6, out[2]], tremida(f, 0.02)), alvo, 38, { foco: [p[0], 1, p[2]], bokeh: 1.2 });
    },
  },
  // P26 cai de pé e dá um passo pra trás (pés, câmera lenta)
  {
    t0: W("n05", "pra") - 0.25,
    nome: "passo-tras",
    cena: (f) => {
      const s = W("n05", "pra") - 0.25 + s30(f);
      const p0 = rua(RUA_VIRA - 0.035);
      const r = rumo(RUA_VIRA) + Math.PI;
      const desce = Math.max(0, 1 - f / 9);
      const tras = smoother(W("n05", "pra", 1) + 0.9, W("n05", "tras") + 0.15, s);
      const dir: V3 = [Math.sin(r), 0, Math.cos(r)];
      return (
        <>
          {dia(1400 + f, { alvoSombra: [p0[0], 0, p0[2]] })}
          <Ator k="teo" p={[p0[0] - dir[0] * tras * 0.35, p0[1] + desce * 1.6, p0[2] - dir[2] * tras * 0.35]} r={r} pose={{ pernaD: tras * 0.6 * (1 - tras) * 2 + Math.sin(tras * Math.PI) * 0.5, pernaE: -0.1, bracoE: -0.9 * (1 - tras * 0.5), bracoD: -0.9, bracoEz: 0.8, bracoDz: 0.8, tronco: 0.2 }} e={{ olhos: "fechado", boca: "aberta", sob: "brava" }} />
        </>
      );
    },
    cam: (f) => {
      const p0 = rua(RUA_VIRA - 0.035);
      const side = rua(RUA_VIRA - 0.08, -6.0);
      return cam([side[0], 1.2, side[2]], [p0[0], 1.25, p0[2]], 36, { foco: [p0[0], 1.0, p0[2]], bokeh: 3, roll: 0.03 + f * 0.0003 });
    },
  },
  // P27 olhei a bússola
  {
    t0: W("n05", "olhei") - 0.12,
    nome: "olha-bussola",
    cena: (f) => {
      const p0 = rua(RUA_VIRA - 0.04);
      const r = rumo(RUA_VIRA) + Math.PI;
      return (
        <>
          {dia(1460 + f, { alvoSombra: [p0[0], 0, p0[2]] })}
          <Ator k="teo" p={p0} r={r} pose={{ cabecaX: 0.4, bracoD: -1.1, bracoDz: -0.3 }} e={{ olhos: "bolinha", boca: "o", sob: "alta", suor: true, olharY: 1 }} />
        </>
      );
    },
    cam: (f, d) => {
      const p0 = rua(RUA_VIRA - 0.04);
      const r = rumo(RUA_VIRA) + Math.PI;
      const h = cabeca(p0);
      const k = smoother(0, 1, f / d);
      return cam([h[0] + Math.sin(r) * lerp(1.5, 1.2, k) + 0.2, h[1] - 0.45, h[2] + Math.cos(r) * lerp(1.5, 1.2, k)], [h[0], h[1] - 0.05, h[2]], 32, { foco: h, bokeh: 6, roll: -0.05 });
    },
  },
  // P28 INSERT 1001
  insertDia(W("n05", "mil") - 0.18, "1001", W("n05", "mil"), "1000", 1500),
  // P29 um passo pra frente, devagar
  {
    t0: W("n05", "dei", 2) - 0.08,
    nome: "passo-frente",
    cena: (f, d) => {
      const p0 = rua(RUA_VIRA - 0.04);
      const r = rumo(RUA_VIRA) + Math.PI;
      const k = smoother(0.1, 0.85, f / d);
      const dir: V3 = [Math.sin(r), 0, Math.cos(r)];
      return (
        <>
          {dia(1540 + f, { alvoSombra: [p0[0], 0, p0[2]] })}
          <Ator k="teo" p={[p0[0] + dir[0] * k * 0.3, p0[1], p0[2] + dir[2] * k * 0.3]} r={r} pose={{ pernaD: -Math.sin(k * Math.PI) * 0.45, pernaE: Math.sin(k * Math.PI) * 0.2, bracoD: -1.1, cabecaX: 0.4 }} e={{ olhos: "bolinha", boca: "reta", sob: "alta", olharY: 1 }} />
        </>
      );
    },
    cam: (f) => {
      const p0 = rua(RUA_VIRA - 0.04);
      const r = rumo(RUA_VIRA) + Math.PI;
      void r;
      const fr = rua(RUA_VIRA - 0.16, -3.2);
      return cam([fr[0], 0.8, fr[2]], [p0[0], 1.2, p0[2]], 40, { foco: [p0[0], 0.8, p0[2]], bokeh: 3, roll: -0.03 + f * 0.0003 });
    },
  },
  // P30 INSERT 1000
  insertDia(W("n05", "mil", 2) - 0.17, "1000", W("n05", "mil", 2), "1001", 1580),
  // P31 contra-plongée: entendendo (câmera sobe)
  {
    t0: W("n05", "nunca") - 0.1,
    nome: "entende",
    mb: 6,
    cena: (f, d) => {
      const p0 = rua(RUA_VIRA - 0.03);
      const r = rumo(RUA_VIRA) + Math.PI;
      const k = f / d;
      return (
        <>
          {dia(1620 + f, { alvoSombra: [p0[0], 0, p0[2]] })}
          <Ator k="teo" p={p0} r={r} pose={{ cabecaX: lerp(0.35, -0.25, smooth(0.1, 0.5, k)), bracoD: -1.1 * (1 - smooth(0.4, 0.8, k)) }} e={k < 0.45 ? { olhos: "normal", boca: "reta", sob: "normal", olharY: 0.8 } : { olhos: "determinado", boca: "sorriso", sob: "alta", olharY: -0.3 }} />
        </>
      );
    },
    cam: (f, d) => {
      const p0 = rua(RUA_VIRA - 0.03);
      const r = rumo(RUA_VIRA) + Math.PI;
      const k = smoother(0, 1, f / d);
      const h = cabeca(p0);
      return cam(orbita(h, r + lerp(0.5, -0.6, k), lerp(1.6, 3.6, k), lerp(-1.1, 1.2, k)), [h[0], h[1] + lerp(0.2, -0.1, k), h[2]], lerp(42, 34, k), { foco: h, bokeh: lerp(3, 4, k), roll: lerp(0.12, 0, k) });
    },
  },
  // P32 a agulha aponta para a névoa (foco passa da bússola para a parede)
  {
    t0: W("n05", "agulha") - 0.25,
    nome: "agulha-nevoa",
    grade: INSERT_G,
    cena: (f, d) => {
      const s = s30(f);
      const A: V3 = [60.4, 1.12, 2.0];
      const camP: V3 = [59.85, 1.28, 2.15];
      const ag = 2.6 * Math.exp(-s * 2.6) * Math.cos(s * 7) + agulhaTreme(s) * 0.4;
      return (
        <>
          {dia(1720 + f, { alvoSombra: [70, 0, 0] })}
          <InsertBussola A={A} cam={camP} texto="1000" brilho={0.85} agulha={ag} />
          {void d}
        </>
      );
    },
    cam: (f, d) => {
      const A: V3 = [60.4, 1.12, 2.0];
      const k = smooth(0.55, 0.85, f / d);
      const foco = mix3(A, [PG[0], 4, 0], k);
      return cam([59.85, 1.28, 2.15], mix3(A, [PG[0], 3.5, 0.2], 0.15), 38, { foco, bokeh: 5 });
    },
  },
  // P33 naquela noite eu fugi (na ponta dos pés)
  {
    t0: W("n05", "naquela") - 0.1,
    nome: "fuga-1",
    mb: 1,
    cena: (f) => {
      const x = -6 + f * 0.035;
      return (
        <>
          {noite(1800 + f, { alvoSombra: [0, 0, 33] })}
          <Ator k="teo" p={[x, 0.61, 33]} r={Math.PI / 2} pose={ponta(f * 0.22)} e={{ olhos: "determinado", boca: "reta", sob: "brava", olharX: Math.sin(f * 0.08) }} />
        </>
      );
    },
    cam: (f) => {
      const x = -6 + f * 0.035;
      return cam([x + 3.0, 0.85, 36.2], [x - 0.2, 1.15, 33], 36, { foco: [x, 1, 33], bokeh: 3.5 });
    },
  },
  // P34 o Tião veio junto (o chapéu enrosca no varal)
  {
    t0: W("n05", "tiao") - 0.15,
    nome: "fuga-2",
    mb: 1,
    cena: (f) => {
      const x = -4.2 + f * 0.035;
      const xt = x - 1.3;
      const VARAL = -2.2;
      const bate = smooth(VARAL - 0.1, VARAL + 0.25, xt);
      const ht = cabeca([xt, 0.61, 33.1], 1.0);
      return (
        <>
          {noite(1860 + f, { alvoSombra: [0, 0, 33] })}
          <Ator k="teo" p={[x, 0.61, 32.9]} r={Math.PI / 2 - 0.2 - bate * 1.4} pose={ponta(f * 0.22)} e={bate > 0.3 ? { olhos: "semi", boca: "o", sob: "brava" } : { olhos: "determinado", boca: "reta", sob: "brava" }} />
          <Ator k="tiaoSem" p={[xt, 0.61, 33.1]} r={Math.PI / 2} pose={ponta(f * 0.22 + 1)} e={{ olhos: bate > 0.2 ? "bolinha" : "normal", boca: bate > 0.2 ? "o" : "reta", sob: "alta" }} />
          <group position={[ht[0] - bate * 0.12, ht[1] + 0.03 + bate * 0.05, ht[2]]} rotation={[0, Math.PI / 2, bate * 0.5]} scale={0.3}>
            <ChapeuTiao />
          </group>
          {/* varal */}
          <group position={[VARAL + 0.15, 0.61, 33]}>
            {[-2.6, 2.6].map((z) => (
              <mesh key={z} position={[0, 1.1, z]}>
                <cylinderGeometry args={[0.05, 0.06, 2.2, 6]} />
                <meshStandardMaterial color="#4a3220" />
              </mesh>
            ))}
            <mesh position={[0, 2.05, 0]} rotation={[Math.PI / 2, 0, 0]}>
              <cylinderGeometry args={[0.008, 0.008, 5.2, 4]} />
              <meshStandardMaterial color="#ddd" />
            </mesh>
            {[
              [-1.6, "#c9584a"],
              [-0.7, "#e9e2d2"],
              [1.2, "#4f7fa8"],
            ].map(([z, c]) => (
              <mesh key={String(z)} position={[0, 1.75, z as number]} rotation={[0, Math.PI / 2, Math.sin(f * 0.05 + (z as number)) * 0.05]}>
                <planeGeometry args={[0.6, 0.55]} />
                <meshStandardMaterial color={c as string} side={THREE.DoubleSide} />
              </mesh>
            ))}
          </group>
        </>
      );
    },
    cam: (f) => {
      const x = -4.2 + f * 0.035;
      return cam([x + 1.0, 1.2, 37.0], [x - 0.6, 1.25, 33], 40, { foco: [x - 0.6, 1.2, 33], bokeh: 3 });
    },
  },
  // P35 no portão, o Guardião sai da sombra
  {
    t0: W("n05", "no") - 0.08,
    nome: "portao-guardiao",
    cena: (f, d) => {
      const k = smoother(0.05, 0.6, f / d);
      const gp = mix3([PG[0] - 0.8, PG[1], 2.9], guardPortao, k);
      return (
        <>
          {noite(1920 + f, { luzes: 0.8, alvoSombra: [84, 0, 0] })}
          <Ator k="teo" p={[PG[0] - 8.2, PG[1], 0.55]} r={Math.PI / 2} pose={{ bracoE: -0.2, bracoD: -0.2 }} e={{ olhos: "bolinha", boca: "o", sob: "alta" }} />
          <Ator k="tiao" p={[PG[0] - 8.5, PG[1], -0.65]} r={Math.PI / 2 + 0.2} e={{ olhos: "bolinha", boca: "aberta", sob: "alta" }} pose={{ bracoE: -0.6, bracoD: -0.6 }} />
          <Ator k="guardiao" p={gp} r={-Math.PI / 2 - 0.6 * (1 - k)} pose={{ ...andar(f * 0.2, 0.35 * (1 - k)), bracoD: -1.1 }} naMao={<group position={[0, -0.3, 0]} scale={1 / 0.3}><LampiaoMao luz={0.2 + k * 2} /></group>} e={{ olhos: "semi", boca: "fechadaTriste", sob: "brava" }} />
        </>
      );
    },
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      return cam([PG[0] - 12.8 + k * 0.6, 1.35, 2.7], [PG[0] - 4.2, 1.45, -0.2], 32, { foco: [PG[0] - 3, 1.6, 0.2], bokeh: 2.2 });
    },
  },
  // P36 "Mais um passo e você morre, menino."
  {
    t0: C("g3").ini - 0.1,
    nome: "guardiao-ameaca",
    cena: (f) => {
      const s = C("g3").ini - 0.1 + s30(f);
      return (
        <>
          {noite(1990 + f, { luzes: 0.8, alvoSombra: [84, 0, 0] })}
          <Ator k="guardiao" p={guardPortao} r={-Math.PI / 2} pose={{ bracoD: -1.2, tronco: 0.12, cabecaX: 0.15 }} naMao={<group position={[0, -0.3, 0]} scale={1 / 0.3}><LampiaoMao luz={0.9} tremor={Math.sin(s * 11)} /></group>} e={{ olhos: "semi", boca: fala(s, ["g3"], "reta"), sob: "brava", raiva: true, olharY: 0.4 }} />
        </>
      );
    },
    cam: (f, d) => {
      const h = cabeca(guardPortao);
      const k = smoother(0, 1, f / d);
      return cam([h[0] - lerp(1.6, 1.3, k), h[1] - 0.42, h[2] - 0.25], [h[0], h[1] - 0.1, h[2]], 33, { foco: h, bokeh: 6, roll: -0.06 });
    },
  },
  // P37 as botas cheias de poeira cinza brilhante
  {
    t0: W("n06", "mas") - 0.06,
    nome: "botas",
    cena: (f) => {
      const s = s30(f);
      return (
        <>
          {noite(2060 + f, { luzes: 0.8, alvoSombra: [84, 0, 0] })}
          <Ator k="guardiao" p={guardPortao} r={-Math.PI / 2} pose={{ bracoD: -1.2 }} naMao={<group position={[0, -0.3, 0]} scale={1 / 0.3}><LampiaoMao luz={2.2} /></group>} />
          <Particulas frame={f} centro={[guardPortao[0], 0.6, guardPortao[2]]} tam={[0.8, 0.6, 1.0]} n={120} tamanho={0.022} cor="#e8eeff" seed={3} />
          <Fumaca t={s} n={18} seed={9} cor="#9aa0b0" opacidade={0.6} tamanho={[0.12, 0.45]} modo={{ tipo: "jato", origem: new THREE.Vector3(guardPortao[0], 0.66, guardPortao[2]), dir: new THREE.Vector3(0, 1, 0), vel: 0.05, abre: 0.35, vida: 2.5 }} />
          {/* placas de poeira grudadas nas botas */}
          {[-0.15, 0.15].map((z) => (
            <mesh key={z} position={[guardPortao[0] - 0.16, 0.72, guardPortao[2] + z]}>
              <boxGeometry args={[0.02, 0.18, 0.26]} />
              <meshStandardMaterial color="#a8acb6" emissive="#5a6070" emissiveIntensity={0.6} roughness={1} />
            </mesh>
          ))}
        </>
      );
    },
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      const b: V3 = [guardPortao[0], 0.78, guardPortao[2]];
      return cam([b[0] - lerp(2.4, 2.0, k), lerp(0.32, 0.4, k), b[2] + lerp(0.9, 0.6, k)], [b[0], lerp(0.75, 0.95, k), b[2]], 36, { foco: b, bokeh: 5, roll: 0.03 });
    },
  },
  // P38 câmera lenta: passam por baixo do braço dele, chicote para a névoa
  {
    t0: W("n06", "gente") - 0.08,
    nome: "passa-braco",
    mb: 3,
    cena: (f, d) => {
      const u = f / d;
      const k = u < 0.75 ? u * 0.55 : 0.41 + (u - 0.75) * 2.4;
      const x = lerp(PG[0] - 6.5, PG[0] + 3, k);
      return (
        <>
          {noite(2140 + f, { luzes: 1, alvoSombra: [86, 0, 0], portaoAberto: 0.6 })}
          <Ator k="guardiao" p={[guardPortao[0], PG[1], 0.9]} r={-Math.PI / 2 + 0.4} pose={{ bracoE: -0.3, bracoEz: 1.45, bracoD: -1.2, tronco: 0.15 }} naMao={<group position={[0, -0.3, 0]} scale={1 / 0.3}><LampiaoMao luz={2} /></group>} e={{ olhos: "bolinha", boca: "aberta", sob: "brava", raiva: true }} />
          <Ator k="teo" p={[x, PG[1], 0.2]} r={Math.PI / 2} pose={{ ...andar(f * 0.35, 0.8), tronco: 0.55 }} e={{ olhos: "determinado", boca: "aberta", sob: "brava" }} />
          <Ator k="tiao" p={[x - 1.1, PG[1], -0.55]} r={Math.PI / 2} pose={{ ...andar(f * 0.35 + 2, 0.8), tronco: 0.55 }} e={{ olhos: "fechado", boca: "aberta", sob: "brava" }} />
        </>
      );
    },
    cam: (f, d) => {
      const u = f / d;
      const kk = u < 0.75 ? u * 0.55 : 0.41 + (u - 0.75) * 2.4;
      const xk = lerp(PG[0] - 6.5, PG[0] + 3, Math.min(kk, 0.62));
      const chicote = Math.pow(smooth(d - 8, d, f), 2) * 1.2;
      return cam([PG[0] - 1.2, 0.65, -2.5], [xk - 0.3, 1.05, 0.2], 40, { foco: [guardPortao[0], 1.0, 0.4], bokeh: 2.5, yaw: -chicote, roll: lerp(0.02, -0.06, u) });
    },
  },
];

function insertDia(t0: number, valor: string, trava: number, antes: string, fbase: number): Plano {
  const p0 = rua(RUA_VIRA - 0.04);
  const r = rumo(RUA_VIRA) + Math.PI;
  const dir: V3 = [Math.sin(r), 0, Math.cos(r)];
  const A: V3 = [p0[0] + dir[0] * 0.42, 0.98, p0[2] + dir[2] * 0.42];
  const camP: V3 = [A[0] + dir[0] * 0.38, A[1] + 0.32, A[2] + dir[2] * 0.38];
  return {
    t0,
    nome: `insert-${valor}`,
    grade: INSERT_G,
    cena: (f) => {
      const s = t0 + s30(f);
      const v = visor(s, trava, valor, antes);
      return (
        <>
          {dia(fbase + f, { alvoSombra: [p0[0], 0, p0[2]] })}
          <InsertBussola A={A} cam={camP} texto={v.texto} brilho={v.brilho} agulha={agulhaTreme(s)} />
        </>
      );
    },
    cam: (f, d) => {
      const k = smoother(0, 1, f / d);
      return cam(mix3(camP, [A[0] + dir[0] * 0.31, A[1] + 0.26, A[2] + dir[2] * 0.31], k), A, 32, { foco: A, bokeh: 7, roll: 0.03 });
    },
  };
}

export const _p1 = { Pose: null as unknown as Pose, TEO_PIER };
