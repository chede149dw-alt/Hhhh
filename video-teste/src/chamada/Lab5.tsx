// Bancada do filme 5: criatura, elenco e sala.
import React from "react";
import { ThreeCanvas } from "@remotion/three";
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { Apagador, MaoApagador } from "./apagador";
import { ComFontes, Escrita, Some } from "./giz";
import { Sala5, DIA, TERROR, ASSOMBRADA, posAluno, CADEIRA_CAIO, SalaP } from "./sala";
import { Ator, V3 } from "./kit5";
import { AmbienteCor, Luz } from "../sombras/interiores";

const Cam: React.FC<{ p: V3; l: V3; fov: number }> = ({ p, l, fov }) => {
  const { camera } = useThree();
  const c = camera as THREE.PerspectiveCamera;
  c.position.set(...p);
  c.fov = fov;
  c.near = 0.05;
  c.far = 300;
  c.lookAt(new THREE.Vector3(...l));
  c.updateProjectionMatrix();
  return null;
};
const Fundo: React.FC = () => (
  <>
    <color attach="background" args={["#0c1c1a"]} />
    <AmbienteCor cor="#8fb0b0" forca={0.45} />
    <ambientLight intensity={0.3} color="#8fd0c8" />
    <Luz pos={[-4, 6, 6]} alvo={[0, 1.4, 0]} cor="#fff0d8" i={3.2} tam={4} />
    <pointLight position={[3, 2, -1.5]} intensity={22} color="#6affd0" distance={9} />
  </>
);
const Classe: React.FC<{ p: SalaP }> = ({ p }) => (
  <>
    <Sala5 {...p} />
    {Array.from({ length: 12 }, (_, i) => {
      const k = i === 5 ? "teo" : i === 6 ? "malu" : `al${i < 5 ? i : i - 2}`;
      const q = posAluno(i);
      return <Ator key={i} k={k} p={[q[0], -0.09, q[2]]} r={Math.PI} pose={{ pernaE: -1.57, pernaD: -1.57, bracoE: -1.15, bracoD: -1.1 }} />;
    })}
    <Ator k="prof" p={[0.2, 0, -3.5]} r={0} pose={{ bracoE: -1.2, bracoD: -0.2 }} />
  </>
);
export const VISTAS: { nome: string; cena: React.ReactNode; p: V3; l: V3; fov: number }[] = [
  { nome: "monstro corpo", cena: <><Fundo /><Apagador t={1.2} boca={0.55} /></>, p: [0, 1.7, 7.2], l: [0, 1.5, 0], fov: 40 },
  { nome: "monstro rosto", cena: <><Fundo /><Apagador t={1.2} boca={0.5} /></>, p: [0.7, 2.2, 3.3], l: [0, 2.05, 0.4], fov: 38 },
  { nome: "mao", cena: <><Fundo /><MaoApagador dobra={0.5} /></>, p: [0.5, 0.1, 2.4], l: [0, -0.4, 0], fov: 36 },
  { nome: "sala dia do fundo", cena: <Classe p={{ t: 1, clima: DIA }} />, p: [0.6, 1.9, 5.1], l: [0, 1.1, -3], fov: 62 },
  { nome: "sala dia da frente", cena: <Classe p={{ t: 1, clima: DIA }} />, p: [-1.2, 2.0, -3.6], l: [0.2, 0.7, 2.5], fov: 62 },
  { nome: "sala terror", cena: <><Classe p={{ t: 1, clima: TERROR, quadro: { racha: 1, abre: 0.9 } }} /><group position={[0, 0, -3.3]}><Apagador t={1.2} boca={0.7} maoE={[-1.7, 1.5, 1.6]} maoD={[1.5, 2.3, 1]} /></group></>, p: [0, 1.5, 3], l: [0, 1.5, -4], fov: 60 },
  { nome: "caio giz", cena: <><Sala5 t={1} clima={ASSOMBRADA} /><Ator k="caioGiz" p={[0, -0.07, CADEIRA_CAIO[2]]} r={Math.PI} e={{ olhos: "branco", boca: "reta", sob: "nenhuma" }} pose={{ pernaE: -1.57, pernaD: -1.57, bracoE: -1.1, bracoD: -1.1 }} /></>, p: [0.7, 1.45, 1.9], l: [0, 0.9, 3.9], fov: 44 },
  { nome: "elenco", cena: <><Fundo />{["teo", "malu", "prof", "caio", "caioGiz", "teoGiz"].map((k, i) => <Ator key={k} k={k} p={[-1.3 + (i % 3) * 1.3, i < 3 ? 1.9 : 0, 0]} />)}</>, p: [0, 1.9, 7], l: [0, 1.8, 0], fov: 38 },
  { nome: "turma", cena: <><Fundo />{Array.from({ length: 9 }, (_, i) => <Ator key={i} k={`al${i}`} p={[-1.3 + (i % 3) * 1.3, 3.4 - Math.floor(i / 3) * 1.7, 0]} />)}</>, p: [0, 2.6, 9], l: [0, 2.5, 0], fov: 38 },
  { nome: "dissolve", cena: <><Fundo /><Some k="lab" u={0.45}><Ator k="teo" p={[-0.6, 0, 0]} /></Some><Some k="lab2" u={0.45} inv><Ator k="caio" p={[0.7, 0, 0]} /></Some><Some k="lab3" u={0.45}><Ator k="caioGiz" p={[0.7, 0, 0]} /></Some><Escrita texto="Caio Luz" p={[0, 1.9, 0]} alt={0.6} u={0.7} /><Escrita texto="Téo João" p={[0, 2.4, 0]} alt={0.5} cor="#ffe15a" apaga={0.5} /></>, p: [0, 1.4, 4.5], l: [0, 1.3, 0], fov: 40 },
];
export const DUR_LAB5 = VISTAS.length;
export const Lab5: React.FC = () => {
  const f = useCurrentFrame();
  const { width, height } = useVideoConfig();
  const V = VISTAS[f % VISTAS.length];
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <ComFontes>
        <ThreeCanvas width={width} height={height} shadows gl={{ antialias: true }}>
          <Cam p={V.p} l={V.l} fov={V.fov} />
          {V.cena}
        </ThreeCanvas>
      </ComFontes>
    </AbsoluteFill>
  );
};
