// Laboratório: elenco do filme 2 lado a lado e closes de rosto/cabelo (um quadro por vista).
import * as THREE from "three";
import React from "react";
import { ThreeCanvas } from "@remotion/three";
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";
import { useThree } from "@react-three/fiber";
import { Boneco2, cinzaU, silMat, ESCALA } from "./boneco";
import { elenco2 } from "./elenco";

export const DURACAO_LAB2 = 16;
const ORDEM = ["nara", "caco", "juca", "acendedor", "mae", "pai", "avo", "ferreiro"];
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
  const E = elenco2();
  const esc = (k: string) => (k === "juca" ? 0.8 : k === "acendedor" ? 1.14 : 1);
  const larg = (k: string) => (k === "acendedor" ? 0.84 : 1);
  const xs = ORDEM.map((_, i) => (i - (ORDEM.length - 1) / 2) * 1.05);
  let cam = { pos: [0, 1.5, 9.5] as [number, number, number], look: [0, 0.95, 0] as [number, number, number], fov: 36 };
  if (f >= 1 && f <= 8) {
    const i = f - 1;
    const k = ORDEM[i];
    const h = CAB * esc(k) + (k === "acendedor" ? 0.18 : 0);
    const ang = i % 2 ? 0.55 : -0.5;
    cam = { pos: [xs[i] + Math.sin(ang) * 1.7, h + 0.15, Math.cos(ang) * 1.7], look: [xs[i], h + 0.02, 0], fov: 32 };
  }
  // 9: Juca cinza com a onda de cor no meio; 10: silhuetas na parede; 11: costas
  const u = cinzaU("lab");
  u.cinza.value = f === 9 ? 1 : 0;
  u.limite.value = f === 9 ? 0.55 : -999;
  if (f === 9) cam = { pos: [xs[2] + 0.6, 0.7, 2.6], look: [xs[2], 0.6, 0], fov: 34 };
  if (f === 10) cam = { pos: [0, 1.4, 8], look: [0, 1.1, -2], fov: 40 };
  if (f >= 12) {
    const a = [-Math.PI / 2, Math.PI, 0.9, 0][f - 12];
    const h = CAB;
    cam = { pos: [xs[0] + Math.sin(a) * 2.6, h + 0.2, Math.cos(a) * 2.6], look: [xs[0], h - 0.05, 0], fov: 38 };
  }
  if (f === 11) cam = { pos: [0, 1.6, -9.5], look: [0, 0.95, 0], fov: 36 };
  return (
    <>
      <Cam {...cam} />
      <color attach="background" args={["#b8c6d4"]} />
      <hemisphereLight args={["#eaf2ff", "#7a6a5a", 1.1]} />
      <directionalLight position={[4, 8, 6]} intensity={2.6} castShadow shadow-mapSize={[2048, 2048]} shadow-camera-left={-8} shadow-camera-right={8} shadow-camera-top={8} shadow-camera-bottom={-8} />
      <directionalLight position={[-6, 3, -5]} intensity={0.8} color="#c9d8ff" />
      <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow>
        <planeGeometry args={[60, 60]} />
        <meshStandardMaterial color="#c9b79a" roughness={0.95} />
      </mesh>
      {f === 10 && (
        <>
          <mesh position={[0, 3, -2.2]} receiveShadow>
            <planeGeometry args={[20, 8]} />
            <meshStandardMaterial color="#e8dcc4" />
          </mesh>
          {ORDEM.map((k, i) => (
            <group key={`s${k}`} position={[xs[i] + 0.25, 0.02, -2.15]} scale={[1, 1.05, 0.02]}>
              <Boneco2 spec={E[k]} expr={{ olhos: "normal", boca: "reta", sob: "normal" }} escala={esc(k)} largura={larg(k)} silhueta={silMat(1)} />
            </group>
          ))}
        </>
      )}
      {ORDEM.map((k, i) => (
        <Boneco2
          key={k}
          spec={E[k]}
          expr={{ olhos: k === "acendedor" ? "semi" : "normal", boca: k === "nara" || k === "juca" ? "sorriso" : "reta", sob: k === "acendedor" ? "brava" : "normal", corado: k === "nara" }}
          position={[xs[i], 0, 0]}
          escala={esc(k)}
          largura={larg(k)}
          cinza={k === "juca" && f === 9 ? "lab" : undefined}
          pose={{ bracoD: k === "nara" ? -0.2 : 0 }}
        />
      ))}
    </>
  );
};

export const LabSombras: React.FC = () => {
  const { width, height } = useVideoConfig();
  return (
    <AbsoluteFill>
      <ThreeCanvas width={width} height={height} shadows flat gl={{ antialias: true }} camera={{ fov: 36, near: 0.03, far: 200, position: [0, 1.5, 9] }}>
        <Cena />
      </ThreeCanvas>
    </AbsoluteFill>
  );
};
