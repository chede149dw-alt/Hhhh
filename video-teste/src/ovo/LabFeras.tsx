// Laboratório das feras do filme 4: cada fera em 3 vistas (3/4, perfil, close), com a luz do filme.
import * as THREE from "three";
import React from "react";
import { ThreeCanvas } from "@remotion/three";
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";
import { useThree } from "@react-three/fiber";
import { Luzes, PAL_TARDE, PAL_NOITE, Chao, Montanhas, Neve } from "./gelo";
import { Ursinho, Lobo, Morsa, Devorador, Passarinho, Fenix } from "./bichos";
import type { V3 } from "../bussola/lib/util";

type Vista = { pos: V3; look: V3; fov: number };
type Item = { nome: string; noite?: boolean; no: React.ReactNode; vistas: Vista[] };
const ITENS: Item[] = [
  {
    nome: "ursinho",
    no: <Ursinho />,
    vistas: [
      { pos: [0.7, 0.6, 1.4], look: [0, 0.45, 0], fov: 40 },
      { pos: [1.6, 0.5, 0.1], look: [0, 0.45, 0], fov: 40 },
      { pos: [0.15, 0.72, 0.75], look: [0, 0.66, 0.05], fov: 40 },
    ],
  },
  {
    nome: "lobo",
    no: <Lobo />,
    vistas: [
      { pos: [1.6, 1.1, 2.2], look: [0, 0.85, 0.1], fov: 44 },
      { pos: [2.8, 0.9, 0.0], look: [0, 0.8, 0], fov: 44 },
      { pos: [0.35, 1.2, 1.5], look: [0, 1.12, 0.65], fov: 38 },
    ],
  },
  {
    nome: "lobo-uiva",
    no: <Lobo uiva={1} brilho={1.6} />,
    vistas: [{ pos: [0.9, 1.0, 2.2], look: [0, 1.15, 0.5], fov: 44 }],
  },
  {
    nome: "morsa",
    no: <Morsa />,
    vistas: [
      { pos: [1.1, 1.2, 2.4], look: [0, 0.75, 0.2], fov: 44 },
      { pos: [0.2, 1.0, 1.7], look: [0, 0.9, 0.6], fov: 38 },
    ],
  },
  {
    nome: "devorador",
    noite: true,
    no: (
      <group scale={1}>
        <Devorador t={1} />
      </group>
    ),
    vistas: [
      { pos: [3, 2.5, 13], look: [0, 6.5, 0], fov: 60 },
      { pos: [1.6, 8.4, 7.5], look: [0, 9.2, 0.6], fov: 46 },
      { pos: [-4.0, 4.0, 9.0], look: [0, 8.0, 0.3], fov: 56 },
    ],
  },
  {
    nome: "devorador-boca",
    noite: true,
    no: <Devorador t={2} boca={1} bracoE={-1.2} bracoD={-1.2} />,
    vistas: [{ pos: [1.0, 8.0, 7.5], look: [0, 9.2, 0.6], fov: 48 }],
  },
  {
    nome: "passarinho",
    noite: true,
    no: <Passarinho sono={0.5} />,
    vistas: [
      { pos: [0.3, 0.35, 0.9], look: [0, 0.22, 0], fov: 38 },
      { pos: [0.9, 0.3, 0.1], look: [0, 0.22, 0], fov: 38 },
    ],
  },
  {
    nome: "fenix",
    noite: true,
    no: (
      <group position={[0, 1.6, 0]}>
        <Fenix t={1} bate={0.6} brilho={1} />
      </group>
    ),
    vistas: [
      { pos: [0.4, 1.3, 5.6], look: [0, 1.6, 0], fov: 46 },
      { pos: [2.4, 1.8, 3.4], look: [0, 1.7, 0], fov: 50 },
      { pos: [0.3, 2.32, 0.95], look: [0, 2.22, 0.05], fov: 42 },
    ],
  },
];
const LISTA: { it: Item; v: Vista; i: number }[] = [];
ITENS.forEach((it) => it.vistas.forEach((v, i) => LISTA.push({ it, v, i })));
export const DURACAO_LABFERAS = LISTA.length;
const Cam: React.FC<Vista> = ({ pos, look, fov }) => {
  const { camera } = useThree();
  const c = camera as THREE.PerspectiveCamera;
  c.position.set(...pos);
  c.lookAt(...look);
  c.fov = fov;
  c.near = 0.02;
  c.updateProjectionMatrix();
  return null;
};
const Cena: React.FC = () => {
  const f = useCurrentFrame();
  const { it, v } = LISTA[Math.min(f, LISTA.length - 1)];
  return (
    <>
      <Cam {...v} />
      <Luzes pal={it.noite ? PAL_NOITE : PAL_TARDE} alvo={[0, 0, 0]} tam={it.nome.startsWith("devorador") ? 16 : 4} />
      <Chao />
      <Montanhas />
      <Neve c={[0, 0, 0]} tam={[8, 6, 8]} t={f * 0.1} n={300} op={0.6} />
      {it.no}
    </>
  );
};
export const LabFeras: React.FC = () => {
  const { width, height } = useVideoConfig();
  return (
    <AbsoluteFill>
      <ThreeCanvas width={width} height={height} shadows gl={{ antialias: true }} camera={{ fov: 40, near: 0.02, far: 2000 }}>
        <Cena />
      </ThreeCanvas>
    </AbsoluteFill>
  );
};
