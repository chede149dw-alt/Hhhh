// Planos do filme 4, parte A (0 – 52,8 s): o dia dos ovos, o ovo que não choca, o Menino da Pedra.
import React from "react";
import { Plano, CamF, W, Ator, andar, cabeca, clamp, lerp, smooth, smoother, mix3, V3, fala, Pose, Expr } from "./kit4";
import { PI, sec, vai, snap, pop, Choca, add, mao } from "./cams4";
import { Luzes, Neve, Brasas, Fogueira, Tocha, Chao, Montanhas, Vila, Lago, Ninho, PAL_TARDE, PAL_NOITE, LAGO } from "./gelo";
import { Ursinho, Lobo, Morsa, OvoPedra, OvoCristal, M } from "./feras";
import { Notas, Quarto, Edredom, Vara, Linha, BuracoGelo, Chapeuzinho } from "./fx4";
import { Faiscas, Raio } from "../heroi/fx";

// ---------------- cenas base ----------------
export const CenaNinho: React.FC<{ s: number; noite?: boolean; runas?: number; children?: React.ReactNode; semOvos?: boolean }> = ({ s, noite, runas = 1, children, semOvos }) => (
  <>
    <Luzes pal={noite ? PAL_NOITE : PAL_TARDE} alvo={[0, 0, 0]} tam={14} />
    <group position={[0, -34, 0]}>
      <Chao />
      <Montanhas />
    </group>
    <Ninho t={s} runas={runas} semOvos={semOvos} />
    {!noite && <Brasas c={[0, 0, 0]} tam={[16, 7, 16]} t={s} n={170} />}
    <Neve c={[0, 0, 0]} tam={[18, 10, 18]} t={s} n={noite ? 900 : 500} op={0.75} />
    {children}
  </>
);
export const CenaVila: React.FC<{ s: number; noite?: boolean; children?: React.ReactNode; racha?: number; buraco?: number; janela?: number; brasas?: boolean }> = ({ s, noite, children, racha = 0, buraco = 0, janela, brasas = true }) => (
  <>
    <Luzes pal={noite ? PAL_NOITE : PAL_TARDE} alvo={[0, 0, 0]} tam={28} />
    <Chao />
    <Montanhas />
    <Vila t={s} janela={janela ?? (noite ? 2.2 : 1.1)} tochas={noite ? 1.4 : 0.8} />
    <Lago t={s} racha={racha} buraco={buraco} />
    <Neve c={[0, 0, 0]} tam={[30, 14, 30]} t={s} n={900} op={0.85} />
    {!noite && brasas && <Brasas c={[0, 0, 0]} tam={[24, 8, 24]} t={s} n={120} />}
    {children}
  </>
);

// ---------------- posições no ninho ----------------
const KAI: V3 = [0, 0, 3.6];
const TITO: V3 = [-3.3, 0, 1.5];
const LINA: V3 = [3.2, 0, 1.3];
const BENTO: V3 = [1.0, 0, -2.0];
const OVO_T: V3 = [-2.5, 0, 1.9];
const OVO_L: V3 = [2.4, 0, 1.8];
const OVO_B: V3 = [1.0, 0, -1.15];
export const OVO_K: V3 = [-1.0, 0.3, -1.0];
const T_TITO = W("n01", "chocou");
const T_ESPIRRO = W("n01", "neve") - 0.1;
const T_LINA = W("n01", "saiu");
const T_BENTO = W("n01", "morsa");
const T_SENTA = W("n01", "sentou");
export const fwd = (r: number, d: number): V3 => [Math.sin(r) * d, 0, Math.cos(r) * d];
// posição do ovo nos braços (origem do OvoPedra) para um ator em p virado para r
export const colo = (p: V3, r: number, esc = 1, alt = 0.82, d = 0.42): V3 => add(add(p, fwd(r, d)), [0, alt - 0.3 * esc, 0]);
export const BRACOS_OVO: Pose = { bracoE: -1.05, bracoD: -1.05, bracoEz: -0.32, bracoDz: -0.32 };
// sentado no chão (pernas para a frente): baixa o corpo
export const SENTA: Pose = { pernaE: -PI / 2, pernaD: -PI / 2 };
export const ySenta = (k = "kai") => -0.43 * (k === "kai" ? 0.95 : 1);

// pedestal de pedra do ovo do Kai
const Pedestal: React.FC = () => (
  <mesh position={[OVO_K[0], 0.15, OVO_K[2]]} material={M("#6a7080", 0.9)} castShadow receiveShadow>
    <cylinderGeometry args={[0.5, 0.6, 0.3, 10]} />
  </mesh>
);
const OvoK: React.FC<{ veios?: number }> = ({ veios = 0 }) => (
  <group position={OVO_K}>
    <OvoPedra escala={1.25} veios={veios} />
  </group>
);

// crianças e feras no ninho (estado ao longo do tempo)
const Turma: React.FC<{ s: number; sem?: string[] }> = ({ s, sem = [] }) => {
  const urso = pop(s, T_TITO + 0.05);
  const lobo = pop(s, T_LINA + 0.05);
  const morsa = pop(s, T_BENTO);
  const pula = smoother(T_SENTA, T_SENTA + 0.4, s);
  const espirro = s > T_ESPIRRO - 0.6 && s < T_ESPIRRO ? smooth(T_ESPIRRO - 0.6, T_ESPIRRO - 0.05, s) : 0;
  const neveNaCara = s > T_ESPIRRO + 0.15;
  const bentoCai = smoother(T_SENTA + 0.2, T_SENTA + 0.42, s);
  const bentoOlha = smooth(T_SENTA - 0.1, T_SENTA + 0.15, s);
  return (
    <>
      {!sem.includes("tito") && (
        <Ator
          k="tito"
          p={TITO}
          r={1.1}
          pose={neveNaCara ? { bracoE: -2.4, bracoD: -2.4, bracoEz: 0.4, bracoDz: 0.4 } : { bracoE: s > T_TITO ? -2.6 : -0.6, bracoD: s > T_TITO ? -2.6 : -0.6 }}
          e={{ olhos: neveNaCara ? "fechado" : s > T_TITO ? "feliz" : "bolinha", boca: neveNaCara ? "tremida" : s > T_TITO ? "aberta" : "o", sob: "alta" }}
          s={s}
        />
      )}
      {!sem.includes("tito") && neveNaCara && <NeveRosto p={cabeca(TITO, "tito")} r={1.1} k={0.86} />}
      {!sem.includes("lina") && (
        <Ator
          k="lina"
          p={LINA}
          r={-1.0}
          pose={{ bracoE: s > T_LINA ? -2.7 : -0.5, bracoD: s > T_LINA ? -2.7 : -0.5, bracoEz: s > T_LINA ? 0.3 : 0, bracoDz: s > T_LINA ? 0.3 : 0 }}
          e={{ olhos: s > T_LINA ? "feliz" : "bolinha", boca: s > T_LINA ? "aberta" : "o", sob: "alta" }}
          s={s}
        />
      )}
      {!sem.includes("lina") && s > T_ESPIRRO + 0.25 && <NeveRosto p={cabeca(LINA, "lina")} r={-1.0} k={0.95} />}
      {!sem.includes("bento") && (
        <Ator
          k="bento"
          p={[BENTO[0], -0.67 * bentoCai, BENTO[2]]}
          r={0}
          pose={{ pitch: (PI / 2) * bentoCai, cabecaX: -1.25 * bentoCai - bentoOlha * 0.6 * (1 - bentoCai), bracoE: -0.5 - bentoCai * 2.4, bracoD: -0.5 - bentoCai * 2.4, bracoEz: bentoCai * 0.6, bracoDz: bentoCai * 0.6, tronco: s > T_BENTO && bentoCai < 0.05 ? 0.25 : 0 }}
          e={{ olhos: bentoCai > 0.5 ? (Math.sin(s * 14) > 0 ? "fechado" : "bolinha") : s > T_BENTO ? "bolinha" : "normal", boca: bentoCai > 0.5 ? "tremida" : s > T_BENTO ? "o" : "sorriso", sob: bentoCai > 0.5 ? "triste" : "alta" }}
          s={s}
        />
      )}
      {/* ovos (somem quando chocam) */}
      {!sem.includes("tito") && s < T_TITO && (
        <group position={OVO_T} rotation={[0, 0, s > T_TITO - 0.7 ? Math.sin(s * 50) * 0.08 : 0]}>
          <OvoCristal cor="#7fe8ff" brilho={1 + smooth(T_TITO - 0.7, T_TITO, s) * 2} />
        </group>
      )}
      {!sem.includes("lina") && s < T_LINA && (
        <group position={OVO_L} rotation={[0, 0, s > T_LINA - 0.7 ? Math.sin(s * 50) * 0.08 : 0]}>
          <OvoCristal cor="#b89aff" brilho={1 + smooth(T_LINA - 0.7, T_LINA, s) * 2} />
        </group>
      )}
      {!sem.includes("bento") && s < T_BENTO && (
        <group position={OVO_B} scale={1.3} rotation={[0, 0, s > T_BENTO - 0.6 ? Math.sin(s * 50) * 0.08 : 0]}>
          <OvoCristal cor="#ffe27a" brilho={1 + smooth(T_BENTO - 0.6, T_BENTO, s) * 2} />
        </group>
      )}
      <Choca s={s} t0={T_TITO} p={OVO_T} cor="#7fe8ff" />
      <Choca s={s} t0={T_LINA} p={OVO_L} cor="#b89aff" />
      <Choca s={s} t0={T_BENTO} p={OVO_B} cor="#ffe27a" escala={1.3} />
      {!sem.includes("urso") && urso > 0 && (
        <group position={OVO_T} rotation={[0, -2.0, 0]} scale={urso}>
          <Ursinho espirro={espirro} cabeca={s > T_ESPIRRO && s < T_ESPIRRO + 0.3 ? 0.5 : 0} />
        </group>
      )}
      {s > T_ESPIRRO && s < T_ESPIRRO + 1.6 && <NuvemNeve s={s} t0={T_ESPIRRO} de={add(OVO_T, [-0.15, 0.62, -0.07])} para={add(cabeca(TITO, "tito"), [0.2, 0, 0.1])} />}
      {!sem.includes("lina") && lobo > 0 && (
        <group position={OVO_L} rotation={[0, 0.4, 0]} scale={lobo}>
          <Lobo uiva={s > T_LINA + 0.25 && s < T_LINA + 2.2 ? 1 : 0.15} passo={0} />
          <Faiscas c={[0, 0.9, 0]} u={((s * 1.7) % 1) * 0.9 + 0.05} n={30} raio={1.0} cor="#7fdcff" seed={Math.floor(s * 1.7)} />
          {s > T_LINA + 0.3 && s < T_LINA + 1.38 && <Raio de={[0, 1.4, 0.6]} ate={[Math.sin(s * 9) * 2, 9, -2]} op={0.5 + 0.5 * Math.abs(Math.sin(s * 23))} seed={Math.floor(s * 12)} />}
        </group>
      )}
      {!sem.includes("bento") && morsa > 0 && (
        <group position={[lerp(OVO_B[0], BENTO[0], pula), Math.sin(pula * PI) * 1.5 + pula * 0.25, lerp(OVO_B[2], BENTO[2] - 0.62, pula)]} scale={morsa * 1.15}>
          <Morsa olhos={pula > 0.95 ? 0.85 : 0.35} />
        </group>
      )}
    </>
  );
};
// rosto coberto de neve (bolinhas brancas na frente da cabeça)
const NeveRosto: React.FC<{ p: V3; r: number; k?: number }> = ({ p, r, k = 1 }) => (
  <group position={p} rotation={[0, r, 0]} scale={k}>
    {Array.from({ length: 22 }, (_, i) => (
      <mesh key={i} position={[Math.sin(i * 2.4) * 0.12 * ((i % 5) / 5 + 0.3), Math.cos(i * 1.7) * 0.1 * ((i % 4) / 4 + 0.3), 0.205 + (i % 3) * 0.01]} material={M("#ffffff", 1)}>
        <icosahedronGeometry args={[0.022 + (i % 4) * 0.007, 1]} />
      </mesh>
    ))}
  </group>
);
// bafo de neve do espirro
const NuvemNeve: React.FC<{ s: number; t0: number; de: V3; para: V3 }> = ({ s, t0, de, para }) => {
  const u = clamp((s - t0) / 0.3);
  const p = mix3(de, para, u);
  const op = s > t0 + 1.0 ? 1 - (s - t0 - 1.0) / 0.6 : 1;
  return (
    <group position={p}>
      {Array.from({ length: 16 }, (_, i) => (
        <mesh key={i} position={[Math.sin(i * 2.4) * 0.12 * (0.3 + u), Math.cos(i * 1.7) * 0.1 * (0.3 + u), Math.sin(i) * 0.08]} scale={0.03 + u * 0.035}>
          <icosahedronGeometry args={[1, 1]} />
          <meshStandardMaterial color="#ffffff" transparent opacity={0.9 * op} roughness={1} />
        </mesh>
      ))}
    </group>
  );
};

// ---------------- construtor de planos ----------------
export const plano = (t0: number, nome: string, cena: (s: number) => React.ReactNode, cam: (s: number) => CamF, extra: Partial<Plano> = {}): Plano => ({
  t0,
  nome,
  cena: (f) => cena(sec(t0, f)),
  cam: (f) => cam(sec(t0, f)),
  mb: 2,
  ...extra,
});
const ninho = (s: number, extra?: React.ReactNode, sem?: string[], noite?: boolean, semOvos?: boolean) => (
  <CenaNinho s={s} noite={noite} semOvos={semOvos}>
    <Turma s={s} sem={sem} />
    <Pedestal />
    {extra}
  </CenaNinho>
);
const kaiNinho = (s: number, e: Partial<Expr> = {}, pose: Pose = {}, p: V3 = KAI, r = 0) => <Ator k="kai" p={p} r={r} pose={{ bracoE: -0.3, bracoD: -0.3, ...pose }} e={{ olhos: "feliz", boca: "aberta", sob: "alta", ...e }} s={s} />;
const HK = cabeca(KAI, "kai");

// ================= n01: o dia dos ovos =================
const A01 = plano(
  0,
  "gancho",
  (s) => ninho(s, <>{kaiNinho(s, {}, { bracoE: -2.8, bracoD: -2.8, bracoEz: 0.35, bracoDz: 0.35 })}<OvoK /></>),
  (s) => vai(s, 0, 1.0, [0.4, 0.3, 6.6], [0.25, 0.55, 5.5], [0, 2.0, 3.0], add(HK, [0, -0.1, 0]), 80, 66, 0.1, 0.03)
);
const A02 = plano(1.0, "kai-close", (s) => ninho(s, <>{kaiNinho(s, { olhos: "determinado", boca: "sorriso" }, { bracoD: -1.7, bracoDz: 0.2 })}<OvoK /></>), (s) => snap(s, 1.0, add(HK, [0, -0.05, 0]), [0.25, 0.05, 1], 2.8, 1.45, 42));
const A03 = plano(2.15, "drone-vila", (s) => <CenaVila s={s} />, (s) => vai(s, 2.15, 4.2, [-34, 26, 34], [-15, 15, 26], [0, 0, -6], [0, 2, -12], 70, 62, -0.08, 0.05, 0.03));
const fila: V3[] = [0, 1, 2, 3].map((i) => [20 + i * 1.6, 0, -6 - i * 2.2] as V3);
const A04 = plano(
  4.2,
  "fila-tochas",
  (s) => (
    <CenaVila s={s}>
      {["kai", "tito", "lina", "bento"].map((k, i) => {
        const p: V3 = [fila[i][0] - (s - 4.2) * 0.45, 0, fila[i][2] - (s - 4.2) * 0.9];
        return (
          <Ator
            key={k}
            k={k}
            p={p}
            r={PI + 0.45}
            pose={{ ...andar(s * 7 + i * 1.7, 0.5), bracoD: -1.15 }}
            e={{ olhos: "determinado", boca: "sorriso" }}
            s={s}
            naMao={
              <group rotation={[1.15, 0, 0]} scale={1.15}>
                <group position={[0, -0.75, 0]}>
                  <Tocha t={s + i} luz={i < 2 ? 0.8 : 0} />
                </group>
              </group>
            }
          />
        );
      })}
    </CenaVila>
  ),
  (s) => vai(s, 4.2, 5.4, [15.6, 0.6, 0.4], [15.4, 0.8, -1.0], [21, 1.3, -10], [20.5, 1.5, -12], 64, 60, 0.06, 0.02),
  { mb: 1 }
);
const A05 = plano(
  5.4,
  "montanha-runas",
  (s) => ninho(s, <>{kaiNinho(s, { olhos: "bolinha", boca: "o" }, { bracoE: -0.2, bracoD: -0.2 }, [0.6, 0, 7.4], PI)}<OvoK /></>),
  (s) => vai(s, 5.4, 6.45, [3.0, 7.5, 15.5], [2.2, 6.2, 13.0], [0, 0.4, 0], [0, 0.2, -0.5], 64, 60, 0, 0, 0.015)
);
const KE: V3 = [0.2, 0, 3.4];
const TRIO: { p: V3; cor: string }[] = [
  { p: add(KE, [-0.35, 0, -0.75]), cor: "#ff9ae0" },
  { p: add(KE, [0.15, 0, -0.95]), cor: "#7fe8ff" },
  { p: add(KE, [0.5, 0, -0.6]), cor: "#9affb0" },
];
const A06 = plano(
  6.45,
  "mao-ovos",
  (s) =>
    ninho(
      s,
      <>
        {kaiNinho(s, { olhos: "bolinha", boca: "o" }, { bracoD: -1.25 - smooth(6.45, 7.3, s) * 0.35, bracoE: -0.3, tronco: 0.45 }, KE, PI)}
        {TRIO.map((o, i) => (
          <group key={i} position={o.p}>
            <OvoCristal cor={o.cor} brilho={1.2 + Math.sin(s * 6 + i) * 0.3} />
          </group>
        ))}
        <OvoK />
      </>
    ),
  (s) => vai(s, 6.45, 7.3, add(KE, [0.35, 0.28, -2.0]), add(KE, [0.3, 0.32, -1.75]), add(KE, [0.05, 0.55, -0.4]), add(KE, [0.05, 0.6, -0.4]), 62, 56)
);
const A07 = plano(7.3, "tito-ovo", (s) => ninho(s), (s) => vai(s, 7.3, 8.65, add(OVO_T, [0.9, 0.55, 1.8]), add(OVO_T, [0.7, 0.6, 1.45]), add(OVO_T, [-0.4, 0.55, -0.2]), add(OVO_T, [-0.4, 0.65, -0.2]), 62, 54, 0.08, 0.02));
const A08 = plano(8.65, "ursinho", (s) => ninho(s), (s) => vai(s, 8.65, 9.9, add(OVO_T, [-0.6, 0.45, -1.15]), add(OVO_T, [-0.45, 0.45, -0.95]), add(OVO_T, [0, 0.5, 0]), add(OVO_T, [0, 0.55, 0]), 50, 44, 0, 0, 0.006));
const A09 = plano(9.9, "ursinho-inspira", (s) => ninho(s, undefined, ["tito"]), (s) => snap(s, 9.9, add(OVO_T, [0, 0.62, 0]), [-0.9, 0.12, -0.42], 2.0, 1.25, 40, 0.006));
const A10 = plano(10.75, "espirro-tito", (s) => ninho(s), (s) => vai(s, 10.75, 11.85, add(TITO, [0.5, 1.5, 2.6]), add(TITO, [0.55, 1.45, 2.2]), add(TITO, [0.6, 1.0, 0.1]), add(TITO, [0.4, 1.25, 0.0]), 56, 50, 0, 0, 0.02));
const A11 = plano(11.85, "lina-neve", (s) => ninho(s), (s) => snap(s, 11.85, add(cabeca(LINA, "lina"), [0, -0.1, 0]), [-0.85, 0.05, 0.55], 2.4, 1.3, 42));
const A12 = plano(12.65, "lina-ovo", (s) => ninho(s), (s) => vai(s, 12.65, 13.85, add(OVO_L, [-0.9, 0.5, 2.2]), add(OVO_L, [-0.75, 0.6, 1.8]), add(OVO_L, [0.3, 0.6, -0.3]), add(OVO_L, [0.3, 0.85, -0.3]), 64, 58, -0.08, -0.03));
const A13 = plano(13.85, "lobo-uiva", (s) => ninho(s), (s) => vai(s, 13.85, 14.85, add(OVO_L, [0.35, 0.25, 2.3]), add(OVO_L, [0.3, 0.3, 2.0]), add(OVO_L, [0.2, 1.4, 0.5]), add(OVO_L, [0.2, 1.6, 0.5]), 68, 62, 0.1, 0.05, 0.02));
const A14 = plano(14.85, "bento-ovo", (s) => ninho(s), (s) => vai(s, 14.85, 15.95, add(BENTO, [0.9, 1.0, 3.6]), add(BENTO, [0.7, 0.95, 3.1]), add(BENTO, [0, 0.9, 0.5]), add(BENTO, [0, 0.85, 0.5]), 56, 52));
const A15 = plano(15.95, "morsa", (s) => ninho(s), (s) => snap(s, 15.95, add(OVO_B, [0, 0.9, 0]), [0.25, 0.05, 1], 3.6, 2.4, 48, 0.008));
const A16 = plano(16.8, "morsa-senta", (s) => ninho(s, undefined, ["lina", "tito", "urso"]), (s) => vai(s, 16.8, 18.1, add(BENTO, [2.6, 1.2, 3.4]), add(BENTO, [2.3, 1.1, 3.1]), add(BENTO, [0, 1.0, 0.5]), add(BENTO, [0, 0.7, 0.5]), 58, 55, 0, 0, 0.02));
const A17 = plano(18.1, "bento-esmagado", (s) => ninho(s), (s) => snap(s, 18.1, [BENTO[0], 0.5, BENTO[2] + 0.5], [0.12, 0.12, 1], 2.6, 1.7, 46, 0.008));

// ================= n02: o ovo que não choca =================
const SEM3 = ["tito", "lina", "bento", "urso"];
const KV: V3 = [-1.0, 0, 0.15]; // Kai diante do ovo
const A18 = plano(
  19.55,
  "minha-vez",
  (s) => {
    const p: V3 = [lerp(0, -0.9, smooth(19.55, 20.95, s)), 0, lerp(2.6, 1.2, smooth(19.55, 20.95, s))];
    return ninho(s, <>{kaiNinho(s, { olhos: "determinado", boca: "sorriso", sob: "normal" }, { ...andar(s * 6.5, 0.5) }, p, PI - 0.2)}<OvoK /></>);
  },
  (s) => vai(s, 19.55, 20.95, [-1.2, 0.15, -0.2], [-1.3, 0.2, -0.55], [-0.4, 1.6, 2.6], [-0.8, 1.5, 1.6], 74, 66, 0.05, 0.02),
  { mb: 1 }
);
const A19 = plano(
  20.95,
  "maior-ovo",
  (s) => ninho(s, <>{kaiNinho(s, { olhos: "bolinha", boca: "aberta" }, { bracoE: -1.3, bracoD: -1.3, bracoEz: -0.1, bracoDz: -0.1, tronco: 0.2 }, KV, PI)}<OvoK /></>, SEM3),
  (s) => vai(s, 20.95, 22.1, add(OVO_K, [0.55, -0.05, -1.3]), add(OVO_K, [0.45, 0.05, -1.05]), add(OVO_K, [0, 0.4, 0.2]), add(OVO_K, [0, 0.45, 0.3]), 62, 56)
);
const A20 = plano(
  22.1,
  "ergue-ovo",
  (s) => {
    const u = smoother(22.1, 22.55, s);
    const p = KV;
    const treme = Math.sin(s * 40) * 0.02 * u;
    return ninho(
      s,
      <>
        {kaiNinho(s, { olhos: "fechado", boca: "tremida", sob: "brava" }, { bracoE: lerp(-1.1, -2.9, u), bracoD: lerp(-1.1, -2.9, u), bracoEz: -0.15, bracoDz: -0.15, pernaE: -0.15, pernaD: 0.15 }, p, PI)}
        <group position={add(p, [treme, lerp(0.5, 1.65, u), lerp(-0.45, -0.05, u)])}>
          <OvoPedra escala={1.25} />
        </group>
      </>,
      SEM3
    );
  },
  (s) => vai(s, 22.1, 23.1, add(KV, [0.6, 0.25, -2.6]), add(KV, [0.5, 0.2, -2.3]), add(KV, [0, 1.5, 0]), add(KV, [0, 1.65, 0]), 66, 62, -0.05, -0.02, 0.02)
);
const KS: V3 = [-1.0, ySenta(), 0.0]; // Kai sentado diante do ovo
const kaiSentado = (s: number, e: Partial<Expr>, extra: Pose = {}) => <Ator k="kai" p={KS} r={PI + 0.5} pose={{ ...SENTA, bracoE: -0.6, bracoD: -0.6, ...extra }} e={{ olhos: "normal", boca: "reta", sob: "normal", ...e }} s={s} />;
const A21 = plano(
  23.1,
  "esperei-1",
  (s) => ninho(s, <>{kaiSentado(s, { olhos: "bolinha" })}<OvoK /></>, SEM3, false, true),
  (s) => vai(s, 23.1, 24.0, [-5.4, 0.75, -0.45], [-5.1, 0.75, -0.45], [-0.9, 0.62, -0.45], [-0.9, 0.62, -0.45], 44, 42, 0, 0, 0.004)
);
const A22 = plano(
  24.0,
  "esperei-2",
  (s) =>
    ninho(
      s,
      <>
        {kaiSentado(s, { olhos: "semi", boca: "reta", sob: "triste" }, { cabecaX: 0.15 })}
        <mesh position={add(cabeca(KS, "kai"), [0, 0.42, 0])} scale={[0.32, 0.16, 0.32]} material={M("#ffffff", 1)}>
          <sphereGeometry args={[1, 14, 10]} />
        </mesh>
        <mesh position={add(OVO_K, [0, 0.82, 0])} scale={[0.2, 0.08, 0.2]} material={M("#ffffff", 1)}>
          <sphereGeometry args={[1, 14, 10]} />
        </mesh>
        <OvoK />
      </>,
      SEM3,
      true,
      true
    ),
  (s) => vai(s, 24.0, 25.0, [-5.4, 0.75, -0.45], [-5.1, 0.75, -0.45], [-0.9, 0.62, -0.45], [-0.9, 0.62, -0.45], 44, 42, 0, 0, 0.004)
);
const A23 = plano(25.0, "nada-1", (s) => ninho(s, <>{kaiSentado(s, { olhos: "semi", sob: "triste" })}<OvoK /></>, SEM3, false, true), (s) => snap(s, 25.0, add(OVO_K, [0, 0.42, 0]), [-1, 0.12, 0.25], 2.8, 1.35, 40, 0.004));
const A24 = plano(
  25.6,
  "chacoalhei",
  (s) => {
    const p = KV;
    const sx = Math.sin(s * 55) * 0.16;
    return ninho(
      s,
      <>
        {kaiNinho(s, { olhos: "fechado", boca: "aberta", sob: "brava" }, { ...BRACOS_OVO, bracoEz: -0.32 + sx, bracoDz: -0.32 - sx }, p, PI)}
        <group position={add(colo(p, PI, 1.25), [sx, Math.abs(sx) * 0.4, 0])} rotation={[0, 0, sx * 2]}>
          <OvoPedra escala={1.25} />
        </group>
      </>,
      SEM3
    );
  },
  (s) => snap(s, 25.6, add(cabeca(KV, "kai"), [0, -0.3, 0]), [0.2, 0.05, -1], 2.4, 2.0, 52, 0.05)
);
const FOG: V3 = [0.2, 0, 0.6];
const A25 = plano(
  26.4,
  "fogueira",
  (s) =>
    ninho(
      s,
      <>
        <group position={FOG}>
          <Fogueira t={s} s={0.9} />
        </group>
        <group position={add(FOG, [0, 0.05, 0])}>
          <OvoPedra escala={1.0} />
        </group>
        {kaiNinho(s, { olhos: "determinado", boca: "o", sob: "brava" }, { tronco: 0.45, bracoE: -1.4 + Math.sin(s * 24) * 0.5, bracoD: -1.4 - Math.sin(s * 24) * 0.5, bracoEz: 0.2, bracoDz: 0.2 }, add(FOG, [-1.0, 0, 0.2]), PI / 2 - 0.15)}
      </>,
      SEM3
    ),
  (s) => vai(s, 26.4, 27.6, add(FOG, [1.1, 0.55, 1.9]), add(FOG, [0.9, 0.55, 1.6]), add(FOG, [-0.45, 0.6, 0.1]), add(FOG, [-0.5, 0.65, 0.1]), 58, 54)
);
const KC: V3 = [0, 0, 1.4];
const A26 = plano(
  27.6,
  "cantei",
  (s) => (
    <CenaNinho s={s}>
      <Ator k="kai" p={KC} r={0} pose={{ bracoE: -1.2, bracoD: -1.2, bracoEz: 0.9, bracoDz: 0.9, tronco: -0.12, cabecaX: -0.25 }} e={{ olhos: "fechado", boca: "aberta", sob: "alta" }} s={s} bob={Math.abs(Math.sin(s * 6)) * 0.04} />
      <Notas c={add(cabeca(KC, "kai"), [0, 0.25, 0.1])} t={s} />
      <group position={add(KC, [0.55, 0, 0.6])}>
        <OvoPedra escala={1.25} />
      </group>
      <Ator k="tito" p={[-1.4, 0, -0.9]} r={0.35} pose={{ bracoE: -2.9, bracoD: -2.9, bracoEz: -0.35, bracoDz: -0.35 }} e={{ olhos: "fechado", boca: "tremida", sob: "triste" }} s={s} />
      <Ator k="lina" p={[1.5, 0, -1.1]} r={-0.35} pose={{ bracoE: -2.9, bracoD: -2.9, bracoEz: -0.35, bracoDz: -0.35 }} e={{ olhos: "fechado", boca: "fechadaTriste", sob: "triste" }} s={s} />
      <group position={[-0.6, 0, -0.5]} rotation={[0, 0.3, 0]}>
        <Ursinho />
        <group position={[0, 0.66, 0.04]}>
          {[-1, 1].map((k) => (
            <mesh key={k} position={[k * 0.22, 0.05, 0]} scale={[0.07, 0.07, 0.07]} material={M("#eef6ff", 0.9)}>
              <sphereGeometry args={[1, 10, 8]} />
            </mesh>
          ))}
        </group>
      </group>
    </CenaNinho>
  ),
  (s) => vai(s, 27.6, 28.75, [0.25, 1.15, 4.6], [0.2, 1.2, 4.1], [0, 1.0, 0.2], [0, 1.1, 0.4], 58, 54)
);
const A27 = plano(
  28.75,
  "piada",
  (s) => {
    const ri = s > 29.6;
    return ninho(
      s,
      <>
        {kaiNinho(s, ri ? { olhos: "feliz", boca: "aberta", sob: "alta" } : { olhos: "normal", boca: Math.sin(s * 22) > 0 ? "sorriso" : "aberta", sob: "alta" }, ri ? { tronco: -0.25 + Math.sin(s * 20) * 0.08, bracoD: -0.7, bracoDz: -0.5, bracoE: -0.7, bracoEz: -0.5 } : { bracoD: -1.5, bracoDz: 0.25 + Math.sin(s * 8) * 0.2, bracoE: -0.2 }, KV, PI - 0.5)}
        <OvoK />
      </>,
      SEM3
    );
  },
  (s) => vai(s, 28.75, 30.4, add(KV, [2.0, 1.15, -2.7]), add(KV, [1.75, 1.1, -2.35]), add(KV, [0, 0.9, -0.5]), add(KV, [0, 0.9, -0.5]), 54, 52, 0, 0, 0.004)
);
const A28 = plano(30.4, "nada-2", (s) => ninho(s, <>{kaiNinho(s, { olhos: "baixo", boca: "fechadaTriste", sob: "triste" }, { bracoE: -0.1, bracoD: -0.1 }, KV, PI)}<OvoK /></>, SEM3), (s) => snap(s, 30.4, add(OVO_K, [0, 0.42, 0]), [-0.3, 0.1, -1], 2.4, 1.3, 40, 0.004));

// ================= n03: o chefe =================
const CH: V3 = [-1.0, 0, -1.85];
const Cajado: React.FC = () => (
  <group>
    <mesh position={[0, 0.2, 0]} material={M("#e8dcc8", 0.6)} castShadow>
      <cylinderGeometry args={[0.035, 0.045, 1.9, 6]} />
    </mesh>
    <mesh position={[0, 1.2, 0]} material={M("#f4f0e8", 0.5)} castShadow>
      <sphereGeometry args={[0.11, 10, 8]} />
    </mesh>
    <mesh position={[0, 1.22, 0.06]} material={M("#7fe8ff", 0.1, "#3fb8ff", 2)}>
      <sphereGeometry args={[0.04, 8, 6]} />
    </mesh>
    {[-1, 1].map((k) => (
      <mesh key={k} position={[k * 0.1, 1.05, 0]} rotation={[0, 0, k * 0.5]} material={M("#c8433a", 0.9)}>
        <coneGeometry args={[0.025, 0.22, 4]} />
      </mesh>
    ))}
  </group>
);
export const chefe = (s: number, p: V3, r: number, pose: Pose, e: Partial<Expr>, cajado = true) => (
  <Ator
    k="chefe"
    p={p}
    r={r}
    pose={pose}
    e={{ olhos: "normal", boca: "reta", sob: "brava", ...e }}
    s={s}
    naMaoE={
      cajado ? (
        <group rotation={[-(pose.bracoE ?? 0), 0, 0]} scale={1 / 0.336}>
          <group position={[0, -0.4, 0]}>
            <Cajado />
          </group>
        </group>
      ) : undefined
    }
  />
);
const A29 = plano(
  31.1,
  "chefe-chega",
  (s) => {
    const u = smooth(31.1, 32.15, s);
    const p: V3 = [-1.0, 0, lerp(-4.2, -2.9, u)];
    return ninho(s, <>{chefe(s, p, 0, { ...andar(s * 5, 0.35), bracoE: -0.5 }, { olhos: "determinado" })}<OvoK />{kaiNinho(s, { olhos: "bolinha", boca: "o" }, {}, KV, PI)}</>, SEM3);
  },
  (s) => vai(s, 31.1, 32.15, [-0.7, 0.12, -0.55], [-0.75, 0.15, -0.8], [-1.0, 1.9, -3.6], [-1.0, 1.9, -2.6], 76, 70, -0.06, -0.03),
  { mb: 1 }
);
const T_BATE = W("n03", "bateu");
const A30 = plano(
  32.15,
  "chefe-bate",
  (s) => {
    const bat = s > T_BATE ? Math.max(0, Math.sin((s - T_BATE) * 22)) * (s < T_BATE + 0.6 ? 1 : 0) : 0;
    return ninho(s, <>{chefe(s, CH, 0, { tronco: 0.35, bracoE: -0.4, bracoD: -1.35 + bat * 0.35, bracoDz: -0.15 }, { olhos: "semi", sob: "brava" })}<OvoK />{kaiNinho(s, { olhos: "bolinha", boca: "o" }, { bracoE: -0.4, bracoD: -0.4 }, KV, PI)}</>, SEM3);
  },
  (s) => vai(s, 32.15, 33.6, add(OVO_K, [2.4, 0.7, -0.15]), add(OVO_K, [2.1, 0.65, -0.1]), add(OVO_K, [0, 0.5, -0.1]), add(OVO_K, [0, 0.55, -0.1]), 60, 56, 0, 0, 0.004)
);
const HC = cabeca(CH, "chefe");
const A31 = plano(
  33.6,
  "chefe-fala",
  (s) => ninho(s, <>{chefe(s, CH, 0, { tronco: 0.12, bracoE: -0.4, bracoD: -0.2, cabecaX: 0.1 }, { olhos: "semi", boca: fala(s, ["c1"]), sob: "brava" })}<OvoK />{kaiNinho(s, { olhos: "bolinha", boca: "o" }, {}, KV, PI)}</>, SEM3),
  (s) => vai(s, 33.6, 34.6, add(HC, [0.4, -0.35, 1.55]), add(HC, [0.35, -0.3, 1.35]), add(HC, [0, -0.05, 0]), add(HC, [0, -0.05, 0]), 44, 40, 0.05, 0.03)
);
export const RISO = (s: number, i: number): Partial<Expr> => ({ olhos: "feliz", boca: Math.sin(s * 18 + i) > -0.3 ? "aberta" : "sorriso", sob: "alta" });
const A32 = plano(
  34.6,
  "kai-arrasado",
  (s) =>
    ninho(
      s,
      <>
        {kaiNinho(s, { olhos: "bolinha", boca: "tremida", sob: "triste" }, { bracoE: -0.05, bracoD: -0.05 }, KV, PI)}
        {(
          [
            [-2.0, 0, 2.2],
            [0.2, 0, 2.5],
            [-1.0, 0, 3.4],
          ] as V3[]
        ).map((p, i) => (
          <Ator key={i} k={`aldeao${i}`} p={p} r={PI + (i - 1) * 0.3} pose={{ bracoD: -1.6, bracoE: -0.6, bracoEz: -0.4, tronco: Math.sin(s * 14 + i) * 0.1 }} e={RISO(s, i)} s={s} bob={Math.abs(Math.sin(s * 12 + i)) * 0.04} />
        ))}
      </>,
      SEM3
    ),
  (s) => snap(s, 34.6, add(cabeca(KV, "kai"), [0, -0.05, 0]), [0.25, 0.08, -1], 2.6, 1.5, 44)
);

// ================= n04: o Menino da Pedra =================
const KW0: V3 = [-6, 0, 9];
const kaiCostas = (s: number, p: V3, r: number, pose: Pose, e: Partial<Expr>) => (
  <>
    <Ator k="kai" p={p} r={r} pose={pose} e={e} s={s} />
    <group position={add(add(p, fwd(r, -0.42)), [0, 0.62, 0])} rotation={[0.15, r, 0]}>
      <OvoPedra escala={1.0} />
    </group>
  </>
);
const A33 = plano(
  35.75,
  "vila-anda",
  (s) => {
    const p: V3 = [lerp(KW0[0], -3.4, smooth(35.75, 37.0, s)), 0, lerp(KW0[2], 6.0, smooth(35.75, 37.0, s))];
    return (
      <CenaVila s={s}>
        {kaiCostas(s, p, PI * 0.8, { ...andar(s * 6, 0.45), tronco: 0.25 }, { olhos: "baixo", boca: "fechadaTriste", sob: "triste" })}
        <Ator k="aldeao3" p={[-1.5, 0, 4.0]} r={-2.2} pose={{ bracoD: -0.4 }} e={{ olhos: "semi", boca: "sorriso", sob: "alta" }} s={s} />
        <Ator k="aldeao4" p={[-0.8, 0, 5.2]} r={-2.0} pose={{ bracoD: -1.0, bracoE: -0.3 }} e={{ olhos: "feliz", boca: "sorriso" }} s={s} />
      </CenaVila>
    );
  },
  (s) => vai(s, 35.75, 37.0, [-8.4, 1.4, 10.8], [-7.4, 1.3, 9.8], [-5.6, 1.0, 8.6], [-3.6, 1.0, 6.2], 56, 56, 0, 0, 0.01),
  { mb: 1 }
);
const RIDENTES: [V3, number][] = [
  [[1.0, 0, 6.0], -1.75],
  [[2.4, 0, 7.4], -1.6],
  [[1.6, 0, 9.0], -1.4],
];
const A34 = plano(
  37.0,
  "aponta-ri",
  (s) => (
    <CenaVila s={s}>
      {RIDENTES.map(([p, r], i) => (
        <Ator key={i} k={`aldeao${i + 1}`} p={p} r={r} pose={{ bracoD: -1.65, bracoE: -0.5, bracoEz: -0.4, tronco: Math.sin(s * 14 + i) * 0.12 }} e={RISO(s, i)} s={s} bob={Math.abs(Math.sin(s * 12 + i * 2)) * 0.05} />
      ))}
      {kaiCostas(s, [-3.0, 0, 8.4], PI * 0.75, { tronco: 0.2 }, { olhos: "baixo", boca: "fechadaTriste", sob: "triste" })}
    </CenaVila>
  ),
  (s) => vai(s, 37.0, 38.45, [-1.2, 1.5, 6.2], [-1.4, 1.5, 8.6], [1.2, 1.35, 6.0], [1.7, 1.35, 8.6], 52, 52, 0, 0, 0.01),
  { mb: 1 }
);
const RODA = (s: number) =>
  [0, 1, 2, 3, 4, 5].map((i) => {
    const a = (i / 6) * PI * 2 + s * 1.6;
    return { p: [Math.sin(a) * 1.7, 0, 7.0 + Math.cos(a) * 1.7] as V3, r: a + PI };
  });
const A35 = plano(
  38.45,
  "roda",
  (s) => (
    <CenaVila s={s}>
      {RODA(s).map((c, i) => (
        <Ator key={i} k={`aldeao${i}`} p={c.p} r={c.r} escala={0.78} pose={{ ...andar(s * 8 + i, 0.4), bracoD: -1.6, bracoE: -0.3 }} e={RISO(s, i)} s={s} />
      ))}
      <Ator k="kai" p={[0, 0, 7.0]} r={0.3} pose={BRACOS_OVO} e={{ olhos: "baixo", boca: "fechadaTriste", sob: "triste" }} s={s} />
      <group position={colo([0, 0, 7.0], 0.3, 0.8)}>
        <OvoPedra escala={0.8} />
      </group>
    </CenaVila>
  ),
  (s) => ({ pos: add([Math.sin(s * -0.8) * 1.2, 5.6, 7.0 + Math.cos(s * -0.8) * 1.2], mao(s, 0.01)), look: [0, 0.6, 7.0], fov: 64, roll: s * 0.3 })
);
// feras dos outros
const LOBO_AR = (s: number): V3 => {
  const u = clamp((s - 39.65) / 1.2);
  return [lerp(-5, 5, u), 0.2 + Math.sin(u * PI) * 3.2, lerp(3.6, 2.4, u)];
};
const A36 = plano(
  39.65,
  "lobo-voa",
  (s) => (
    <CenaVila s={s}>
      <group position={LOBO_AR(s)} rotation={[-0.2 + clamp((s - 39.65) / 1.2) * 0.5, PI / 2 - 0.1, 0]} scale={1.6}>
        <Lobo passo={PI / 2} uiva={0.4} brilho={1.4} />
        <Faiscas c={[0, 0.8, -0.6]} u={((s * 2.3) % 1) * 0.9 + 0.05} n={30} raio={1.3} cor="#7fdcff" seed={Math.floor(s * 2.3)} />
      </group>
      <Ator k="lina" p={[1.0, 0, 3.6]} r={PI - 0.2} pose={{ bracoE: -2.8, bracoD: -2.8, bracoEz: 0.3, bracoDz: 0.3 }} e={{ olhos: "feliz", boca: "aberta", sob: "alta" }} s={s} />
    </CenaVila>
  ),
  (s) => ({ pos: add([0.6, 0.6, 6.2], mao(s, 0.01)), look: add(LOBO_AR(s), [0, 0.6, 0]), fov: 70, roll: -0.08 }),
  { mb: 1 }
);
const URSO_CORRE = (s: number): V3 => [lerp(-5, 4, clamp((s - 40.9) / 0.75)), Math.abs(Math.sin(s * 16)) * 0.22, 4.2];
const A37 = plano(
  40.9,
  "urso-corre",
  (s) => (
    <CenaVila s={s}>
      <group position={URSO_CORRE(s)} rotation={[0.3, PI / 2, 0]} scale={1.2}>
        <Ursinho />
      </group>
      <Faiscas c={add(URSO_CORRE(s), [-0.6, 0.1, 0])} u={((s * 3) % 1) * 0.9 + 0.05} n={24} raio={0.7} cor="#ffffff" seed={Math.floor(s * 3)} />
      <Ator k="tito" p={[1.8, 0, 2.6]} r={-0.4} pose={{ bracoE: -2.6, bracoD: -2.6 }} e={{ olhos: "feliz", boca: "aberta", sob: "alta" }} s={s} />
    </CenaVila>
  ),
  (s) => ({ pos: add([-0.2, 0.3, 6.4], mao(s, 0.01)), look: add(URSO_CORRE(s), [0, 0.35, 0]), fov: 56 }),
  { mb: 1 }
);
const A38 = plano(
  41.65,
  "lobo-raio",
  (s) => (
    <CenaVila s={s}>
      <group position={[0.8, 0, -1.2]} rotation={[0, 0.3, 0]} scale={1.35}>
        <Lobo uiva={1} brilho={1.8} />
        <Faiscas c={[0, 1.2, 0.5]} u={((s * 2) % 1) * 0.9 + 0.05} n={40} raio={1.6} cor="#7fdcff" seed={Math.floor(s * 2)} />
      </group>
      {[0, 1, 2].map((k) => (
        <Raio key={k} de={[1.0, 1.9, -0.5]} ate={[0.8 + Math.sin(s * 3 + k * 2) * 5, 16, -5.2 + k * 3]} op={0.6 * Math.abs(Math.sin(s * 17 + k * 1.3))} seed={Math.floor(s * 10) + k * 7} />
      ))}
      <pointLight position={[0.8, 3, -0.6]} color="#7fdcff" intensity={12 + Math.abs(Math.sin(s * 17)) * 18} distance={12} decay={2} />
    </CenaVila>
  ),
  (s) => vai(s, 41.65, 43.4, [3.4, 0.5, 1.6], [3.0, 0.55, 1.2], [0.8, 1.7, -1.0], [0.8, 2.1, -1.0], 66, 62, 0.08, 0.04, 0.02)
);
const KB: V3 = [-4.4, 0.23, 7.2]; // Kai sentado no barril
const kaiBarril = (s: number, e: Partial<Expr>, pose: Pose = {}) => (
  <>
    <mesh position={[KB[0], 0.4, KB[2]]} material={M("#6a4428", 0.9)} castShadow>
      <cylinderGeometry args={[0.33, 0.36, 0.8, 12]} />
    </mesh>
    <Ator k="kai" p={KB} r={0.5} pose={{ ...SENTA, ...BRACOS_OVO, bracoE: -0.75, bracoD: -0.75, ...pose }} e={e} s={s} />
    <group position={colo(KB, 0.5, 0.75, 0.78, 0.34)}>
      <OvoPedra escala={0.75} />
    </group>
  </>
);
const A39 = plano(
  43.4,
  "colo",
  (s) => <CenaVila s={s}>{kaiBarril(s, { olhos: "baixo", boca: "fechadaTriste", sob: "triste" }, { cabecaX: 0.25 })}</CenaVila>,
  (s) => vai(s, 43.4, 45.55, add(KB, [1.6, 1.0, 2.6]), add(KB, [1.25, 0.85, 2.0]), add(KB, [0, 0.75, 0]), add(KB, [0, 0.8, 0]), 52, 48, 0, 0, 0.004)
);
const A40 = plano(
  45.55,
  "nao-larguei",
  (s) => <CenaVila s={s}>{kaiBarril(s, { olhos: "determinado", boca: "reta", sob: "brava" }, { bracoEz: -0.42, bracoDz: -0.42 })}</CenaVila>,
  (s) => snap(s, 45.55, add(KB, [0.15, 1.15, 0.1]), [0.7, 0.1, 1], 2.6, 1.35, 44)
);
// quarto
const KQ: V3 = [-0.7, 0.05, -0.98];
const A41 = plano(
  46.75,
  "dormia",
  (s) => (
    <>
      <ambientLight intensity={0.55} color="#8a9ad8" />
      <hemisphereLight args={["#8a9ae8", "#5a3a20", 0.9]} />
      <directionalLight position={[2, 3, 1]} intensity={0.8} color="#ffc890" />
      <pointLight position={[0.9, 1.9, -1.4]} color="#9ab8ff" intensity={4} distance={4} decay={2} />
      <Quarto t={s} />
      <Ator k="kai" p={KQ} r={0} pose={{ pitch: -PI / 2, bracoE: -0.3, bracoD: -2.9, bracoEz: 0, bracoDz: 0.25 }} e={{ olhos: "fechado", boca: "sorriso", sob: "normal" }} s={s} bob={Math.sin(s * 2.2) * 0.008} />
      <group position={[-0.28, 0.5, -1.45]} rotation={[0.2, 0, -0.25]}>
        <OvoPedra escala={0.62} />
      </group>
      <Edredom p={[-0.7, 0.72, -0.25]} />
    </>
  ),
  (s) => vai(s, 46.75, 48.3, [-0.35, 2.45, -0.45], [-0.37, 2.3, -0.6], [-0.45, 0.66, -1.42], [-0.45, 0.66, -1.44], 46, 42, 0, 0, 0.004),
  { grade: { contraste: 0.04, bloom: 1.0 } }
);
// pesca no lago
const KP: V3 = [LAGO.c[0] + 3, ySenta(), LAGO.c[2] + 22];
const BUR: V3 = [KP[0] - 0.2, 0, KP[2] - 1.5];
const A42 = plano(
  48.3,
  "pesca",
  (s) => (
    <CenaVila s={s} brasas={false}>
      <BuracoGelo p={BUR} />
      <Ator
        k="kai"
        p={KP}
        r={PI}
        pose={{ ...SENTA, bracoD: -0.9, bracoE: -0.3 }}
        e={{ olhos: "semi", boca: "sorriso", sob: "normal" }}
        s={s}
        naMao={
          <group rotation={[0.4, 0, 0]} scale={1 / 0.285}>
            <Vara />
          </group>
        }
      />
      <Linha de={add(KP, [0.45, 0.43 + 1.3, -1.1])} ate={add(BUR, [0, 0.05, 0])} />
      <group position={add(KP, [-0.75, -ySenta(), 0.05])}>
        <OvoPedra escala={0.75} />
        <group position={[0, 0.6, 0]} rotation={[0, 0, 0.2]}>
          <Chapeuzinho />
        </group>
      </group>
    </CenaVila>
  ),
  (s) => vai(s, 48.3, 49.95, add(KP, [-1.5, 1.1, -3.6]), add(KP, [-1.3, 1.0, -3.2]), add(KP, [-0.35, 0.55, -0.3]), add(KP, [-0.35, 0.55, -0.3]), 52, 50, 0, 0, 0.004)
);
const KF: V3 = [KP[0], KP[1], KP[2]];
const OF: V3 = add(KF, [0.0, -ySenta(), -0.55]);
const kaiQuente = (s: number, veios: number, e: Partial<Expr>) => (
  <CenaVila s={s} brasas={false}>
    <BuracoGelo p={BUR} />
    <Ator k="kai" p={KF} r={PI} pose={{ ...SENTA, bracoE: -1.0, bracoD: -1.0, bracoEz: -0.2, bracoDz: -0.2, tronco: 0.15 }} e={e} s={s} />
    <group position={OF}>
      <OvoPedra escala={0.75} veios={veios} />
    </group>
  </CenaVila>
);
const A43 = plano(
  49.95,
  "sente",
  (s) => kaiQuente(s, 0, { olhos: s > 50.6 ? "bolinha" : "semi", boca: s > 50.6 ? "o" : "reta", sob: s > 50.6 ? "alta" : "normal" }),
  (s) => vai(s, 49.95, 51.4, add(cabeca(KF, "kai"), [0.55, -0.1, -1.9]), add(cabeca(KF, "kai"), [0.45, -0.1, -1.6]), add(cabeca(KF, "kai"), [0, -0.35, 0]), add(cabeca(KF, "kai"), [0, -0.3, 0]), 48, 44)
);
const A44 = plano(
  51.4,
  "quentinho",
  (s) => kaiQuente(s, 0.6 * Math.max(0, Math.sin((s - 51.5) * 3.2)) * (s < 52.5 ? 1 : 0), { olhos: "bolinha", boca: "sorriso", sob: "alta" }),
  (s) => vai(s, 51.4, 52.8, add(OF, [0.45, 0.4, -0.95]), add(OF, [0.38, 0.36, -0.8]), add(OF, [0, 0.3, 0]), add(OF, [0, 0.3, 0]), 44, 40, 0, 0, 0.003)
);

export const PLANOS_A: Plano[] = [A01, A02, A03, A04, A05, A06, A07, A08, A09, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20, A21, A22, A23, A24, A25, A26, A27, A28, A29, A30, A31, A32, A33, A34, A35, A36, A37, A38, A39, A40, A41, A42, A43, A44];
void [smoother, Chao, Montanhas, Vila, Lago, Brasas, Neve, Luzes, PAL_NOITE, Tocha];
