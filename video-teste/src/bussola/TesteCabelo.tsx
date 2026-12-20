// Laboratório: giro de 360° em volta das cabeças para ajustar cabelo e rosto.
import * as THREE from "three";
import React, { useEffect, useMemo } from "react";
import { ThreeCanvas } from "@remotion/three";
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";
import { useFrame, useThree } from "@react-three/fiber";
import { EffectComposer, RenderPass, EffectPass, BloomEffect, ToneMappingEffect, ToneMappingMode } from "postprocessing";
import { Boneco, elenco } from "./Boneco";

export const DURACAO_LAB = 120;

const Diretor: React.FC<{ frame: number; alvo: number }> = ({ frame, alvo }) => {
  const { gl, scene, camera: cam, size } = useThree();
  const composer = useMemo(() => {
    const c = new EffectComposer(gl, { multisampling: 4, frameBufferType: THREE.HalfFloatType });
    c.addPass(new RenderPass(scene, cam));
    c.addPass(new EffectPass(cam, new BloomEffect({ luminanceThreshold: 0.85, intensity: 0.6, mipmapBlur: true }), new ToneMappingEffect({ mode: ToneMappingMode.NEUTRAL })));
    return c;
  }, [gl, scene, cam]);
  useEffect(() => composer.setSize(size.width, size.height), [composer, size]);
  useFrame(() => {
    const a = (frame / DURACAO_LAB) * Math.PI * 2;
    const pc = cam as THREE.PerspectiveCamera;
    const cx = alvo;
    const y = 1.45;
    pc.position.set(cx + Math.sin(a) * 1.5, y + 0.12, Math.cos(a) * 1.5);
    pc.lookAt(cx, y, 0);
    pc.fov = 35;
    pc.updateProjectionMatrix();
    composer.render();
  }, 1);
  return null;
};

export const TesteCabelo: React.FC = () => {
  const frame = useCurrentFrame();
  const { width, height } = useVideoConfig();
  const cast = elenco();
  // 0-59: Téo | 60-119: Mãe  (cada um gira 360° duas vezes mais rápido)
  const quem = Math.floor(frame / 40);
  const f = (frame % 40) * 3;
  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      <ThreeCanvas width={width} height={height} shadows flat gl={{ alpha: false, antialias: false }} camera={{ fov: 35, position: [0, 1.5, 2] }}>
        <color attach="background" args={["#e9b9b0"]} />
        <hemisphereLight args={["#ffd9e6", "#6d5a7a", 1.1]} />
        <directionalLight position={[-3, 4, 3]} intensity={3.0} color="#ffd2a8" castShadow shadow-mapSize={[2048, 2048]} shadow-bias={-0.0004} shadow-normalBias={0.02} />
        <directionalLight position={[3, 2, -3]} intensity={1.6} color="#b9c8ff" />
        <Boneco spec={cast.teo} expr={{ olhos: "determinado", boca: "reta", sob: "normal" }} position={[0, 0, 0]} />
        <Boneco spec={cast.mae} expr={{ olhos: "normal", boca: "sorriso", sob: "alta" }} position={[3, 0, 0]} />
        <Boneco spec={cast.guardiao} expr={{ olhos: "semi", boca: "fechadaTriste", sob: "brava", barba: "#eceae6", sobCor: "#f2f0ea", sobGrossa: true }} position={[6, 0, 0]} />
        <Diretor frame={f} alvo={quem * 3} />
      </ThreeCanvas>
    </AbsoluteFill>
  );
};
