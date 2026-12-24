// Treino: dragão no estilo da referência 4, com luz dourada, círculo de runas e poeira no ar.
import * as THREE from "three";
import React from "react";
import { ThreeCanvas } from "@remotion/three";
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";
import { useThree } from "@react-three/fiber";
import { Luzes, PAL_TARDE, Runas, Brasas } from "./gelo";
import { canvasTex, stoneBlockTex } from "../bussola/lib/tex";
import { rng } from "../bussola/lib/util";
import { Dragao } from "./dragao";
import type { V3 } from "../bussola/lib/util";
import { smoother, lerp } from "./kit4";

const Cam: React.FC<{ pos: V3; look: V3; fov: number; roll?: number }> = ({ pos, look, fov, roll = 0 }) => {
  const c = useThree((s) => s.camera) as THREE.PerspectiveCamera;
  c.position.set(...pos);
  c.up.set(Math.sin(roll), Math.cos(roll), 0);
  c.lookAt(...look);
  c.fov = fov;
  c.near = 0.05;
  c.updateProjectionMatrix();
  return null;
};
export const DUR_DRAGAO = 150;
export const VISTAS: { pos: V3; look: V3; fov: number; abre: number; rot: number }[] = [
  { pos: [3.1, 3.25, 3.7], look: [0.02, 3.72, 0.75], fov: 48, abre: 0.72, rot: -0.12 },
  { pos: [0.95, 4.5, 3.9], look: [0.0, 3.75, 0.5], fov: 40, abre: 0.1, rot: 0 },
  { pos: [1.55, 3.7, 2.5], look: [0.1, 3.68, 0.9], fov: 30, abre: 0.35, rot: 0 },
];
const PAL = { ...PAL_TARDE, sunI: 1.5, hemiI: 0.32, fogNear: 16, fogFar: 75, fog: "#c08a80" };
// céu de fim de tarde pintado (nuvens suaves e serra nevada ao longe, já desfocados)
const tCeu = () =>
  canvasTex("dg-ceu", 2048, 1024, (ctx, w, h) => {
    const g = ctx.createLinearGradient(0, 0, 0, h * 0.62);
    g.addColorStop(0, "#38508e");
    g.addColorStop(0.45, "#8c7fae");
    g.addColorStop(0.72, "#dc9a94");
    g.addColorStop(1, "#ffcf94");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, w, h);
    const r = rng(12);
    ctx.filter = "blur(16px)";
    for (let i = 0; i < 130; i++) {
      const y = h * (0.12 + r() * 0.36),
        x = r() * w;
      ctx.fillStyle = r() > 0.45 ? `rgba(255,190,160,${0.1 + r() * 0.2})` : `rgba(120,110,170,${0.08 + r() * 0.16})`;
      ctx.beginPath();
      ctx.ellipse(x, y, 90 + r() * 240, 6 + r() * 20, -0.06, 0, 7);
      ctx.fill();
    }
    const serra = (y0: number, a: number, cor: string, neve: string, sem: number) => {
      const q = rng(sem);
      ctx.filter = "blur(5px)";
      for (let i = 0; i < 26; i++) {
        const x = (i / 26) * w * 1.05 - 20,
          al = a * (0.5 + q() * 0.7),
          lg = 70 + q() * 80;
        ctx.fillStyle = cor;
        ctx.beginPath();
        ctx.moveTo(x - lg, y0);
        ctx.lineTo(x, y0 - al);
        ctx.lineTo(x + lg, y0);
        ctx.fill();
        ctx.fillStyle = neve;
        ctx.beginPath();
        ctx.moveTo(x - lg * 0.42, y0 - al * 0.58);
        ctx.lineTo(x, y0 - al);
        ctx.lineTo(x + lg * 0.42, y0 - al * 0.58);
        ctx.lineTo(x + lg * 0.12, y0 - al * 0.68);
        ctx.lineTo(x - lg * 0.12, y0 - al * 0.6);
        ctx.fill();
      }
    };
    serra(h * 0.53, 120, "#8d83a8", "#f6d6cf", 3);
    serra(h * 0.55, 80, "#6a6088", "#e6c2c4", 8);
    ctx.filter = "none";
    ctx.fillStyle = "#a98078";
    ctx.fillRect(0, h * 0.535, w, h);
  });
const Ceu: React.FC = () => (
  <mesh rotation={[0, 0.9, 0]}>
    <sphereGeometry args={[400, 48, 32]} />
    <meshBasicMaterial map={tCeu()} side={THREE.BackSide} fog={false} toneMapped={false} />
  </mesh>
);
const Cena: React.FC<{ vista?: number }> = ({ vista = -1 }) => {
  const f = useCurrentFrame();
  const t = f / 30;
  let v = VISTAS[Math.max(0, vista)];
  let abre = v.abre;
  let pisca = 0;
  if (vista < 0) {
    // clipe: aproxima, encara, ruge
    const u = smoother(0, 2.4, t),
      w = smoother(2.9, 3.4, t);
    v = { pos: [lerp(3.5, 2.7, u) + w * 0.35, lerp(4.3, 3.55, u), lerp(4.3, 3.9, u) + w * 0.3], look: [0.05, 3.88, 0.75], fov: 46, abre: 0, rot: lerp(-0.55, 0.05, u) };
    abre = 0.08 + 0.06 * Math.sin(t * 2) + 0.95 * w * (1 - 0.1 * Math.abs(Math.sin(t * 30)));
    pisca = Math.max(0, 1 - Math.abs(t - 1.7) / 0.1);
  }
  return (
    <>
      <Cam pos={v.pos} look={v.look} fov={v.fov} />
      <Luzes pal={PAL} alvo={[0, 3.4, 0.4]} tam={3.2} />
      <directionalLight position={[5, 6.5, 6]} color="#ffd49a" intensity={2.15} castShadow shadow-mapSize={[4096, 4096]} shadow-camera-left={-2.6} shadow-camera-right={2.6} shadow-camera-top={5} shadow-camera-bottom={-2.6} shadow-bias={-0.0004} shadow-normalBias={0.006} />
      <directionalLight position={[-5, 3, 2]} color="#6f9cff" intensity={0.7} />
      <Ceu />
      <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow>
        <circleGeometry args={[60, 48]} />
        <meshStandardMaterial map={stoneBlockTex([26, 26])} color="#8a7a70" roughness={0.85} />
      </mesh>
      <Runas p={[0, 0.03, 0.8]} raio={4.2} giro={t * 0.15} />
      <Brasas c={[0, 0, 1]} tam={[7, 6, 6]} t={t} n={110} tamanho={0.012} />
      <group position={[0, 3.6, 0]} rotation={[0.04 + Math.sin(t * 1.4) * 0.015, v.rot, 0]}>
        <Dragao t={t} abre={abre} pisca={pisca} />
      </group>
    </>
  );
};
export const LabDragao: React.FC<{ vista?: number }> = ({ vista = -1 }) => {
  const { width, height } = useVideoConfig();
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ filter: "contrast(1.14) saturate(1.22)" }}>
      <ThreeCanvas width={width} height={height} shadows gl={{ antialias: true }} camera={{ fov: 40, near: 0.05, far: 2000 }}>
        <Cena vista={vista === -2 ? f : vista} />
      </ThreeCanvas>
    </AbsoluteFill>
  );
};
