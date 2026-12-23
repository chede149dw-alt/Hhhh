// Plano da capa de Reels: Davi de máscara correndo no mundo congelado, bochechas cheias e vermelhas,
// as bolhas de fôlego quase acabando; atrás, a Ventania parada com o carro-forte no tornado.
import React from "react";
import { Plano, Ator, cabeca, andar, add, V3 } from "./kit3";
import { Centro, CarroForte } from "./cidade";
import { Bolhas, Tornado, tempoParado } from "./fx";
import { TURBINA } from "./elenco3";

const PI = Math.PI;
const D: V3 = [-1.2, 0, 4.6];
const V: V3 = [-0.15, 0, 1.3];
const F: V3 = [3.2, 2.6, -3.6];
const papeis: [V3, V3, string][] = [
  [[-2.4, 1.9, 5.4], [0.4, 1.2, 0.3], "#f4f2ec"],
  [[0.3, 2.4, 4.9], [1.2, 0.2, 0.9], "#ffe9a8"],
  [[-2.6, 0.6, 4.0], [0.2, 2.2, 0.4], "#cfe8ff"],
  [[-2.0, 2.8, 3.6], [2.1, 0.6, 1.1], "#f4f2ec"],
  [[0.6, 2.9, 1.8], [0.9, 1.7, 0.2], "#ffe9a8"],
  [[-3.0, 1.1, 4.2], [1.4, 0.3, 2.0], "#3fae7a"],
];
export const PLANO_CAPA: Plano = {
  t0: 0,
  nome: "capa",
  cena: () => {
    tempoParado(10, 0, 1e9);
    TURBINA.ang = 3;
    TURBINA.vira = 0;
    return (
      <>
        <Centro t={50} carros={false} alvoSombra={D} tamSombra={12} />
        <group position={F}>
          <CarroForte />
        </group>
        <Tornado base={[F[0], 0, F[2]]} tt={48.8} escala={0.17} n={500} />
        <Ator k="ventania" p={V} r={0.25} pose={{ bracoD: -1.5, bracoE: 0.2, bracoEz: 0.4, tronco: 0.1 }} e={{ olhos: "determinado", boca: "sorriso", sob: "brava" }} />
        {papeis.map(([p, r, c], i) => (
          <mesh key={i} position={p} rotation={r}>
            <planeGeometry args={[0.24, 0.3]} />
            <meshStandardMaterial color={c} side={2} roughness={0.9} />
          </mesh>
        ))}
        <Ator k="daviMascara" p={D} r={0.35} pose={{ ...andar(1.3, 0.85, 1.1), tronco: 0.3 }} e={{ olhos: "determinado", boca: "reta", sob: "brava", corado: true, suor: true }} boch={1.0} vivo />
        <Bolhas c={add(cabeca(D, "davi"), [0, 0.6, 0])} resta={2.4} rotY={0.35} tam={0.9} />
      </>
    );
  },
  cam: () => {
    const h = cabeca(D, "davi");
    return { pos: [h[0] + 0.5, 0.9, h[2] + 2.9], look: [h[0] + 0.22, 1.42, h[2] - 0.8], fov: 50 };
  },
};
void PI;
