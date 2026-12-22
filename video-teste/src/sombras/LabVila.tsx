// Laboratório da vila: vistas fixas para conferir cenário e luz.
import * as THREE from "three";
import React from "react";
import { ThreeCanvas } from "@remotion/three";
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";
import { useThree } from "@react-three/fiber";
import { Vila, FAROL, ARCO, ladY, Preset } from "./vila";
import { V3 } from "../bussola/lib/util";

const VISTAS: { pos: V3; look: V3; fov: number; preset: Preset; feixe?: number; feira?: boolean }[] = [
  { pos: [-70, 70, 110], look: [20, 0, -20], fov: 50, preset: "dourado" },
  { pos: [2, 1.6, 12], look: [-2, 3, -15], fov: 45, preset: "dourado", feira: true },
  { pos: [0, 1.5, -14], look: [0, ladY(-50) + 1, -50], fov: 45, preset: "dia" },
  { pos: [30, 1.7, 2], look: [ARCO.x, 4, 0], fov: 45, preset: "noite" },
  { pos: [-6, 2.2, 14], look: [4, 6, -12], fov: 50, preset: "noite", feixe: 1 },
  { pos: [-20, 4, 20], look: [FAROL.x, FAROL.y + 10, FAROL.z], fov: 30, preset: "dia" },
  { pos: [0, 1.6, 8], look: [0, 3, 21.5], fov: 45, preset: "dia" },
  { pos: [-40, 30, 40], look: [FAROL.x * 0.5, 20, FAROL.z * 0.5], fov: 45, preset: "noite", feixe: 1 },
];
export const DURACAO_LABVILA = VISTAS.length;
const Cam: React.FC<{ pos: V3; look: V3; fov: number }> = ({ pos, look, fov }) => {
  const { camera } = useThree();
  const c = camera as THREE.PerspectiveCamera;
  c.position.set(...pos);
  c.lookAt(...look);
  c.fov = fov;
  c.far = 1500;
  c.updateProjectionMatrix();
  return null;
};
const Cena: React.FC = () => {
  const f = useCurrentFrame();
  const v = VISTAS[f];
  return (
    <>
      <Cam pos={v.pos} look={v.look} fov={v.fov} />
      <Vila frame={f * 10} preset={v.preset} feixe={v.feixe ?? 0} feira={v.feira} alvoSombra={[v.look[0] * 0.5 + v.pos[0] * 0.5, 0, v.look[2] * 0.5 + v.pos[2] * 0.5]} tamSombra={60} />
    </>
  );
};
export const LabVila: React.FC = () => {
  const { width, height } = useVideoConfig();
  return (
    <AbsoluteFill>
      <ThreeCanvas width={width} height={height} shadows flat gl={{ antialias: true }} camera={{ fov: 45, near: 0.1, far: 1500, position: [0, 5, 10] }}>
        <Cena />
      </ThreeCanvas>
    </AbsoluteFill>
  );
};
