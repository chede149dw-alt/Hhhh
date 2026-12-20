// Cena de teste (10 s): abertura de "A Bússola dos Mil Passos".
import * as THREE from "three";
import React, { useEffect, useMemo, useRef } from "react";
import { ThreeCanvas } from "@remotion/three";
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";
import { useFrame, useThree } from "@react-three/fiber";
import {
  EffectComposer,
  RenderPass,
  EffectPass,
  BloomEffect,
  ToneMappingEffect,
  ToneMappingMode,
  DepthOfFieldEffect,
  VignetteEffect,
  HueSaturationEffect,
  BrightnessContrastEffect,
} from "postprocessing";
import { Mundo, DECK_Y, PIER_FIM } from "./Mundo";
import { Boneco, elenco, Pose, ESCALA } from "./Boneco";
import { Bussola } from "./Bussola";
import { Respingo, Aneis, Gotas, Particulas } from "./Efeitos";
import { Expr } from "./lib/rosto";
import { clamp, lerp, smooth, smoother, easeOutBack, V3, mix3 } from "./lib/util";

export const DURACAO = 300;

// ---------------- planos ----------------
// S1 aéreo 0-75 | S2 pulo 75-111 | S3 respingo 111-135 | S4 sai da água 135-195
// S5 close 195-232 | S6 insert 232-270 | S7 Guardião 270-300
const CORTES = [0, 75, 111, 135, 195, 232, 270, 300];
export const planoDe = (f: number) => {
  let i = 0;
  while (i < CORTES.length - 2 && f >= CORTES[i + 1]) i++;
  return { i, f0: CORTES[i], f1: CORTES[i + 1], t: (f - CORTES[i]) / (CORTES[i + 1] - CORTES[i]) };
};

export const TEO_PIER: V3 = [0, DECK_Y, PIER_FIM + 0.55];
export const TEO_AGUA: V3 = [0, 0, 11.4];
export const MERGULHO: V3 = [0, 0, 12.3];
export const GUARD_POS: V3 = [1.05, DECK_Y, PIER_FIM + 2.2];

// ---------------- Téo ----------------
export function teo(f: number) {
  const sec = f / 30;
  let pos: V3 = TEO_PIER;
  let pitch = 0;
  let visivel = true;
  const pose: Pose = {};
  let expr: Expr = { olhos: "determinado", boca: "reta", sob: "normal" };
  const breathe = Math.sin(sec * 3) * 0.03;
  pose.bracoE = breathe;
  pose.bracoD = -breathe;
  if (f < 75) {
    // parado na ponta, braços balançando de leve
    pose.cabecaY = Math.sin(sec * 1.3) * 0.08;
  } else if (f < 111) {
    const a = smooth(75, 92, f); // preparação
    const j = clamp((f - 92) / 19); // pulo
    pose.tronco = 0.45 * a * (1 - j) - 0.15 * j;
    pose.bracoE = lerp(0.9 * a, -2.8, smoother(0, 0.5, j));
    pose.bracoD = pose.bracoE;
    pose.pernaE = lerp(-0.25 * a, 0.35, j);
    pose.pernaD = lerp(0.25 * a, -0.2, j);
    pose.cabecaX = 0.2 * a * (1 - j) - 0.25 * j;
    const y = TEO_PIER[1] - 0.12 * a * (1 - j) + 2.0 * (2 * j - j * j);
    pos = [0, y, TEO_PIER[2] - 1.5 * j];
    expr = j > 0 ? { olhos: "fechado", boca: "aberta", sob: "brava" } : { olhos: "determinado", boca: "reta", sob: "brava" };
  } else if (f < 135) {
    const u = clamp((f - 111) / 8);
    pitch = lerp(0.6, 2.7, u);
    pos = mix3([0, 3.0, 12.9], [0, -1.6, MERGULHO[2]], u);
    pose.bracoE = -2.9;
    pose.bracoD = -2.9;
    pose.pernaE = 0.1;
    pose.pernaD = -0.05;
    expr = { olhos: "fechado", boca: "reta", sob: "brava" };
    if (f >= 119) visivel = false;
  } else {
    // sai da água: sobe, passa um pouco e assenta, balançando
    const k = (f - 135) / 30;
    const rise = easeOutBack(clamp(k / 0.45), 2.2);
    const y = lerp(-2.0, -0.92, rise) + Math.sin(sec * 2.6) * 0.025;
    pos = [TEO_AGUA[0], y, TEO_AGUA[2]];
    pose.cabecaX = -0.25 * (1 - smooth(135, 150, f));
    // braços remando e depois a bússola sobe
    const lift = smoother(158, 178, f);
    pose.bracoE = Math.sin(sec * 5) * 0.25 * (1 - lift * 0.5) - 0.3;
    pose.bracoEz = 0.35;
    pose.bracoD = lerp(Math.sin(sec * 5 + 1) * 0.25 - 0.3, -1.32, lift);
    pose.bracoDz = lerp(0.35, -0.72, lift);
    pose.cabecaX = lerp(pose.cabecaX ?? 0, 0.26, smooth(165, 185, f));
    pose.tronco = -0.05;
    if (f < 147) expr = { olhos: "fechado", boca: "aberta", sob: "triste" };
    else if (f < 170) expr = { olhos: "normal", boca: "o", sob: "alta", olharY: 0.2 };
    else if (f < 200) expr = { olhos: "normal", boca: "reta", sob: "normal", olharY: 0.7, olharX: -0.2 };
    else expr = { olhos: "bolinha", boca: "o", sob: "alta", olharY: 0.6, suor: f >= 206 };
    // piscada
    if ((f >= 186 && f < 189) || (f >= 252 && f < 255)) expr = { ...expr, olhos: "fechado" };
  }
  return { pos, pitch, pose, expr, visivel };
}

// ---------------- Guardião ----------------
export function guardiao(f: number): { expr: Expr; pose: Pose } {
  const pose: Pose = { cabecaY: 0, bracoE: Math.sin(f / 20) * 0.03 };
  const base: Expr = { olhos: "normal", boca: "reta", sob: "normal", barba: "#eceae6", sobCor: "#f2f0ea", sobGrossa: true };
  if (f < 270) return { expr: base, pose };
  if (f < 283) return { expr: { ...base, olhos: "bolinha", boca: "o", sob: "alta" }, pose: { ...pose, cabecaX: -0.05 } };
  const k = smooth(283, 296, f);
  return {
    expr: { ...base, olhos: k > 0.4 ? "semi" : "normal", boca: "fechadaTriste", sob: "brava", olharY: 0.3 },
    pose: { ...pose, cabecaX: 0.06 * k },
  };
}

// ---------------- câmera ----------------
type Cam = { pos: V3; look: V3; fov: number; roll: number; foco: THREE.Vector3 | null; bokeh: number; yaw?: number };

function shake(f: number, f0: number, amp: number, dur = 7): V3 {
  const t = f - f0;
  if (t < 0 || t > dur) return [0, 0, 0];
  const e = (1 - t / dur) * amp;
  return [Math.sin(t * 2.9) * e, Math.cos(t * 3.7) * e, 0];
}

function camera(f: number, refs: { bussola: THREE.Vector3; cabecaTeo: THREE.Vector3; cabecaGuard: THREE.Vector3 }): Cam {
  const { i, t } = planoDe(f);
  switch (i) {
    case 0: {
      // mergulho em espiral: rápido no começo (desacelera), depois quase parado no Téo
      const u = clamp(f / 48);
      const k = 1 - Math.pow(1 - u, 3) * 0.86 - 0.14 * (1 - u); // easeOutCubic
      const k2 = smoother(48, 75, f);
      const ang = lerp(-3.4, -1.82, k) + 0.1 * k2;
      const rad = lerp(46, 10, k) - 1.5 * k2;
      const pos: V3 = [Math.cos(ang) * rad, lerp(30, 4.6, k) - 0.4 * k2, TEO_PIER[2] + Math.sin(ang) * rad];
      const look = mix3([0, 0, 20], [0, 2.0, TEO_PIER[2]], smoother(0, 1, Math.min(1, u * 1.15)));
      return { pos, look, fov: lerp(58, 36, k), roll: lerp(-0.28, 0.03, k), foco: k > 0.7 ? new THREE.Vector3(0, 2, TEO_PIER[2]) : null, bokeh: 2.5 * smooth(0.7, 1, k) };
    }
    case 1: {
      const tt = teo(f);
      const drift = (f - 75) * 0.004;
      const look: V3 = [0, tt.pos[1] + 1.0, tt.pos[2]];
      return { pos: [0.85 - drift, 0.42, 10.6 + drift], look, fov: 40, roll: -0.07, foco: new THREE.Vector3(...look), bokeh: 2.5 };
    }
    case 2: {
      const s = shake(f, 119, 0.09);
      return { pos: [4.6 + s[0], 0.6 + s[1], 13.2], look: [0, 0.7, 12.4], fov: 42, roll: 0.03, foco: new THREE.Vector3(...MERGULHO), bokeh: 2 };
    }
    case 3: {
      const k = smoother(0, 1, t);
      const h = refs.cabecaTeo;
      return {
        pos: [lerp(0.45, 0.3, k), lerp(0.55, 0.62, k), lerp(8.0, 8.6, k)],
        look: [h.x * 0.6, lerp(0.15, h.y - 0.22, smooth(0, 0.35, t)), h.z],
        fov: 30,
        roll: 0.02,
        foco: h.clone(),
        bokeh: 4,
      };
    }
    case 4: {
      const h = refs.cabecaTeo;
      const k = smoother(0, 1, t);
      return { pos: [h.x + 0.1, h.y - 0.12, h.z - lerp(2.0, 1.75, k)], look: [h.x, h.y - 0.06, h.z], fov: 30, roll: lerp(0.0, -0.04, k), foco: h.clone(), bokeh: 6 };
    }
    case 5: {
      const b = refs.bussola;
      const k = smoother(0, 1, t);
      const d = lerp(0.5, 0.41, k);
      const chicote = Math.pow(smooth(263, 270, f), 2) * 1.1; // giro rápido para a direita no fim
      return { pos: [b.x + 0.01, b.y + 0.15 * d, b.z - d], look: [b.x, b.y + 0.012, b.z], fov: 30, roll: 0.035, foco: b.clone(), bokeh: 6, yaw: -chicote };
    }
    default: {
      const g = refs.cabecaGuard;
      const k = smoother(0, 1, t);
      const chicote = Math.pow(1 - smooth(270, 277, f), 2) * 1.1; // chega do giro vindo da esquerda
      return { pos: [g.x - 0.25, g.y - 0.15, g.z - lerp(2.1, 1.85, k)], look: [g.x, g.y - 0.1, g.z], fov: 32, roll: 0.03, foco: g.clone(), bokeh: 5, yaw: chicote };
    }
  }
}

// ---------------- diretor + acabamento ----------------
const Diretor: React.FC<{
  frame: number;
  bussolaRef: React.RefObject<THREE.Group | null>;
  maoRef: React.RefObject<THREE.Group | null>;
  cabecaTeoRef: React.RefObject<THREE.Group | null>;
  cabecaGuardRef: React.RefObject<THREE.Group | null>;
}> = ({ frame, bussolaRef, maoRef, cabecaTeoRef, cabecaGuardRef }) => {
  const { gl, scene, camera: cam, size } = useThree();
  const fx = useMemo(() => {
    const composer = new EffectComposer(gl, { multisampling: 4, frameBufferType: THREE.HalfFloatType });
    composer.addPass(new RenderPass(scene, cam));
    const dof = new DepthOfFieldEffect(cam, { worldFocusDistance: 10, worldFocusRange: 2, bokehScale: 0, resolutionScale: 0.6 });
    const bloom = new BloomEffect({ luminanceThreshold: 0.74, luminanceSmoothing: 0.3, intensity: 0.95, radius: 0.7, mipmapBlur: true });
    composer.addPass(new EffectPass(cam, dof));
    const final = new EffectPass(
      cam,
      bloom,
      new ToneMappingEffect({ mode: ToneMappingMode.NEUTRAL }),
      new HueSaturationEffect({ saturation: 0.03 }),
      new BrightnessContrastEffect({ contrast: 0.06, brightness: 0.01 }),
      new VignetteEffect({ darkness: 0.38, offset: 0.32 })
    );
    composer.addPass(final);
    // acumulação para borrão de movimento da câmera (média de sub-quadros)
    const acc = new THREE.WebGLRenderTarget(1, 1, { type: THREE.HalfFloatType, depthBuffer: false });
    const quadCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
    const quadMat = new THREE.ShaderMaterial({
      uniforms: { tex: { value: null }, opacity: { value: 1 } },
      vertexShader: "varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }",
      fragmentShader: "uniform sampler2D tex; uniform float opacity; varying vec2 vUv; void main(){ gl_FragColor = vec4(texture2D(tex, vUv).rgb, opacity);\n#include <colorspace_fragment>\n}",
      transparent: true,
      depthTest: false,
      depthWrite: false,
    });
    const quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), quadMat);
    const quadScene = new THREE.Scene();
    quadScene.add(quad);
    return { composer, dof, final, acc, quadCam, quadMat, quadScene };
  }, [gl, scene, cam]);
  useEffect(() => {
    fx.composer.setSize(size.width, size.height);
    fx.acc.setSize(size.width * gl.getPixelRatio(), size.height * gl.getPixelRatio());
  }, [fx, size, gl]);

  useFrame(() => {
    scene.updateMatrixWorld(true);
    const v = (r: React.RefObject<THREE.Object3D | null>, off: V3 = [0, 0, 0]) => {
      const o = new THREE.Vector3();
      if (r.current) r.current.localToWorld(o.set(...off));
      return o;
    };
    // bússola presa na mão, mostrador virado para a câmera (−z) e um pouco para cima
    if (bussolaRef.current && maoRef.current) {
      const p = v(maoRef, [0, -0.2, 0.3]);
      bussolaRef.current.position.copy(p);
      bussolaRef.current.rotation.set(-0.35, Math.PI + 0.06, 0);
      bussolaRef.current.scale.setScalar(0.68);
      bussolaRef.current.visible = frame >= 150;
      bussolaRef.current.updateMatrixWorld(true);
    }
    const refs = {
      bussola: bussolaRef.current ? bussolaRef.current.getWorldPosition(new THREE.Vector3()) : new THREE.Vector3(),
      cabecaTeo: v(cabecaTeoRef, [0, 0.72, 0]),
      cabecaGuard: v(cabecaGuardRef, [0, 0.62, 0]),
    };
    const pc = cam as THREE.PerspectiveCamera;
    const aplicar = (c: Cam) => {
      pc.position.set(...c.pos);
      pc.up.set(0, 1, 0);
      pc.lookAt(new THREE.Vector3(...c.look));
      pc.rotateZ(c.roll);
      if (c.yaw) pc.rotateY(c.yaw);
      pc.fov = c.fov;
      pc.near = 0.05;
      pc.far = 1200;
      pc.updateProjectionMatrix();
      pc.updateMatrixWorld(true);
      fx.dof.target = c.foco;
      fx.dof.bokehScale = c.bokeh * (size.height / 1920);
    };
    // quanto a imagem se move neste quadro? (posição relativa à distância + giro do olhar)
    const plano = planoDe(frame).i;
    const SHUT = 0.75; // obturador em fração de quadro
    const lo = planoDe(frame - SHUT / 2).i === plano ? -SHUT / 2 : 0;
    const hi = planoDe(frame + SHUT / 2).i === plano ? SHUT / 2 : 0;
    const ca = camera(frame + lo, refs),
      cb = camera(frame + hi, refs);
    const da = new THREE.Vector3(...ca.look).sub(new THREE.Vector3(...ca.pos));
    const db = new THREE.Vector3(...cb.look).sub(new THREE.Vector3(...cb.pos));
    const mov = da.angleTo(db) + Math.abs((ca.yaw ?? 0) - (cb.yaw ?? 0)) + new THREE.Vector3(...ca.pos).distanceTo(new THREE.Vector3(...cb.pos)) / Math.max(0.5, da.length()) + Math.abs(ca.roll - cb.roll);
    const forca = (globalThis as { __mb?: number }).__mb;
    const k = forca ?? (mov < 0.006 ? 1 : Math.min(16, Math.max(3, Math.round(mov * 230))));
    if (k === 1) {
      aplicar(camera(frame, refs));
      fx.final.renderToScreen = true;
      fx.composer.render();
      return;
    }
    fx.final.renderToScreen = false;
    const autoClear = gl.autoClear;
    const W = fx.composer.inputBuffer.width,
      H = fx.composer.inputBuffer.height;
    if (fx.acc.width !== W || fx.acc.height !== H) fx.acc.setSize(W, H);
    for (let i = 0; i < k; i++) {
      aplicar(camera(frame + lo + ((hi - lo) * i) / (k - 1), refs));
      fx.composer.render();
      fx.quadMat.uniforms.tex.value = fx.composer.inputBuffer.texture;
      fx.quadMat.uniforms.opacity.value = 1 / (i + 1);
      gl.setRenderTarget(fx.acc);
      gl.autoClear = false;
      if (i === 0) gl.clear();
      gl.render(fx.quadScene, fx.quadCam);
      gl.autoClear = autoClear;
    }
    gl.setRenderTarget(null);
    fx.quadMat.uniforms.tex.value = fx.acc.texture;
    fx.quadMat.uniforms.opacity.value = 1;
    gl.render(fx.quadScene, fx.quadCam);
  }, 1);
  return null;
};

const Cena: React.FC = () => {
  const frame = useCurrentFrame();
  const cast = elenco();
  const bussolaRef = useRef<THREE.Group>(null);
  const maoRef = useRef<THREE.Group>(null);
  const cabecaTeoRef = useRef<THREE.Group>(null);
  const cabecaGuardRef = useRef<THREE.Group>(null);
  const T = teo(frame);
  const Gd = guardiao(frame);
  const sec = frame / 30;
  // visor: apagado -> números embaralhando -> 1000
  let texto = "----";
  let brilho = 0.15;
  if (frame >= 236 && frame < 246) {
    texto = String(1000 + ((frame * 7919) % 8999)).slice(0, 4);
    brilho = 0.55;
  } else if (frame >= 246) {
    texto = "1000";
    brilho = 0.85 + 0.15 * Math.sin((frame - 246) * 0.5);
  }
  const agulha = Math.sin(sec * 9) * 0.08 + Math.sin(sec * 23) * 0.03 + (frame > 240 ? 0.0 : 0.6 * (1 - smooth(200, 240, frame)));
  return (
    <>
      <Mundo frame={frame} />
      <group visible={T.visivel}>
        <Boneco spec={cast.teo} expr={T.expr} pose={{ ...T.pose, pitch: T.pitch }} position={T.pos} rotY={Math.PI} handRef={maoRef} headRef={cabecaTeoRef} />
      </group>
      <Bussola texto={texto} brilho={brilho} agulha={agulha} groupRef={bussolaRef} />
      <Boneco spec={cast.guardiao} expr={Gd.expr} pose={Gd.pose} position={GUARD_POS} rotY={Math.PI - 0.1} headRef={cabecaGuardRef} />
      <Boneco
        spec={cast.mae}
        expr={{ olhos: frame > 120 ? "bolinha" : "normal", boca: frame > 120 ? "o" : "sorriso", sob: "alta" }}
        pose={{ bracoE: -0.4, bracoD: -0.4, bracoEz: -0.2, bracoDz: -0.2 }}
        position={[-0.95, DECK_Y, PIER_FIM + 2.9]}
        rotY={Math.PI + 0.15}
      />
      <Boneco
        spec={cast.tiao}
        expr={{ olhos: frame > 115 ? "bolinha" : "feliz", boca: frame > 115 ? "aberta" : "sorriso", sob: "alta" }}
        pose={{ bracoE: frame < 111 ? -2.7 + Math.sin(sec * 8) * 0.2 : -0.6, bracoD: frame < 111 ? -2.6 + Math.sin(sec * 8 + 1) * 0.2 : -0.6 }}
        position={[-0.35, DECK_Y, PIER_FIM + 4.4]}
        rotY={Math.PI - 0.1}
        largura={1.12}
      />
      {frame >= 111 && frame < 140 && <Respingo t={(frame - 119) / 30} at={MERGULHO} />}
      {frame >= 135 && <Aneis t={(frame - 137) / 30} at={TEO_AGUA} n={3} periodo={1.05} />}
      {frame >= 140 && frame < 232 && <Gotas t={(frame - 140) / 30} at={[T.pos[0], T.pos[1] + 1.25, T.pos[2] + 0.05]} />}
      <Particulas frame={frame} centro={[0, DECK_Y - 1.2, PIER_FIM + 1]} tam={[16, 7, 16]} n={520} tamanho={0.06} />
      <Particulas frame={frame} centro={[0, 0, 8]} tam={[80, 26, 80]} n={700} tamanho={0.28} seed={21} cor="#ffc79a" />
      <Diretor frame={frame} bussolaRef={bussolaRef} maoRef={maoRef} cabecaTeoRef={cabecaTeoRef} cabecaGuardRef={cabecaGuardRef} />
    </>
  );
};

export const CenaAbertura: React.FC = () => {
  const { width, height } = useVideoConfig();
  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      <ThreeCanvas width={width} height={height} shadows flat gl={{ alpha: false, antialias: false, powerPreference: "high-performance" }} camera={{ fov: 40, near: 0.05, far: 1200, position: [0, 5, 0] }}>
        <Cena />
      </ThreeCanvas>
    </AbsoluteFill>
  );
};

export const _ESC = ESCALA;
