// Planos 1:03–2:55 (partida, floresta, Farol, clímax, cura, gancho final, pergunta).
import * as THREE from "three";
import React from "react";
import { Plano, CamF, FPS, W, C, fala, Ator, cabeca, lerp, smooth, smoother, clamp, andar, ponta, V3, LEMBRANCA, tremida, mix3, rng } from "./kit";
import { Vila, ARCO, FAROL, LAMPADA, CASA_NARA, ladY } from "./vila";
import { Quarto, Floresta, trilhaX, TRONCOS, SalaLampada, LAMP_IN, MANIVELA, PAREDE_FAROL, Cozinha, COZ_FUNDO, QUARTO_FUNDO } from "./interiores";
import { SombraParede, SombraChao, CabecasExtras, Passarinho, Pote, Bando, gerarBando, Sugadas } from "./sombras";
import { GuardaChuvaNaMao, LampiaoNaMao, LampiaoAcendedor, Vela } from "./objetos";
import { Povo, gerarPessoas, Estado } from "./povo";
import { LampiaoMao } from "../bussola/filme/personagens";
import { ESCALA } from "./boneco";

const cam = (pos: V3, look: V3, fov: number, o: Partial<CamF> = {}): CamF => ({ pos, look, fov, ...o });
const S = (t0: number) => (f: number) => t0 + f / FPS;
const LanternaNara: React.FC<{ luz?: number; s?: number }> = ({ luz = 1.6, s = 0 }) => (
  <group position={[0, -0.3, 0]} scale={1 / ESCALA}>
    <LampiaoMao luz={luz} tremor={Math.sin(s * 11) * 0.4} />
  </group>
);
// gesto de "levantar a lanterna": braço direito à frente
const segura = { bracoD: -0.9, bracoDz: -0.1 };

// ================= PARTIDA (noite) =================
function fugaRua(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "fuga-rua",
    cena: (f) => {
      const ss = s(f);
      const x = lerp(1.5, 8.5, (ss - t0) / 4);
      const fase = ss * 5;
      const pop = smoother(66.45, 66.6, ss);
      const susto = smooth(66.45, 66.6, ss) * (1 - smooth(67.0, 67.3, ss));
      return (
        <>
          <Vila frame={ss * 30} preset="noite" feixe={1} alvoSombra={[x, 0, 13]} tamSombra={10} />
          <Ator k="nara" p={[x, susto * 0.12, 13.2]} r={Math.PI / 2} pose={{ ...ponta(fase), ...segura }} e={{ olhos: susto > 0.3 ? "bolinha" : "determinado", boca: susto > 0.3 ? "aberta" : "reta", sob: susto > 0.3 ? "alta" : "normal" }} naMao={<LanternaNara s={ss} />} />
          <Ator k="caco" p={[x - 1.1, susto * 0.15, 12.6]} r={Math.PI / 2} pose={{ ...ponta(fase + 1), bracoD: -1.4 - pop * 0.9, bracoE: -0.9 }} e={{ olhos: susto > 0.3 ? "bolinha" : "normal", boca: susto > 0.3 ? "aberta" : "reta", sob: "alta" }} naMao={<GuardaChuvaNaMao abre={pop} incl={-0.5} />} />
        </>
      );
    },
    cam: (f, d) => {
      const x = lerp(1.5, 8.5, f / d);
      return cam([x + 3.6, 0.9, 15.6], [x - 0.2, 1.0, 12.9], 50);
    },
    mb: 1,
  };
}
const AC_ARCO: V3 = [ARCO.x - 1.2, 0, 0.2];
function arcoAcendedor(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "arco-acendedor",
    cena: (f) => {
      const ss = s(f);
      const sai = smoother(t0 + 0.1, t0 + 1.1, ss);
      const P: V3 = [AC_ARCO[0] + 1.6 * (1 - sai), 0, AC_ARCO[2]];
      return (
        <>
          <Vila frame={ss * 30} preset="noite" alvoSombra={AC_ARCO} tamSombra={10} />
          <Ator k="acendedor" p={P} r={-Math.PI / 2} pose={{ ...andar(ss * 4 * (1 - sai), 0.3, 0.2), bracoE: -2.2 * sai, bracoEz: 0.1 }} e={{ olhos: "determinado", boca: "reta", sob: "brava" }} naMaoE={<LampiaoNaMao t={ss} luz={1.6} />} />
          <Ator k="nara" p={[AC_ARCO[0] - 5.0, 0, 0.9]} r={Math.PI / 2} pose={{ ...segura, cabecaX: -0.1 }} e={{ olhos: "bolinha", boca: "o", sob: "alta" }} naMao={<LanternaNara s={ss} luz={1.2} />} />
          <Ator k="caco" p={[AC_ARCO[0] - 5.4, 0, -0.5]} r={Math.PI / 2} pose={{ bracoD: -0.3 }} e={{ olhos: "bolinha", boca: "aberta", sob: "alta" }} naMao={<GuardaChuvaNaMao abre={1} incl={-0.5} />} />
        </>
      );
    },
    cam: (f, d) => cam([AC_ARCO[0] - 7.6, 1.3, lerp(2.4, 2.1, f / d)], [AC_ARCO[0] - 0.4, 1.8, 0.1], 46),
  };
}
function acendedorAmeaca(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "acendedor-ameaca",
    cena: (f) => {
      const ss = s(f);
      return (
        <>
          <Vila frame={ss * 30} preset="noite" alvoSombra={AC_ARCO} tamSombra={8} />
          <Ator k="acendedor" p={AC_ARCO} r={-Math.PI / 2} pose={{ bracoE: -2.2, bracoEz: 0.1, tronco: 0.1 * smooth(t0, t0 + 2, ss), cabecaX: 0.12 }} e={{ olhos: "determinado", boca: fala(ss, ["a3"]), sob: "brava", olharY: 0.4 }} naMaoE={<LampiaoNaMao t={ss} luz={2.2} />} />
        </>
      );
    },
    cam: (f, d) => {
      const h = cabeca(AC_ARCO, "acendedor");
      return cam([h[0] - lerp(2.0, 1.45, f / d), h[1] - 0.45, h[2] + 0.3], [h[0], h[1] - 0.05, h[2] - 0.05], 36);
    },
  };
}
function lampiaoPreso(t0: number): Plano {
  const s = S(t0);
  const L: V3 = [AC_ARCO[0] - 0.75, 1.55, AC_ARCO[2] - 0.55];
  return {
    t0,
    nome: "lampiao-preso",
    cena: (f) => {
      const ss = s(f);
      return (
        <>
          <Vila frame={ss * 30} preset="noite" alvoSombra={AC_ARCO} tamSombra={8} lampioes={2} />
          <Ator k="acendedor" p={AC_ARCO} r={-Math.PI / 2} pose={{ bracoE: -0.2 }} e={{ olhos: "determinado", boca: "reta", sob: "brava" }} />
          <group position={L} scale={2.2}>
            <LampiaoAcendedor t={ss * 1.6} luz={0.25} />
          </group>
        </>
      );
    },
    cam: (f, d) => cam([L[0] - lerp(1.6, 1.3, f / d), L[1] - 0.25, L[2] + 0.05], [L[0], L[1] - 0.3, L[2]], 36, { foco: [L[0], L[1] - 0.3, L[2]], bokeh: 6 }),
    grade: { bloom: 0.7 },
  };
}
function passamCorrendo(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "passam-correndo",
    cena: (f) => {
      const ss = s(f);
      const u = (ss - t0) / 0.8;
      const fase = ss * 14;
      return (
        <>
          <Vila frame={ss * 30} preset="noite" alvoSombra={AC_ARCO} tamSombra={10} />
          <Ator k="acendedor" p={AC_ARCO} r={-Math.PI / 2 + 0.6 * u} pose={{ bracoE: -1.2, bracoD: -1.4 * u, bracoDz: 0.6 }} e={{ olhos: "bolinha", boca: "aberta", sob: "brava" }} naMaoE={<LampiaoNaMao t={ss} luz={1.4} />} />
          <Ator k="nara" p={[lerp(AC_ARCO[0] - 3, AC_ARCO[0] + 4, u), 0, 1.3]} r={Math.PI / 2} pose={andar(fase, 0.9, 1)} e={{ olhos: "determinado", boca: "aberta", sob: "normal" }} naMao={<LanternaNara s={ss} />} />
          <Ator k="caco" p={[lerp(AC_ARCO[0] - 3.6, AC_ARCO[0] + 3.4, u), 0, -1.1]} r={Math.PI / 2} pose={andar(fase + 1, 0.9, 1)} e={{ olhos: "fechado", boca: "aberta", sob: "alta" }} naMao={<GuardaChuvaNaMao abre={0} />} />
        </>
      );
    },
    cam: (f, d) => cam([AC_ARCO[0] + 3.2, 1.0, lerp(0.4, 0.2, f / d)], [AC_ARCO[0] - 1, 1.2, lerp(0.6, -0.6, f / d)], 50),
    mb: 4,
  };
}

// ================= FLORESTA =================
const zFl = (ss: number, t0: number, v = 1.1) => lerp(4, -4, 0) - (ss - t0) * v;
function florestaEscura(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "floresta-escura",
    cena: (f) => {
      const ss = s(f);
      const z = 2 - (ss - t0) * 0.9;
      const fase = ss * 4.5;
      return (
        <>
          <Floresta t={ss} />
          <Ator k="nara" p={[trilhaX(z) + 0.3, 0, z]} r={Math.PI} pose={{ ...andar(fase, 0.35, 0.3), ...segura }} e={{ olhos: "bolinha", boca: "reta", sob: "alta" }} naMao={<LanternaNara s={ss} luz={2.2} />} />
          <Ator k="caco" p={[trilhaX(z) - 0.45, 0, z + 0.7]} r={Math.PI} pose={{ ...andar(fase + 1, 0.35, 0.3), bracoE: -0.6 }} e={{ olhos: "bolinha", boca: "o", sob: "alta", suor: true }} naMao={<GuardaChuvaNaMao abre={0} />} />
        </>
      );
    },
    cam: (f, d) => {
      const z = 2 - (f / d) * 1.8;
      return cam([trilhaX(z) - 0.3, 0.9, z - 2.6], [trilhaX(z), 1.15, z + 0.3], 50);
    },
    grade: { bloom: 0.9, preto: 0.02 },
  };
}
function sombraTroncos(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "sombra-troncos",
    cena: (f) => {
      const ss = s(f);
      const z = 0.5 - (ss - t0) * 0.9;
      const zs = z - 2.6 - Math.sin((ss - t0) * 2.2) * 0.25;
      const aceno = Math.sin(ss * 9) * 0.5;
      const vira = Math.sin((ss - t0) * 1.4) > 0 ? 1 : 0;
      return (
        <>
          <Floresta t={ss} />
          <Ator k="nara" p={[trilhaX(z), 0, z]} r={Math.PI} pose={{ ...andar(ss * 4.5, 0.35, 0.3), ...segura }} e={{ olhos: "bolinha", boca: "o", sob: "alta" }} naMao={<LanternaNara s={ss} luz={3.2} />} />
          <SombraChao k="juca" p={[trilhaX(zs) + 0.1, 0, zs]} ang={Math.PI * vira} comp={1.5} op={0.8} pose={{ bracoD: -2.6, bracoDz: 0.3 + aceno, ...andar(ss * 10 * (1 - vira), 0.6, 0.6) }} />
        </>
      );
    },
    cam: (f, d) => {
      const z = 0.5 - (f / d) * 2.5;
      return cam([trilhaX(z) + 1.5, 2.4, z + 1.4], [trilhaX(z - 2.6) - 0.2, 0.15, z - 2.7], 52);
    },
    grade: { bloom: 0.9 },
  };
}
// luzes frias dos potes entre as árvores
const LUZES: V3[] = (() => {
  const r = rng(91);
  return Array.from({ length: 110 }, () => [(r() - 0.5) * 50, 0.8 + r() * 0.6, -14 - r() * 40] as V3);
})();
const luzMat = new THREE.MeshBasicMaterial({ color: new THREE.Color(1.4, 1.9, 2.4), toneMapped: false });
function luzesAparecem(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "luzes-aparecem",
    cena: (f) => {
      const ss = s(f);
      const n = ss < W("n06", "uma") ? 0 : ss < W("n06", "dez") ? 1 : ss < W("n06", "cem") ? 10 : Math.min(110, 10 + Math.floor((ss - W("n06", "cem")) * 200));
      return (
        <>
          <Floresta t={ss} nevoa={0.6} />
          {LUZES.slice(0, n).map((p, i) => (
            <mesh key={i} position={[p[0], p[1] + Math.sin(ss * 2 + i) * 0.05, p[2]]} material={luzMat}>
              <sphereGeometry args={[0.14, 8, 6]} />
            </mesh>
          ))}
          <Ator k="nara" p={[trilhaX(-3) + 0.4, 0, -3]} r={Math.PI} pose={{ ...segura, cabecaX: -0.05 }} e={{ olhos: "bolinha", boca: "o", sob: "alta" }} naMao={<LanternaNara s={ss} luz={0.8} />} />
          <Ator k="caco" p={[trilhaX(-3) - 0.5, 0, -2.6]} r={Math.PI + 0.2} e={{ olhos: "bolinha", boca: "aberta", sob: "alta" }} naMao={<GuardaChuvaNaMao abre={0} />} />
        </>
      );
    },
    cam: (f, d) => cam([trilhaX(-3) + 0.1, 2.15, lerp(-0.6, -1.1, f / d)], [trilhaX(-3) + 0.3, 1.0, -22], 46),
    grade: { bloom: 1.4 },
  };
}
// a fila de Apagados atravessando a floresta (da esquerda para a direita, subindo para o Farol)
const FILA = gerarPessoas(90, 11);
const filaEstado = (zF: number) => (i: number, t: number, p: { ph: number }): Estado => {
  const x = -30 + ((i * 1.25 + t * 1.1) % 60);
  return { x, y: 0, z: zF + Math.sin(i * 1.7) * 0.25, rot: Math.PI / 2, passo: t * 5 + p.ph, pote: true, cor: 0, rosto: 0 };
};
const LuzesFila: React.FC<{ t: number }> = ({ t }) => (
  <>
    {[-12, -4, 4, 12].map((x0, i) => (
      <pointLight key={i} position={[-30 + ((x0 + 30 + t * 1.1) % 60), 1.1, -11.6]} color="#bfe6ff" intensity={9} distance={9} decay={2} />
    ))}
  </>
);
function filaApagados(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "fila-apagados",
    cena: (f) => {
      const ss = s(f);
      return (
        <>
          <Floresta t={ss} nevoa={0.5} />
          <Povo pessoas={FILA} t={ss} estado={filaEstado(-12)} />
          <LuzesFila t={ss} />
          <Ator k="nara" p={[trilhaX(-6) + 0.6, 0, -6]} r={Math.PI} pose={{ ...segura }} e={{ olhos: "bolinha", boca: "reta", sob: "alta" }} naMao={<LanternaNara s={ss} luz={0.6} />} />
        </>
      );
    },
    cam: (f, d) => cam([trilhaX(-6) - 1.6, lerp(1.7, 1.5, f / d), lerp(-3.4, -3.8, f / d)], [lerp(-1, 1, f / d), 1.0, -12], 52),
    grade: { bloom: 1.2 },
  };
}
function apagadoPassa(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "apagado-passa",
    cena: (f) => {
      const ss = s(f);
      const x = lerp(-3.2, 1.4, (ss - t0) / 1.05);
      return (
        <>
          <Floresta t={ss} nevoa={0.5} />
          <Povo pessoas={FILA} t={ss} estado={filaEstado(-12)} />
          <LuzesFila t={ss} />
          <Ator k="ferreiro" p={[x, 0, -9.4]} r={Math.PI / 2} pose={{ ...andar(ss * 5, 0.3, 0.2), bracoE: -1.2, bracoD: -1.2 }} e={{ olhos: "semi", boca: "nenhuma", sob: "nenhuma" }} cinza="apgFer" cinzaV={1} sombra={false} />
          <Ator k="nara" p={[trilhaX(-8.2) + 0.25, 0, -8.2]} r={Math.PI + 0.15} pose={{ ...segura, tronco: -0.1 }} e={{ olhos: "bolinha", boca: "fechadaTriste", sob: "alta", suor: true }} naMao={<LanternaNara s={ss} luz={0.3} />} />
        </>
      );
    },
    cam: (f, d) => cam([trilhaX(-11) - 0.2, 1.35, -11.0], [trilhaX(-8.2) + 0.25, 1.25, -8.2], 50),
    grade: { bloom: 1.0 },
  };
}
const AVO: V3 = [-1.2, 0, -11.6];
function cacoAvo(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "caco-avo",
    cena: (f) => {
      const ss = s(f);
      const aponta = smooth(t0 + 0.6, t0 + 1.2, ss);
      const xA = AVO[0] + (ss - t0) * 0.4;
      return (
        <>
          <Floresta t={ss} nevoa={0.5} />
          <Ator k="avo" p={[xA, 0, AVO[2]]} r={Math.PI / 2 + 0.3} pose={{ ...andar(ss * 4, 0.25, 0.1), bracoE: -1.2, bracoD: -1.2 }} e={{ olhos: "semi", boca: "nenhuma", sob: "nenhuma" }} cinza="apgAvo" cinzaV={1} sombra={false} naMao={<group position={[0.9, -0.6, 1.2]} scale={1 / ESCALA}><Pote t={ss} seed={8} /></group>} />
          <Ator k="caco" p={[0.6, 0, -8.6]} r={Math.PI - 0.5} pose={{ bracoD: -1.6 * aponta, bracoDz: -0.2 * aponta, tronco: 0.1 * aponta }} e={{ olhos: aponta > 0.5 ? "bolinha" : "normal", boca: fala(ss, ["c1"], aponta > 0.5 ? "o" : "reta"), sob: "alta", lagrima: ss > W("c1", "avo") }} naMao={<GuardaChuvaNaMao abre={0} />} />
          <Ator k="nara" p={[1.5, 0, -8.2]} r={Math.PI - 0.2} pose={{ ...segura }} e={{ olhos: "bolinha", boca: "o", sob: "alta" }} naMao={<LanternaNara s={ss} luz={0.8} />} />
        </>
      );
    },
    cam: (f, d) => cam([lerp(-2.4, -2.2, f / d), 1.35, -13.0], [0.8, 1.15, -8.6], 50),
    grade: { bloom: 1.0 },
  };
}
function seloPote(t0: number): Plano {
  const s = S(t0);
  const P: V3 = [0, 1.05, -10];
  return {
    t0,
    nome: "selo-pote",
    cena: (f) => {
      const ss = s(f);
      return (
        <>
          <Floresta t={ss} nevoa={0.4} />
          <group position={P} rotation={[0.1, -0.3, 0]} scale={2.0}>
            <Pote t={ss} seed={4} luz={0.6} />
          </group>
        </>
      );
    },
    cam: (f, d) => cam([P[0] + 0.05, P[1] + 0.72, P[2] + lerp(1.4, 1.0, f / d)], [P[0], P[1] + 0.62, P[2]], 34, { foco: [P[0], P[1] + 0.7, P[2] + 0.3], bokeh: 5 }),
    grade: { bloom: 0.9 },
  };
}

// ================= O FAROL =================
const POTEIROS = gerarPessoas(6, 21);
const poteirosEstado = (ss: number) => (i: number): Estado => {
  const a = -0.6 + i * 0.32;
  return { x: Math.sin(a) * 3.4, y: 0, z: Math.cos(a) * 3.4, rot: a + Math.PI, pote: true, cor: 0, rosto: 0, inclina: 0.15 + Math.sin(ss * 2 + i) * 0.05 };
};
function farolRevela(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "farol-revela",
    cena: (f) => {
      const ss = s(f);
      return (
        <>
          <SalaLampada t={ss} giro={ss * 0.4} />
          <Povo pessoas={POTEIROS} t={ss} estado={poteirosEstado(ss)} />
          <Sugadas t={ss} de={[[-1.2, 1.2, 2.4], [0.4, 1.2, 3.1], [1.6, 1.2, 2.6], [-0.4, 1.2, 3.3]]} alvo={LAMP_IN} cam={[0, 2, 7]} />
          <Ator k="nara" p={[-1.8, 0, 5.6]} r={Math.PI - 0.1} pose={{ cabecaX: -0.2 }} e={{ olhos: "bolinha", boca: "o", sob: "alta" }} />
          <Ator k="caco" p={[-2.6, 0, 6.0]} r={Math.PI - 0.3} pose={{ cabecaX: -0.2 }} e={{ olhos: "bolinha", boca: "aberta", sob: "alta" }} />
        </>
      );
    },
    cam: (f, d) => cam([lerp(-3.2, -2.9, f / d), lerp(1.7, 2.0, f / d), lerp(7.6, 7.2, f / d)], [0.2, 2.4, 0], 52),
    grade: { bloom: 1.2 },
  };
}
function fiosPraca(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "fios-praca",
    cena: (f) => <Vila frame={s(f) * 30} preset="noite" feixe={1} alvoSombra={[60, 0, -60]} tamSombra={60} lampioes={5} fios={2.5} />,
    cam: (f, d) => {
      const u = smoother(0, 1, f / d);
      const de = new THREE.Vector3(FAROL.x - 36, FAROL.y + 16, FAROL.z + 30);
      const para = new THREE.Vector3(36, 20, -10);
      const p = de.clone().lerp(para, u);
      return cam([p.x, p.y, p.z], [lerp(60, 0, u), lerp(12, 4, u), lerp(-60, 0, u)], 52);
    },
  };
}
// gato no telhado
const Gato: React.FC<{ p: V3; r?: number }> = ({ p, r = 0 }) => {
  const m = React.useMemo(() => new THREE.MeshStandardMaterial({ color: "#e8a050", roughness: 0.7 }), []);
  return (
    <group position={p} rotation={[0, r, 0]}>
      <mesh position={[0, 0.16, 0]} material={m} castShadow>
        <boxGeometry args={[0.2, 0.2, 0.42]} />
      </mesh>
      <mesh position={[0, 0.3, 0.24]} material={m} castShadow>
        <boxGeometry args={[0.2, 0.18, 0.18]} />
      </mesh>
      {[-1, 1].map((k) => (
        <mesh key={k} position={[k * 0.06, 0.42, 0.24]} material={m}>
          <coneGeometry args={[0.035, 0.07, 4]} />
        </mesh>
      ))}
      <mesh position={[0, 0.3, -0.28]} rotation={[0.8, 0, 0]} material={m}>
        <boxGeometry args={[0.04, 0.3, 0.04]} />
      </mesh>
    </group>
  );
};
function gatoSombra(t0: number): Plano {
  const s = S(t0);
  const G: V3 = [-2.0, 0, -28.6];
  return {
    t0,
    nome: "gato-sombra",
    cena: (f) => {
      const ss = s(f);
      const tira = smooth(t0 + 1.2, t0 + 2.6, ss);
      const Gy = ladY(G[2]) + 0.02;
      return (
        <>
          <Vila frame={(ss + 20) * 30} preset="noite" feixe={1.4} alvoSombra={[G[0], Gy, G[2]]} tamSombra={10} />
          <Gato p={[G[0], Gy, G[2]]} r={0.6} />
          <pointLight position={[G[0] + lerp(-6, 6, clamp((ss - t0) / 2.4)), Gy + 3, G[2] + 1]} color="#dff2ff" intensity={30} distance={9} decay={2} />
          {/* a sombra do gato descola e voa para o Farol */}
          <group position={[G[0] + 0.3 + tira * 3, Gy + 0.02 + tira * tira * 6, G[2] + 0.2 - tira * 5]} rotation={[-Math.PI / 2 + tira * 1.2, 0, 0.6 + tira]}>
            <mesh>
              <planeGeometry args={[0.32, 0.6]} />
              <meshBasicMaterial color="#05050a" transparent opacity={0.8 * (1 - tira * 0.5)} depthWrite={false} />
            </mesh>
          </group>
        </>
      );
    },
    cam: (f, d) => cam([G[0] - 1.4, ladY(G[2]) + 0.9, G[2] + lerp(2.0, 1.7, f / d)], [G[0] + 0.3, ladY(G[2]) + 0.6, G[2] - 0.4], 50),
  };
}
const JUCA_IN: V3 = [MANIVELA[0] + 0.7, 0, MANIVELA[2] + 0.05];
function jucaManivela(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "juca-manivela",
    cena: (f) => {
      const ss = s(f);
      const gira = ss * 1.6;
      return (
        <>
          <SalaLampada t={ss} giro={gira / 3} />
          <Ator k="juca" p={JUCA_IN} r={-Math.PI / 2} pose={{ bracoD: -1.7 + Math.sin(gira) * 0.5, bracoE: -1.5 + Math.sin(gira) * 0.5, tronco: 0.15 + Math.cos(gira) * 0.08, pernaE: 0.2, pernaD: -0.2 }} e={{ olhos: "semi", boca: "nenhuma", sob: "nenhuma" }} cinza="jucaC" cinzaV={1} sombra={false} />
        </>
      );
    },
    cam: (f, d) => {
      const u = smoother(0, 1, f / d);
      const h = cabeca(JUCA_IN, "juca");
      return cam([lerp(0.6, 1.3, u), lerp(1.75, h[1] + 0.25, u), lerp(1.9, 1.75, u)], mix3([MANIVELA[0], 1.25, MANIVELA[2]], h, u), lerp(40, 34, u));
    },
    grade: { bloom: 1.0 },
  };
}
const NARA_IN: V3 = [-1.0, 0, 3.6];
function sombraPara(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "sombra-para",
    cena: (f) => {
      const ss = s(f);
      return (
        <>
          <SalaLampada t={ss} giro={ss * 0.5} />
          <Ator k="nara" p={NARA_IN} r={Math.PI + 0.2} e={{ olhos: "bolinha", boca: "o", sob: "alta" }} />
          <SombraChao k="juca" p={[NARA_IN[0] - 0.7, 0, NARA_IN[2] + 0.1]} ang={Math.atan2(-(-1.0 - 0), -(3.6 - 0)) + Math.PI} comp={1.6} op={0.75} />
          <Ator k="juca" p={JUCA_IN} r={-Math.PI / 2} pose={{ bracoD: -1.6, bracoE: -1.5 }} e={{ olhos: "semi", boca: "nenhuma", sob: "nenhuma" }} cinza="jucaC" cinzaV={1} sombra={false} />
        </>
      );
    },
    cam: (f, d) => cam([lerp(-3.4, -3.6, f / d), 2.4, lerp(6.0, 6.2, f / d)], [-0.6, 0.3, 3.2], 52),
    grade: { bloom: 1.0 },
  };
}

// ================= CLÍMAX =================
function sombraCorre(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "sombra-corre",
    cena: (f) => {
      const ss = s(f);
      const u = smoother(t0 + 0.2, t0 + 1.8, ss);
      const de: V3 = [NARA_IN[0] - 0.7, 0, NARA_IN[2] + 0.1];
      const para: V3 = [JUCA_IN[0] - 0.3, 0, JUCA_IN[2] + 0.5];
      const P = mix3(de, para, u);
      const ang = Math.atan2(-(P[0] - LAMP_IN[0]), -(P[2] - LAMP_IN[2])) + Math.PI;
      return (
        <>
          <SalaLampada t={ss} giro={ss * 0.5} />
          <Ator k="nara" p={NARA_IN} r={Math.PI + 0.6} pose={{ bracoD: -0.8 * u }} e={{ olhos: "bolinha", boca: "o", sob: "alta" }} />
          <SombraChao k="juca" p={P} ang={ang} comp={1.4} op={0.8} pose={andar(ss * 12 * (u < 1 ? 1 : 0), 0.8, 1)} />
          <Ator k="juca" p={JUCA_IN} r={-Math.PI / 2} pose={{ bracoD: -1.6, bracoE: -1.5 }} e={{ olhos: "semi", boca: "nenhuma", sob: "nenhuma" }} cinza="jucaC" cinzaV={1} sombra={false} />
        </>
      );
    },
    cam: (f, d) => cam([lerp(-3.6, -3.4, f / d), 1.9, lerp(5.4, 5.0, f / d)], [0.8, 0.2, 2.0], 54),
    grade: { bloom: 1.0 },
  };
}
const AC_IN: V3 = [NARA_IN[0] - 0.5, 0, NARA_IN[2] + 0.9];
function maoFria(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "mao-fria",
    cena: (f) => {
      const ss = s(f);
      const pega = smoother(t0 + 0.1, t0 + 0.4, ss);
      return (
        <>
          <SalaLampada t={ss} giro={ss * 0.5} />
          <Ator k="nara" p={NARA_IN} r={Math.PI + 0.6} pose={{ bracoD: -0.6, bracoE: -0.3 - pega * 0.3 }} e={{ olhos: "bolinha", boca: "aberta", sob: "alta" }} />
          <Ator k="acendedor" p={AC_IN} r={Math.PI + 0.3} pose={{ bracoD: -1.0 * pega - 0.2, bracoDz: -0.35 * pega, tronco: 0.1 }} e={{ olhos: "determinado", boca: "sorriso", sob: "brava" }} />
        </>
      );
    },
    cam: (f, d) => cam([NARA_IN[0] - 0.85, 1.35, NARA_IN[2] - lerp(1.3, 1.1, f / d)], [NARA_IN[0] - 0.1, 1.15, NARA_IN[2] + 0.5], 48),
    grade: { bloom: 1.0 },
  };
}
function acendedorNinguem(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "acendedor-ninguem",
    cena: (f) => {
      const ss = s(f);
      return (
        <>
          <SalaLampada t={ss} giro={ss * 0.5} />
          <Ator k="nara" p={NARA_IN} r={Math.PI + 0.6} pose={{ bracoE: -0.6 }} e={{ olhos: "bolinha", boca: "tremida", sob: "triste" }} />
          <Ator k="acendedor" p={AC_IN} r={Math.PI + 0.3} pose={{ bracoD: -1.2, bracoDz: -0.35, tronco: 0.25, cabecaX: 0.25 }} e={{ olhos: "determinado", boca: fala(ss, ["a4"], "sorriso"), sob: "brava", olharY: 0.5 }} />
          <SombraParede k="acendedor" p={[PAREDE_FAROL.p[0] - 0.8, 0.1, PAREDE_FAROL.p[2] - 0.5]} rotY={PAREDE_FAROL.rotY} escala={2.1} op={1} pose={{ bracoD: -1.2, bracoDz: -0.35, tronco: 0.25 }} extra={<CabecasExtras t={ss} n={4} />} />
        </>
      );
    },
    cam: (f, d) => {
      const h = cabeca(AC_IN, "acendedor");
      return cam([h[0] - lerp(2.1, 1.85, f / d), h[1] - 0.25, h[2] - 0.75], [h[0] - 0.1, h[1] - 0.05, h[2] - 0.1], 46);
    },
    grade: { bloom: 1.0 },
  };
}
function guardaChuvaCara(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "guarda-chuva-cara",
    cena: (f) => {
      const ss = s(f);
      const abre = smoother(W("n08", "abriu") - 0.05, W("n08", "abriu") + 0.2, ss);
      const pulo = Math.sin(clamp((ss - (W("n08", "abriu") - 0.4)) / 0.8) * Math.PI) * 0.5;
      const chapeu = clamp((ss - W("n08", "cara")) / 0.9);
      return (
        <>
          <SalaLampada t={ss} giro={ss * 0.5} />
          <Ator k="acendedor" p={AC_IN} r={Math.PI + 0.3} pose={{ bracoE: -2.2 * abre, bracoD: -2.0 * abre, tronco: -0.25 * abre, cabecaX: -0.3 * abre }} e={{ olhos: abre > 0.5 ? "fechado" : "determinado", boca: abre > 0.5 ? "aberta" : "sorriso", sob: "brava" }} />
          <Ator k="caco" p={[AC_IN[0] - 0.4, pulo, AC_IN[2] - 1.0]} r={0.3} pose={{ bracoD: -1.5 - 0.3 * abre, bracoE: -0.6, pernaE: -0.6 * pulo, pernaD: 0.4 * pulo }} e={{ olhos: "determinado", boca: "aberta", sob: "brava" }} naMao={<GuardaChuvaNaMao abre={abre} incl={1.15} />} />
          {chapeu > 0 && (
            <mesh position={[AC_IN[0] + chapeu * 1.2, 2.0 + chapeu * 1.6 - chapeu * chapeu * 2.4, AC_IN[2] + chapeu * 1.4]} rotation={[chapeu * 5, chapeu * 2, chapeu * 3]}>
              <cylinderGeometry args={[0.19, 0.17, 0.39, 18]} />
              <meshStandardMaterial color="#1b1c24" roughness={0.6} />
            </mesh>
          )}
        </>
      );
    },
    cam: (f, d) => cam([AC_IN[0] - 3.4, 1.5, AC_IN[2] + lerp(0.8, 0.5, f / d)], [AC_IN[0] - 0.3, 1.5, AC_IN[2] - 0.4], 52),
    mb: 3,
    grade: { bloom: 1.0 },
  };
}
function jucaMaos(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "juca-maos",
    cena: (f) => {
      const ss = s(f);
      const ergue = smooth(t0 + 0.4, t0 + 1.2, ss);
      const ave = smooth(W("n08", "passarinho") - 0.3, W("n08", "passarinho") + 0.2, ss);
      const ux = (ss - W("n08", "passarinho")) * 0.6;
      return (
        <>
          <SalaLampada t={ss} giro={0.2} />
          <Ator k="juca" p={JUCA_COR} r={JUCA_R} pose={{ bracoE: -1.8 * ergue, bracoD: -1.8 * ergue, bracoEz: -0.2, bracoDz: -0.2 }} e={{ olhos: "semi", boca: "nenhuma", sob: "nenhuma" }} cinza="jucaC" cinzaV={1} sombra={false} />
          {ave > 0 && <Passarinho t={ss} p={[PAREDE_FAROL.p[0] - 1.2 + ux, 3.0 + Math.sin(ss * 2) * 0.3, PAREDE_FAROL.p[2] + 0.02 - ux * 0.65]} rotY={PAREDE_FAROL.rotY} escala={2.4 * ave} op={0.9} />}
        </>
      );
    },
    cam: (f, d) => cam([CAM_LAMP[0] - lerp(0.1, 0, f / d), CAM_LAMP[1], CAM_LAMP[2] + lerp(0.1, 0, f / d)], [2.7, 2.0, -3.6], 58),
    grade: { bloom: 1.0 },
  };
}
function lembrancaRevela(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "lembranca-revela",
    cena: (f) => {
      const ss = s(f);
      return (
        <>
          <Quarto t={ss} noite={1} />
          <pointLight position={[0.2, 1.6, 0.8]} color="#ffc890" intensity={7} distance={6} decay={2} />
          <Ator k="nara" p={[-1.6, 0.17, -1.15]} escala={0.82} pose={{ pernaE: -1.5, pernaD: -1.5 }} e={{ olhos: "feliz", boca: "sorriso", sob: "normal", corado: true }} sombra={false} />
          <Ator k="juca" p={[-0.75, 0, -1.25]} r={0.5} pose={{ bracoE: -1.7, bracoD: -1.7, bracoEz: -0.25, bracoDz: -0.25, cabecaY: -0.4 }} e={{ olhos: "feliz", boca: "sorriso", sob: "normal" }} sombra={false} />
          <Passarinho t={ss} p={[-0.6 + Math.sin(ss * 1.3) * 0.3, 1.75, QUARTO_FUNDO + 0.02]} escala={0.62} op={0.9} />
        </>
      );
    },
    cam: (f, d) => cam([lerp(0.6, 0.4, f / d), 1.25, 1.6], [-1.0, 1.25, -1.6], 54),
    grade: LEMBRANCA,
  };
}
function naraLembra(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "nara-lembra",
    cena: (f) => {
      const ss = s(f);
      const grita = ss > W("n09", "juca") - 0.05;
      return (
        <>
          <SalaLampada t={ss} giro={0.2} />
          <Ator k="nara" p={NARA_IN} r={Math.PI + 0.9} pose={{ tronco: grita ? 0.15 : 0, cabecaX: grita ? -0.1 : 0.05 }} e={{ olhos: grita ? "fechado" : "bolinha", boca: grita ? "aberta" : "tremida", sob: grita ? "brava" : "triste", lagrima: true }} />
        </>
      );
    },
    cam: (f, d) => {
      const h = cabeca(NARA_IN);
      const fr: V3 = [Math.sin(Math.PI + 0.9), 0, Math.cos(Math.PI + 0.9)];
      const dd = lerp(1.25, 0.95, f / d);
      return cam([h[0] + fr[0] * dd, h[1] - 0.02, h[2] + fr[2] * dd], [h[0], h[1], h[2]], 38);
    },
    grade: { bloom: 1.0 },
  };
}
const JUCA_COR: V3 = [2.0, 0, -2.6];
const JUCA_R = Math.atan2(-2.0, 2.6);
const CAM_LAMP: V3 = [0.95, 1.4, -0.75];
function corVolta(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "cor-volta",
    cena: (f) => {
      const ss = s(f);
      const pula = smoother(W("n10", "pulou") - 0.1, W("n10", "pulou") + 0.4, ss);
      const lim = lerp(-0.1, 1.9, smoother(W("n10", "irmao") - 0.2, W("n10", "novo") + 0.3, ss));
      const pisca = ss > W("n10", "novo") + 0.1 && ss < W("n10", "novo") + 0.25;
      const colorido = ss > W("n10", "novo") + 0.3;
      return (
        <>
          <SalaLampada t={ss} giro={0.2} />
          {pula < 1 && <SombraChao k="juca" p={[JUCA_COR[0] - 0.9 * (1 - pula), 0, JUCA_COR[2] + 0.6 * (1 - pula)]} ang={Math.atan2(-2.0, 2.6) + Math.PI} comp={1.3} op={0.8} pose={{ pernaE: -0.8, pernaD: 0.6, bracoD: -2.5, bracoE: -2.5 }} />}
          <Ator k="juca" p={JUCA_COR} r={JUCA_R} pose={{ bracoE: -0.4, bracoD: -0.4 }} e={{ olhos: colorido ? (pisca ? "fechado" : "normal") : "semi", boca: colorido ? "o" : "nenhuma", sob: colorido ? "alta" : "nenhuma" }} cinza="jucaC" cinzaV={1} limite={lim} sombra={colorido} />
        </>
      );
    },
    cam: (f, d) => cam([lerp(CAM_LAMP[0], CAM_LAMP[0] + 0.3, f / d), 1.15, lerp(CAM_LAMP[2], CAM_LAMP[2] - 0.4, f / d)], [JUCA_COR[0], 0.72, JUCA_COR[2]], 48),
    grade: { bloom: 1.0 },
  };
}
function viramLente(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "viram-lente",
    cena: (f) => {
      const ss = s(f);
      const v = smoother(t0 + 0.1, t0 + 1.4, ss);
      const empurra = { bracoE: -1.5, bracoD: -1.5, tronco: 0.35 };
      return (
        <>
          <SalaLampada t={ss} giro={0.2} lenteVira={v} />
          <Ator k="nara" p={[LAMP_IN[0] - 1.7, 0, LAMP_IN[2] + 0.6]} r={Math.PI / 2 - 0.3} pose={{ ...empurra, pernaE: 0.4, pernaD: -0.3 }} e={{ olhos: "determinado", boca: "aberta", sob: "brava" }} />
          <Ator k="juca" p={[LAMP_IN[0] - 1.5, 0, LAMP_IN[2] - 0.5]} r={Math.PI / 2 + 0.2} pose={{ ...empurra, pernaE: 0.4, pernaD: -0.3 }} e={{ olhos: "determinado", boca: "aberta", sob: "brava" }} />
          <Ator k="caco" p={[LAMP_IN[0] - 0.4, 0, LAMP_IN[2] + 1.75]} r={Math.PI - 0.2} pose={{ ...empurra, pernaE: 0.4, pernaD: -0.3 }} e={{ olhos: "determinado", boca: "aberta", sob: "brava" }} />
        </>
      );
    },
    cam: (f, d) => cam([lerp(-4.8, -4.6, f / d), 1.7, lerp(3.8, 3.6, f / d)], [-0.6, 1.5, 0.3], 54),
    grade: { bloom: 1.2 },
  };
}
function lampadaEstoura(t0: number): Plano {
  const s = S(t0);
  const tE = W("n10", "estourou");
  return {
    t0,
    nome: "lampada-estoura",
    cena: (f) => {
      const ss = s(f);
      const trinca = smoother(W("n10", "engasgou") - 0.1, tE - 0.1, ss);
      const est = ss >= tE ? 1 : 0;
      return (
        <>
          <SalaLampada t={ss} giro={0.2} lenteVira={1} trinca={trinca} estouro={est} lampada={1 + 0.6 * Math.sin(ss * 40) * trinca} />
          {est > 0 && (
            <pointLight position={LAMP_IN} color="#ffffff" intensity={400 * Math.exp(-(ss - tE) * 5)} distance={30} decay={2} />
          )}
        </>
      );
    },
    cam: (f, d) => {
      const tr = tremida(f, s(f) > tE ? 0.05 : 0.01 * f / d, 5);
      return cam([LAMP_IN[0] - 2.4 + tr[0], LAMP_IN[1] - 0.3 + tr[1], LAMP_IN[2] + lerp(3.0, 2.4, f / d)], LAMP_IN, 44);
    },
    grade: { bloom: 1.8 },
  };
}
const VOO_FAROL = gerarBando(
  80,
  5,
  () => [LAMPADA.x, LAMPADA.y, LAMPADA.z],
  (r) => [LAMPADA.x - 60 - r() * 120, 10 + r() * 30, LAMPADA.z + 40 + r() * 120],
  0,
  1.6,
  [2.0, 3.2],
  [2.5, 4]
);
function sombrasVoando(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "sombras-voando",
    cena: (f) => {
      const ss = s(f);
      const camP: V3 = [FAROL.x - 40, FAROL.y + 8, FAROL.z + 36];
      return (
        <>
          <Vila frame={ss * 30} preset="noite" alvoSombra={[FAROL.x, FAROL.y, FAROL.z]} tamSombra={30} lampioes={0.3} />
          <Bando voos={VOO_FAROL} t={ss - t0} cam={camP} />
        </>
      );
    },
    cam: (f, d) => cam([FAROL.x - 40, FAROL.y + 8, FAROL.z + lerp(36, 30, f / d)], [FAROL.x - 8, FAROL.y + 18, FAROL.z + 6], 54),
  };
}
function sombraDesmancha(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "sombra-desmancha",
    cena: (f) => {
      const ss = s(f);
      const u = smoother(t0 + 0.2, t0 + 1.8, ss);
      const W0 = PAREDE_FAROL;
      return (
        <>
          <SalaLampada t={ss} giro={0} estouro={1} potes={0} />
          <pointLight position={[-1.5, 3.2, 2.5]} color="#dfe8ff" intensity={60} distance={20} decay={2} />
          <Ator k="acendedor" p={[1.6, 0, -1.6]} r={-2.6} pose={{ bracoE: -1.2, bracoD: -1.4, bracoDz: 0.5, bracoEz: 0.5, tronco: -0.15 }} e={{ olhos: "bolinha", boca: "aberta", sob: "alta" }} sombra={false} />
          {/* a sombra de muitas cabeças se desfaz em pedaços que voam embora */}
          <SombraParede k="acendedor" p={[W0.p[0] - 0.8 + u * 0.2, 0.1, W0.p[2] - 0.5]} rotY={W0.rotY} escala={2.4} op={1 - u} pose={{ bracoE: -1.2, bracoD: -1.4, bracoDz: 0.5, bracoEz: 0.5 }} extra={<CabecasExtras t={ss} n={Math.max(0, 4 - Math.floor(u * 5))} />} />
          {Array.from({ length: 9 }, (_, i) => {
            const k = clamp(u * 1.4 - i * 0.06);
            if (k <= 0 || k >= 1) return null;
            const a = i * 0.8;
            return (
              <mesh key={i} position={[W0.p[0] - 0.6 + Math.cos(a) * k * 5, 2.4 + Math.sin(a) * k * 3 + k * 2, W0.p[2] + 0.2 + k * 3]} rotation={[0, W0.rotY, k * 6]}>
                <planeGeometry args={[0.9 - k * 0.5, 1.0 - k * 0.5]} />
                <meshBasicMaterial color="#05050a" transparent opacity={1 - k} depthWrite={false} />
              </mesh>
            );
          })}
        </>
      );
    },
    cam: (f, d) => cam([lerp(-2.4, -2.2, f / d), 1.8, lerp(1.4, 1.2, f / d)], [2.4, 2.4, -3.4], 58),
  };
}

// ================= A CURA =================
const VOO_CEU = gerarBando(
  90,
  9,
  (r) => [FAROL.x - 30 - r() * 40, 30 + r() * 20, FAROL.z + 30 + r() * 40],
  (r) => [(r() - 0.5) * 60, 6 + r() * 4, (r() - 0.5) * 60],
  0,
  2.5,
  [2.5, 3.8],
  [2.2, 3.4]
);
function solNasce(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "sol-nasce",
    cena: (f) => {
      const ss = s(f);
      const camP: V3 = [-38, 16, 44];
      return (
        <>
          <Vila frame={ss * 30} preset="dourado" alvoSombra={[0, 0, 0]} tamSombra={40} lampioes={0} />
          <Bando voos={VOO_CEU} t={ss - t0} cam={camP} op={0.85} />
        </>
      );
    },
    cam: (f, d) => cam([-38, lerp(16, 14, f / d), lerp(44, 40, f / d)], [lerp(30, 20, f / d), 18, lerp(-50, -40, f / d)], 50),
  };
}
const PRACA_POVO = gerarPessoas(70, 33);
const praçaEstado = (ss: number, tC: number) => (i: number, t: number, p: { ph: number }): Estado => {
  const a = i * 2.39996;
  const rr = 3 + Math.sqrt(i) * 1.3;
  const x = Math.cos(a) * rr,
    z = Math.sin(a) * rr + 2;
  const atraso = rr * 0.09;
  const k = clamp((ss - tC - atraso) / 0.5);
  return { x, y: 0, z, rot: Math.atan2(-x, -z + 2) + Math.PI, cor: k, rosto: k > 0.6 ? 2 : k > 0.2 ? 1 : 0, bracosCima: k > 0.7 ? 1 : 0, passo: undefined };
};
function corVoltaPovo(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "cor-volta-povo",
    cena: (f) => {
      const ss = s(f);
      return (
        <>
          <Vila frame={ss * 30} preset="dourado" alvoSombra={[0, 0, 2]} tamSombra={18} lampioes={0} />
          <Povo pessoas={PRACA_POVO} t={ss} estado={praçaEstado(ss, t0 + 0.1)} sombra={ss > t0 + 0.8} />
        </>
      );
    },
    cam: (f, d) => cam([lerp(10, 9, f / d), 4.5, 16], [0, 0.8, 1], 48),
  };
}
function cacoAvoAbraco(t0: number): Plano {
  const s = S(t0);
  const A: V3 = [1.0, 0, 5.0];
  return {
    t0,
    nome: "caco-avo-abraco",
    cena: (f) => {
      const ss = s(f);
      const u = smoother(t0, t0 + 0.5, ss);
      return (
        <>
          <Vila frame={ss * 30} preset="dourado" alvoSombra={A} tamSombra={8} lampioes={0} />
          <Ator k="avo" p={A} r={-0.6} pose={{ bracoE: -1.3 * u, bracoD: -1.3 * u, bracoEz: -0.3, bracoDz: -0.3, tronco: 0.15 }} e={{ olhos: "feliz", boca: "aberta", sob: "alta", lagrima: true }} />
          <Ator k="caco" p={[A[0] - 0.65 * u - 1.2 * (1 - u), 0.1 * Math.sin(u * Math.PI), A[2] + 0.55 * u + 0.9 * (1 - u)]} r={Math.PI - 0.6} pose={{ bracoE: -1.4, bracoD: -1.4, bracoEz: -0.3, bracoDz: -0.3 }} e={{ olhos: "feliz", boca: "aberta", sob: "alta" }} />
        </>
      );
    },
    cam: (f, d) => cam([A[0] + 1.2, 1.35, A[2] + lerp(3.4, 3.0, f / d)], [A[0] - 0.4, 1.05, A[2] + 0.3], 46),
  };
}
function ferreiroRi(t0: number): Plano {
  const s = S(t0);
  const P: V3 = [-3.5, 0, 4.0];
  return {
    t0,
    nome: "ferreiro",
    cena: (f) => {
      const ss = s(f);
      return (
        <>
          <Vila frame={ss * 30} preset="dourado" alvoSombra={P} tamSombra={8} lampioes={0} />
          <Ator k="ferreiro" p={P} r={0.5} pose={{ bracoE: -2.8, bracoD: -2.6, bracoEz: 0.3, bracoDz: 0.3 }} e={{ olhos: "feliz", boca: "aberta", sob: "alta" }} bob={Math.abs(Math.sin(ss * 8)) * 0.08} />
        </>
      );
    },
    cam: (f, d) => {
      const h = cabeca(P, "ferreiro");
      return cam([h[0] + 0.9, h[1] - 0.3, h[2] + lerp(2.2, 1.9, f / d)], [h[0], h[1] - 0.1, h[2]], 40);
    },
  };
}
function acendedorCinza(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "acendedor-cinza",
    cena: (f) => {
      const ss = s(f);
      const z = lerp(-34, -28, (ss - t0) / 4.3);
      const fase = ss * 3.2;
      return (
        <>
          <Vila frame={ss * 30} preset="dourado" alvoSombra={[0, ladY(z), z]} tamSombra={10} lampioes={0} />
          <Ator k="acendedor" p={[0.6, ladY(z), z]} r={0} pose={{ ...andar(fase, 0.25, 0.15), cabecaX: 0.3 }} e={{ olhos: "semi", boca: "nenhuma", sob: "nenhuma" }} cinza="acCinza" cinzaV={1} sombra={false} />
          <Ator k="mae" p={[-1.6, ladY(z + 2.5 - (ss - t0) * 1.4), z + 2.5 - (ss - t0) * 1.4]} r={Math.PI} pose={andar(ss * 5, 0.35, 0.4)} e={{ olhos: "feliz", boca: "sorriso" }} />
          <Ator k="pai" p={[2.4, ladY(z + 4 - (ss - t0) * 1.5), z + 4 - (ss - t0) * 1.5]} r={Math.PI} pose={andar(ss * 5 + 1, 0.35, 0.4)} e={{ olhos: "feliz", boca: "sorriso" }} />
        </>
      );
    },
    cam: (f, d) => {
      const z = lerp(-34, -28, f / d);
      return cam([0.4, ladY(z + 5) + 1.4, z + 5.2], [0.6, ladY(z) + 1.0, z], 44);
    },
  };
}
const PORTA: V3 = [CASA_NARA.x, 0, CASA_NARA.z];
function maePorta(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "mae-porta",
    cena: (f) => {
      const ss = s(f);
      const abre = smoother(t0 + 0.1, t0 + 0.8, ss);
      const lembra = smooth(W("n11", "lembrou") - 0.2, W("n11", "lembrou") + 0.2, ss);
      return (
        <>
          <Vila frame={ss * 30} preset="dourado" alvoSombra={PORTA} tamSombra={8} lampioes={0} />
          {/* porta (folha de madeira abrindo para dentro) */}
          <group position={[PORTA[0] - 0.62, 0, PORTA[2] + 0.02]} rotation={[0, -abre * 1.6, 0]}>
            <mesh position={[0.62, 1.15, 0.03]} castShadow>
              <boxGeometry args={[1.24, 2.3, 0.08]} />
              <meshStandardMaterial color="#4f7a5a" roughness={0.8} />
            </mesh>
          </group>
          <mesh position={[PORTA[0], 1.15, PORTA[2] + 0.06]}>
            <planeGeometry args={[1.24, 2.3]} />
            <meshStandardMaterial color="#2a1e16" roughness={1} />
          </mesh>
          <Ator k="mae" p={[PORTA[0], 0, PORTA[2] - 0.35]} r={Math.PI} pose={{ bracoE: -0.4 * lembra, bracoD: -0.6 * lembra, cabecaX: 0.25 }} e={{ olhos: lembra > 0.5 ? "bolinha" : "normal", boca: lembra > 0.5 ? "tremida" : "reta", sob: lembra > 0.5 ? "triste" : "normal", lagrima: lembra > 0.5 }} />
          <Ator k="juca" p={[PORTA[0] + 0.2, 0, PORTA[2] - 1.5]} r={0} e={{ olhos: "normal", boca: "sorriso", sob: "normal" }} s={ss} />
          <Ator k="nara" p={[PORTA[0] - 0.8, 0, PORTA[2] - 1.9]} r={0.2} e={{ olhos: "feliz", boca: "sorriso", sob: "normal" }} />
        </>
      );
    },
    cam: (f, d) => cam([PORTA[0] + 2.4, 1.3, PORTA[2] - lerp(3.0, 2.7, f / d)], [PORTA[0] - 0.35, 1.25, PORTA[2] - 0.7], 48),
  };
}
function abracoFamilia(t0: number): Plano {
  const s = S(t0);
  const P: V3 = [PORTA[0], 0, PORTA[2] - 1.2];
  return {
    t0,
    nome: "abraco-familia",
    cena: (f) => {
      const ss = s(f);
      const junta = smoother(t0 + 1.0, t0 + 2.0, ss);
      return (
        <>
          <Vila frame={ss * 30} preset="dourado" alvoSombra={P} tamSombra={8} lampioes={0} />
          <Ator k="mae" p={[P[0], -0.25, P[2] + 0.2]} r={Math.PI} pose={{ pernaE: -0.9, pernaD: 0.3, bracoE: -1.3, bracoD: -1.3, bracoEz: -0.35, bracoDz: -0.35, tronco: 0.2 }} e={{ olhos: "fechado", boca: "sorriso", sob: "triste", lagrima: true }} />
          <Ator k="juca" p={[P[0], 0, P[2] - 0.35]} r={0} pose={{ bracoE: -1.4, bracoD: -1.4, bracoEz: -0.3, bracoDz: -0.3 }} e={{ olhos: "fechado", boca: "sorriso", sob: "normal" }} />
          <Ator k="nara" p={[P[0] - 0.75 + 0.2 * (1 - junta), 0, P[2] - 0.3 - 0.8 * (1 - junta)]} r={0.6} pose={{ bracoD: -1.3 * junta, bracoDz: -0.3 }} e={{ olhos: "feliz", boca: "sorriso", sob: "normal", lagrima: true }} />
          <Ator k="pai" p={[P[0] + 0.85, 0, P[2] + 0.3 - 0.9 * (1 - junta)]} r={-0.7} pose={{ bracoE: -1.2 * junta, bracoEz: -0.3 }} e={{ olhos: "feliz", boca: "sorriso", sob: "normal" }} />
        </>
      );
    },
    cam: (f, d) => cam([P[0] + 1.6, 1.5, P[2] - lerp(4.2, 3.8, f / d)], [P[0], 0.85, P[2]], 48),
  };
}

// ================= GANCHO FINAL (cozinha à luz de vela) =================
const BANCO_Z = -1.35;
const FAM = [
  { k: "pai", x: -0.95 },
  { k: "mae", x: -0.3 },
  { k: "nara", x: 0.38 },
  { k: "juca", x: 0.98 },
];
const sentado = { pernaE: -1.5, pernaD: -1.5 };
const Banco: React.FC = () => (
  <mesh position={[0, 0.23, BANCO_Z - 0.05]} castShadow receiveShadow>
    <boxGeometry args={[2.6, 0.46, 0.4]} />
    <meshStandardMaterial color="#6a4a2e" roughness={0.85} />
  </mesh>
);
// silhuetas da família na parede do fundo (luz da vela na mesa: sombras maiores e mais altas)
const SombrasFamilia: React.FC<{ quinta?: number; viraQuinta?: number; t: number }> = ({ quinta = 0, viraQuinta = 0, t }) => (
  <>
    {FAM.map((m) => (
      <SombraParede key={m.k} k={m.k} p={[m.x * 1.4, 0.3, COZ_FUNDO + 0.012]} pose={sentado} escala={1.32} alonga={1.05} op={0.85} />
    ))}
    {quinta > 0 && <SombraParede k="acendedor" p={[0.85, -0.2 + (1 - quinta) * -2.5, COZ_FUNDO + 0.014]} escala={1.32} alonga={1.18} op={0.9 * quinta} pose={{ cabecaZ: viraQuinta * 0.35 + Math.sin(t * 0.7) * 0.03, cabecaX: viraQuinta * 0.1, bracoE: -0.1, bracoD: -0.1 }} />}
  </>
);
function cozinhaSombras(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "cozinha-sombras",
    cena: (f) => {
      const ss = s(f);
      return (
        <>
          <Cozinha t={ss} noite={1} vela={0} />
          <group position={[0.2, 0.82, -0.6]}>
            <Vela t={ss} luz={3.4} sombra={false} />
          </group>
          <Banco />
          {FAM.map((m, i) => (
            <Ator key={m.k} k={m.k} p={[m.x, m.k === "juca" ? 0.36 : 0.16, BANCO_Z]} pose={sentado} e={{ olhos: "feliz", boca: i === 3 ? "aberta" : "sorriso", sob: "normal" }} sombra={false} />
          ))}
          <SombrasFamilia t={ss} />
        </>
      );
    },
    cam: (f, d) => cam([lerp(0.4, 0.2, f / d), 1.5, lerp(3.4, 3.0, f / d)], [0, 1.35, -1.6], 54),
    grade: { bloom: 1.2 },
  };
}
function contaSombras(t0: number): Plano {
  const s = S(t0);
  const tempos = [W("n12", "pai"), W("n12", "mae"), W("n12", "eu"), W("n12", "juca")];
  return {
    t0,
    nome: "conta-sombras",
    cena: (f) => {
      const ss = s(f);
      return (
        <>
          <Cozinha t={ss} noite={1} vela={0} />
          <group position={[0.2, 0.82, -0.6]}>
            <Vela t={ss} luz={3.4} sombra={false} />
          </group>
          <Banco />
          {FAM.map((m) => (
            <Ator key={m.k} k={m.k} p={[m.x, m.k === "juca" ? 0.36 : 0.16, BANCO_Z]} pose={sentado} e={{ olhos: "feliz", boca: "sorriso", sob: "normal" }} sombra={false} />
          ))}
          <SombrasFamilia t={ss} />
        </>
      );
    },
    cam: (f, d) => {
      const ss = s(f);
      let k = 0;
      for (let i = 0; i < 4; i++) if (ss > tempos[i] - 0.2) k = i;
      const prox = Math.min(3, k + 1);
      const u = smoother(tempos[k] - 0.2, (tempos[prox] ?? tempos[k] + 0.6) - 0.2, ss);
      const x = lerp(FAM[k].x, FAM[prox].x, k === 3 ? 0 : u) * 1.55;
      return cam([x * 0.9, 2.15, -0.1], [x, 1.9, COZ_FUNDO], 50);
    },
    grade: { bloom: 1.0 },
  };
}
function quintaSombra(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "quinta-sombra",
    cena: (f) => {
      const ss = s(f);
      const q = smoother(W("n12", "mais") - 0.3, W("n12", "uma") + 0.3, ss);
      const vira = smoother(W("n12", "atras") - 0.2, W("n12", "gente") + 0.5, ss);
      return (
        <>
          <Cozinha t={ss} noite={1} vela={0} />
          <group position={[0.2, 0.82, -0.6]}>
            <Vela t={ss} luz={3.4} sombra={false} />
          </group>
          <Banco />
          {FAM.map((m) => (
            <Ator key={m.k} k={m.k} p={[m.x, m.k === "juca" ? 0.36 : 0.16, BANCO_Z]} pose={{ ...sentado, cabecaY: m.k === "nara" ? 2.6 * vira : 0 }} e={{ olhos: m.k === "nara" ? "bolinha" : "feliz", boca: m.k === "nara" ? "o" : "sorriso", sob: m.k === "nara" ? "alta" : "normal", suor: m.k === "nara" && vira > 0.5 }} sombra={false} />
          ))}
          <SombrasFamilia t={ss} quinta={q} />
        </>
      );
    },
    cam: (f, d) => cam([lerp(0.6, 0.5, f / d), 1.45, lerp(2.2, 1.8, f / d)], [0.3, 1.7, COZ_FUNDO], 58),
    grade: { bloom: 1.0, vinheta: 0.55 },
  };
}
const FIM = 174.95;
function pergunta(t0: number): Plano {
  const s = S(t0);
  return {
    t0,
    nome: "pergunta",
    cena: (f) => {
      const ss = s(f);
      if (ss >= FIM) return <color attach="background" args={["#000"]} />;
      const vira = smoother(t0 + 0.6, t0 + 2.4, ss);
      return (
        <>
          <Cozinha t={ss} noite={1} vela={0} />
          <group position={[0.2, 0.82, -0.6]}>
            <Vela t={ss} luz={3.2} sombra={false} />
          </group>
          <SombrasFamilia t={ss} quinta={1} viraQuinta={vira} />
        </>
      );
    },
    cam: (f, d) => cam([0.5, 1.8, lerp(1.4, 0.6, f / d)], [0.5, 1.75, COZ_FUNDO], 52),
    grade: { bloom: 0.9, vinheta: 0.7 },
  };
}

export const PLANOS_2: Plano[] = [
  fugaRua(63.35),
  arcoAcendedor(67.4),
  acendedorAmeaca(69.3),
  lampiaoPreso(72.55),
  passamCorrendo(75.45),
  florestaEscura(76.25),
  sombraTroncos(78.2),
  luzesAparecem(80.95),
  filaApagados(84.8),
  apagadoPassa(88.4),
  cacoAvo(89.45),
  seloPote(92.1),
  farolRevela(94.95),
  fiosPraca(98.95),
  gatoSombra(102.2),
  jucaManivela(105.75),
  sombraPara(108.95),
  sombraCorre(110.7),
  maoFria(113.25),
  acendedorNinguem(114.65),
  guardaChuvaCara(118.25),
  jucaMaos(120.95),
  lembrancaRevela(124.95),
  naraLembra(126.8),
  corVolta(128.8),
  viramLente(132.55),
  lampadaEstoura(134.25),
  sombrasVoando(136.65),
  sombraDesmancha(138.9),
  solNasce(141.0),
  corVoltaPovo(145.75),
  cacoAvoAbraco(147.4),
  ferreiroRi(148.55),
  acendedorCinza(149.4),
  maePorta(153.7),
  abracoFamilia(156.9),
  cozinhaSombras(160.35),
  contaSombras(163.5),
  quintaSombra(166.25),
  pergunta(169.6),
];
export const _p2 = { C, zFl, smooth };
