// Planos 0:00–1:03 (gancho, regras, noite, primeira virada).
import * as THREE from "three";
import React from "react";
import { Plano, CamF, FPS, W, C, fala, Ator, cabeca, lerp, smooth, smoother, clamp, andar, V3, LEMBRANCA, INSERT_G, tremida, mix3 } from "./kit";
import { Vila, ladY, LAMPS, FAROL, LAMPADA } from "./vila";
import { Quarto, Cozinha, QUARTO_FUNDO } from "./interiores";
import { SombraParede, SombraChao, CabecasExtras, Passarinho, DesenhoCasa } from "./sombras";
import { GuardaChuvaNaMao, Carroca, VaraNaMao, LampiaoNaMao } from "./objetos";
import { pedraTex } from "./tex2";

const cam = (pos: V3, look: V3, fov: number, o: Partial<CamF> = {}): CamF => ({ pos, look, fov, ...o });
const S = (t0: number) => (f: number) => t0 + f / FPS;
// direção da sombra no chão (pelo sol do preset) -> ângulo para SombraChao
const angSombra = (dx: number, dz: number) => Math.atan2(-dx, -dz);
const SOMBRA_DOURADO = angSombra(0.73, 0.69);
const SOMBRA_DIA = angSombra(0.7, 0.71);

// muro caiado na praça (tela das sombras): de x = -13 a -4, em z = -19.4, virado para +z
export const MURO_Z = -19.4;
const Muro: React.FC = () => {
  const m = React.useMemo(() => new THREE.MeshStandardMaterial({ color: "#efe7d6", roughness: 0.95 }), []);
  const p = React.useMemo(() => new THREE.MeshStandardMaterial({ map: pedraTex("muro", [176, 164, 148], [6, 1]), roughness: 0.9 }), []);
  return (
    <group position={[-8.5, 0, MURO_Z - 0.2]}>
      <mesh position={[0, 1.3, 0]} material={m} castShadow receiveShadow>
        <boxGeometry args={[9, 2.6, 0.4]} />
      </mesh>
      <mesh position={[0, 2.68, 0]} material={p} castShadow>
        <boxGeometry args={[9.3, 0.18, 0.55]} />
      </mesh>
      <mesh position={[0, 0.15, 0.02]} material={p}>
        <boxGeometry args={[9.05, 0.3, 0.42]} />
      </mesh>
    </group>
  );
};

// ---------- QUARTO (manhã) ----------
const NARA_CAMA: V3 = [-1.6, 0.17, -1.15];
const sentada = (extra: object = {}) => ({ pernaE: -1.5, pernaD: -1.5, ...extra });
// silhuetas na parede do fundo: a dela (maior, à direita) e a pequena ao lado
const SilNara: React.FC<{ pose: object; dx?: number }> = ({ pose, dx = 0 }) => <SombraParede k="nara" p={[NARA_CAMA[0] + 0.75 + dx, 0.42, QUARTO_FUNDO + 0.012]} pose={pose} escala={1.1} alonga={1.08} op={0.72} />;
const SilJuca: React.FC<{ pose: object; x: number; y?: number; op?: number }> = ({ pose, x, y = 0.42, op = 0.72 }) => <SombraParede k="juca" p={[x, y, QUARTO_FUNDO + 0.014]} pose={pose} escala={1.12} alonga={1.06} op={op} />;

function quartoAcorda(t0: number): Plano {
  const s = S(t0);
  const pose = (f: number) => {
    const u = smoother(0.15, 0.55, (s(f) - t0) / 2.2);
    const d = smoother(0.75, 1.0, (s(f) - t0) / 2.4);
    const up = u * (1 - d);
    return sentada({ bracoE: -2.9 * up, bracoD: -2.9 * up, bracoEz: 0.25 * up, bracoDz: 0.25 * up, tronco: -0.12 * up, cabecaX: -0.15 * up });
  };
  return {
    t0,
    nome: "quarto-acorda",
    cena: (f) => {
      const ss = s(f);
      const p = pose(f);
      const pj = pose(Math.max(0, f - 5));
      const olhos = ss < W("n01", "acordei") ? "fechado" : "bolinha";
      return (
        <>
          <Quarto t={ss} />
          <Ator k="nara" p={NARA_CAMA} pose={p} e={{ olhos, boca: ss < 1.6 ? "o" : "reta", sob: "normal" }} sombra={false} />
          <SilNara pose={p} />
          <SilJuca pose={{ ...sentada(), ...pj }} x={NARA_CAMA[0] + 1.55} />
        </>
      );
    },
    cam: (f, d) => cam([lerp(0.7, 0.55, f / d), 1.35, lerp(2.4, 2.1, f / d)], [-0.95, 1.0, -1.7], 60),
  };
}
function quartoDuas(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "quarto-duas",
    cena: (f) => {
      const ss = s(f);
      const vira = smooth(t0 + 0.1, t0 + 0.5, ss);
      return (
        <>
          <Quarto t={ss} />
          <Ator k="nara" p={NARA_CAMA} pose={sentada({ cabecaY: 2.3 * vira, tronco: -0.05 })} e={{ olhos: "bolinha", boca: "o", sob: "alta" }} sombra={false} />
          <SilNara pose={sentada({ cabecaY: 0.6 * vira })} />
          <SilJuca pose={sentada({ cabecaY: -0.5 * vira })} x={NARA_CAMA[0] + 1.55} />
        </>
      );
    },
    cam: (f, d) => cam([lerp(0.35, 0.2, f / d), 1.45, lerp(1.4, 1.2, f / d)], [-1.05, 1.35, -1.9], 58),
  };
}
function quartoAcena(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "quarto-acena",
    cena: (f) => {
      const ss = s(f);
      const a = Math.sin((ss - t0) * 9) * 0.25;
      const ergue = smooth(t0, t0 + 0.3, ss);
      const ergueJ = smooth(t0 + 0.35, t0 + 0.75, ss);
      return (
        <>
          <Quarto t={ss} />
          <Ator k="nara" p={NARA_CAMA} pose={sentada({ bracoD: -2.6 * ergue, bracoDz: 0.2 + a * ergue })} e={{ olhos: "bolinha", sob: "alta" }} sombra={false} />
          <SilNara pose={sentada({ bracoD: -2.6 * ergue, bracoDz: 0.2 + a * ergue })} />
          <SilJuca pose={sentada({ bracoE: -2.4 * ergueJ, bracoEz: 0.2 - Math.sin((ss - t0) * 9 + 1) * 0.25 * ergueJ, cabecaZ: 0.15 * ergueJ })} x={NARA_CAMA[0] + 1.55} />
        </>
      );
    },
    cam: (f, d) => cam([lerp(-0.4, -0.35, f / d), 1.35, lerp(1.3, 1.1, f / d)], [-0.45, 1.35, QUARTO_FUNDO], 50),
    grade: { bloom: 0.6 },
  };
}
function quartoOlhaLado(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "quarto-olha-lado",
    cena: (f) => {
      const ss = s(f);
      const olha = smooth(t0 + 0.05, t0 + 0.35, ss) * (1 - smooth(t0 + 1.0, t0 + 1.3, ss));
      return (
        <>
          <Quarto t={ss} />
          <Ator k="nara" p={NARA_CAMA} pose={sentada({ cabecaY: -0.9 * olha, cabecaX: 0.15 * olha })} e={{ olhos: "bolinha", boca: olha > 0.5 ? "o" : "tremida", sob: "alta", suor: ss > t0 + 1.1, olharX: -0.6 * olha }} sombra={false} />
          <SilNara pose={sentada({ cabecaY: -0.3 * olha })} />
          <SilJuca pose={sentada({ cabecaY: 0.4 * olha })} x={NARA_CAMA[0] + 1.55} />
        </>
      );
    },
    cam: (f, d) => cam([lerp(-1.05, -1.1, f / d), 1.55, lerp(-0.1, -0.2, f / d)], [-1.6, 1.53, -1.15], 46),
  };
}
function quartoMaoDada(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "quarto-mao-dada",
    cena: (f) => {
      const ss = s(f);
      const u = smoother(t0 + 0.05, t0 + 0.7, ss);
      const xj = lerp(NARA_CAMA[0] + 1.55, NARA_CAMA[0] + 1.3, u);
      return (
        <>
          <Quarto t={ss} />
          <Ator k="nara" p={NARA_CAMA} pose={sentada({ bracoD: -0.25 })} e={{ olhos: "bolinha", sob: "alta" }} sombra={false} />
          <SilNara pose={sentada({ bracoD: -0.25, bracoDz: 0.18 })} />
          <SilJuca pose={sentada({ bracoE: -0.4 * u, bracoEz: 0.55 * u, cabecaZ: -0.12 * u })} x={xj} />
        </>
      );
    },
    cam: (f, d) => cam([-0.35, 1.15, lerp(0.8, 0.5, f / d)], [-0.35, 1.08, QUARTO_FUNDO], 46),
    grade: { bloom: 0.6 },
  };
}

// ---------- PRAÇA (fim de tarde dourado) ----------
const NARA_PRACA: V3 = [2.5, 0, 5];
const AC_PRACA: V3 = [NARA_PRACA[0] + 0.73 * 7.6, 0, NARA_PRACA[2] + 0.69 * 7.6];
const AC_R = Math.atan2(-0.73, -0.69);
function acendedorOlha(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "acendedor-olha",
    cena: (f) => {
      const ss = s(f);
      const k = smooth(t0 + 0.6, t0 + 1.5, ss);
      return (
        <>
          <Vila frame={ss * 30} preset="dourado" alvoSombra={[6, 0, 8]} tamSombra={14} />
          <Ator k="nara" p={NARA_PRACA} r={Math.atan2(0.73, 0.69)} pose={{ cabecaX: 0.3 }} e={{ olhos: "bolinha", sob: "alta", olharY: 0.6 }} sombra={false} />
          <SombraChao k="nara" p={NARA_PRACA} ang={SOMBRA_DOURADO} comp={5.2} op={0.5} />
          <SombraChao k="juca" p={[NARA_PRACA[0] - 0.6, 0, NARA_PRACA[2] + 0.62]} ang={SOMBRA_DOURADO} comp={5.2} op={0.5} />
          <Ator k="acendedor" p={AC_PRACA} r={AC_R} pose={{ tronco: 0.25 * (1 - k * 0.3), cabecaX: 0.45, bracoD: -0.1 }} e={{ olhos: k > 0.5 ? "determinado" : "normal", boca: k > 0.4 ? "reta" : "sorriso", sob: k > 0.5 ? "brava" : "normal" }} naMao={<VaraNaMao acesa={1} />} />
        </>
      );
    },
    cam: (f, d) => {
      const u = f / d;
      return cam([NARA_PRACA[0] - 1.3 + 0.9, lerp(2.6, 2.4, u), NARA_PRACA[2] - 1.2 - 0.9], [AC_PRACA[0] - 1.8, lerp(0.5, 0.75, u), AC_PRACA[2] - 1.8], 42);
    },
  };
}
function acendedorFala(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "acendedor-fala",
    cena: (f) => {
      const ss = s(f);
      return (
        <>
          <Vila frame={ss * 30} preset="dourado" alvoSombra={AC_PRACA} tamSombra={10} />
          <Ator k="acendedor" p={AC_PRACA} r={AC_R} pose={{ tronco: 0.12, cabecaX: 0.1 }} e={{ olhos: "determinado", boca: fala(ss, ["a1"]), sob: "brava", olharY: 0.3 }} naMao={<VaraNaMao acesa={1} />} />
        </>
      );
    },
    cam: (f, d) => {
      const h = cabeca(AC_PRACA, "acendedor");
      const u = f / d;
      const fr: V3 = [-0.73, 0, -0.69];
      return cam([h[0] + fr[0] * lerp(1.9, 1.45, u) + 0.35, h[1] - 0.25, h[2] + fr[2] * lerp(1.9, 1.45, u) - 0.25], [h[0], h[1] + 0.02, h[2]], 34);
    },
  };
}

// ---------- COZINHA: mãe fecha as janelas ----------
function maeJanelas(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "mae-janelas",
    cena: (f) => {
      const ss = s(f);
      const fecha = smoother(t0 + 0.4, t0 + 1.9, ss);
      return (
        <>
          <Cozinha t={ss} fecha={fecha} />
          <Ator k="mae" p={[2.55, 0, -0.1]} r={Math.PI / 2 - 0.2} pose={{ bracoE: -1.4, bracoD: -1.4, bracoEz: -0.2 + 0.4 * fecha, bracoDz: -0.2 + 0.4 * fecha }} e={{ olhos: "fechado", boca: "tremida", sob: "triste", lagrima: true }} />
          <Ator k="nara" p={[-0.9, 0, 0.6]} r={0.9} pose={{ cabecaX: 0.15 }} e={{ olhos: "baixo", boca: "fechadaTriste", sob: "triste" }} />
        </>
      );
    },
    cam: (f, d) => cam([lerp(-2.9, -2.7, f / d), 1.6, 2.7], [1.2, 1.05, -0.6], 58),
  };
}

// ---------- montagem: guarda-chuva ----------
function cacoGuarda(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "caco-guarda",
    cena: (f) => {
      const ss = s(f);
      const x = lerp(-7, -2.2, (ss - t0) / 1.9);
      const fase = (ss - t0) * 9;
      return (
        <>
          <Vila frame={ss * 30} preset="dia" feira alvoSombra={[x, 0, 2]} tamSombra={12} />
          <Ator k="nara" p={[x, 0, 2.2]} r={Math.PI / 2} pose={andar(fase, 0.45)} e={{ olhos: "baixo", boca: "reta", sob: "triste" }} bob={Math.abs(Math.sin(fase)) * 0.03} />
          <Ator k="caco" p={[x - 0.45, 0, 1.4]} r={Math.PI / 2} pose={{ ...andar(fase + 1, 0.45), bracoD: -2.5, bracoDz: 0.15 }} e={{ olhos: "determinado", boca: "sorriso", sob: "normal" }} naMao={<GuardaChuvaNaMao abre={1} incl={-0.45} />} bob={Math.abs(Math.sin(fase + 1)) * 0.03} />
        </>
      );
    },
    cam: (f, d) => {
      const x = lerp(-7, -2.2, f / d);
      return cam([x + 0.6, 1.25, 7.4], [x + 0.2, 1.05, 1.8], 38);
    },
    mb: 1,
  };
}
function chifrinho(t0: number): Plano {
  const s = S(t0);
  const V: V3 = [-9.4, 0, MURO_Z + 1.3];
  const N: V3 = [-7.2, 0, MURO_Z + 2.7];
  return {
    t0,
    nome: "chifrinho",
    cena: (f) => {
      const ss = s(f);
      const ch = smooth(t0 + 0.35, t0 + 0.65, ss);
      const ri = ss > t0 + 0.9;
      return (
        <>
          <Vila frame={ss * 30} preset="dia" alvoSombra={[-8.5, 0, MURO_Z + 2]} tamSombra={8} />
          <Muro />
          <Ator k="ferreiro" p={V} r={0.35} pose={{ bracoD: -0.5 }} e={{ olhos: "normal", boca: "sorriso" }} sombra={false} />
          <SombraParede k="ferreiro" p={[V[0] + 0.5, 0.05, MURO_Z + 0.012]} pose={{ bracoD: -0.5 }} op={0.75} />
          {/* a sombrinha escapa e faz chifrinho atrás da cabeça da sombra do vendedor */}
          <SombraParede k="juca" p={[V[0] + 0.5 + (1 - ch) * 1.2, 0.05 + 0.3 * ch, MURO_Z + 0.014]} pose={{ bracoD: -2.9 * ch, bracoE: -2.9 * ch, bracoDz: -0.3 * ch, bracoEz: -0.3 * ch }} op={0.75} />
          <Ator k="nara" p={N} r={-0.6} e={{ olhos: ri ? "feliz" : "semi", boca: ri ? "aberta" : "reta", sob: "normal" }} />
          <Ator k="caco" p={[N[0] + 0.6, 0, N[2] + 0.3]} r={-0.6} pose={{ bracoD: -2.5 }} e={{ olhos: ri ? "feliz" : "normal", boca: ri ? "aberta" : "reta" }} naMao={<GuardaChuvaNaMao abre={1} incl={-0.45} />} />
        </>
      );
    },
    cam: (f, d) => cam([lerp(-8.2, -8.0, f / d), 1.45, MURO_Z + lerp(6.4, 6.0, f / d)], [-8.6, 1.3, MURO_Z], 46),
  };
}

// ---------- regras ----------
function aereoVila(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "aereo-vila",
    cena: (f) => <Vila frame={s(f) * 30} preset="dia" feira alvoSombra={[0, 0, -10]} tamSombra={70} lampioes={2.2} />,
    cam: (f, d) => {
      const u = f / d;
      return cam([lerp(-62, -50, u), lerp(58, 50, u), lerp(78, 64, u)], [lerp(8, 12, u), 2, lerp(-22, -26, u)], 46);
    },
  };
}
function acendedorPoste(t0: number): Plano {
  const s = S(t0);
  const L = LAMPS[6]; // (8, -16)
  const P: V3 = [L[0] + 1.1, 0, L[2] + 1.0];
  return {
    t0,
    nome: "acendedor-poste",
    cena: (f) => {
      const ss = s(f);
      const toca = smooth(t0 + 0.4, t0 + 1.0, ss);
      return (
        <>
          <Vila frame={ss * 30} preset="dia" alvoSombra={P} tamSombra={10} lampioes={2.4} />
          <Ator k="acendedor" p={P} r={-2.4 + 0.25 * smooth(t0 + 1.4, t0 + 1.9, ss)} pose={{ bracoD: -2.0 - 0.3 * toca, cabecaX: -0.35 }} e={{ olhos: "determinado", boca: "sorriso", sob: "normal" }} naMao={<VaraNaMao acesa={1} />} />
        </>
      );
    },
    cam: (f, d) => cam([L[0] + 0.1, 0.55, L[2] - 1.7], [lerp(P[0] - 0.1, P[0], f / d), 1.95, P[2]], 46),
  };
}
const RUA_X0 = 26;
function apagadoRua(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "apagado-rua",
    cena: (f) => {
      const ss = s(f);
      const u = (ss - t0) / 2.2;
      const x = lerp(RUA_X0 + 9, RUA_X0 + 4.5, u);
      const fase = ss * 6;
      return (
        <>
          <Vila frame={ss * 30} preset="dia" alvoSombra={[RUA_X0 + 5, 0, 0]} tamSombra={10} />
          <Ator k="pai" p={[x, 0, -0.4]} r={-Math.PI / 2} pose={andar(fase, 0.35, 0.4)} e={{ olhos: "semi", boca: "nenhuma", sob: "nenhuma" }} cinza="apagado1" cinzaV={1} sombra={false} />
          <Ator k="mae" p={[RUA_X0 + 2.0, 0, 2.3]} r={Math.PI * 0.75} pose={{ cabecaY: 0.4 }} e={{ olhos: "normal", boca: "reta", sob: "triste" }} />
          <Ator k="caco" p={[RUA_X0 + 1.2, 0, -2.0]} r={Math.PI * 0.4} e={{ olhos: "bolinha", boca: "o", sob: "alta" }} />
        </>
      );
    },
    cam: (f, d) => cam([RUA_X0 - 2.0, 1.2, lerp(1.3, 1.0, f / d)], [RUA_X0 + 5, 0.9, 0.0], 56),
  };
}
function apagadoClose(t0: number): Plano {
  const s = S(t0);
  const P: V3 = [RUA_X0 + 4.2, 0, -0.4];
  return {
    t0,
    nome: "apagado-close",
    cena: (f) => {
      const ss = s(f);
      return (
        <>
          <Vila frame={ss * 30} preset="dia" alvoSombra={P} tamSombra={8} />
          <Ator k="pai" p={P} r={-Math.PI / 2 + 0.35} pose={{ cabecaZ: 0.08 * Math.sin(ss * 0.8), cabecaX: 0.05 }} e={{ olhos: "semi", boca: "nenhuma", sob: "nenhuma" }} cinza="apagado1" cinzaV={1} sombra={false} />
        </>
      );
    },
    cam: (f, d) => {
      const h = cabeca(P, "pai");
      return cam([h[0] - lerp(1.6, 1.2, f / d), h[1] - 0.05, h[2] + 0.55], [h[0], h[1], h[2]], 34);
    },
    grade: { sat: -0.2 },
  };
}
function farolDia(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "farol-dia",
    cena: (f) => <Vila frame={s(f) * 30} preset="dia" alvoSombra={[FAROL.x, FAROL.y, FAROL.z]} tamSombra={30} />,
    cam: (f, d) => {
      const u = f / d;
      return cam([lerp(FAROL.x - 80, FAROL.x - 70, u), lerp(32, 36, u), lerp(FAROL.z + 70, FAROL.z + 60, u)], [FAROL.x, FAROL.y + 12, FAROL.z], 30);
    },
  };
}
// ---------- lembrança: passarinho de sombra ----------
function lembrancaPassarinho(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "lembranca-passarinho",
    cena: (f) => {
      const ss = s(f);
      const u = (ss - t0) / 3.4;
      const bx = lerp(-1.6, 0.4, u) + Math.sin(ss * 1.3) * 0.2;
      const by = 1.55 + Math.sin(ss * 2.2) * 0.18;
      return (
        <>
          <Quarto t={ss} noite={1} />
          <Passarinho t={ss} p={[bx, by, QUARTO_FUNDO + 0.02]} escala={0.62} rotZ={Math.sin(ss * 2) * 0.15} op={0.9} />
          {/* mãozinhas fora de foco na frente da vela */}
          <group position={[-0.55, 0.92, -1.45]} rotation={[0, 0.2, 0]}>
            {[-1, 1].map((k) => (
              <mesh key={k} position={[k * 0.04, Math.sin(ss * 9 + k) * 0.012, 0]} rotation={[0, 0, k * 0.4 + Math.sin(ss * 9) * 0.2 * k]}>
                <boxGeometry args={[0.05, 0.11, 0.04]} />
                <meshStandardMaterial color="#efc29a" roughness={0.6} />
              </mesh>
            ))}
          </group>
        </>
      );
    },
    cam: (f, d) => cam([lerp(-0.2, 0.0, f / d), 1.25, 0.9], [-0.4, 1.4, QUARTO_FUNDO], 44, { foco: [-0.4, 1.5, QUARTO_FUNDO], bokeh: 5 }),
    grade: LEMBRANCA,
  };
}
function naraPensa(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "nara-pensa",
    cena: (f) => {
      const ss = s(f);
      return (
        <>
          <Quarto t={ss} />
          <Ator k="nara" p={NARA_CAMA} pose={sentada({ cabecaY: -0.35, cabecaZ: 0.12, cabecaX: -0.1 })} e={{ olhos: "normal", boca: "reta", sob: "triste", olharY: -0.5, olharX: -0.5 }} sombra={false} s={ss} />
          <SilNara pose={sentada({ cabecaY: 0.5 })} />
          <SilJuca pose={sentada({ cabecaZ: -0.25 })} x={NARA_CAMA[0] + 1.3} op={0.55} />
        </>
      );
    },
    cam: (f, d) => cam([lerp(-1.05, -1.1, f / d), 1.6, lerp(-0.05, -0.2, f / d)], [-1.6, 1.58, -1.15], 44),
  };
}

// ---------- NOITE ----------
function noiteFeixe(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "noite-feixe",
    cena: (f) => <Vila frame={(s(f) - 8) * 30} preset="noite" feixe={1} alvoSombra={[0, 0, -10]} tamSombra={40} />,
    cam: (f, d) => {
      const u = f / d;
      return cam([lerp(-30, -26, u), lerp(22, 20, u), lerp(46, 40, u)], [lerp(30, 34, u), 14, lerp(-60, -64, u)], 48);
    },
  };
}
const AC_NOITE: V3 = [-6.0, 0, MURO_Z + 1.6];
function acendedorAvisa(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "acendedor-avisa",
    cena: (f) => {
      const ss = s(f);
      const vira = smooth(W("a2", "fica") - 0.6, W("a2", "fica") - 0.1, ss);
      return (
        <>
          <Vila frame={ss * 30} preset="noite" feixe={1} alvoSombra={AC_NOITE} tamSombra={10}  />
          <Muro />
          <Ator k="acendedor" p={AC_NOITE} r={lerp(-0.6, 0.35, vira)} pose={{ bracoD: -2.1 * (1 - vira) - 0.3, bracoE: -0.5, cabecaX: -0.2 * (1 - vira) }} e={{ olhos: "determinado", boca: fala(ss, ["a2"]), sob: "brava" }} naMao={<VaraNaMao acesa={1} />} naMaoE={<LampiaoNaMao t={ss} luz={1} />} />
        </>
      );
    },
    cam: (f, d) => {
      const h = cabeca(AC_NOITE, "acendedor");
      return cam([h[0] + 0.9, h[1] - 0.3, h[2] + lerp(3.2, 2.5, f / d)], [h[0], h[1] - 0.15, h[2]], 38);
    },
  };
}
function sombraCabecas(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "sombra-cabecas",
    cena: (f) => {
      const ss = s(f);
      const u = (ss - t0) / 4;
      const x = lerp(-10.5, -6.5, Math.min(u, 0.7));
      const fase = ss * 5.5;
      const vira = smooth(t0 + 2.9, t0 + 3.3, ss);
      const viraSombra = smooth(t0 + 3.3, t0 + 3.8, ss);
      const anda = u < 0.7 ? andar(fase, 0.4, 0.3) : {};
      const P: V3 = [x, 0, MURO_Z + 1.4];
      return (
        <>
          <Vila frame={ss * 30} preset="noite" alvoSombra={P} tamSombra={10}  />
          <Muro />
          <Ator k="acendedor" p={P} r={lerp(-Math.PI / 2 + Math.PI, 0.3, vira) * 0 + lerp(Math.PI / 2, 0.2, vira)} pose={{ ...anda, bracoE: -0.4 }} e={{ olhos: "determinado", boca: "reta", sob: "brava" }} naMaoE={<LampiaoNaMao t={ss} luz={1.2} />} sombra={false} />
          <SombraParede k="acendedor" p={[x + 1.7 + viraSombra * 0.3, 0.05, MURO_Z + 0.012]} pose={{ ...anda, bracoE: -0.4 }} escala={1.5} alonga={1.0} op={1} extra={<CabecasExtras t={ss} n={4} />} />
        </>
      );
    },
    cam: (f, d) => cam([lerp(-7.4, -6.8, f / d), 1.7, MURO_Z + 9.0], [-7.4, 2.35, MURO_Z], 54),
  };
}

// ---------- LADEIRA: carroça ----------
const NARA_LAD: V3 = [0.4, 0, -17.4];
const carroZ = (ss: number) => {
  const tA = 45.6;
  const tB = W("n04", "puxou") + 0.15; // passa pela Nara
  const u = (ss - tA) / (tB - tA);
  return u < 1 ? lerp(-50, NARA_LAD[2], clamp(u) * clamp(u) * 0.55 + clamp(u) * 0.45) : NARA_LAD[2] + (ss - tB) * 9;
};
const Carro: React.FC<{ ss: number }> = ({ ss }) => {
  const z = carroZ(ss);
  const y = ladY(z);
  const ang = z < -18 ? Math.atan(0.16) : 0;
  return (
    <group position={[0.3, y, z]} rotation={[ang, 0, Math.sin(ss * 13) * 0.03]}>
      <Carroca roda={ss * 8} perde={clamp((ss - W("n04", "desceu")) / 1.4) * 0.8} />
    </group>
  );
};
function carrocaDesce(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "carroca-desce",
    cena: (f) => {
      const ss = s(f);
      return (
        <>
          <Vila frame={ss * 30} preset="dia" alvoSombra={[0, 3, -32]} tamSombra={26} />
          <Carro ss={ss} />
        </>
      );
    },
    cam: (f, d) => {
      const ss = s(f);
      const z = carroZ(ss);
      return cam([1.3, 1.25, NARA_LAD[2] + 0.5], [0.3, ladY(z) + 0.8, z], 24, { roll: 0.03 });
    },
  };
}
function naraCongela(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "nara-congela",
    cena: (f) => {
      const ss = s(f);
      return (
        <>
          <Vila frame={ss * 30} preset="dia" alvoSombra={NARA_LAD} tamSombra={8} />
          <Ator k="nara" p={NARA_LAD} r={Math.PI} pose={{ bracoE: -0.3, bracoD: -0.3, bracoEz: 0.4, bracoDz: 0.4 }} e={{ olhos: "bolinha", boca: "aberta", sob: "alta", suor: true }} />
        </>
      );
    },
    cam: (f, d) => {
      const h = cabeca(NARA_LAD);
      const tr = tremida(f, 0.02, 3);
      return cam([h[0] + tr[0], h[1] + 0.1 + tr[1], h[2] - lerp(1.5, 1.2, f / d)], h, 36);
    },
  };
}
function puxao(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "puxao",
    cena: (f) => {
      const ss = s(f);
      const pux = smoother(W("n04", "puxou") - 0.05, W("n04", "puxou") + 0.35, ss);
      const x = lerp(NARA_LAD[0], -2.4, pux);
      const P: V3 = [x, 0, NARA_LAD[2]];
      const tomb = smooth(W("n04", "puxou") + 0.2, W("n04", "puxou") + 0.6, ss);
      return (
        <>
          <Vila frame={ss * 30} preset="dia" alvoSombra={P} tamSombra={10} />
          <Carro ss={ss} />
          <Ator k="nara" p={P} r={Math.PI} pose={{ bracoE: -0.4 - pux * 1.2, bracoD: -0.4, bracoEz: 0.4 + pux * 0.6, bracoDz: 0.5, tronco: -0.2 * pux, cabecaZ: 0.3 * pux, pernaE: -0.3 * pux, pernaD: 0.3 * pux }} e={{ olhos: "bolinha", boca: "aberta", sob: "alta" }} />
          {/* a sombrinha no chão segurando a sombra dela e puxando */}
          <SombraChao k="juca" p={[x - 0.6 - (1 - pux) * 0.4, 0, NARA_LAD[2] + 0.7]} ang={SOMBRA_DIA - 0.2} comp={1.25} op={0.75} pose={{ bracoD: -1.6, bracoDz: 1.0, tronco: 0.3 * tomb, pernaE: -0.5, pernaD: 0.4 }} />
        </>
      );
    },
    cam: (f, d) => cam([lerp(-4.0, -4.2, f / d), 5.6, NARA_LAD[2] + 3.2], [-1.2, 0.0, NARA_LAD[2] - 0.3], 50),
    mb: 3,
  };
}
function cacoCai(t0: number): Plano {
  const s = S(t0);
  const N: V3 = [-2.4, 0, NARA_LAD[2]];
  return {
    t0,
    nome: "caco-cai",
    cena: (f) => {
      const ss = s(f);
      const cai = smoother(t0, t0 + 0.4, ss);
      return (
        <>
          <Vila frame={ss * 30} preset="dia" alvoSombra={N} tamSombra={10} />
          <Carro ss={ss} />
          <Ator k="nara" p={[N[0], -0.18, N[2]]} r={Math.PI - 0.4} pose={{ pernaE: -1.5, pernaD: -1.4, bracoE: 0.5, bracoD: 0.5, bracoEz: 0.3, bracoDz: 0.3 }} e={{ olhos: "bolinha", boca: "o", sob: "alta" }} />
          <Ator k="caco" p={[N[0] - 1.5, -0.2 * cai, N[2] + 0.4]} r={Math.PI - 0.9} pose={{ pernaE: -1.5 * cai, pernaD: -1.3 * cai, bracoE: -1.6, bracoD: -1.9, tronco: -0.25 * cai }} e={{ olhos: "fechado", boca: "aberta", sob: "alta" }} />
        </>
      );
    },
    cam: (f, d) => cam([N[0] - 0.6, 1.1, N[2] - lerp(4.0, 3.6, f / d)], [N[0] - 0.8, 0.5, N[2]], 54),
  };
}

// ---------- o desenho no muro ----------
const MX = -8.5; // centro do desenho no muro
function desenhaCasa(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "desenha-casa",
    cena: (f) => {
      const ss = s(f);
      const u = smoother(t0 + 0.2, t0 + 2.9, ss);
      const tr = Math.min(7.999, u * 8);
      // a sombrinha acompanha a ponta do traço
      const xs = MX - 1.1 + (tr / 8) * 2.4;
      return (
        <>
          <Vila frame={ss * 30} preset="dia" alvoSombra={[MX, 0, MURO_Z + 2]} tamSombra={10} />
          <Muro />
          <DesenhoCasa p={[MX, 0.25, MURO_Z + 0.012]} u={u} fam={0} />
          <SombraParede k="juca" p={[xs - 0.4, 0.05, MURO_Z + 0.014]} pose={{ bracoD: -2.2 + Math.sin(ss * 6) * 0.4, bracoDz: 0.2 }} escala={1} op={0.85} />
        </>
      );
    },
    cam: (f, d) => cam([MX + 0.2, 1.45, MURO_Z + lerp(5.0, 4.4, f / d)], [MX, 1.25, MURO_Z], 42),
  };
}
function familia(t0: number): Plano {
  const s = S(t0);
  const tJ = W("n04", "menino");
  return {
    t0,
    nome: "familia",
    cena: (f) => {
      const ss = s(f);
      const fam = clamp((ss - (W("n04", "pai") - 0.15)) / (tJ + 0.25 - W("n04", "pai")) * 1.0);
      return (
        <>
          <Vila frame={ss * 30} preset="dia" alvoSombra={[MX, 0, MURO_Z + 2]} tamSombra={10} />
          <Muro />
          <DesenhoCasa p={[MX, 0.25, MURO_Z + 0.012]} u={1} fam={fam} destaque={Math.max(0, ss - tJ)} />
          <SombraParede k="juca" p={[MX + 1.6, 0.05, MURO_Z + 0.014]} pose={{ bracoE: -1.2, bracoEz: 0.6 }} escala={1} op={0.85} />
        </>
      );
    },
    cam: (f, d) => {
      const ss = s(f);
      const z = lerp(4.4, 3.4, smoother(t0, tJ + 0.4, ss));
      return cam([MX + 0.1, 1.2, MURO_Z + z], [MX, 1.05, MURO_Z], 42);
    },
  };
}
function naraTres(t0: number): Plano {
  const s = S(t0);
  const P: V3 = [MX + 0.6, 0, MURO_Z + 2.6];
  return {
    t0,
    nome: "nara-tres",
    cena: (f) => {
      const ss = s(f);
      return (
        <>
          <Vila frame={ss * 30} preset="dia" alvoSombra={P} tamSombra={8} />
          <Muro />
          <DesenhoCasa p={[MX, 0.25, MURO_Z + 0.012]} u={1} fam={1} />
          <Ator k="nara" p={P} r={Math.PI + 0.15} pose={{ cabecaX: -0.05 }} e={{ olhos: "bolinha", boca: "tremida", sob: "triste", olharY: -0.2 }} />
        </>
      );
    },
    cam: (f, d) => {
      const h = cabeca(P);
      const u = f / d;
      return cam([h[0] + 0.25, h[1] - lerp(0.25, 0.05, u), h[2] - lerp(1.15, 1.35, u)], [h[0], h[1] + lerp(0.0, 0.08, u), h[2]], 36);
    },
  };
}
function apontaFarol(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "aponta-farol",
    cena: (f) => {
      const ss = s(f);
      const est = smooth(t0 + 0.1, t0 + 0.7, ss);
      return (
        <>
          <Vila frame={ss * 30} preset="dia" alvoSombra={[MX, 0, MURO_Z + 2]} tamSombra={12} />
          <Muro />
          <DesenhoCasa p={[MX, 0.25, MURO_Z + 0.012]} u={1} fam={1} />
          <SombraParede k="juca" p={[MX + 1.9, 0.05, MURO_Z + 0.014]} pose={{ bracoD: -2.2 * est, bracoDz: 0.9 * est }} escala={1} op={0.85} />
          {/* braço que estica pela parede */}
          <mesh position={[MX + 2.35 + est * 1.2, 1.32 + est * 0.42, MURO_Z + 0.016]} rotation={[0, 0, 0.32]}>
            <planeGeometry args={[0.1 + est * 2.4, 0.09]} />
            <meshBasicMaterial color="#07070d" transparent opacity={0.85 * est} depthWrite={false} />
          </mesh>
        </>
      );
    },
    cam: (f, d) => {
      const ss = s(f);
      const pan = smoother(t0 + 0.8, t0 + 1.9, ss);
      const look = mix3([MX + 1.5, 1.4, MURO_Z], [FAROL.x, FAROL.y + 12, FAROL.z], pan);
      return cam(mix3([MX + 1.0, 1.5, MURO_Z + 4.6], [MX + 4, 16, MURO_Z + 16], pan), look, lerp(44, 28, pan));
    },
  };
}

export const PLANOS_1: Plano[] = [
  quartoAcorda(0),
  quartoDuas(2.6),
  quartoAcena(3.8),
  quartoOlhaLado(5.0),
  quartoMaoDada(6.72),
  acendedorOlha(7.95),
  acendedorFala(10.2),
  maeJanelas(13.2),
  cacoGuarda(15.55),
  chifrinho(17.4),
  aereoVila(19.05),
  acendedorPoste(21.5),
  apagadoRua(24.0),
  apagadoClose(26.15),
  farolDia(29.1),
  lembrancaPassarinho(31.4),
  naraPensa(34.9),
  noiteFeixe(36.5),
  acendedorAvisa(39.15),
  sombraCabecas(42.05),
  carrocaDesce(46.1),
  naraCongela(48.55),
  puxao(49.15),
  cacoCai(51.7),
  desenhaCasa(52.85),
  familia(55.9),
  naraTres(59.0),
  apontaFarol(61.35),
];
export const _p1 = { C, LAMPADA, INSERT_G };
