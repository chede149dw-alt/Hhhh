// Planos do filme 3, parte A: do gancho (0 s) até a ideia da Bia (80 s).
import React from "react";
import { Plano, CamF, FPS, W, C, Ator, fala, andar, cabeca, clamp, lerp, smooth, smoother, mix3, orbita, tremida, add, V3, tela, tm, chaves, prende } from "./kit3";
import { Praia, Centro, CarroForte, Carro, PRAIA, CENTRO } from "./cidade";
import { Sala, Quarto3, SALA, QUARTO, MascaraPapelao } from "./casa";
import { Gaivota, Bola, Gato, Vaso, Casquinha, BolaSorvete, CaixaPizza, SacosLixo } from "./objetos3";
import { TEMPO, tempoParado, Chuva, Raio, Faiscas, Bolhas, Vento, Aguaceiro, Tornado } from "./fx";
import { TURBINA } from "./elenco3";
import { Multidao, SENTADO, MAOS_CINTURA, ySentado, yBrucos } from "./comum3";

const sec = (t0: number, f: number) => t0 + f / FPS;
const PI = Math.PI;
// bolhas restantes a partir de um congelamento em t0 que dura "dur" segundos até 0
const restam = (s: number, t0: number, dur: number) => clamp(7 * (1 - (s - t0) / dur), 0, 7);

// ---------------- tempos-chave ----------------
const T_PARA = W("n01", "para") - 0.08; // o mundo para no gancho
const T_SOLTA1 = W("n01", "segundos") + 0.12;
const T_RAIO = W("n02", "capacete");
const T_PRENDE2 = W("n02", "ar") - 0.1;
const T_SOLTA2 = W("n02", "Soltei") + 0.05;
const T_CAIU = W("n02", "caiu");
const T_BOLA_PRENDE = W("n03", "Prendia") + 0.1;
const T_BOLA_SOLTA = W("n03", "soltava") + 0.1;
const T_VPRENDE = W("n05", "ar") + 0.0;
const T_VSOLTA = W("n05", "Faltou") + 0.02;
const T_BPRENDE = W("n06", "ar") - 0.08;
const T_BSOLTA = W("n06", "Ai") - 0.05;

// ===================== GANCHO (calçadão) =====================
const DAVI0: V3 = [-0.6, 0.15, 10];
const camA1 = (s: number): CamF => {
  const u = smoother(0, 3.4, s);
  const alvo: V3 = [DAVI0[0] + lerp(-0.4, 0, u), 1.3, DAVI0[2]];
  return { pos: add([alvo[0] + lerp(3.6, 2.7, u), 1.42, alvo[2] + lerp(0.9, 0.6, u)], tremida(s * 30, 0.004)), look: alvo, fov: 40 };
};
const gaivotaX = (tw: number) => -6 + tw * 2.4;
const A1: Plano = {
  t0: 0,
  nome: "gancho-prende",
  cena: (f) => {
    const s = sec(0, f);
    const tw = tm(s, [[T_PARA, 1e9]]);
    const anda = s < 1.0;
    const x = DAVI0[0] - 0.4 * (1 - smooth(0, 1.0, s));
    const b = prende(s, 1.15, 1e9, 0.8);
    const c = camA1(s);
    if (s >= T_PARA) tempoParado(s, T_PARA, 1e9, tela(c, cabeca([x, 0.15, DAVI0[2]], "davi")), 0.5);
    return (
      <>
        <Praia t={tw} alvoSombra={[0, 0, 10]} tamSombra={14} />
        <Multidao n={22} seed={3} t={tw} area={[-45, -4, 11.9, 13.6]} y={0.15} />
        <Ator k="davi" p={[x, 0.15, DAVI0[2]]} r={PI / 2 - 0.15} pose={anda ? andar(s * 8, 0.45) : { cabecaX: s > 1.15 && s < 2.9 ? -0.08 : 0, cabecaY: s > 1.6 ? 0.25 : 0 }} e={{ olhos: s > 1.15 ? "determinado" : "normal", sob: s > 1.15 ? "alta" : "normal" }} boch={b} s={s} vivo />
        <group position={[gaivotaX(tw), 2.5 + Math.sin(tw * 1.3) * 0.2, 9.2]}>
          <Gaivota bate={Math.sin(tw * 11) * 0.7} />
        </group>
        <group position={[lerp(-4, 2.2, clamp(tw / 3.1)), 1.0 + Math.sin(clamp(tw / 3.1) * PI) * 2.1, 8.6]}>
          <Bola />
        </group>
        {s > T_PARA + 0.3 && <Bolhas c={add(cabeca([x, 0.15, DAVI0[2]], "davi"), [0, 0.6, 0])} resta={7} op={smooth(T_PARA + 0.3, T_PARA + 0.5, s)} rotY={PI / 2 + 0.3} tam={0.9} />}
      </>
    );
  },
  cam: (f) => camA1(sec(0, f)),
};
// orbita ao redor dele no mundo parado; a bola fica pendurada sobre o caminho; ele solta o ar e leva a bolada
const A2_T0 = 3.45;
const BOLA2: V3 = [1.25, 2.05, 10.05];
const daviA2 = (s: number): V3 => [DAVI0[0] + clamp((s - A2_T0) * 0.75, 0, 1.75), 0.15, DAVI0[2]];
const camA2 = (s: number): CamF => {
  const u = smoother(A2_T0, 6.3, s);
  const p = daviA2(s);
  const alvo: V3 = [p[0] + 0.3, 1.45, p[2]];
  return { pos: orbita(alvo, lerp(1.25, 2.35, u), lerp(3.6, 3.0, u), lerp(0.25, 0.05, u)), look: alvo, fov: 44 };
};
const A2: Plano = {
  t0: A2_T0,
  nome: "gancho-orbita",
  mb: 1,
  cena: (f) => {
    const s = sec(A2_T0, f);
    const tw = tm(s, [[T_PARA, T_SOLTA1]]);
    const p = daviA2(s);
    const c = camA2(s);
    tempoParado(s, T_PARA, T_SOLTA1, [0.5, 0.5], 0.5, tela(c, cabeca(p, "davi")));
    const andando = s < A2_T0 + 1.75 + 0.1 && s < T_SOLTA1;
    const b = s < T_SOLTA1 ? lerp(0.8, 1.0, smooth(4.4, 5.3, s)) : prende(s, 0, T_SOLTA1, 1.0);
    // bola: parada até soltar; depois cai, quica na cabeça e vai embora
    const dt = Math.max(0, s - T_SOLTA1);
    const tBate = 0.3;
    let bola: V3 = BOLA2;
    if (dt > 0) bola = dt < tBate ? [BOLA2[0] + dt * 1.2, BOLA2[1] - 4.9 * dt * dt * 1.6, BOLA2[2]] : [BOLA2[0] + tBate * 1.2 + (dt - tBate) * 2.6, 1.6 + (dt - tBate) * 3.2 - 4.9 * (dt - tBate) ** 2, BOLA2[2] - (dt - tBate) * 1.4];
    const levou = dt > tBate;
    return (
      <>
        <Praia t={tw} alvoSombra={[0, 0, 10]} tamSombra={14} />
        <Multidao n={22} seed={3} t={tw} area={[-45, -4, 11.9, 13.6]} y={0.15} />
        <Ator
          k="davi"
          p={p}
          r={PI / 2}
          pose={andando ? andar(s * 6, 0.35) : levou ? { cabecaX: 0.25, cabecaZ: Math.sin(s * 18) * 0.08 } : {}}
          e={{ olhos: levou ? "bolinha" : s > 4.9 && s < T_SOLTA1 ? "fechado" : "determinado", boca: dt > 0 && !levou ? "o" : levou ? "tremida" : "reta", sob: "alta", corado: s > 4.6, suor: s > 4.9 && s < T_SOLTA1 + 0.3 }}
          boch={b}
          s={s}
          vivo
        />
        <group position={bola}>
          <Bola />
        </group>
        <group position={[gaivotaX(tw), 2.5 + Math.sin(tw * 1.3) * 0.2, 9.2]}>
          <Gaivota bate={Math.sin(tw * 11) * 0.7} />
        </group>
        <Bolhas c={add(cabeca(p, "davi"), [0, 0.62, 0])} resta={s < T_SOLTA1 ? restam(s, T_PARA, T_SOLTA1 - T_PARA) : 0} op={1 - smooth(T_SOLTA1, T_SOLTA1 + 0.25, s)} rotY={camA2(s).pos[0] > p[0] ? PI / 2 : 0} tam={0.9} />
      </>
    );
  },
  cam: (f) => camA2(sec(A2_T0, f)),
};

// ===================== A TEMPESTADE (centro à noite) =====================
const A3_T0 = 6.3;
const RAIO_LONGE: V3 = [70, 60, -40];
const A3: Plano = {
  t0: A3_T0,
  nome: "tempestade",
  cena: (f) => {
    const s = sec(A3_T0, f);
    const fl = Math.max(0, 1 - Math.abs(s - 7.05) * 6) + Math.max(0, 1 - Math.abs(s - 7.3) * 9) * 0.6;
    const c = camA3(s);
    return (
      <>
        <Centro t={s} noite flash={fl * 0.5} />
        <Chuva c={[c.pos[0] + 14, 0, 0]} tam={[34, 24, 20]} n={2600} tc={s} op={0.4} />
        <Raio de={RAIO_LONGE} ate={[64, 32, -30]} op={fl} seed={4} grossura={0.25} galhos={4} />
      </>
    );
  },
  cam: (f) => camA3(sec(A3_T0, f)),
};
function camA3(s: number): CamF {
  const u = smoother(A3_T0, 8.3, s);
  return { pos: [lerp(-34, -26, u), lerp(20, 3.2, u), lerp(1.5, 2.5, u)], look: [lerp(10, 6, u), lerp(9, 2.4, u), -1.5], fov: 52 };
}
// Davi entregando pizza na chuva
const A4_T0 = 8.3;
const daviA4 = (s: number): V3 => [-8 + (s - A4_T0) * 1.55, 0.15, -8.6];
const camA4 = (s: number): CamF => {
  const p = daviA4(s);
  return { pos: [p[0] + 3.4, 1.2, -5.2], look: [p[0] + 0.6, 1.0, p[2]], fov: 46 };
};
const PIZZA_MAO = (p: V3): V3 => [p[0] + 0.34, p[1] + 0.82, p[2]];
const A4: Plano = {
  t0: A4_T0,
  nome: "entrega-chuva",
  mb: 1,
  cena: (f) => {
    const s = sec(A4_T0, f);
    const p = daviA4(s);
    return (
      <>
        <Centro t={s} noite />
        <Chuva c={[p[0], 0, -6]} tam={[16, 9, 10]} n={2400} tc={s} op={0.42} />
        <pointLight position={[p[0] + 1.2, 2.6, p[2] + 1.8]} color="#ffd9a8" intensity={14} distance={7} decay={2} />
        <Ator k="daviCapacete" p={p} r={PI / 2} pose={{ ...andar(s * 9.5, 0.5, 0), bracoE: -1.25, bracoD: -1.25, bracoEz: -0.18, bracoDz: -0.18, cabecaX: 0.12 }} e={{ olhos: "semi", boca: "reta", sob: "triste" }} s={s} />
        <group position={PIZZA_MAO(p)} rotation={[0, 0, 0]}>
          <CaixaPizza n={2} />
        </group>
      </>
    );
  },
  cam: (f) => camA4(sec(A4_T0, f)),
};
// o raio cai no capacete
const A5_T0 = 9.85;
const DAVI5: V3 = [-2.6, 0.15, -8.6];
const camA5 = (s: number): CamF => {
  const u = smoother(A5_T0, T_RAIO, s);
  const tr = s > T_RAIO ? tremida(s * 30, 0.06 * Math.max(0, 1 - (s - T_RAIO) * 1.5)) : ([0, 0, 0] as V3);
  return { pos: add([DAVI5[0] + 2.3, lerp(0.55, 0.45, u), DAVI5[2] + lerp(4.3, 3.6, u)], tr), look: [DAVI5[0] - 0.1, 1.55, DAVI5[2]], fov: 52 };
};
const A5: Plano = {
  t0: A5_T0,
  nome: "raio",
  cena: (f) => {
    const s = sec(A5_T0, f);
    const dr = s - T_RAIO;
    const fl = dr > 0 ? Math.max(0, 1 - dr * 2.2) : 0;
    const choque = dr > 0 && dr < 0.9;
    const cap = add(cabeca(DAVI5, "davi"), [0, 0.32, 0]);
    const andando = s < 10.5;
    const p: V3 = andando ? [DAVI5[0] - (10.5 - s) * 1.4, 0.15, DAVI5[2]] : DAVI5;
    return (
      <>
        <Centro t={s} noite flash={fl * 0.9} />
        <Chuva c={[DAVI5[0], 0, -6]} tam={[16, 12, 10]} n={2400} tc={s} op={0.42} />
        <Ator
          k="daviCapacete"
          p={p}
          r={andando ? PI / 2 : PI / 2 - 0.6}
          pose={andando ? { ...andar(s * 9.5, 0.5, 0), bracoE: -1.25, bracoD: -1.25 } : choque ? { bracoE: -2.6 + Math.sin(s * 60) * 0.3, bracoD: -2.7 + Math.cos(s * 55) * 0.3, bracoEz: 0.5, bracoDz: 0.5, pernaE: Math.sin(s * 50) * 0.2, pernaD: -Math.sin(s * 50) * 0.2 } : { bracoE: -1.25, bracoD: -1.25, cabecaX: -0.35 }}
          e={{ olhos: choque ? "bolinha" : "normal", boca: choque ? "aberta" : "reta", sob: choque ? "alta" : "normal" }}
          bob={choque ? Math.abs(Math.sin(s * 40)) * 0.06 : 0}
          s={s}
        />
        {!choque && dr < 0 && (
          <group position={PIZZA_MAO(p)}>
            <CaixaPizza n={2} />
          </group>
        )}
        {dr > 0 && (
          <group position={[DAVI5[0] + 0.6, 0.06 + Math.max(0, 0.9 - dr * 3), DAVI5[2] + 0.5]} rotation={[0, dr * 2, Math.min(dr * 6, PI / 2)]}>
            <CaixaPizza n={2} />
          </group>
        )}
        <Raio de={[cap[0] + 6, 70, cap[2] - 10]} ate={cap} op={dr > -0.05 && dr < 0.35 ? 1 - Math.max(0, dr) * 2.6 : 0} seed={7} grossura={0.11} galhos={3} />
        <Faiscas c={cap} u={clamp(dr / 0.7)} n={70} raio={1.2} />
        {dr > 0 && <pointLight position={cap} color="#9fd8ff" intensity={60 * fl} distance={9} decay={2} />}
      </>
    );
  },
  cam: (f) => camA5(sec(A5_T0, f)),
};
// susto e prende o ar (close)
const A6_T0 = 12.05;
const camA6 = (s: number): CamF => {
  const h = cabeca(DAVI5, "davi");
  const u = smoother(A6_T0, 13.5, s);
  return { pos: add([h[0] + 1.25 + lerp(0.2, 0, u), h[1] - 0.02, h[2] + lerp(1.25, 1.0, u)], tremida(s * 30, 0.006)), look: [h[0], h[1] - 0.12, h[2]], fov: 36 };
};
const A6: Plano = {
  t0: A6_T0,
  nome: "susto",
  cena: (f) => {
    const s = sec(A6_T0, f);
    const c = camA6(s);
    if (s >= T_PRENDE2 + 0.12) tempoParado(s, T_PRENDE2 + 0.12, 1e9, tela(c, cabeca(DAVI5, "davi")), 0.45);
    const pulo = W("n02", "susto");
    return (
      <>
        <Centro t={tm(s, [[T_PRENDE2 + 0.12, 1e9]])} noite />
        <Chuva c={[DAVI5[0], 0, DAVI5[2] + 2]} tam={[8, 6, 8]} n={1800} tc={Math.min(s, T_PRENDE2 + 0.12)} forma={smooth(T_PRENDE2 + 0.12, T_PRENDE2 + 0.4, s)} op={0.45} />
        <Ator
          k="daviCapacete"
          p={DAVI5}
          r={PI / 2 - 0.6}
          pose={{ cabecaX: -0.05, bracoE: -0.6, bracoD: -0.6 }}
          bob={s > pulo && s < pulo + 0.25 ? Math.sin(((s - pulo) / 0.25) * PI) * 0.08 : 0}
          e={{ olhos: s < T_PRENDE2 ? "bolinha" : "determinado", boca: s < T_PRENDE2 ? "o" : "reta", sob: "alta" }}
          boch={prende(s, T_PRENDE2, 1e9, 0.8)}
          s={s}
          vivo
        />
        <Faiscas c={add(cabeca(DAVI5, "davi"), [0.05, 0.3, 0.1])} u={clamp((s - A6_T0) / 1.2)} n={24} raio={0.5} seed={3} />
      </>
    );
  },
  cam: (f) => camA6(sec(A6_T0, f)),
};
// a chuva parada no ar (beleza)
const A7_T0 = 13.55;
const camA7 = (s: number): CamF => {
  const u = smoother(A7_T0, 16.1, s);
  const h = cabeca(DAVI5, "davi");
  const alvo: V3 = [h[0] + 0.15, h[1] - 0.15, h[2]];
  return { pos: orbita(alvo, lerp(0.15, 1.05, u), lerp(2.9, 2.3, u), lerp(0.35, 0.1, u)), look: alvo, fov: 42, foco: alvo, bokeh: 2.5 };
};
const A7: Plano = {
  t0: A7_T0,
  nome: "chuva-parada",
  mb: 2,
  cena: (f) => {
    const s = sec(A7_T0, f);
    tempoParado(s, 0, 1e9);
    const toca = smooth(14.6, 15.2, s);
    const gotaP: V3 = add(cabeca(DAVI5, "davi"), [0.62, -0.05, 0.35]);
    return (
      <>
        <Centro t={T_PRENDE2} noite />
        <Chuva c={[DAVI5[0], 0, DAVI5[2] + 1]} tam={[9, 6, 9]} n={2600} tc={T_PRENDE2 + 0.12} forma={1} op={0.55} livre={camA7(s).pos} raioLivre={1.2} />
        <Ator k="daviCapacete" p={DAVI5} r={PI / 2 - 0.6} pose={{ bracoD: lerp(-0.4, -1.45, toca), bracoDz: lerp(0, -0.25, toca), cabecaY: lerp(0, -0.3, toca), cabecaX: 0.05 }} e={{ olhos: "bolinha", boca: "reta", sob: "alta" }} boch={0.82} s={s} vivo />
        <group position={gotaP} scale={1 + 0.35 * Math.sin(Math.max(0, s - 15.15) * 18) * Math.exp(-Math.max(0, s - 15.15) * 3) * (s > 15.15 ? 1 : 0)}>
          <mesh scale={[0.045, 0.055, 0.045]}>
            <sphereGeometry args={[1, 14, 10]} />
            <meshStandardMaterial color="#cfe6ff" transparent opacity={0.7} roughness={0.02} emissive="#6fa8ff" emissiveIntensity={0.4} />
          </mesh>
        </group>
        <Bolhas c={add(cabeca(DAVI5, "davi"), [0, 0.65, 0])} resta={restam(s, T_PRENDE2 + 0.12, T_SOLTA2 - T_PRENDE2)} rotY={PI / 2 + 0.9} tam={0.85} />
      </>
    );
  },
  cam: (f) => camA7(sec(A7_T0, f)),
};
// solta o ar e a chuva inteira cai de uma vez
const A8_T0 = 16.1;
const camA8 = (s: number): CamF => {
  const h = cabeca(DAVI5, "davi");
  const tr = s > T_CAIU ? tremida(s * 30, 0.025 * Math.max(0, 1 - (s - T_CAIU) * 1.2)) : ([0, 0, 0] as V3);
  return { pos: add([h[0] + 1.8, h[1] - 0.05, h[2] + 1.35], tr), look: [h[0], h[1] - 0.35, h[2]], fov: 40 };
};
const A8: Plano = {
  t0: A8_T0,
  nome: "aguaceiro",
  cena: (f) => {
    const s = sec(A8_T0, f);
    const c = camA8(s);
    tempoParado(s, 0, T_SOLTA2, [0.5, 0.5], 0.5, tela(c, cabeca(DAVI5, "davi")));
    const tc = tm(s, [[T_PRENDE2 + 0.12, T_SOLTA2]]);
    const u = clamp((s - (T_CAIU - 0.25)) / 0.7);
    const molhado = u > 0.45;
    return (
      <>
        <Centro t={tc} noite />
        <Chuva c={[DAVI5[0], 0, DAVI5[2] + 1]} tam={[9, 6, 9]} n={2600} tc={tc} forma={1 - smooth(T_SOLTA2, T_SOLTA2 + 0.3, s)} op={0.5} />
        <Ator
          k="daviCapacete"
          p={DAVI5}
          r={PI / 2 - 0.6}
          pose={molhado ? { bracoE: 0.15, bracoD: 0.15, bracoEz: 0.12, bracoDz: 0.12, cabecaX: 0.12 } : { cabecaX: s > T_SOLTA2 && s < T_CAIU - 0.4 ? -0.35 : 0 }}
          e={{ olhos: molhado ? "semi" : s > T_SOLTA2 + 0.3 ? "normal" : "determinado", boca: molhado ? "fechadaTriste" : s > T_SOLTA2 && s < T_SOLTA2 + 0.4 ? "o" : "reta", sob: molhado ? "triste" : "alta" }}
          boch={prende(s, 0, T_SOLTA2, 0.85)}
          s={s}
          vivo={s < T_SOLTA2}
        />
        <Aguaceiro c={add(DAVI5, [0, 0.0, 0])} u={u} />
        {molhado && <Chuva c={add(cabeca(DAVI5, "davi"), [0, -1.0, 0])} tam={[0.7, 1.2, 0.5]} n={40} tc={s * 0.4} op={0.5} vel={3} seed={8} />}
      </>
    );
  },
  cam: (f) => camA8(sec(A8_T0, f)),
};

// ===================== OS TESTES (quarto) =====================
const A9_T0 = 20.0;
const DAVI_MESA: V3 = [QUARTO.mesa[0], ySentado(0.47, 0.94), QUARTO.mesa[2] + 0.62];
const A9: Plano = {
  t0: A9_T0,
  nome: "caderno-testes",
  cena: (f) => {
    const s = sec(A9_T0, f);
    return (
      <>
        <Quarto3 t={s} />
        <Ator k="daviCasa" p={DAVI_MESA} r={PI} pose={{ ...SENTADO, bracoD: -1.1 + Math.sin(s * 14) * 0.08, bracoE: -0.9, cabecaX: 0.45 }} e={{ olhos: "baixo", boca: "sorriso", sob: "normal", olharY: -0.4 }} s={s} />
      </>
    );
  },
  cam: (f) => {
    const s = sec(A9_T0, f);
    const u = smoother(A9_T0, 21.9, s);
    const m = QUARTO.mesa;
    return { pos: [lerp(0.0, -0.15, u), lerp(1.55, 1.38, u), lerp(-2.1, -2.3, u)], look: [lerp(1.0, 0.9, u), lerp(0.8, 1.18, u), lerp(-2.05, -1.55, u)], fov: 46 };
  },
};
// joga a bola, prende o ar, guarda a bola na lixeira (cesta!) e solta
const A10_T0 = 21.9;
const DAVI10: V3 = [0.2, 0, 0.35];
const camA10 = (s: number): CamF => {
  const u = smoother(A10_T0, 25.15, s);
  return { pos: [lerp(-1.4, -1.0, u), 1.25, lerp(2.3, 2.1, u)], look: [lerp(0.6, 1.0, u), 1.05, lerp(-0.6, -1.0, u)], fov: 54 };
};
const A10: Plano = {
  t0: A10_T0,
  nome: "teste-bola",
  cena: (f) => {
    const s = sec(A10_T0, f);
    const c = camA10(s);
    tempoParado(s, T_BOLA_PRENDE, T_BOLA_SOLTA, tela(c, cabeca(DAVI10, "davi")), 0.5, tela(c, cabeca([1.6, 0, -1.4], "davi")));
    // trajetória: sobe (jogada) até o ponto alto e para; ele pega (23,0) e leva até a lixeira; solta e a bola cai dentro
    const tJ = A10_T0 + 0.05;
    const tw = tm(s, [[T_BOLA_PRENDE, T_BOLA_SOLTA]]);
    const pega = W("n03", "mudava");
    const larga = W("n03", "lugar") + 0.1;
    let bola: V3;
    const mao: V3 = [DAVI10[0] + 0.25, 1.0, DAVI10[2] + 0.2];
    if (s < pega) {
      const dt = Math.max(0, tw - tJ);
      bola = [mao[0], mao[1] + 3.6 * dt - 4.9 * dt * dt, mao[2]];
    } else if (s < larga) {
      bola = mix3([DAVI10[0] + 0.25, 1.62, DAVI10[2]], [QUARTO.lixo[0], 0.75, QUARTO.lixo[2]], smoother(pega, larga, s));
    } else {
      const dt = Math.max(0, s - T_BOLA_SOLTA);
      bola = [QUARTO.lixo[0], Math.max(0.2, 0.75 - 4.9 * dt * dt), QUARTO.lixo[2]];
    }
    const vai = smoother(pega - 0.1, larga, s);
    const pd: V3 = mix3(DAVI10, [1.45, 0, -1.45], vai);
    const sorri = s > T_BOLA_SOLTA + 0.25;
    return (
      <>
        <Quarto3 t={s} />
        <Ator
          k="daviCasa"
          p={pd}
          r={lerp(0.3, 2.2, vai)}
          pose={s < T_BOLA_PRENDE ? { bracoD: -2.4 + smooth(tJ, tJ + 0.2, s) * 0.3, cabecaX: -0.3 } : vai > 0.02 && vai < 0.98 ? { ...andar(s * 8, 0.4), bracoD: -1.6 } : sorri ? { bracoE: -2.6, bracoD: -2.6, bracoEz: 0.3, bracoDz: 0.3 } : { bracoD: -1.4 }}
          e={{ olhos: sorri ? "feliz" : "determinado", boca: sorri ? "aberta" : "reta", sob: "alta" }}
          bob={sorri ? Math.abs(Math.sin((s - T_BOLA_SOLTA) * 9)) * 0.08 : 0}
          boch={prende(s, T_BOLA_PRENDE - 0.15, T_BOLA_SOLTA, 0.8)}
          s={s}
          vivo
        />
        <group position={bola} userData={{ vivo: s >= pega && s < larga + 0.05 }}>
          <Bola r={0.13} cor="#ff8a3a" />
        </group>
      </>
    );
  },
  cam: (f) => camA10(sec(A10_T0, f)),
};

// ===================== HERÓI DE COISA PEQUENA (praia) =====================
const A11_T0 = 25.15;
const DAVI11: V3 = [6, 0.15, 10.2];
const A11: Plano = {
  t0: A11_T0,
  nome: "pose-heroi",
  cena: (f) => {
    const s = sec(A11_T0, f);
    return (
      <>
        <Praia t={s} alvoSombra={DAVI11} tamSombra={12} vento={0.5} />
        <Ator k="davi" p={DAVI11} r={0.25} pose={{ ...MAOS_CINTURA, cabecaY: -0.15, cabecaX: -0.1 }} e={{ olhos: "determinado", boca: "sorriso", sob: "alta" }} s={s} />
        <Vento c={[DAVI11[0], 0.4, DAVI11[2]]} tam={[12, 2.2, 3]} t={s} n={18} op={0.35} vel={10} dir={0.2} />
      </>
    );
  },
  cam: (f) => {
    const s = sec(A11_T0, f);
    const u = smoother(A11_T0, 27.05, s);
    return { pos: [DAVI11[0] + lerp(1.2, 0.8, u), lerp(0.35, 0.45, u), DAVI11[2] + lerp(3.4, 2.5, u)], look: [DAVI11[0], 1.15, DAVI11[2]], fov: 46 };
  },
};
// vaso caindo da janela (o mundo parado; ele tira o vaso do ar)
const A12_T0 = 27.05;
const VOVO12: V3 = [12.6, 0.15, 27.2];
const DAVI12: V3 = [13.4, 0.15, 26.4];
const A12: Plano = {
  t0: A12_T0,
  nome: "vaso",
  cena: (f) => {
    const s = sec(A12_T0, f);
    tempoParado(s, 0, 1e9);
    const pega = smoother(27.5, 28.2, s);
    const vaso: V3 = mix3([12.65, 2.15, 27.15], [13.55, 1.0, 26.72], pega);
    return (
      <>
        <Praia t={27} alvoSombra={DAVI12} tamSombra={10} carros={false} />
        <Ator k="vovo" p={VOVO12} r={PI / 2 + 0.3} pose={andar(1.1, 0.35)} e={{ olhos: "normal", boca: "sorriso" }} />
        <Ator k="davi" p={DAVI12} r={-0.9 + pega * 0.6} pose={{ bracoD: lerp(-2.7, -1.2, pega), bracoE: lerp(-2.5, -1.2, pega), cabecaX: lerp(-0.5, 0, pega) }} e={{ olhos: "determinado", boca: "reta", sob: "alta" }} boch={0.85} s={s} vivo />
        <group position={vaso} userData={{ vivo: pega > 0.05 }}>
          <Vaso />
        </group>
      </>
    );
  },
  cam: (f) => {
    const s = sec(A12_T0, f);
    const u = smoother(A12_T0, 28.6, s);
    return { pos: [lerp(10.2, 10.5, u), lerp(0.55, 0.65, u), lerp(22.6, 23.0, u)], look: [13.0, 1.75, 27.0], fov: 46 };
  },
};
// o gato no meio da rua
const A13_T0 = 28.6;
const GATO0: V3 = [2, 0, 19];
const A13: Plano = {
  t0: A13_T0,
  nome: "gato",
  mb: 1,
  cena: (f) => {
    const s = sec(A13_T0, f);
    tempoParado(s, 0, 1e9);
    const u = smoother(28.85, 30.1, s);
    const pd: V3 = mix3([2.4, 0, 19.6], [2.4, 0.15, 24.6], u);
    return (
      <>
        <Praia t={28} alvoSombra={GATO0} tamSombra={10} carros={false} />
        <group position={[GATO0[0] - 3.4, 0, GATO0[2] - 0.1]}>
          <Carro cor="#e8433a" farol={0.3} />
        </group>
        {u < 0.04 ? (
          <group position={GATO0} rotation={[0, -1.2, 0]}>
            <Gato susto={1} />
          </group>
        ) : null}
        <Ator
          k="davi"
          p={pd}
          r={u < 0.04 ? PI + 0.4 : 0.1}
          pose={u > 0.04 && u < 0.97 ? { ...andar(s * 8, 0.45), bracoE: -1.1, bracoD: -1.1 } : { bracoE: -1.1, bracoD: -1.1 }}
          e={{ olhos: "determinado", boca: "reta", sob: "alta" }}
          boch={0.85}
          s={s}
          vivo
          naMao={
            u >= 0.04 ? (
              <group position={[-0.5, 0.05, 0.35]} rotation={[PI / 2, 0, 0]} scale={3.2}>
                <Gato susto={1} />
              </group>
            ) : undefined
          }
        />
      </>
    );
  },
  cam: (f) => {
    const s = sec(A13_T0, f);
    const u = smoother(A13_T0, 30.15, s);
    const pd: V3 = mix3([2.4, 0, 19.6], [2.4, 0.15, 24.6], smoother(28.85, 30.1, s));
    return { pos: [lerp(6.2, 6.0, u), 1.15, lerp(16.4, 17.4, u)], look: [lerp(1.8, 2.3, u), 0.7, lerp(19.4, pd[2] - 0.6, u)], fov: 54 };
  },
};
// o sorvete da irmã
const A14_T0 = 30.15;
const BIA14: V3 = [-8, 0.15, 9.6];
const A14: Plano = {
  t0: A14_T0,
  nome: "sorvete",
  cena: (f) => {
    const s = sec(A14_T0, f);
    tempoParado(s, 0, 1e9);
    const u = smoother(30.35, 31.25, s);
    const mao: V3 = [BIA14[0] + 0.43, 0.85, BIA14[2] + 0.33];
    const bola: V3 = mix3([mao[0] + 0.03, mao[1] - 0.3, mao[2] + 0.05], [mao[0], mao[1] + 0.16, mao[2]], u);
    return (
      <>
        <Praia t={30} alvoSombra={BIA14} tamSombra={8} />
        <Ator
          k="bia"
          p={BIA14}
          r={0.2}
          pose={{ bracoD: -1.05, cabecaX: 0.25 }}
          e={{ olhos: "bolinha", boca: "o", sob: "triste" }}
          naMao={
            <group rotation={[1.05, 0, 0]} scale={1 / 0.24}>
              <group position={[0, 0.1, 0]}>
                <Casquinha />
              </group>
            </group>
          }
        />
        <group position={bola} userData={{ vivo: u > 0.02 }}>
          <BolaSorvete />
        </group>
        <Ator k="davi" p={[BIA14[0] + 0.78, 0.15, BIA14[2] - 0.3]} r={-0.45} pose={{ bracoD: lerp(-0.75, -1.05, u), cabecaX: 0.35, tronco: 0.2 }} e={{ olhos: "determinado", boca: "reta", sob: "alta" }} boch={0.85} s={s} vivo />
      </>
    );
  },
  cam: (f) => {
    const s = sec(A14_T0, f);
    const u = smoother(A14_T0, 31.6, s);
    return { pos: [BIA14[0] + lerp(0.15, 0.25, u), lerp(1.15, 1.1, u), BIA14[2] + lerp(2.6, 2.3, u)], look: [BIA14[0] + 0.4, 0.92, BIA14[2] + 0.1], fov: 44 };
  },
};
// a máscara de caixa de pizza
const A15_T0 = 31.6;
const DAVI15: V3 = [0.4, 0, 0.2];
const A15: Plano = {
  t0: A15_T0,
  nome: "mascara",
  cena: (f) => {
    const s = sec(A15_T0, f);
    const poe = W("n03", "mascara");
    const com = s > poe + 0.35;
    const pose = s > poe + 0.6;
    return (
      <>
        <Quarto3 t={s} />
        <Ator
          k={com ? "daviMascaraCasa" : "daviCasa"}
          p={DAVI15}
          r={-0.25}
          pose={pose ? { ...MAOS_CINTURA, cabecaX: -0.12 } : { bracoE: -2.4, bracoD: -2.4, bracoEz: -0.3, bracoDz: -0.3 }}
          e={{ olhos: pose ? "determinado" : "normal", boca: "sorriso", sob: "alta" }}
          bob={pose ? Math.max(0, Math.sin((s - poe - 0.6) * 6)) * 0.03 : 0}
          s={s}
          naMao={
            !com ? (
              <group position={[-0.25, 0.25, 0.45]} scale={3.3} rotation={[-0.2, 0, 0]}>
                <MascaraPapelao naCabeca={false} />
              </group>
            ) : undefined
          }
        />
        <group position={[1.2, 0.01, 0.9]} rotation={[0, 0.4, 0]}>
          <mesh rotation={[-PI / 2, 0, 0]}>
            <planeGeometry args={[0.55, 0.55]} />
            <meshStandardMaterial color="#d8b27a" roughness={0.9} />
          </mesh>
        </group>
      </>
    );
  },
  cam: (f) => {
    const s = sec(A15_T0, f);
    const u = smoother(A15_T0, 34.1, s);
    const h = cabeca(DAVI15, "davi");
    return { pos: [h[0] - 0.4, h[1] - 0.2, h[2] + lerp(3.2, 2.3, u)], look: [h[0], h[1] - 0.4, h[2]], fov: 46 };
  },
};

// ===================== A BIA (sala) =====================
const A16_T0 = 34.1;
const BIA_CHAO: V3 = [SALA.bia[0], yBrucos(0.8) + 0.02, SALA.bia[2] - 0.2];
const BiaDesenhando: React.FC<{ s: number; olhar?: number }> = ({ s, olhar = 0 }) => (
  <Ator
    k="bia"
    p={BIA_CHAO}
    r={0.5}
    pose={{ pitch: PI / 2 - 0.08, cabecaX: -1.05 + olhar * 0.2, pernaE: -1.1 + Math.sin(s * 3.2) * 0.45, pernaD: -1.1 - Math.sin(s * 3.2) * 0.45, bracoD: -2.75 + Math.sin(s * 11) * 0.12, bracoE: -2.9, bracoEz: 0.25 }}
    e={{ olhos: "baixo", boca: "sorriso", sob: "normal", olharY: -0.3 }}
    s={s}
  />
);
const A16: Plano = {
  t0: A16_T0,
  nome: "bia-desenha",
  cena: (f) => {
    const s = sec(A16_T0, f);
    return (
      <>
        <Sala t={s} />
        <BiaDesenhando s={s} />
      </>
    );
  },
  cam: (f) => {
    const s = sec(A16_T0, f);
    const u = smoother(A16_T0, 37.0, s);
    const b = SALA.bia;
    return { pos: [b[0] + lerp(1.4, 1.0, u), lerp(0.45, 0.55, u), b[2] + lerp(1.6, 1.2, u)], look: [b[0] + 0.15, 0.25, b[2] + 0.1], fov: 46 };
  },
};
const A17_T0 = 37.0;
const DAVI_PORTA: V3 = [SALA.w / 2 - 0.45, 0, SALA.porta[2]];
const A17: Plano = {
  t0: A17_T0,
  nome: "davi-porta",
  cena: (f) => {
    const s = sec(A17_T0, f);
    const esconde = smooth(37.4, 37.9, s);
    return (
      <>
        <Sala t={s} />
        <BiaDesenhando s={s} />
        <Ator
          k="daviCasa"
          p={DAVI_PORTA}
          r={-PI / 2 - 0.25}
          pose={{ bracoE: lerp(-1.2, 0.5, esconde), bracoD: lerp(-1.2, 0.5, esconde), cabecaZ: 0.1 * esconde }}
          e={{ olhos: "normal", boca: s > 38.0 ? "sorriso" : "reta", sob: "alta", suor: s > 38.2 }}
          s={s}
          naMao={
            <group position={[0.2, 0, 0.0]} rotation={[0, PI / 2, 0]} scale={3.3}>
              <MascaraPapelao naCabeca={false} />
            </group>
          }
        />
      </>
    );
  },
  cam: (f) => {
    const s = sec(A17_T0, f);
    const u = smoother(A17_T0, 39.0, s);
    return { pos: [lerp(-1.9, -1.7, u), 0.62, lerp(0.05, 0.25, u)], look: [DAVI_PORTA[0], 1.0, DAVI_PORTA[2]], fov: 44 };
  },
};

// ===================== A VENTANIA (centro de dia) =====================
const VENT0: V3 = [0, 0.0, 1.0];
const A18_T0 = 39.0;
const A18: Plano = {
  t0: A18_T0,
  nome: "ventania-chega",
  cena: (f) => {
    const s = sec(A18_T0, f);
    const u = smoother(A18_T0, 40.4, s);
    const y = lerp(14, 0, u);
    const pouso = s > 40.4;
    TURBINA.ang = s * 30;
    TURBINA.brilho = 1;
    return (
      <>
        <Centro t={s} carros={false} alvoSombra={VENT0} tamSombra={16} />
        <Ator k="ventania" p={[VENT0[0], y, VENT0[2]]} r={0} pose={pouso ? { pernaE: -0.5, pernaD: 0.2, bracoE: 0.3, bracoD: -0.4, bracoEz: 0.6, bracoDz: 0.9, tronco: 0.15 } : { pernaE: 0.25, pernaD: -0.15, bracoEz: 0.35, bracoDz: 0.35, cabecaX: -0.2 }} e={{ olhos: "determinado", boca: "sorriso", sob: "brava" }} s={s} />
        <Vento c={[VENT0[0], 0.3, VENT0[2]]} tam={[16, 6, 8]} t={s} n={40} op={0.4} vel={14} />
        <Vento c={[VENT0[0], y - 1, VENT0[2]]} tam={[2, 3, 2]} t={s * 1.5} n={14} op={0.5} vel={6} dir={PI / 2} seed={4} />
        {pouso && (
          <mesh rotation={[-PI / 2, 0, 0]} position={[VENT0[0], 0.04, VENT0[2]]}>
            <ringGeometry args={[0.2 + (s - 40.4) * 5, 0.5 + (s - 40.4) * 5.5, 40]} />
            <meshBasicMaterial color="#ffffff" transparent opacity={Math.max(0, 0.5 - (s - 40.4) * 0.8)} depthWrite={false} />
          </mesh>
        )}
      </>
    );
  },
  cam: (f) => {
    const s = sec(A18_T0, f);
    const u = smoother(A18_T0, 40.95, s);
    return { pos: [VENT0[0] + 1.6, 0.4, VENT0[2] + 6.5], look: [VENT0[0], lerp(7.5, 1.3, u), VENT0[2]], fov: 52 };
  },
};
// sopra um carro como papel
const A19_T0 = 40.95;
const CARRO19: V3 = [-7, 0, 4.6];
const A19: Plano = {
  t0: A19_T0,
  nome: "sopra-carro",
  cena: (f) => {
    const s = sec(A19_T0, f);
    const sopra = W("n04", "soprava");
    const dt = Math.max(0, s - sopra - 0.25);
    TURBINA.ang = s * 34;
    const carro: V3 = [CARRO19[0] - dt * 7, Math.max(0, dt * 6 - dt * dt * 1.4), CARRO19[2] - dt * 1.4];
    return (
      <>
        <Centro t={s} carros={false} alvoSombra={[-4, 0, 3]} tamSombra={18} />
        <Ator k="ventania" p={VENT0} r={-PI / 2 + 0.25} pose={{ bracoD: s > sopra ? -1.55 : -0.3, bracoDz: s > sopra ? 0.1 : 0.3, bracoE: 0.2, bracoEz: 0.4, pernaE: -0.3, pernaD: 0.2 }} e={{ olhos: "determinado", boca: s > sopra ? "aberta" : "sorriso", sob: "brava" }} s={s} />
        <group position={carro} rotation={[dt * 2.2, dt * 0.6, dt * 3.1]}>
          <Carro cor="#2f7fd8" />
        </group>
        <Vento c={[-6, 0.6, 3]} tam={[18, 3.5, 5]} t={s} n={46} op={s > sopra ? 0.55 : 0.15} vel={22} dir={0} />
      </>
    );
  },
  cam: (f) => {
    const s = sec(A19_T0, f);
    const u = smoother(A19_T0, 43.4, s);
    return { pos: [lerp(6.5, 6.0, u), 1.3, lerp(10.5, 11.0, u)], look: [lerp(-1.5, -4.5, u), lerp(1.4, 2.6, u), 3.0], fov: 56 };
  },
};
// quer o carro-forte do banco
const A20_T0 = 43.4;
const FORTE: V3 = [3.5, 0, -4.4];
const forteY = (s: number) => smoother(43.9, 45.0, s) * 2.6 + (s > 45 ? 2.6 + (s - 45) * 0.25 : 0) * 0;
const A20: Plano = {
  t0: A20_T0,
  nome: "carro-forte",
  cena: (f) => {
    const s = sec(A20_T0, f);
    TURBINA.ang = s * 34;
    const y = forteY(s);
    return (
      <>
        <Centro t={s} carros={false} alvoSombra={FORTE} tamSombra={18} />
        <group position={[FORTE[0], y, FORTE[2]]} rotation={[0, Math.sin(s * 2) * 0.15, Math.sin(s * 3) * 0.05]}>
          <CarroForte />
        </group>
        <Tornado base={[FORTE[0], 0, FORTE[2]]} tt={s} escala={0.12 + y * 0.02} op={smooth(43.6, 44.0, s)} n={500} />
        <Ator k="ventania" p={[VENT0[0] - 1.5, 0, VENT0[2] + 2]} r={PI - 0.6} pose={{ bracoE: -2.6, bracoD: -2.6, bracoEz: 0.3, bracoDz: 0.3, pernaE: -0.2 }} e={{ olhos: "feliz", boca: "sorriso", sob: "brava" }} s={s} />
      </>
    );
  },
  cam: (f) => {
    const s = sec(A20_T0, f);
    const u = smoother(A20_T0, 45, s);
    return { pos: [lerp(-4.5, -5.5, u), 0.7, lerp(7.5, 8.0, u)], look: [lerp(2.5, 2.0, u), lerp(3.5, 4.5, u), -6], fov: 56 };
  },
};
// "Sai da frente, ou vai voar junto!" — por cima do ombro do Davi mascarado
const DAVI21: V3 = [-1.4, 0, 6.2];
const VENT21: V3 = [-1.0, 0, 2.2];
const A21_T0 = 45.0;
const A21: Plano = {
  t0: A21_T0,
  nome: "ventania-ameaca",
  cena: (f) => {
    const s = sec(A21_T0, f);
    TURBINA.ang = s * 34;
    return (
      <>
        <Centro t={s} carros={false} alvoSombra={VENT21} tamSombra={12} />
        <group position={[FORTE[0], 2.6, FORTE[2]]} rotation={[0, Math.sin(s * 2) * 0.15, Math.sin(s * 3) * 0.05]}>
          <CarroForte />
        </group>
        <Tornado base={[FORTE[0], 0, FORTE[2]]} tt={s} escala={0.17} n={500} />
        <Ator k="ventania" p={VENT21} r={0.1} pose={{ bracoD: -1.5 + Math.sin(s * 3) * 0.1, bracoE: 0.2, bracoEz: 0.4, tronco: 0.1 }} e={{ olhos: "determinado", boca: fala(s, ["v1"], "sorriso"), sob: "brava" }} s={s} />
        <Ator k="daviMascara" p={DAVI21} r={PI + 0.1} pose={{ bracoE: 0.2, bracoD: 0.2, bracoEz: 0.3, bracoDz: 0.3 }} e={{ olhos: "determinado", boca: "reta", sob: "brava" }} s={s} />
        <Vento c={[VENT21[0], 0.5, VENT21[2] + 2]} tam={[10, 3, 5]} t={s} n={30} op={0.35} vel={16} dir={0.3} />
      </>
    );
  },
  cam: (f) => {
    const s = sec(A21_T0, f);
    const u = smoother(A21_T0, 47.75, s);
    const h = cabeca(VENT21, "ventania");
    return { pos: [DAVI21[0] + 0.55, 1.45, DAVI21[2] + lerp(0.9, 0.6, u)], look: [h[0], h[1] - 0.1, h[2]], fov: lerp(34, 30, u), foco: h, bokeh: 3 };
  },
};
// prende o ar e corre
const A22_T0 = 47.75;
const camA22 = (s: number): CamF => {
  const h = cabeca(DAVI21, "davi");
  const sai = smooth(49.1, 49.7, s);
  return { pos: [h[0] - 0.25 - sai * 0.6, h[1] + 0.02, h[2] - 1.25 - sai * 1.6], look: [h[0], h[1] - 0.05 - sai * 0.2, h[2] - sai * 0.8], fov: 38 + sai * 8 };
};
const A22: Plano = {
  t0: A22_T0,
  nome: "prende-corre",
  mb: 1,
  cena: (f) => {
    const s = sec(A22_T0, f);
    const c = camA22(s);
    tempoParado(s, T_VPRENDE + 0.22, 1e9, tela(c, cabeca(DAVI21, "davi")), 0.5);
    const tw = tm(s, [[T_VPRENDE + 0.22, 1e9]]);
    TURBINA.ang = tw * 34;
    const sai = smooth(49.1, 49.7, s);
    const p: V3 = [DAVI21[0], 0, DAVI21[2] - sai * 0.8];
    return (
      <>
        <Centro t={tw} carros={false} alvoSombra={DAVI21} tamSombra={10} />
        <group position={[FORTE[0], 2.6, FORTE[2]]} rotation={[0, Math.sin(tw * 2) * 0.15, Math.sin(tw * 3) * 0.05]}>
          <CarroForte />
        </group>
        <Tornado base={[FORTE[0], 0, FORTE[2]]} tt={tw} escala={0.17} n={500} />
        <Ator k="ventania" p={VENT21} r={0.1} pose={{ bracoD: -1.5, bracoE: 0.2, bracoEz: 0.4, tronco: 0.1 }} e={{ olhos: "determinado", boca: "sorriso", sob: "brava" }} />
        <Ator k="daviMascara" p={p} r={PI + 0.1} pose={sai > 0.02 ? { ...andar(s * 12, 0.7, 0.9), tronco: 0.3 } : { bracoE: 0.2, bracoD: 0.2 }} e={{ olhos: "determinado", boca: "reta", sob: "brava" }} boch={prende(s, T_VPRENDE - 0.05, 1e9, 0.85)} s={s} vivo />
      </>
    );
  },
  cam: (f) => camA22(sec(A22_T0, f)),
};
// "Três. Quatro." — correndo pelo mundo parado (papéis no ar)
const elapsedV = (s: number) =>
  chaves(s, [
    [T_VPRENDE + 0.22, 0],
    [W("n05", "Tres"), 3],
    [W("n05", "Quatro"), 4],
    [W("n05", "Cinco"), 5],
    [W("n05", "Seis"), 6],
    [T_VSOLTA, 7],
  ]);
const A23_T0 = 49.7;
const daviA23 = (s: number): V3 => [DAVI21[0] + (s - A23_T0) * 0.05, 0, DAVI21[2] - 0.8 - (s - A23_T0) * 0.9];
const camA23 = (s: number): CamF => {
  const p = daviA23(s);
  return { pos: [p[0] + 3.0, 1.15, p[2] - 0.4], look: [p[0], 1.0, p[2] - 0.15], fov: 48 };
};
const Papeis: React.FC<{ c: V3; n?: number; seed?: number }> = ({ c, n = 26, seed = 2 }) => {
  const pts = React.useMemo(() => {
    let x = seed * 997;
    const r = () => ((x = (x * 9301 + 49297) % 233280), x / 233280);
    return Array.from({ length: n }, () => ({ p: [c[0] + (r() - 0.5) * 8, 0.4 + r() * 3, c[2] + (r() - 0.5) * 8] as V3, rot: [r() * 6, r() * 6, r() * 6] as V3, cor: ["#f4f2ec", "#ffe9a8", "#cfe8ff", "#3fae7a"][Math.floor(r() * 4)] }));
  }, [c, n, seed]);
  return (
    <group>
      {pts.map((q, i) => (
        <mesh key={i} position={q.p} rotation={q.rot}>
          <planeGeometry args={[0.24, 0.3]} />
          <meshStandardMaterial color={q.cor} side={2} roughness={0.9} />
        </mesh>
      ))}
    </group>
  );
};
const A23: Plano = {
  t0: A23_T0,
  nome: "corre-conta",
  mb: 1,
  cena: (f) => {
    const s = sec(A23_T0, f);
    tempoParado(s, 0, 1e9);
    const p = daviA23(s);
    const el = elapsedV(s);
    return (
      <>
        <Centro t={T_VPRENDE} carros={false} alvoSombra={p} tamSombra={10} />
        <group position={[FORTE[0], 2.6, FORTE[2]]}>
          <CarroForte />
        </group>
        <Tornado base={[FORTE[0], 0, FORTE[2]]} tt={T_VPRENDE} escala={0.17} n={500} />
        <Ator k="ventania" p={VENT21} r={0.1} pose={{ bracoD: -1.5, bracoE: 0.2, bracoEz: 0.4, tronco: 0.1 }} e={{ olhos: "determinado", boca: "sorriso", sob: "brava" }} />
        <Papeis c={[p[0], 0, 3]} />
        <Ator k="daviMascara" p={p} r={PI + 0.05} pose={{ ...andar(s * 12, 0.75, 1), tronco: 0.3 }} e={{ olhos: "determinado", boca: "reta", sob: "brava", corado: el > 4, suor: el > 4.5 }} boch={0.85 + (el / 7) * 0.15} s={s} vivo />
        <Bolhas c={add(cabeca(p, "davi"), [0, 0.6, 0])} resta={7 - el} rotY={PI / 2} tam={0.85} />
      </>
    );
  },
  cam: (f) => camA23(sec(A23_T0, f)),
};
// "Cinco. Seis..." — rosto vermelho, a mão quase na turbina
const A24_T0 = 51.6;
const DAVI24: V3 = [VENT21[0] - 0.1, 0, VENT21[2] + 1.6];
const camA24 = (s: number): CamF => {
  const h = cabeca(DAVI24, "davi");
  const u = smoother(A24_T0, 53.6, s);
  return { pos: [h[0] + lerp(0.95, 0.85, u), h[1] + 0.02, h[2] - lerp(1.55, 1.4, u)], look: [h[0] - 0.1, h[1] - 0.15, h[2] - 0.25], fov: 44, foco: h, bokeh: 1.8 };
};
const A24: Plano = {
  t0: A24_T0,
  nome: "cinco-seis",
  cena: (f) => {
    const s = sec(A24_T0, f);
    tempoParado(s, 0, 1e9);
    const el = elapsedV(s);
    const estica = smooth(52.2, 53.4, s);
    return (
      <>
        <Centro t={T_VPRENDE} carros={false} alvoSombra={DAVI24} tamSombra={8} />
        <Ator k="ventania" p={VENT21} r={0.1} pose={{ bracoD: -1.5, bracoE: 0.2, bracoEz: 0.4, tronco: 0.1 }} e={{ olhos: "determinado", boca: "sorriso", sob: "brava" }} />
        <Ator k="daviMascara" p={DAVI24} r={PI} pose={{ bracoD: lerp(-1.2, -1.75, estica), bracoE: 0.4, tronco: 0.25 + estica * 0.1, cabecaX: -0.1 }} e={{ olhos: el > 5.6 ? "fechado" : "determinado", boca: "reta", sob: "brava", corado: true, suor: true }} boch={1.0} bob={Math.sin(s * 40) * 0.006} s={s} vivo />
        <Bolhas c={add(cabeca(DAVI24, "davi"), [0, 0.62, 0])} resta={7 - el} rotY={0} tam={0.85} />
      </>
    );
  },
  cam: (f) => camA24(sec(A24_T0, f)),
};
// "Faltou um segundo." — solta o ar, a rajada o joga no lixo
const A25_T0 = 53.6;
const LIXO25: V3 = [-3.2, 0.15, 10.4];
const camA25 = (s: number): CamF => {
  const u = smoother(A25_T0, 55.85, s);
  const tr = s > 54.7 ? tremida(s * 30, 0.03 * Math.max(0, 1 - (s - 54.7) * 2)) : ([0, 0, 0] as V3);
  const voo = clamp((s - (T_VSOLTA + 0.25)) / 0.85);
  const pv: V3 = mix3(DAVI24, [LIXO25[0], 0.35, LIXO25[2] - 0.3], smoother(0, 1, voo));
  pv[1] += Math.sin(voo * PI) * 1.8;
  void u;
  return { pos: add([3.6, 1.5, 9.4], tr), look: [pv[0], pv[1] + 0.75, pv[2]], fov: 54 };
};
const A25: Plano = {
  t0: A25_T0,
  nome: "voa-lixo",
  cena: (f) => {
    const s = sec(A25_T0, f);
    const c = camA25(s);
    tempoParado(s, 0, T_VSOLTA, [0.5, 0.5], 0.45, tela(c, cabeca(DAVI24, "davi")));
    const tw = tm(s, [[T_VPRENDE + 0.22, T_VSOLTA]]);
    TURBINA.ang = tw * 34;
    const voo = clamp((s - (T_VSOLTA + 0.25)) / 0.85);
    const pv: V3 = mix3(DAVI24, [LIXO25[0], 0.35, LIXO25[2] - 0.3], smoother(0, 1, voo));
    pv[1] += Math.sin(voo * PI) * 1.8;
    const caiu = voo >= 1;
    return (
      <>
        <Centro t={tw} carros={false} alvoSombra={[-2, 0, 6]} tamSombra={12} />
        <group position={[FORTE[0], 2.6, FORTE[2]]} rotation={[0, Math.sin(tw * 2) * 0.15, 0]}>
          <CarroForte />
        </group>
        <Tornado base={[FORTE[0], 0, FORTE[2]]} tt={tw} escala={0.17} n={500} />
        <Ator k="ventania" p={VENT21} r={s > T_VSOLTA + 0.1 ? 0.5 : 0.1} pose={{ bracoD: s > T_VSOLTA + 0.1 ? -1.6 : -1.5, bracoE: 0.2, bracoEz: 0.4, tronco: 0.1 }} e={{ olhos: "determinado", boca: s > T_VSOLTA + 0.1 ? "aberta" : "sorriso", sob: "brava" }} s={s} />
        <group position={[LIXO25[0], LIXO25[1], LIXO25[2]]} rotation={[0, 0.3, 0]}>
          <SacosLixo amassa={caiu ? 1 : 0} />
        </group>
        <Ator
          k="daviMascara"
          p={pv}
          r={PI + voo * 0.4}
          pose={voo > 0 && !caiu ? { pitch: -voo * 1.6, bracoE: -2.6, bracoD: -2.4, pernaE: -0.8, pernaD: -0.4 } : caiu ? { ...SENTADO, bracoE: -0.4, bracoD: -2.6, bracoEz: 0.6, bracoDz: 0.5, cabecaZ: 0.25 } : { bracoD: -1.75, tronco: 0.3 }}
          e={{ olhos: caiu ? "bolinha" : voo > 0 ? "bolinha" : "fechado", boca: voo > 0 ? "aberta" : s > T_VSOLTA ? "o" : "reta", sob: "alta", corado: s < T_VSOLTA + 0.3 }}
          boch={prende(s, 0, T_VSOLTA, 1.0)}
          s={s}
          vivo={s < T_VSOLTA}
        />
        <Papeis c={[-1, 0, 4]} seed={5} n={20} />
        <Vento c={[0, 0.5, 6]} tam={[16, 3, 6]} t={s} n={40} op={s > T_VSOLTA ? 0.55 : 0} vel={24} dir={-PI / 2 + 0.4} />
      </>
    );
  },
  cam: (f) => camA25(sec(A25_T0, f)),
};
// "Ih, olha aí o herói de sete segundos!" — ela ri e vai embora com o carro-forte
const A26_T0 = 55.85;
const A26: Plano = {
  t0: A26_T0,
  nome: "ventania-ri",
  cena: (f) => {
    const s = sec(A26_T0, f);
    TURBINA.ang = s * 34;
    const sobe = smoother(57.9, 58.9, s);
    const pv: V3 = [VENT21[0], sobe * 6, VENT21[2] - sobe * 3];
    return (
      <>
        <Centro t={s} carros={false} alvoSombra={VENT21} tamSombra={12} />
        <group position={[FORTE[0], 2.6 + sobe * 5, FORTE[2] - sobe * 2]} rotation={[0, Math.sin(s * 2) * 0.15, 0]}>
          <CarroForte />
        </group>
        <Tornado base={[FORTE[0], 0, FORTE[2]]} tt={s} escala={0.17 + sobe * 0.1} n={500} />
        <Ator k="ventania" p={pv} r={0.35 - sobe * 0.6} pose={{ bracoE: -0.5, bracoD: s < 57.9 ? -2.2 + Math.sin(s * 9) * 0.25 : -2.8, bracoEz: 0.5, tronco: -0.15 + Math.sin(s * 14) * 0.05, cabecaX: -0.2 }} e={{ olhos: s < 57.9 ? "feliz" : "determinado", boca: fala(s, ["v2"], "sorriso"), sob: "alta" }} s={s} />
        <Vento c={[pv[0], pv[1] + 0.5, pv[2]]} tam={[6, 3, 4]} t={s} n={20} op={0.35} vel={10} dir={PI / 2} seed={9} />
      </>
    );
  },
  cam: (f) => {
    const s = sec(A26_T0, f);
    const u = smoother(A26_T0, 58.9, s);
    const h = cabeca(VENT21, "ventania");
    return { pos: [h[0] + 1.6, 0.8, h[2] + 3.4], look: [h[0], lerp(h[1] - 0.15, h[1] + 3.2, smooth(57.8, 58.9, s)), h[2] - lerp(0, 1.5, u)], fov: 42 };
  },
};

// ===================== O DIA SEGUINTE =====================
const A27_T0 = 58.9;
const DAVI_SOFA: V3 = [SALA.sofa[0] + 0.3, ySentado(0.52, 0.94), SALA.sofa[2] + 0.25];
const A27: Plano = {
  t0: A27_T0,
  nome: "tv-noticia",
  cena: (f) => {
    const s = sec(A27_T0, f);
    const afunda = smooth(60.5, 63, s);
    return (
      <>
        <Sala t={s} tv={1} papeis={false} />
        <pointLight position={[SALA.tv[0] + 0.5, 1.2, SALA.tv[2]]} color="#bfd8ff" intensity={4} distance={5} decay={2} />
        <Ator k="daviCasa" p={[DAVI_SOFA[0], DAVI_SOFA[1] - afunda * 0.12, DAVI_SOFA[2]]} r={-PI / 2 + 0.25} pose={{ ...SENTADO, tronco: -0.25 - afunda * 0.2, bracoE: -0.3, bracoD: -0.3, cabecaX: 0.1 }} e={{ olhos: "semi", boca: "fechadaTriste", sob: "triste" }} s={s} />
      </>
    );
  },
  cam: (f) => {
    const s = sec(A27_T0, f);
    const u = smoother(A27_T0, 63.15, s);
    return { pos: [lerp(2.0, -0.6, u), lerp(1.4, 1.3, u), lerp(0.6, 0.0, u)], look: mix3([DAVI_SOFA[0], 0.85, DAVI_SOFA[2]], [SALA.tv[0], SALA.tv[1] - 0.02, SALA.tv[2]], smoother(59.6, 61.8, s)), fov: lerp(52, 42, u) };
  },
};
const A28_T0 = 63.15;
const A28: Plano = {
  t0: A28_T0,
  nome: "mascara-lixo",
  cena: (f) => {
    const s = sec(A28_T0, f);
    const solta = W("n06", "lixo") - 0.6;
    const dt = Math.max(0, s - solta);
    const y = Math.max(0.36, 1.05 - 4.9 * dt * dt);
    const dentro = y <= 0.36;
    const sai = smooth(64.2, 65.2, s);
    return (
      <>
        <Quarto3 t={s} lixoMascara={dentro} />
        {!dentro && (
          <group position={[QUARTO.lixo[0] + 0.02, y, QUARTO.lixo[2] + 0.02]} rotation={[-1.1 * clamp(dt * 3), 0.4, 0.2]} scale={0.3}>
            <MascaraPapelao naCabeca={false} />
          </group>
        )}
        <Ator k="daviCasa" p={[2.3, 0, -1.55 + sai * 1.3]} r={sai > 0.05 ? 0.1 : -2.4} pose={sai > 0.05 ? andar(s * 6, 0.35) : { bracoD: -0.9, cabecaX: 0.4 }} e={{ olhos: "baixo", boca: "fechadaTriste", sob: "triste" }} s={s} />
      </>
    );
  },
  cam: (f) => {
    const s = sec(A28_T0, f);
    const u = smoother(A28_T0, 65.2, s);
    return { pos: [1.15, lerp(0.8, 0.7, u), -0.5], look: [2.1, lerp(0.75, 0.45, u), -1.85], fov: 54 };
  },
};
const A29_T0 = 65.2;
const DAVI_CAMA: V3 = [QUARTO.cama[0] + 0.55, ySentado(0.6, 0.94), QUARTO.cama[2] + 0.4];
const BIA_PORTA: V3 = [QUARTO.w / 2 - 0.45, 0, -0.9];
const A29: Plano = {
  t0: A29_T0,
  nome: "chorando",
  mb: 1,
  cena: (f) => {
    const s = sec(A29_T0, f);
    const espia = smooth(66.0, 66.6, s);
    return (
      <>
        <Quarto3 t={s} />
        <Ator k="daviCasa" p={DAVI_CAMA} r={PI / 2} pose={{ ...SENTADO, tronco: 0.35, cabecaX: 0.45 + Math.sin(s * 7) * 0.03, bracoE: -0.7, bracoD: -0.7 }} e={{ olhos: "fechado", boca: "tremida", sob: "triste", lagrima: true }} s={s} />
        <Ator k="bia" p={[BIA_PORTA[0] + (1 - espia) * 0.5, 0, BIA_PORTA[2]]} r={-PI / 2 + 0.3} pose={{ tronco: -0.12 * espia, cabecaZ: 0.25 * espia, bracoD: -0.4 }} e={{ olhos: "normal", boca: "o", sob: "triste" }} s={s} />
      </>
    );
  },
  cam: (f) => {
    const s = sec(A29_T0, f);
    const u = smoother(A29_T0, 67.45, s);
    const pan = smoother(65.85, 66.5, s);
    return { pos: [0.4, 1.25, lerp(1.7, 1.6, u)], look: mix3([DAVI_CAMA[0] + 0.05, 0.75, DAVI_CAMA[2]], [BIA_PORTA[0], 1.0, BIA_PORTA[2]], pan), fov: 56 };
  },
};
// Ela segura a mão dele bem na hora em que ele prende o ar (soluço)
const A30_T0 = 67.45;
const BIA_CAMA: V3 = [QUARTO.cama[0] + 0.55, ySentado(0.6, 0.8), QUARTO.cama[2] + 1.05];
const camA30 = (s: number): CamF => {
  const u = smoother(A30_T0, 70.45, s);
  const m: V3 = [DAVI_CAMA[0] + 0.35, 0.95, (DAVI_CAMA[2] + BIA_CAMA[2]) / 2];
  return { pos: [m[0] + lerp(1.9, 1.6, u), lerp(1.75, 1.65, u), m[2] + lerp(1.5, 1.25, u)], look: [m[0], lerp(0.85, 1.0, u), m[2]], fov: 42 };
};
const A30: Plano = {
  t0: A30_T0,
  nome: "segura-mao",
  cena: (f) => {
    const s = sec(A30_T0, f);
    const c = camA30(s);
    tempoParado(s, T_BPRENDE + 0.22, 1e9, tela(c, cabeca(DAVI_CAMA, "davi")), 0.5);
    const segura = smooth(W("n06", "segurou") - 0.1, W("n06", "mao"), s);
    return (
      <>
        <Quarto3 t={s} />
        <Ator k="daviCasa" p={DAVI_CAMA} r={PI / 2} pose={{ ...SENTADO, tronco: 0.25, cabecaX: s > T_BPRENDE ? 0.0 : 0.35, bracoE: -0.7, bracoD: -0.6 - segura * 0.2 }} e={{ olhos: s > T_BPRENDE ? "bolinha" : "fechado", boca: s > T_BPRENDE ? "reta" : "tremida", sob: "triste", lagrima: s < T_BPRENDE + 0.4 }} boch={prende(s, T_BPRENDE, 1e9, 0.75)} s={s} vivo />
        <Ator k="bia" p={BIA_CAMA} r={PI / 2 + 0.25} pose={{ ...SENTADO, bracoE: -0.75 - segura * 0.25, bracoEz: -0.25 * segura, cabecaY: -0.35, cabecaX: 0.1 }} e={{ olhos: "normal", boca: "reta", sob: "triste" }} s={s} vivo />
      </>
    );
  },
  cam: (f) => camA30(sec(A30_T0, f)),
};
// "E ela não congelou." — a Bia, colorida no meio do mundo azul, olha em volta
const A31_T0 = 70.45;
const camA31 = (s: number): CamF => {
  const h = cabeca(BIA_CAMA, "bia");
  const u = smoother(A31_T0, 71.95, s);
  return { pos: [h[0] + 1.25, h[1] + 0.35, h[2] + lerp(1.0, 0.85, u)], look: [h[0], h[1] - 0.08, h[2]], fov: 38 };
};
const Poeira: React.FC<{ c: V3; seed?: number }> = ({ c, seed = 3 }) => {
  const pts = React.useMemo(() => {
    let x = seed * 31;
    const r = () => ((x = (x * 9301 + 49297) % 233280), x / 233280);
    return Array.from({ length: 50 }, () => [c[0] + (r() - 0.5) * 2.4, c[1] + (r() - 0.5) * 1.6, c[2] + (r() - 0.5) * 2.4, 0.006 + r() * 0.01] as const);
  }, [c, seed]);
  return (
    <group>
      {pts.map((p, i) => (
        <mesh key={i} position={[p[0], p[1], p[2]]} scale={p[3]}>
          <sphereGeometry args={[1, 6, 4]} />
          <meshBasicMaterial color="#fff6dc" />
        </mesh>
      ))}
    </group>
  );
};
const A31: Plano = {
  t0: A31_T0,
  nome: "bia-nao-congela",
  cena: (f) => {
    const s = sec(A31_T0, f);
    tempoParado(s, 0, 1e9);
    const olha = Math.sin((s - A31_T0) * 3.2);
    return (
      <>
        <Quarto3 t={70} />
        <Poeira c={add(cabeca(BIA_CAMA, "bia"), [0.4, 0, 0])} />
        <Ator k="daviCasa" p={DAVI_CAMA} r={PI / 2} pose={{ ...SENTADO, tronco: 0.25, bracoE: -0.7, bracoD: -0.55 }} e={{ olhos: "bolinha", boca: "reta", sob: "alta" }} boch={0.75} s={s} vivo />
        <Ator k="bia" p={BIA_CAMA} r={PI / 2 + 0.25} pose={{ ...SENTADO, bracoE: -0.6, bracoEz: -0.2, cabecaY: olha * 0.6, cabecaX: -0.1 }} e={{ olhos: "bolinha", boca: "o", sob: "alta", olharX: olha * 0.5 }} s={s} vivo />
      </>
    );
  },
  cam: (f) => camA31(sec(A31_T0, f)),
};
// "Quem encosta em mim entra no tempo parado também." — de pé, ela cutuca o lápis parado no ar
const A32_T0 = 71.95;
const DAVI32: V3 = [-0.35, 0, -0.55];
const BIA32: V3 = [0.4, 0, -0.55];
const LAPIS: V3 = [0.05, 1.22, -0.7];
const R_D32 = 1.0;
const R_B32 = -1.0;
const A32: Plano = {
  t0: A32_T0,
  nome: "lapis-parado",
  cena: (f) => {
    const s = sec(A32_T0, f);
    tempoParado(s, 0, 1e9);
    const cutuca = W("n06", "tempo");
    const gira = Math.max(0, s - cutuca) * 6;
    return (
      <>
        <Quarto3 t={70} />
        <Poeira c={[0.3, 1.1, -1.0]} seed={5} />
        <Ator k="daviCasa" p={DAVI32} r={R_D32} pose={{ bracoD: -0.5, bracoDz: -0.2 }} e={{ olhos: "normal", boca: "reta", sob: "alta" }} boch={0.75} s={s} vivo />
        <Ator k="bia" p={BIA32} r={R_B32} pose={{ bracoE: -0.5, bracoEz: -0.3, bracoD: s > cutuca - 0.4 ? -1.35 : -0.3, cabecaX: 0.25 }} e={{ olhos: s > cutuca + 0.3 ? "feliz" : "bolinha", boca: s > cutuca + 0.3 ? "aberta" : "o", sob: "alta" }} s={s} vivo />
        <group position={LAPIS} rotation={[0.3, gira, 1.1]} userData={{ vivo: s > cutuca }}>
          <mesh>
            <cylinderGeometry args={[0.012, 0.012, 0.22, 6]} />
            <meshStandardMaterial color="#ffd23a" roughness={0.5} />
          </mesh>
          <mesh position={[0, 0.12, 0]}>
            <coneGeometry args={[0.012, 0.03, 6]} />
            <meshStandardMaterial color="#e8c89a" roughness={0.6} />
          </mesh>
        </group>
      </>
    );
  },
  cam: (f) => {
    const s = sec(A32_T0, f);
    const u = smoother(A32_T0, 74.7, s);
    return { pos: [lerp(0.4, 0.2, u), 1.15, lerp(1.9, 1.6, u)], look: [0.05, 0.95, -0.8], fov: 50 };
  },
};
// "Aí ela teve a ideia:" — ele solta o ar (a cor volta); o rosto dela se acende
const A33_T0 = 74.7;
const camA33 = (s: number): CamF => {
  const h = cabeca(BIA32, "bia");
  return { pos: [h[0] - 0.45, h[1] + 0.02, h[2] + 0.95], look: [h[0], h[1] - 0.02, h[2]], fov: 38 };
};
const A33: Plano = {
  t0: A33_T0,
  nome: "ideia",
  cena: (f) => {
    const s = sec(A33_T0, f);
    const c = camA33(s);
    tempoParado(s, 0, T_BSOLTA, [0.5, 0.5], 0.5, tela(c, cabeca(DAVI32, "davi")));
    const ideia = smooth(75.3, 75.6, s);
    return (
      <>
        <Quarto3 t={74} />
        <Ator k="daviCasa" p={DAVI32} r={R_D32} pose={{ bracoD: -0.5 }} e={{ olhos: "normal", boca: s > T_BSOLTA && s < T_BSOLTA + 0.4 ? "o" : "reta", sob: "alta" }} boch={prende(s, 0, T_BSOLTA, 0.75)} s={s} />
        <Ator k="bia" p={BIA32} r={R_B32} pose={{ bracoD: lerp(-0.4, -2.85, ideia), bracoDz: 0.1, cabecaX: -0.05, cabecaY: 0.2 }} e={{ olhos: ideia > 0.5 ? "feliz" : "normal", boca: ideia > 0.5 ? "aberta" : "reta", sob: "alta" }} bob={ideia > 0.5 ? Math.max(0, Math.sin((s - 75.5) * 10)) * 0.03 : 0} s={s} />
      </>
    );
  },
  cam: (f) => camA33(sec(A33_T0, f)),
};
// "E se a gente revezar? Quando você soltar o ar, eu seguro!"
const A34_T0 = 76.0;
const A34: Plano = {
  t0: A34_T0,
  nome: "revezar",
  cena: (f) => {
    const s = sec(A34_T0, f);
    const sorri = smooth(78.6, 79.2, s);
    return (
      <>
        <Quarto3 t={s} />
        <Ator k="daviCasa" p={DAVI32} r={R_D32} pose={{ bracoD: -1.0, bracoDz: -0.25 }} e={{ olhos: "normal", boca: sorri > 0.5 ? "sorriso" : "reta", sob: "alta" }} s={s} />
        <Ator k="bia" p={BIA32} r={R_B32} pose={{ bracoE: -1.0, bracoEz: -0.2, bracoD: -0.4 + Math.sin(s * 4) * 0.1, cabecaX: -0.18 }} e={{ olhos: "feliz", boca: fala(s, ["b1"], "sorriso"), sob: "alta" }} s={s} />
      </>
    );
  },
  cam: (f) => {
    const s = sec(A34_T0, f);
    const u = smoother(A34_T0, 80, s);
    const h = cabeca(BIA32, "bia");
    const d = cabeca(DAVI32, "davi");
    return { pos: [lerp(0.0, 0.2, u), lerp(1.1, 1.05, u), lerp(2.2, 1.6, u)], look: [lerp(0.05, h[0] - 0.1, u), lerp(0.95, h[1] - 0.1, u), -0.55], fov: 42, foco: h, bokeh: 1.4 };
  },
};

export const PLANOS_A: Plano[] = [A1, A2, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20, A21, A22, A23, A24, A25, A26, A27, A28, A29, A30, A31, A32, A33, A34];
void TEMPO;
void C;
void Bolhas;
