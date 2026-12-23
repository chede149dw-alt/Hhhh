// Planos do filme 4, parte B (52,8 s – fim): a aurora vermelha, o Devorador, a vila congelada, o ovo que choca,
// a fênix, a vitória, o mapa e o ovo vermelho.
import * as THREE from "three";
import React, { useLayoutEffect, useMemo, useRef } from "react";
import { Plano, CamF, W, Ator, cabeca, clamp, lerp, smooth, smoother, mix3, V3, fala, Pose, Expr, rng } from "./kit4";
import { PI, vai, snap, add, mao, orb } from "./cams4";
import { Luzes, Aurora, Neve, Brasas, Chao, Montanhas, Vila, Lago, PAL_NOITE, PAL_VERMELHA, PAL_ESCURO, LAGO, Runas } from "./gelo";
import { Ursinho, Lobo, Morsa, Devorador, Passarinho, Fenix, OvoPedra, Cacos, M } from "./feras";
import { BlocoGelo, OndaGelo, Sopro, Choque, Vortice, RaiosLuz, CascaMapa, OvoVermelho, Caverna } from "./fx4";
import { Faiscas } from "../heroi/fx";
import { plano, colo, BRACOS_OVO, fwd, chefe, RISO } from "./planosA4";

// ---------------- linha do tempo do mundo ----------------
const GIG: V3 = [0, -7.8, -26];
const GK = 2.6;
const T_VERM = W("n05", "vermelha");
const T_RACHA = W("n05", "rachou");
const T_SAI = W("n05", "saiu");
const T_SOPRO = W("n05", "soprou");
const T_CONG = W("n05", "congelou");
const T_FUGIU = W("n05", "fugiu");
const T_RIU = W("n06", "riu");
const T_JOGA = W("n06", "Joguei");
const T_BRILHA = W("n07", "brilhar");
const T_R1 = W("n07", "rachadura");
const T_R2 = W("n07", "Duas");
const T_R3 = W("n07", "Mil");
const T_ABRE = W("n07", "saiu...");
const T_GARG = W("n07", "gargalhou");
const T_BICO = W("n08", "abriu");
const T_ENGOLE = W("n08", "engoliu");
const T_ESCURO = W("n08", "escuro");
const T_CRESCE = W("n08", "crescer");
const T_CASA = W("n08", "casa");
const T_MONT = W("n08", "montanha");
const T_FENIX = W("n08", "fênix");
const T_BATE = W("n08", "bateu");
const T_NEVE = W("n08", "neve");
const T_DESC = W("n08", "descongelou");
export const TL = {
  vermelha: (s: number) => (s > 117.6 ? 1 - smooth(117.6, 118.4, s) : smooth(T_VERM - 0.3, T_VERM + 0.6, s)),
  suga: (s: number) => (s > 117.6 ? 1 - smooth(117.6, 118.6, s) : smooth(T_ENGOLE, T_ENGOLE + 1.3, s)),
  racha: (s: number) => smooth(T_RACHA - 0.1, T_RACHA + 1.3, s),
  gigY: (s: number) => GIG[1] + lerp(-30, 0, smoother(T_SAI + 0.2, T_SAI + 2.2, s)),
  fogo: (s: number) => 0.35 + 0.65 * smooth(62.9, 63.6, s),
  inclina: (s: number) => (s < T_GARG ? 0.28 * smooth(74.9, 75.6, s) : s < 98.4 ? 0.28 - 0.42 * smooth(T_GARG, T_GARG + 0.4, s) : -0.14 + 0.2 * smooth(98.4, 99.2, s)),
  boca: (s: number) => {
    if (s > T_SOPRO - 0.1 && s < T_SOPRO + 1.8) return s < T_SOPRO + 0.45 ? 0.35 : 1;
    if (s > T_RIU - 0.3 && s < T_RIU + 0.6) return 0.5 + 0.5 * Math.abs(Math.sin(s * 14));
    if (s > T_GARG && s < 98.3) return 0.6 + 0.4 * Math.abs(Math.sin(s * 12));
    if (s > T_BATE + 0.3 && s < T_NEVE + 0.2) return 0.9;
    return 0.12;
  },
  // anel de gelo a partir do gigante
  anel: (s: number) => Math.max(0, s - (T_SOPRO + 1.25)) * 30,
  degelo: (s: number) => smooth(T_DESC - 0.6, T_DESC, s),
  gigEsc: (s: number) => 1 - smoother(T_NEVE - 0.45, T_NEVE + 0.45, s),
  ovoU: (s: number) => clamp((s - (T_JOGA + 0.5)) / 1.9),
  veios: (s: number) => smooth(T_BRILHA, T_BRILHA + 0.6, s) * 1.3,
  rachas: (s: number) => (s >= T_R3 ? 3 : s >= T_R2 ? 2 : s >= T_R1 ? 1 : 0),
  pinto: (s: number) => s > T_ABRE + 0.3,
  cresce: (s: number) => 1 + smooth(T_CRESCE, T_CASA - 0.05, s) * 5,
  fenix: (s: number) => s >= T_CASA - 0.05,
  fenK: (s: number) => (s < T_MONT ? 4.2 + (s - T_CASA) * 0.3 : lerp(4.6, 15, smoother(T_MONT - 0.7, T_MONT + 0.6, s))),
};
const PAL = (s: number) => (s < T_VERM - 0.1 ? PAL_NOITE : s < T_ESCURO - 0.6 ? PAL_VERMELHA : s < T_FENIX ? PAL_ESCURO : PAL_NOITE);
const d2 = (p: V3, q: V3) => Math.hypot(p[0] - q[0], p[2] - q[2]);
const gelo = (s: number, p: V3) => (s >= T_DESC ? 0 : clamp((TL.anel(s) - d2(p, GIG)) / 3));
const quebra = (s: number) => (s < T_DESC - 0.4 ? 0 : clamp((s - (T_DESC - 0.4)) / 0.9));
// posições na praça (noite)
export const K5: V3 = [0, 0, -5.5];
const TITO_V: V3 = [-3.2, 0, -3.0];
const URSO_V: V3 = [-2.3, 0, -3.7];
const LINA_V: V3 = [3.2, 0, -3.2];
const LOBO_V: V3 = [4.3, 0, -4.0];
const BENTO_V: V3 = [1.8, 0, -1.2];
const MORSA_V: V3 = [3.1, 0, -0.5];
const CHEFE_V: V3 = [-1.6, 0, -0.8];
const ALDEOES: V3[] = [
  [-5.5, 0, -1.5],
  [5.8, 0, -1.0],
  [-3.8, 0, 1.8],
  [4.0, 0, 1.5],
  [-1.0, 0, 2.6],
  [1.8, 0, 3.2],
];
// cabeça do gigante no mundo (com a inclinação)
export function cabecaGig(s: number, off: V3 = [0, 0, 0]): V3 {
  const th = TL.inclina(s);
  const y = 9.25 + off[1],
    z = 0.75 + off[2];
  return [GIG[0] + off[0] * GK, TL.gigY(s) + GK * (y * Math.cos(th) - z * Math.sin(th)), GIG[2] + GK * (y * Math.sin(th) + z * Math.cos(th))];
}
export const OVO_AR: V3 = [0, 13.0, -10.6];
const maoKai = (): V3 => add(K5, [0.35, 2.0, 0.1]);
function posOvo(s: number): V3 {
  const u = TL.ovoU(s);
  const e = 1 - Math.pow(1 - u, 2.4);
  const p = mix3(maoKai(), OVO_AR, e);
  p[1] += Math.sin(u * PI) * 2.5;
  if (u >= 1) p[1] += Math.sin(s * 2.4) * 0.12;
  return p;
}
const posFenix = (s: number): V3 => {
  const k = TL.fenK(s);
  return [OVO_AR[0], OVO_AR[1] + k * 0.62 - 1, OVO_AR[2] + 1];
};

// cristais de gelo brotando no chão da vila
const Geada: React.FC<{ s: number }> = ({ s }) => {
  const ref = useRef<THREE.InstancedMesh>(null);
  const base = useMemo(() => {
    const r = rng(91);
    const out: { p: V3; k: number; rot: V3 }[] = [];
    while (out.length < 420) {
      const a = r() * Math.PI * 2,
        R = 2 + Math.sqrt(r()) * 34;
      const p: V3 = [Math.cos(a) * R, 0, 4 + Math.sin(a) * R];
      if (d2(p, K5) < 2.2) continue;
      if (Math.hypot(p[0] - LAGO.c[0], p[2] - LAGO.c[2]) < LAGO.r) continue;
      out.push({ p, k: 0.25 + r() * 0.75, rot: [(r() - 0.5) * 0.9, r() * 6, (r() - 0.5) * 0.9] });
    }
    return out;
  }, []);
  const mat = useMemo(() => new THREE.MeshStandardMaterial({ color: "#bff4ff", roughness: 0.05, emissive: new THREE.Color("#3fb8ff"), emissiveIntensity: 0.6, transparent: true, opacity: 0.85 }), []);
  useLayoutEffect(() => {
    const im = ref.current!;
    const m = new THREE.Matrix4(),
      q = new THREE.Quaternion(),
      e = new THREE.Euler(),
      sc = new THREE.Vector3(),
      p = new THREE.Vector3();
    base.forEach((b, i) => {
      const g = gelo(s, b.p) * (1 - quebra(s));
      e.set(...b.rot);
      q.setFromEuler(e);
      sc.set(0.25 * b.k * g + 1e-4, 0.9 * b.k * g + 1e-4, 0.25 * b.k * g + 1e-4);
      p.set(b.p[0], 0.35 * b.k * g, b.p[2]);
      m.compose(p, q, sc);
      im.setMatrixAt(i, m);
    });
    im.instanceMatrix.needsUpdate = true;
  });
  return (
    <instancedMesh ref={ref} args={[undefined, mat, base.length]} frustumCulled={false} castShadow>
      <octahedronGeometry args={[1, 0]} />
    </instancedMesh>
  );
};

// gente com medo → congelada → comemorando
const exprPovo = (s: number, i: number): Partial<Expr> => (s > T_DESC + 0.3 ? RISO(s, i) : { olhos: "bolinha", boca: "o", sob: "alta" });
const posePovo = (s: number, i: number): Pose =>
  s > T_DESC + 0.3 ? { bracoE: -2.8 + Math.sin(s * 9 + i) * 0.2, bracoD: -2.8 - Math.sin(s * 9 + i) * 0.2, bracoEz: 0.3, bracoDz: 0.3 } : { bracoE: -0.9, bracoD: -0.9, bracoEz: 0.4, bracoDz: 0.4, tronco: -0.12, cabecaX: -0.35 };
const Pessoa: React.FC<{ s: number; k: string; p: V3; r: number; i: number; tam?: V3 }> = ({ s, k, p, r, i, tam = [1.0, 2.0, 0.9] }) => (
  <>
    <Ator k={k} p={p} r={r} pose={posePovo(s, i)} e={exprPovo(s, i)} s={s} bob={s > T_DESC + 0.3 ? Math.abs(Math.sin(s * 8 + i)) * 0.12 : 0} />
    <BlocoGelo p={p} tam={tam} u={gelo(s, p) + (s >= T_DESC - 0.4 ? 1 : 0)} quebra={quebra(s)} seed={i + 3} />
  </>
);

type MundoProps = { s: number; kai?: React.ReactNode | null; sem?: string[]; extra?: React.ReactNode; ceu?: boolean };
export const Mundo: React.FC<MundoProps> = ({ s, kai, sem = [], extra }) => {
  const pal = PAL(s);
  const vermelha = TL.vermelha(s);
  const g = s < T_DESC ? (x: number, z: number) => gelo(s, [x, 0, z]) * (1 - quebra(s)) : undefined;
  const mostraGig = s > T_SAI && s < T_NEVE + 1.0;
  const gy = TL.gigY(s);
  const boca = TL.boca(s);
  const ovoP = posOvo(s);
  const fen = TL.fenix(s) && s < 118.4 && !sem.includes("fenix");
  const morsaX = s > T_FUGIU - 0.1 ? smooth(T_FUGIU - 0.1, T_FUGIU + 1.4, s) * 22 : 0;
  return (
    <>
      <Luzes pal={pal} alvo={[0, 0, -4]} tam={30} />
      <Chao />
      <Montanhas />
      <Vila t={s} janela={1.8} tochas={1.2 * (g ? 1 - g(0, -4) : 1)} gelo={g} />
      <Lago t={s} racha={TL.racha(s)} />
      {/* buraco no gelo onde o gigante sai */}
      {s > T_SAI - 0.05 && (
        <mesh rotation={[-Math.PI / 2, 0, 0]} position={[GIG[0], 0.07, GIG[2]]}>
          <circleGeometry args={[7.5 * smooth(T_SAI - 0.05, T_SAI + 0.3, s), 40]} />
          <meshStandardMaterial color="#041624" roughness={0.15} metalness={0.4} emissive="#0a3a6a" emissiveIntensity={0.6} />
        </mesh>
      )}
      {s > T_SAI - 0.1 && s < T_SAI + 2.5 && (
        <group position={[GIG[0], 0, GIG[2]]}>
          <Cacos u={clamp((s - T_SAI + 0.05) / 2.2)} cor="#cfefff" n={40} seed={71} />
          <group scale={9}>
            <Faiscas c={[0, 0.2, 0]} u={clamp((s - T_SAI) / 1.6)} n={60} raio={1.4} cor="#9fe8ff" seed={5} />
          </group>
          <pointLight position={[0, 4, 0]} color="#5fc8ff" intensity={600 * (1 - clamp((s - T_SAI) / 2))} distance={60} decay={2} />
        </group>
      )}
      <Aurora t={s} forca={1} vermelha={vermelha} suga={TL.suga(s)} centro={[0, 0, -30]} />
      {s > T_ENGOLE - 0.2 && s < 101.74 && <Vortice c={ovoP} t={s} forca={Math.sin(clamp((s - T_ENGOLE + 0.2) / 1.8) * PI)} raio={70} cor1={vermelha > 0.5 ? "#ff4a3a" : "#3dff9a"} cor2={vermelha > 0.5 ? "#ff9a4a" : "#9a5aff"} />}
      {mostraGig && (
        <group position={[GIG[0], gy, GIG[2]]} scale={GK * TL.gigEsc(s)}>
          <Devorador t={s} boca={boca} inclina={TL.inclina(s)} fogo={TL.fogo(s)} bracoE={-0.15 - Math.sin(s * 0.8) * 0.1 - (s > T_GARG && s < 98.3 ? 0.6 : 0)} bracoD={-0.15 + Math.sin(s * 0.8) * 0.1 - (s > T_GARG && s < 98.3 ? 0.6 : 0)} />
        </group>
      )}
      {/* sopro gelado da boca até a vila */}
      {mostraGig && s > T_SOPRO + 0.4 && s < T_SOPRO + 2.2 && <Sopro de={cabecaGig(s, [0, -0.2, 0.9])} dir={[0, -0.55, 1]} u={clamp((s - T_SOPRO - 0.4) / 1.8)} t={s} comp={34} larg={14} n={500} />}
      <OndaGelo c={[GIG[0], 0, GIG[2]]} r={s < T_DESC ? TL.anel(s) : 0} op={1 - smooth(68, 69.5, s)} />
      {s > T_CONG - 1 && s < T_DESC + 1 && <Geada s={s} />}
      {/* virou neve: explosão de neve */}
      {s > T_NEVE - 0.45 && s < T_NEVE + 3 && (
        <group position={[GIG[0], 12, GIG[2]]} scale={20}>
          <Faiscas c={[0, 0, 0]} u={clamp((s - T_NEVE + 0.45) / 2.5)} n={160} raio={1.2} cor="#ffffff" seed={9} />
        </group>
      )}
      {s > T_NEVE && <Neve c={[0, 6, -10]} tam={[60, 26, 60]} t={s} n={1800} op={0.9 * smooth(T_NEVE, T_NEVE + 1, s)} vel={1.2} seed={11} />}
      <Neve c={[0, 0, -4]} tam={[34, 16, 34]} t={s} n={900} op={0.8} />
      {/* povo */}
      {!sem.includes("povo") &&
        ALDEOES.map((p, i) => <Pessoa key={i} s={s} k={`aldeao${i}`} p={p} r={PI + (p[0] > 0 ? -0.25 : 0.25)} i={i} />)}
      {!sem.includes("chefe") && (
        <>
          {chefe(s, CHEFE_V, PI + 0.15, posePovo(s, 7), { ...exprPovo(s, 7), sob: s > T_DESC ? "alta" : "brava" })}
          <BlocoGelo p={CHEFE_V} tam={[1.2, 2.3, 1.0]} u={gelo(s, CHEFE_V) + (s >= T_DESC - 0.4 ? 1 : 0)} quebra={quebra(s)} seed={17} />
        </>
      )}
      {!sem.includes("tito") && <Pessoa s={s} k="tito" p={TITO_V} r={PI + 0.3} i={8} />}
      {!sem.includes("lina") && <Pessoa s={s} k="lina" p={LINA_V} r={PI - 0.3} i={9} />}
      {!sem.includes("bento") && <Pessoa s={s} k="bento" p={BENTO_V} r={PI - 0.1} i={10} tam={[1.15, 2.1, 1.0]} />}
      {!sem.includes("urso") && (
        <>
          <group position={add(URSO_V, [0, s > T_DESC + 0.3 ? Math.abs(Math.sin(s * 7)) * 0.4 : 0, 0])} rotation={[0, PI + 0.2, 0]}>
            <Ursinho cabeca={-0.35} />
          </group>
          <BlocoGelo p={URSO_V} tam={[0.85, 1.0, 0.85]} u={gelo(s, URSO_V) + (s >= T_DESC - 0.4 ? 1 : 0)} quebra={quebra(s)} seed={21} />
        </>
      )}
      {!sem.includes("lobo") && (
        <>
          <group position={LOBO_V} rotation={[0, PI - 0.2, 0]}>
            <Lobo uiva={s > T_DESC + 0.3 ? 1 : 0.55} brilho={gelo(s, LOBO_V) > 0.5 && s < T_DESC ? 0.3 : 1.2} />
          </group>
          <BlocoGelo p={add(LOBO_V, [0, 0, 0])} tam={[0.9, 1.75, 1.9]} u={gelo(s, LOBO_V) + (s >= T_DESC - 0.4 ? 1 : 0)} quebra={quebra(s)} seed={23} />
        </>
      )}
      {!sem.includes("morsa") && morsaX < 21 && (
        <group position={add(MORSA_V, [morsaX, 0, morsaX * 0.15])} rotation={[0, s > T_FUGIU - 0.1 ? PI / 2 - 0.2 : PI - 0.5, 0]}>
          <Morsa olhos={s > 71.0 ? 0 : 0.4} foge={s > T_FUGIU - 0.1 ? s : 0} />
        </group>
      )}
      {/* Kai */}
      {kai !== undefined ? kai : <KaiPadrao s={s} />}
      {/* ovo voando / parado no ar */}
      {s > T_JOGA + 0.5 && s < T_ABRE && (
        <group position={add(ovoP, [0, -0.25, 0])} rotation={[TL.ovoU(s) < 1 ? s * 9 : 0, TL.ovoU(s) < 1 ? s * 5 : Math.sin(s * 1.5) * 0.1, 0]}>
          <group scale={1 + TL.ovoU(s) * 0.8}>
            <OvoPedra escala={0.8} veios={TL.veios(s)} rachas={TL.rachas(s)} />
          </group>
        </group>
      )}
      {s > T_BRILHA - 1.2 && s < T_ABRE + 0.2 && TL.ovoU(s) >= 1 && <Runas p={add(OVO_AR, [0, -0.1, -0.8])} rot={[PI / 2, 0, 0]} raio={2.8 + clamp((s - 85.2) / 2) * 1.6} giro={s * 0.8} forca={smooth(85.1, 85.8, s)} />}
      {s > T_BRILHA && s < T_ABRE + 0.4 && <RaiosLuz c={OVO_AR} u={smooth(T_BRILHA, T_ABRE, s) * (s > T_ABRE ? 1 - (s - T_ABRE) / 0.4 : 1)} n={14} comp={4.5} />}
      {s > T_ABRE - 0.05 && s < T_ABRE + 1.2 && (
        <group position={add(OVO_AR, [0, -0.25, 0])} scale={3.2}>
          <Cacos u={clamp((s - T_ABRE) / 1.1)} cor="#7a7c84" n={22} seed={41} />
          <Faiscas c={[0, 0.3, 0]} u={clamp((s - T_ABRE) / 1.0)} n={70} raio={2.2} cor="#ffd88a" seed={3} />
          <pointLight position={[0, 0.5, 0.5]} color="#ffd88a" intensity={300 * (1 - clamp((s - T_ABRE) / 1.0))} distance={30} decay={2} />
        </group>
      )}
      {/* o passarinho */}
      {TL.pinto(s) && !TL.fenix(s) && (
        <group position={add(posOvo(s), [0, -0.3, 0])} scale={smooth(T_ABRE + 0.3, T_ABRE + 0.6, s) * 2.8 * TL.cresce(s) * (TL.cresce(s) > 1 ? 1 - 0.3 * smooth(1, 6, TL.cresce(s)) : 1)} rotation={[0, 0, Math.sin(s * 1.3) * 0.06]}>
          <Passarinho
            sono={s < 98.6 ? (s > 94.2 && s < 95.0 ? 0.8 : 0.5) : 0}
            boceja={s > 94.2 && s < 95.0 ? Math.sin(((s - 94.2) / 0.8) * PI) : s > T_BICO && s < T_ENGOLE + 1.5 ? smooth(T_BICO, T_BICO + 0.3, s) : 0}
            asas={Math.sin(s * 9) * 0.3}
            brilho={smooth(T_ENGOLE + 1.2, T_ENGOLE + 1.8, s) * 1.5 + smooth(T_CRESCE, T_CASA, s) * 2}
          />
          <pointLight position={[0.5, 0.7, 1.4]} color="#fff0dc" intensity={5 + smooth(T_CRESCE, T_CASA, s) * 40} distance={24} decay={2} />
        </group>
      )}
      {fen && (
        <group position={posFenix(s)} scale={TL.fenK(s)} rotation={[0.1, 0, 0]}>
          <Fenix t={s} bate={s > T_BATE - 0.2 && s < T_BATE + 0.9 ? -1.2 + smooth(T_BATE - 0.2, T_BATE + 0.35, s) * 2.6 - smooth(T_BATE + 0.35, T_BATE + 0.9, s) * 1.4 : Math.sin(s * 2.2) * 0.35 + 0.35} brilho={1.2} escala={TL.fenK(s)} bico={s > T_FENIX && s < T_FENIX + 1.3 ? 1 : 0} />
        </group>
      )}
      {fen && s > T_BATE + 0.2 && s < T_BATE + 2.2 && <Choque c={add(posFenix(s), [0, 0, -2])} u={clamp((s - T_BATE - 0.2) / 1.8)} raio={90} rot={[0, 0, 0]} espessura={0.08} />}
      {extra}
    </>
  );
};
const KaiPadrao: React.FC<{ s: number }> = ({ s }) => {
  const joga = s > T_JOGA - 0.1 && s < T_JOGA + 0.9;
  const depois = s >= T_JOGA + 0.9;
  if (joga) {
    const u = clamp((s - (T_JOGA - 0.1)) / 1.0);
    const bd = u < 0.55 ? lerp(-0.9, -3.3, u / 0.55) : lerp(-3.3, -1.0, (u - 0.55) / 0.45);
    return (
      <>
        <Ator k="kai" p={K5} r={PI} pose={{ bracoD: bd, bracoE: -0.6, tronco: u < 0.55 ? -0.2 : 0.35, pernaE: -0.3, pernaD: 0.25 }} e={{ olhos: "determinado", boca: "aberta", sob: "brava" }} s={s} />
        {s < T_JOGA + 0.5 && (
          <group position={add(K5, [0.35, 1.55 + (u < 0.55 ? u * 0.9 : 0.5), u < 0.55 ? 0.3 + u * 0.4 : 0.1])}>
            <OvoPedra escala={0.8} />
          </group>
        )}
      </>
    );
  }
  if (depois) {
    const protege = s > T_ABRE - 0.1 && s < T_ABRE + 1.0;
    return <Ator k="kai" p={K5} r={PI} pose={protege ? { bracoD: -2.3, bracoDz: -0.5, bracoE: -0.3, cabecaX: 0.2 } : { bracoE: -0.25, bracoD: -0.25, cabecaX: -0.45 }} e={{ olhos: protege ? "fechado" : "bolinha", boca: "o", sob: "alta" }} s={s} />;
  }
  return (
    <>
      <Ator k="kai" p={K5} r={PI} pose={{ ...BRACOS_OVO, cabecaX: -0.3 }} e={{ olhos: "bolinha", boca: "o", sob: "alta" }} s={s} />
      <group position={colo(K5, PI, 0.8)}>
        <OvoPedra escala={0.8} veios={0} />
      </group>
    </>
  );
};
const mundo = (s: number, p: Partial<MundoProps> = {}) => <Mundo s={s} {...p} />;
const HK5 = cabeca(K5, "kai");

// ================= n05: a aurora vermelha =================
const B01 = plano(52.8, "noite-aurora", (s) => mundo(s), (s) => vai(s, 52.8, 54.0, [5, 13, 24], [3.5, 11, 20], [0, 4, -12], [0, 5, -16], 64, 60, -0.06, -0.02, 0.02));
const B02 = plano(54.0, "aurora-vermelha", (s) => mundo(s), (s) => vai(s, 54.0, 55.3, [2.1, 0.5, 6.8], [2.0, 0.45, 6.3], [0.5, 6, -12], [0.5, 9, -16], 78, 74, 0.1, 0.05, 0.01));
const B03 = plano(55.3, "lago", (s) => mundo(s), (s) => vai(s, 55.3, 56.3, add(K5, [1.5, 2.0, 3.6]), add(K5, [1.2, 1.8, 2.9]), [-7, 1.2, -30], [-6.4, 1.2, -32], 60, 56, 0, 0, 0.01));
const B04 = plano(
  56.3,
  "racha",
  (s) => mundo(s),
  (s) => {
    const u = smooth(56.3, 58.0, s);
    return { pos: add([lerp(1.5, -1.0, u), 0.6, lerp(-10, -30, u)], mao(s, 0.04)), look: [lerp(0, 0, u), 0, lerp(-20, -42, u)], fov: 74, roll: 0.06 };
  },
  { mb: 1 }
);
const B05 = plano(58.0, "explode", (s) => mundo(s), (s) => ({ ...vai(s, 58.0, 59.45, [3, 2.2, -8], [4, 2.8, -6.5], [0, 2, -26], [0, 6, -26], 64, 70, 0, 0.05, 0.06) }));
const B06 = plano(59.45, "gigante-sobe", (s) => mundo(s), (s) => vai(s, 59.45, 60.85, [1.2, 0.35, -6.8], [1.0, 0.3, -7.2], [0, 6, -24], [0, 14, -24], 80, 76, -0.08, -0.03, 0.05));
const B07 = plano(60.85, "sobe-corpo", (s) => mundo(s), (s) => vai(s, 60.85, 62.75, [3.4, 2.2, -5.5], [2.6, 5, -5.5], [0, 3.5, -26], [0, 13.6, -25], 64, 62, 0.06, 0.02, 0.02));
const B08 = plano(62.75, "olhos-fogo", (s) => mundo(s), (s) => vai(s, 62.75, 64.45, add(cabecaGig(62.75), [3.6, -2.2, 19]), add(cabecaGig(64.45), [2.2, -1.2, 13.5]), cabecaGig(62.75, [0, 0, 0.6]), cabecaGig(64.45, [0, 0, 0.6]), 46, 42, 0.05, 0.03, 0.01));
const B09 = plano(64.45, "sopro", (s) => mundo(s), (s) => vai(s, 64.45, 65.85, add(K5, [1.3, 0.5, 1.6]), add(K5, [1.1, 0.45, 1.2]), cabecaGig(64.45, [0, -0.9, 0]), cabecaGig(65.85, [0, -1.6, 0]), 72, 68, -0.06, -0.02, 0.03));
const B10 = plano(65.85, "vila-congela", (s) => mundo(s), (s) => vai(s, 65.85, 67.6, [-10, 14, 18], [-8, 11, 15], [0, 0, -4], [0, 0, -8], 64, 60, 0.05, 0.02, 0.03));
const B11 = plano(67.6, "urso-congelado", (s) => mundo(s), (s) => vai(s, 67.6, 69.35, add(URSO_V, [0.9, 0.9, -2.4]), add(URSO_V, [0.6, 0.85, -1.9]), add(URSO_V, [-0.4, 0.9, 0.3]), add(URSO_V, [-0.4, 0.85, 0.3]), 54, 50, 0, 0, 0.004));
const B12 = plano(69.35, "lobo-congelado", (s) => mundo(s), (s) => vai(s, 69.35, 71.1, add(LOBO_V, [-1.2, 1.2, -2.8]), add(LOBO_V, [-1.0, 1.1, -2.3]), add(LOBO_V, [0, 1.1, -0.3]), add(LOBO_V, [0, 1.15, -0.3]), 56, 52, 0, 0, 0.004));
const B13 = plano(71.1, "morsa-olha", (s) => mundo(s), (s) => snap(s, 71.1, add(MORSA_V, [0, 1.0, 0]), [0.55, 0.2, -0.9], 3.6, 2.3, 46, 0.006));
const B14 = plano(72.25, "morsa-foge", (s) => mundo(s), (s) => ({ pos: add([9, 1.0, 4.0], mao(s, 0.02)), look: add(MORSA_V, [smooth(T_FUGIU - 0.1, T_FUGIU + 1.4, s) * 22, 0.6, smooth(T_FUGIU - 0.1, T_FUGIU + 1.4, s) * 3.3]), fov: 62 }), { mb: 1 });

// ================= n06: só sobrou eu =================
const B15 = plano(72.9, "so-eu", (s) => mundo(s), (s) => ({ pos: add([Math.sin(s * 0.3) * 1.5, 8, -5.5 + Math.cos(s * 0.3) * 1.5], mao(s, 0.02)), look: add(K5, [0, 0, 0]), fov: 58, roll: s * 0.15 }));
const B16 = plano(73.95, "minha-pedra", (s) => mundo(s), (s) => vai(s, 73.95, 75.0, add(colo(K5, PI, 0.8), [0.35, 0.45, -1.2]), add(colo(K5, PI, 0.8), [0.3, 0.42, -1.0]), add(colo(K5, PI, 0.8), [0, 0.3, 0]), add(colo(K5, PI, 0.8), [0, 0.35, 0]), 50, 46));
const B17 = plano(75.0, "gigante-ri", (s) => mundo(s), (s) => vai(s, 75.0, 76.5, add(HK5, [-0.5, -0.4, 1.4]), add(HK5, [-0.6, -0.5, 1.1]), cabecaGig(75.0, [0, 0.3, 0]), cabecaGig(76.5, [0, 0.3, 0]), 66, 62, 0.08, 0.04, 0.01));
const B18 = plano(
  76.5,
  "sem-fera",
  (s) =>
    mundo(s, {
      kai: (
        <>
          <Ator k="kai" p={K5} r={-0.9} pose={{ ...BRACOS_OVO }} e={{ olhos: "baixo", boca: "fechadaTriste", sob: "triste" }} s={s} />
          <group position={colo(K5, -0.9, 0.8)}>
            <OvoPedra escala={0.8} />
          </group>
        </>
      ),
    }),
  (s) => vai(s, 76.5, 77.65, add(K5, [0.9, 1.7, -1.4]), add(K5, [0.75, 1.65, -1.2]), add(URSO_V, [0, 0.6, 0]), add(URSO_V, [0, 0.6, 0]), 56, 52)
);
const B19 = plano(
  77.65,
  "sem-arma",
  (s) =>
    mundo(s, {
      kai: (
        <>
          <Ator k="kai" p={K5} r={PI} pose={{ bracoD: -1.3, bracoE: -0.8, bracoEz: -0.3, cabecaX: 0.35 }} e={{ olhos: "baixo", boca: "tremida", sob: "triste" }} s={s} />
          <group position={colo(K5, PI, 0.8, 0.62, 0.34)}>
            <OvoPedra escala={0.8} />
          </group>
        </>
      ),
    }),
  (s) => snap(s, 77.65, add(HK5, [0, -0.25, 0]), [0.3, 0.25, -1], 2.4, 1.5, 46)
);
const B20 = plano(78.65, "nada-gigante", (s) => mundo(s), (s) => vai(s, 78.65, 79.7, add(K5, [0.8, 0.25, 2.5]), add(K5, [0.7, 0.25, 2.9]), [0, 7, -16], [0, 8, -16], 80, 82, 0, 0, 0.01));
const B21 = plano(
  79.7,
  "decide",
  (s) =>
    mundo(s, {
      kai: (
        <>
          <Ator k="kai" p={K5} r={PI} pose={{ ...BRACOS_OVO, cabecaX: -0.35 }} e={{ olhos: "determinado", boca: "reta", sob: "brava" }} s={s} />
          <group position={colo(K5, PI, 0.8)}>
            <OvoPedra escala={0.8} />
          </group>
        </>
      ),
    }),
  (s) => vai(s, 79.7, 81.85, add(HK5, [0.6, -0.15, -2.4]), add(HK5, [0.25, -0.05, -1.25]), add(HK5, [0, 0.05, 0]), add(HK5, [0, 0.05, 0]), 46, 42, 0.03, 0, 0.004)
);
const B22 = plano(81.85, "joga", (s) => mundo(s), (s) => vai(s, 81.85, 82.9, add(K5, [1.5, 1.5, 3.3]), add(K5, [1.2, 1.4, 3.0]), add(K5, [0.1, 2.4, -3]), add(K5, [0, 4.4, -6]), 66, 68, -0.06, -0.03, 0.02));
const B23 = plano(82.9, "ovo-voa", (s) => mundo(s), (s) => ({ pos: add(posOvo(s), [3.0, -1.2, 6.5]), look: add(posOvo(s), [-0.2, 1.0, -4]), fov: 58, roll: -0.1 }), { mb: 1 });

// ================= n07: o ovo choca =================
const B24 = plano(83.75, "nao-quebrou", (s) => mundo(s), (s) => vai(s, 83.75, 85.1, add(OVO_AR, [4.4, -1.0, 8.6]), add(OVO_AR, [3.4, -0.8, 7.2]), add(OVO_AR, [-0.2, 1.0, -2]), add(OVO_AR, [-0.2, 1.1, -2]), 60, 56, 0.04, 0.02, 0.008));
const B25 = plano(85.1, "parou-ar", (s) => mundo(s), (s) => orb(s, 85.1, 86.15, OVO_AR, 0.5, -0.1, 4.68, 0.3, 44));
const B26 = plano(86.15, "brilha", (s) => mundo(s), (s) => vai(s, 86.15, 87.4, add(OVO_AR, [0.72, 0.18, 3.42]), add(OVO_AR, [0.54, 0.09, 2.7]), add(OVO_AR, [0.0, -0.09, 0.0]), add(OVO_AR, [0.0, -0.09, 0.0]), 46, 42, 0, 0, 0.004));
const B27 = plano(87.4, "racha-1", (s) => mundo(s), (s) => snap(s, 87.4, add(OVO_AR, [0.0, -0.09, 0.0]), [0.5, 0.1, 1], 3.6, 2.07, 40, 0.004));
const B28 = plano(88.6, "racha-2", (s) => mundo(s), (s) => snap(s, 88.6, add(OVO_AR, [0.0, -0.09, 0.0]), [-0.6, -0.1, 1], 3.24, 1.89, 40, 0.008));
const B29 = plano(89.4, "racha-mil", (s) => mundo(s), (s) => snap(s, 89.4, add(OVO_AR, [0.0, -0.09, 0.0]), [0.1, 0.3, 1], 2.88, 1.71, 42, 0.02));
const B30 = plano(90.0, "explosao", (s) => mundo(s), (s) => vai(s, 90.0, 91.4, add(K5, [1.7, 0.8, 3.0]), add(K5, [1.9, 0.7, 3.6]), add(K5, [0.1, 5.4, -6]), add(K5, [0.1, 5.6, -6]), 74, 78, 0, 0.06, 0.05));
const B31 = plano(91.4, "passarinho", (s) => mundo(s), (s) => vai(s, 91.4, 92.3, add(OVO_AR, [0.9, 0.18, 4.32]), add(OVO_AR, [0.72, 0.09, 3.6]), add(OVO_AR, [0.0, -0.09, 0.0]), add(OVO_AR, [0.0, -0.09, 0.0]), 46, 42));
const B32 = plano(
  92.3,
  "kai-galinha",
  (s) =>
    mundo(s, {
      kai: <Ator k="kai" p={K5} r={PI} pose={{ bracoE: -0.1, bracoD: -0.1, cabecaX: -0.4 }} e={{ olhos: "semi", boca: "reta", sob: "normal" }} s={s} />,
    }),
  (s) => vai(s, 92.3, 93.8, add(HK5, [0.3, 0.05, -1.4]), add(HK5, [0.25, 0.05, -1.25]), add(HK5, [0, 0.05, 0]), add(HK5, [0, 0.05, 0]), 44, 42, 0, 0, 0.003)
);
const B33 = plano(93.8, "sono", (s) => mundo(s), (s) => vai(s, 93.8, 95.0, add(OVO_AR, [0.8, 0.6, 4.2]), add(OVO_AR, [0.6, 0.5, 3.5]), add(OVO_AR, [0, 0.32, 0]), add(OVO_AR, [0, 0.35, 0]), 42, 40));
const B34 = plano(95.0, "gargalha", (s) => mundo(s), (s) => vai(s, 95.0, 96.35, add(cabecaGig(95.0, [0, 0, 0]), [7, -5, 25]), add(cabecaGig(96.35, [0, 0, 0]), [5.5, -4.5, 21]), cabecaGig(95.0, [0, 0.3, 0]), cabecaGig(96.35, [0, 0.3, 0]), 50, 46, 0.12, 0.08, 0.03));
const B35 = plano(96.35, "montanha-treme", (s) => mundo(s), (s) => ({ ...vai(s, 96.35, 98.4, [6, 4, 10], [5, 4.5, 9], [0, 10, -60], [0, 12, -60], 58, 56, 0, 0, 0.25 * (1 - smooth(97.6, 98.3, s))) }));

// ================= n08: a fênix =================
const B36 = plano(98.4, "abre-bico", (s) => mundo(s), (s) => vai(s, 98.4, 100.35, add(OVO_AR, [0.9, 0.3, 4.6]), add(OVO_AR, [0.7, 0.4, 3.6]), add(OVO_AR, [0, 0.32, 0]), add(OVO_AR, [0, 0.36, 0]), 42, 40, 0, 0, 0.003));
const B37 = plano(100.35, "engole", (s) => mundo(s), (s) => vai(s, 100.35, 101.75, add(OVO_AR, [6, -4, 14]), add(OVO_AR, [5, -3.5, 12]), add(OVO_AR, [0, 3, -6]), add(OVO_AR, [0, 1, -2]), 70, 64, 0.06, 0, 0.02));
const B38 = plano(101.75, "inteira", (s) => mundo(s), (s) => snap(s, 101.75, add(OVO_AR, [0, 0.3, 0]), [0.3, 0.05, 1], 5.5, 3.8, 42, 0.006));
const B39 = plano(102.6, "ceu-escuro", (s) => mundo(s), (s) => vai(s, 102.6, 104.15, [-8, 2.5, 8], [-7, 2.8, 7], [0, 8, -20], [0, 10, -20], 70, 66, 0, 0, 0.01));
const B40 = plano(104.15, "cresce", (s) => mundo(s), (s) => vai(s, 104.15, 105.55, add(OVO_AR, [2.04, -0.85, 8.5]), add(OVO_AR, [3.4, -2.04, 15.3]), add(OVO_AR, [0.0, 0.34, 0.0]), add(OVO_AR, [0.0, 1.36, 0.0]), 50, 54, 0, 0, 0.02));
const B41 = plano(105.55, "casa", (s) => mundo(s), (s) => vai(s, 105.55, 107.05, [-9.5, 1.5, 5.5], [-9.0, 1.6, 4.8], add(posFenix(105.55), [-3, -2, 0]), add(posFenix(107.05), [-3, -2, 0]), 62, 60, 0, 0, 0.01));
const B42 = plano(107.05, "montanha", (s) => mundo(s), (s) => vai(s, 107.05, 108.65, [1.5, 1.0, 8.5], [1.2, 0.9, 9.5], [0, 12, -14], [0, 17, -18], 80, 84, 0, 0, 0.02));
const B43 = plano(108.65, "fenix-heroi", (s) => mundo(s), (s) => vai(s, 108.65, 110.2, add(posFenix(109.5), [9, -10, 38]), add(posFenix(109.5), [4, -7, 28]), add(posFenix(109.5), [0, -1, 0]), add(posFenix(109.5), [0, 0, 0]), 62, 58, -0.1, 0, 0.02));
const B44 = plano(110.2, "asas-luz", (s) => mundo(s), (s) => orb(s, 110.2, 111.95, add(posFenix(110.2), [10, 4, 0]), 0.4, 0.9, 22, 4, 56));
const B45 = plano(111.95, "bate-asas", (s) => mundo(s), (s) => vai(s, 111.95, 113.9, add(posFenix(112.5), [11, -5, 40]), add(posFenix(112.5), [8, -4, 34]), add(posFenix(112.5), [0, -2, 0]), add(posFenix(112.5), [0, -2, 0]), 62, 66, 0, 0.05, 0.02 + 0.3 * smooth(T_BATE + 0.2, T_BATE + 0.5, s) * (1 - smooth(T_BATE + 0.8, T_BATE + 1.6, s))));
const B46 = plano(113.9, "vira-neve", (s) => mundo(s, { sem: ["fenix"] }), (s) => vai(s, 113.9, 115.65, [-9, 4.5, -7.5], [-8, 5.5, -8.5], cabecaGig(113.9, [0, -1.2, 0]), cabecaGig(113.9, [0, -1.8, 0]), 76, 74, 0, 0, 0.02));
const B47 = plano(115.65, "descongela", (s) => mundo(s), (s) => vai(s, 115.65, 117.0, add(TITO_V, [0, 4.6, 4.2]), add(TITO_V, [0, 4.2, 3.8]), add(TITO_V, [0.4, 0.8, -0.3]), add(TITO_V, [0.4, 0.9, -0.3]), 62, 58, 0, 0, 0.01));
const B48 = plano(117.0, "feras-livres", (s) => mundo(s, { sem: ["fenix"] }), (s) => vai(s, 117.0, 118.45, add(LOBO_V, [-1.7, 0.75, -3.9]), add(LOBO_V, [-1.4, 0.7, -3.3]), add(LOBO_V, [-0.45, 1.15, 0]), add(LOBO_V, [-0.4, 1.25, 0]), 58, 54, 0.06, 0.02, 0.01));

// ================= n09: o Menino da Fênix =================
const KH: V3 = [0, 0, 3.6];
const FEN_H: V3 = [0, 6.6, -3.4];
const Vitoria: React.FC<{ s: number; ajoelha?: number; baixa?: number; kaiE?: Partial<Expr>; kaiP?: Pose; kai?: React.ReactNode }> = ({ s, ajoelha = 0, baixa = 0, kaiE, kaiP, kai }) => (
  <>
    <Luzes pal={PAL_NOITE} alvo={[0, 0, 3]} tam={22} />
    <Chao />
    <Montanhas />
    <Vila t={s} janela={2.4} tochas={1.4} semTotem />
    <Lago t={s} />
    <Aurora t={s} forca={1} centro={[0, 0, -30]} />
    <Neve c={[0, 0, 3]} tam={[30, 14, 30]} t={s} n={800} op={0.8} />
    <Brasas c={[0, 2, -3]} tam={[16, 10, 10]} t={s} n={140} cor="#9ff6ff" />
    <group position={FEN_H} scale={5.6}>
      <Fenix t={s} bate={0.85 + Math.sin(s * 1.6) * 0.25} brilho={1.1} escala={5.6} />
    </group>
    {kai ?? <Ator k="kai" p={KH} r={0} pose={{ bracoE: -0.15, bracoD: -0.15, ...kaiP }} e={{ olhos: "determinado", boca: "sorriso", sob: "normal", ...kaiE }} s={s} />}
    {chefe(s, [-2.6, -0.25 * ajoelha, 5.8], PI + 0.35, { tronco: 0.95 * ajoelha, cabecaX: 0.35 * ajoelha, pernaE: -1.1 * ajoelha, pernaD: 0.35 * ajoelha, bracoE: -0.5, bracoD: -0.9 * ajoelha }, { olhos: ajoelha > 0.5 ? "fechado" : "normal", boca: "sorriso", sob: "normal" })}
    {/* luz quente de tocha no rosto do Kai */}
    <pointLight position={add(KH, [1.3, 2.3, 2.6])} color="#ffd2a0" intensity={16} distance={9} decay={2} />
    {/* feras em fila baixando a cabeça */}
    <group position={[0.78, 0, 7.9]} rotation={[0.25 * baixa, PI - 0.35, 0]}>
      <Lobo uiva={-0.7 * baixa} brilho={1.2} />
    </group>
    <group position={[-0.62, 0, 7.7]} rotation={[0.3 * baixa, PI + 0.3, 0]}>
      <Ursinho cabeca={0.6 * baixa} />
    </group>
    <group position={[0.2, 0, 9.2]} rotation={[0.2 * baixa, PI - 0.1, 0]}>
      <Morsa olhos={0.6 * baixa} />
    </group>
    {[
      ["tito", [-0.9, 0, 10.4]],
      ["lina", [1.0, 0, 10.6]],
      ["bento", [2.4, 0, 11.2]],
      ["aldeao0", [-2.6, 0, 10.2]],
      ["aldeao1", [-4.2, 0, 8.8]],
      ["aldeao2", [4.6, 0, 11.4]],
      ["aldeao3", [-1.4, 0, 12.0]],
    ].map(([k, p], i) => (
      <Ator key={k as string} k={k as string} p={p as V3} r={PI + (i % 2 ? 0.2 : -0.2)} pose={{ tronco: 0.5 * baixa, cabecaX: 0.3 * baixa, bracoE: -0.3, bracoD: -0.3 }} e={{ olhos: "feliz", boca: "sorriso", sob: "alta" }} s={s} />
    ))}
  </>
);
const HKH = cabeca(KH, "kai");
const B49 = plano(118.45, "naquela-noite", (s) => <Vitoria s={s} />, (s) => vai(s, 118.45, 119.55, [-2.4, 8.6, 13], [-1.6, 7.4, 11.4], [0, 5.4, 0], [0, 5.6, 0], 70, 66, 0.04, 0.02, 0.02));
const B50 = plano(119.55, "chefe-ajoelha", (s) => <Vitoria s={s} ajoelha={smooth(120.2, 120.9, s)} />, (s) => vai(s, 119.55, 121.2, [-5.4, 1.1, 3.8], [-5.2, 1.0, 4.1], [-2.6, 0.85, 5.8], [-2.6, 0.7, 5.8], 54, 50, 0, 0, 0.004));
const B51 = plano(121.2, "feras-baixam", (s) => <Vitoria s={s} ajoelha={1} baixa={smooth(121.5, 122.3, s)} />, (s) => vai(s, 121.2, 123.4, [0.25, 1.35, 4.3], [0.15, 1.2, 4.9], [0, 0.65, 8.0], [0, 0.6, 8.0], 66, 62, 0, 0, 0.004));
const B52 = plano(123.4, "menino-pedra", (s) => <Vitoria s={s} ajoelha={1} baixa={1} kaiE={{ olhos: "normal", boca: "reta" }} />, (s) => vai(s, 123.4, 124.7, add(HKH, [0.4, -0.5, 2.6]), add(HKH, [0.3, -0.4, 2.0]), add(HKH, [0, -0.2, 0]), add(HKH, [0, -0.15, 0]), 50, 46));
const B53 = plano(124.7, "menino-fenix", (s) => <Vitoria s={s} ajoelha={1} baixa={1} kaiP={{ bracoD: -2.9, bracoDz: 0.2 }} kaiE={{ olhos: "feliz", boca: "aberta", sob: "alta" }} />, (s) => vai(s, 124.7, 126.4, add(KH, [0.6, 0.25, 3.4]), add(KH, [0.5, 0.2, 2.8]), add(KH, [0, 2.5, -1]), add(KH, [0, 3.2, -2]), 76, 72, -0.06, -0.03, 0.01));
// cascas e mapa
const KJ: V3 = [0, -0.41, 3.6];
const kaiJunta = (s: number, olha = 0) => (
  <>
    <Ator k="kai" p={KJ} r={0} pose={{ pernaE: -PI / 2, pernaD: -PI / 2, tronco: 0.25 - olha * 0.2, cabecaX: 0.12 - olha * 0.2, bracoD: -1.2 - olha * 0.3, bracoE: -1.0 }} e={{ olhos: olha > 0.5 ? "bolinha" : "normal", boca: olha > 0.5 ? "o" : "reta", sob: olha > 0.5 ? "alta" : "normal" }} s={s} />
    {[
      [0.4, 0.03, 4.0, 0.3],
      [-0.3, 0.03, 4.2, 2.1],
      [0.1, 0.03, 4.5, 4.0],
      [0.6, 0.03, 4.4, 1.0],
    ].map(([x, y, z, r], i) => (
      <mesh key={i} position={[x, y, z]} rotation={[-Math.PI / 2 + 0.3, 0, r]} material={M("#7a7c84", 0.95)} castShadow>
        <sphereGeometry args={[0.16, 10, 8, 0, 1.6, 0, 1.2]} />
      </mesh>
    ))}
  </>
);
const B54 = plano(126.4, "junta-casca", (s) => <Vitoria s={s} ajoelha={1} baixa={0.4} kai={kaiJunta(s)} />, (s) => vai(s, 126.4, 129.1, add(KJ, [0.7, 0.5, 2.3]), add(KJ, [0.6, 0.45, 2.0]), add(KJ, [0, 0.85, 0.4]), add(KJ, [0, 0.82, 0.4]), 54, 50, 0, 0, 0.004));
const CASCA_P: V3 = add(KJ, [0.12, 1.05, 0.55]);
const B55 = plano(
  129.1,
  "desenho",
  (s) => (
    <Vitoria
      s={s}
      ajoelha={1}
      baixa={0.4}
      kai={
        <>
          {kaiJunta(s, 1)}
          <group position={CASCA_P} rotation={[0.15, lerp(PI, 0, smoother(129.2, 130.0, s)), 0]} scale={0.7}>
            <CascaMapa brilho={smooth(129.6, 130.4, s)} />
          </group>
        </>
      }
    />
  ),
  (s) => vai(s, 129.1, 131.0, add(CASCA_P, [0.3, 0.25, 1.4]), add(CASCA_P, [0.25, 0.2, 1.1]), add(CASCA_P, [0, -0.15, 0]), add(CASCA_P, [0, -0.1, 0]), 50, 46, 0, 0, 0.003)
);
const mapaClose = (s: number) => (
  <>
    <color attach="background" args={["#05060c"]} />
    <ambientLight intensity={0.3} />
    <group position={[0, 0, 0]}>
      <CascaMapa brilho={1} />
    </group>
  </>
);
const B56 = plano(131.0, "mapa", (s) => mapaClose(s), (s) => vai(s, 131.0, 131.8, [0, 0.0, 1.15], [0, 0.0, 1.0], [0, 0.0, 0], [0, 0.0, 0], 46, 44, 0, 0, 0.002), { grade: { bloom: 1.4 } });
const B57 = plano(131.8, "outro-ovo", (s) => mapaClose(s), (s) => vai(s, 131.8, 133.1, [0, -0.05, 0.95], [0, -0.12, 0.6], [0, -0.08, 0], [0, -0.14, 0], 42, 38, 0, 0, 0.002), { grade: { bloom: 1.4 } });
// mergulho: da praça até a caverna embaixo da vila
const CAV: V3 = [0, -30, 4];
const B58 = plano(
  133.1,
  "mergulho",
  (s) => (
    <>
      <Vitoria s={s} ajoelha={1} baixa={0.4} kai={kaiJunta(s, 1)} />
      <group position={CAV}>
        <Caverna />
        <OvoVermelho racha={0} olho={0} t={s} />
        <pointLight position={[1.5, 6, 3.5]} color="#ff5a3a" intensity={130} distance={22} decay={1.6} />
      </group>
    </>
  ),
  (s) => {
    const u = smoother(133.1, 134.45, s);
    return { pos: [0.3, lerp(6, -25.5, u), lerp(4.5, 7.5, u)], look: [0, lerp(0, -29, u), lerp(3.5, 4, u)], fov: lerp(70, 64, u), roll: u * 0.6 };
  },
  { mb: 1 }
);
const B59 = plano(
  134.45,
  "olho-vermelho",
  (s) => (
    <>
      <color attach="background" args={["#020102"]} />
      <ambientLight intensity={0.15} color="#ff6a6a" />
      <group position={CAV}>
        <Caverna />
        <OvoVermelho racha={smooth(134.6, 135.2, s)} olho={smooth(135.3, 135.7, s)} t={s} />
      </group>
    </>
  ),
  (s) => vai(s, 134.45, 136.2, add(CAV, [0.4, 1.4, 5.5]), add(CAV, [0.2, 1.45, 3.4]), add(CAV, [0, 1.4, 0]), add(CAV, [0, 1.45, 0]), 48, 44, 0, 0, 0.004 + 0.02 * smooth(135.3, 135.6, s)),
  { grade: { contraste: 0.1 } }
);

// ================= n10: CTA =================
const kaiCTA = (s: number, aponta: number) => (
  <>
    <Ator
      k="kai"
      p={KH}
      r={0}
      pose={{ bracoD: lerp(-0.2, -1.6, aponta), bracoDz: lerp(0, -0.25, aponta), bracoE: -0.15 }}
      e={{ olhos: aponta > 0.5 ? "feliz" : "normal", boca: fala(s, ["n10"], "sorriso"), sob: "alta" }}
      s={s}
    />
    <group position={add(KH, [-0.42, 0.75, 0.3])} rotation={[0.4, PI, 0.3]} scale={0.6}>
      <CascaMapa brilho={0.6} />
    </group>
  </>
);
const B60 = plano(136.2, "e-voce", (s) => <Vitoria s={s} ajoelha={1} baixa={0} kai={kaiCTA(s, 0)} />, (s) => vai(s, 136.2, 139.0, add(HKH, [0.25, -0.15, 2.4]), add(HKH, [0.15, -0.1, 1.55]), add(HKH, [0, -0.2, 0]), add(HKH, [0, -0.1, 0]), 50, 46, 0, 0, 0.004));
const B61 = plano(139.0, "o-que-sairia", (s) => <Vitoria s={s} ajoelha={1} baixa={0} kai={kaiCTA(s, 0)} />, (s) => vai(s, 139.0, 140.7, add(KH, [0.8, 0.6, 4.4]), add(KH, [0.6, 0.7, 3.8]), add(KH, [0, 2.6, -2]), add(KH, [0, 2.8, -2]), 72, 70, 0, 0, 0.004));
const B62 = plano(140.7, "segue-comenta", (s) => <Vitoria s={s} ajoelha={1} baixa={0} kai={kaiCTA(s, smooth(140.75, 141.05, s))} />, (s) => snap(s, 140.7, add(HKH, [0.1, -0.3, 0]), [0.1, 0.05, 1], 3.2, 2.0, 48, 0.006));

export const PLANOS_B: Plano[] = [
  B01, B02, B03, B04, B05, B06, B07, B08, B09, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31,
  B32, B33, B34, B35, B36, B37, B38, B39, B40, B41, B42, B43, B44, B45, B46, B47, B48, B49, B50, B51, B52, B53, B54, B55, B56, B57, B58, B59, B60, B61, B62,
];
void [Fenix, Passarinho, Brasas, PAL_ESCURO];
export type { CamF };
