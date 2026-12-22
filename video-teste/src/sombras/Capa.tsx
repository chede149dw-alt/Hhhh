// Cena da capa de Reels: Nara na cama, assustada, com a própria sombra e a sombra pequena de mãos dadas na parede.
import * as THREE from "three";
import React from "react";
import { ThreeCanvas } from "@remotion/three";
import { AbsoluteFill, useVideoConfig } from "remotion";
import { useThree } from "@react-three/fiber";
import { Quarto, QUARTO_FUNDO } from "./interiores";
import { SombraParede } from "./sombras";
import { Ator } from "./kit";

const Cam: React.FC = () => {
  const { camera } = useThree();
  const c = camera as THREE.PerspectiveCamera;
  c.position.set(0.55, 1.5, 2.5);
  c.lookAt(-0.75, 1.3, -1.9);
  c.fov = 60;
  c.updateProjectionMatrix();
  return null;
};
const sent = { pernaE: -1.5, pernaD: -1.5 };
export const CapaSombras: React.FC = () => {
  const { width, height } = useVideoConfig();
  const N: [number, number, number] = [-1.6, 0.17, -1.15];
  return (
    <AbsoluteFill>
      <ThreeCanvas width={width} height={height} shadows flat gl={{ antialias: true, stencil: true }} camera={{ fov: 56, near: 0.03, far: 100, position: [0, 1.4, 2] }}>
        <Cam />
        <Quarto t={1} />
        <Ator k="nara" p={N} pose={{ ...sent, cabecaY: 0.55, bracoD: -0.25 }} e={{ olhos: "bolinha", boca: "o", sob: "alta", suor: true, olharX: 0.6 }} sombra={false} />
        <SombraParede k="nara" p={[N[0] + 0.55, 0.5, QUARTO_FUNDO + 0.012]} pose={{ ...sent, bracoD: -0.25, bracoDz: 0.35 }} escala={0.95} alonga={1.05} op={0.8} />
        <SombraParede k="juca" p={[N[0] + 1.62, 0.5, QUARTO_FUNDO + 0.014]} pose={{ ...sent, bracoE: -0.3, bracoEz: 0.75, cabecaZ: -0.15 }} escala={0.95} alonga={1.05} op={0.8} />
      </ThreeCanvas>
    </AbsoluteFill>
  );
};
