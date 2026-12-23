// Laboratório do filme 3: elenco lado a lado e closes (um quadro por vista).
import * as THREE from "three";
import React from "react";
import { ThreeCanvas } from "@remotion/three";
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";
import { useThree } from "@react-three/fiber";
import { Boneco2, ESCALA } from "../sombras/boneco";
import { elenco3, ESC3, LARG3 } from "./elenco3";

const ORDEM = ["davi", "bia", "ventania", "mae", "salva", "vovo", "sorveteiro", "surfista", "pescador"];
export const DURACAO_LAB3 = 2 + ORDEM.length * 2 + 4;
const CAB = 4.66 * ESCALA;
const Cam: React.FC<{ pos: [number, number, number]; look: [number, number, number]; fov: number }> = ({ pos, look, fov }) => {
  const { camera } = useThree();
  const c = camera as THREE.PerspectiveCamera;
  c.position.set(...pos);
  c.lookAt(...look);
  c.fov = fov;
  c.updateProjectionMatrix();
  return null;
};
const Cena: React.FC = () => {
  const f = useCurrentFrame();
  const E = elenco3();
  const xs = ORDEM.map((_, i) => (i - (ORDEM.length - 1) / 2) * 1.25);
  let cam = { pos: [0, 1.6, 12] as [number, number, number], look: [0, 0.95, 0] as [number, number, number], fov: 36 };
  let boch = 0;
  if (f >= 2 && f < 2 + ORDEM.length * 2) {
    const i = Math.floor((f - 2) / 2);
    const k = ORDEM[i];
    const h = CAB * ESC3(k);
    const ang = (f - 2) % 2 ? 2.6 : 0.45;
    cam = { pos: [xs[i] + Math.sin(ang) * 1.9, h + 0.2, Math.cos(ang) * 1.9], look: [xs[i], h - 0.05, 0], fov: 34 };
  }
  if (f === 1) cam = { pos: [0, 1.7, -12], look: [0, 0.95, 0], fov: 36 };
  const fx = 2 + ORDEM.length * 2;
  if (f >= fx) {
    boch = [0.5, 0.8, 1, 1][f - fx];
    const k = f - fx === 3 ? 1 : 0;
    const h = CAB * ESC3(ORDEM[k]);
    cam = { pos: [xs[k] + 0.3, h + 0.1, 1.5], look: [xs[k], h - 0.05, 0], fov: 32 };
  }
  return (
    <>
      <Cam {...cam} />
      <color attach="background" args={["#b8c6d4"]} />
      <hemisphereLight args={["#eaf2ff", "#7a6a5a", 1.1]} />
      <directionalLight position={[4, 8, 6]} intensity={2.6} castShadow shadow-mapSize={[2048, 2048]} shadow-camera-left={-8} shadow-camera-right={8} shadow-camera-top={8} shadow-camera-bottom={-8} />
      <directionalLight position={[-6, 3, -5]} intensity={0.8} color="#c9d8ff" />
      <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow>
        <planeGeometry args={[60, 60]} />
        <meshStandardMaterial color="#e8d6a8" roughness={0.95} />
      </mesh>
      {ORDEM.map((k, i) => (
        <Boneco2
          key={k}
          spec={E[k]}
          expr={{ olhos: k === "ventania" ? "determinado" : "normal", boca: k === "ventania" ? "sorriso" : k === "bia" ? "sorriso" : "reta", sob: k === "ventania" ? "brava" : "normal" }}
          position={[xs[i], 0, 0]}
          escala={ESC3(k)}
          largura={LARG3(k)}
          bochecha={i <= 1 ? boch : 0}
        />
      ))}
    </>
  );
};
export const LabHeroi: React.FC = () => {
  const { width, height } = useVideoConfig();
  return (
    <AbsoluteFill>
      <ThreeCanvas width={width} height={height} shadows flat gl={{ antialias: true }} camera={{ fov: 36, near: 0.03, far: 200, position: [0, 1.5, 9] }}>
        <Cena />
      </ThreeCanvas>
    </AbsoluteFill>
  );
};
