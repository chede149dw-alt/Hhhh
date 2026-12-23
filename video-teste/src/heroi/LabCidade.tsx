// Laboratório dos cenários do filme 3 (um quadro por vista).
import * as THREE from "three";
import React from "react";
import { ThreeCanvas } from "@remotion/three";
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";
import { useThree } from "@react-three/fiber";
import { Praia, Centro, CarroForte } from "./cidade";
import { Boneco2 } from "../sombras/boneco";
import { elenco3, ESC3 } from "./elenco3";
import { V3 } from "../bussola/lib/util";

type Vista = { set: "praia" | "praiaD" | "centro" | "centroN"; pos: V3; look: V3; fov: number };
const VISTAS: Vista[] = [
  { set: "praia", pos: [0, 1.6, 22], look: [0, 1.2, -20], fov: 55 },
  { set: "praia", pos: [-6, 1.3, 2], look: [4, 1.5, 10], fov: 55 },
  { set: "praia", pos: [0, 30, -40], look: [0, 0, 10], fov: 50 },
  { set: "praia", pos: [3, 1.2, -4], look: [-2, 1.4, 14], fov: 50 },
  { set: "praiaD", pos: [0, 1.6, 12], look: [0, 1.5, -20], fov: 55 },
  { set: "praiaD", pos: [10, 6, -30], look: [0, 3, 0], fov: 50 },
  { set: "centro", pos: [0, 1.6, 9], look: [0, 4, -12], fov: 60 },
  { set: "centro", pos: [-20, 2, 0], look: [10, 3, 0], fov: 55 },
  { set: "centro", pos: [0, 40, 30], look: [0, 0, -5], fov: 50 },
  { set: "centroN", pos: [-10, 1.6, 6], look: [10, 3, -6], fov: 55 },
  { set: "centroN", pos: [0, 12, 30], look: [0, 1, 0], fov: 55 },
  { set: "centroN", pos: [-22, 1.0, 9], look: [-20, 2, 0], fov: 55 },
];
export const DURACAO_LABCIDADE = VISTAS.length;
const Cam: React.FC<{ pos: V3; look: V3; fov: number }> = ({ pos, look, fov }) => {
  const { camera } = useThree();
  const c = camera as THREE.PerspectiveCamera;
  c.position.set(...pos);
  c.lookAt(...look);
  c.fov = fov;
  c.near = 0.05;
  c.far = 1200;
  c.updateProjectionMatrix();
  return null;
};
const Cena: React.FC = () => {
  const f = useCurrentFrame();
  const v = VISTAS[f];
  const E = elenco3();
  const t = f;
  return (
    <>
      <Cam pos={v.pos} look={v.look} fov={v.fov} />
      {v.set === "praia" && <Praia t={t} />}
      {v.set === "praiaD" && <Praia t={t} preset="dourado" />}
      {(v.set === "centro" || v.set === "centroN") && <Centro t={t} noite={v.set === "centroN"} />}
      {v.set.startsWith("centro") && (
        <group position={[2, 0, -4.6]}>
          <CarroForte />
        </group>
      )}
      <Boneco2 spec={E.davi} expr={{ olhos: "normal", boca: "sorriso", sob: "normal" }} position={v.set.startsWith("centro") ? [-2, 0.15, 8] : [0, 0.15, 9]} escala={ESC3("davi")} />
      <Boneco2 spec={E.bia} expr={{ olhos: "normal", boca: "sorriso", sob: "normal" }} position={v.set.startsWith("centro") ? [-1, 0.15, 8.4] : [1, 0, -2]} escala={ESC3("bia")} />
    </>
  );
};
export const LabCidade: React.FC = () => {
  const { width, height } = useVideoConfig();
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <ThreeCanvas width={width} height={height} shadows flat gl={{ antialias: true }} camera={{ fov: 50, near: 0.05, far: 1200, position: [0, 2, 10] }}>
        <Cena />
      </ThreeCanvas>
    </AbsoluteFill>
  );
};
