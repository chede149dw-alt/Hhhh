// "A Chamada" — filme 5: diretor do filme 3 + lente olho de peixe + legenda palavra por palavra.
import * as THREE from "three";
import React, { useEffect, useMemo } from "react";
import { ThreeCanvas } from "@remotion/three";
import { AbsoluteFill, Audio, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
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
import { CamF, Plano, FPS, TOTAL, Grade } from "./kit5";
import { PLANOS5 } from "./planos5";
import { ComFontes } from "./giz";
import { TempoEffect, renderMascara, zeraTempo, TEMPO } from "../heroi/fx";
import { BarrilEffect, LENTE, Legenda } from "./estilo5";
const PLANO_CAPA: Plano = PLANOS5[0];

export const PLANOS: Plano[] = PLANOS5;
const INI = PLANOS.map((p) => Math.round(p.t0 * FPS));
export const DURACAO_FILME5 = Math.ceil(TOTAL * FPS);

export function planoNo(frame: number) {
  let i = 0;
  while (i < PLANOS.length - 1 && frame >= INI[i + 1]) i++;
  const f0 = INI[i];
  const f1 = i < PLANOS.length - 1 ? INI[i + 1] : DURACAO_FILME5;
  return { i, p: PLANOS[i], f: frame - f0, d: f1 - f0 };
}

const Diretor: React.FC<{ frame: number; capa?: boolean }> = ({ frame, capa }) => {
  const { gl, scene, camera: cam, size } = useThree();
  const fx = useMemo(() => {
    const composer = new EffectComposer(gl, { multisampling: 4, frameBufferType: THREE.HalfFloatType, stencilBuffer: true });
    const rp = new RenderPass(scene, cam);
    rp.clearPass.setClearFlags(true, true, true);
    composer.addPass(rp);
    const dof = new DepthOfFieldEffect(cam, { worldFocusDistance: 10, worldFocusRange: 2, bokehScale: 0, resolutionScale: 0.6 });
    const bloom = new BloomEffect({ luminanceThreshold: 0.86, luminanceSmoothing: 0.25, intensity: 0.8, radius: 0.78, mipmapBlur: true });
    const hs = new HueSaturationEffect({ saturation: 0.03 });
    const bc = new BrightnessContrastEffect({ contrast: 0.06, brightness: 0.01 });
    const vig = new VignetteEffect({ darkness: 0.38, offset: 0.32 });
    composer.addPass(new EffectPass(cam, dof));
    const tempo = new TempoEffect();
    const barril = new BarrilEffect();
    const final = new EffectPass(cam, barril, tempo, bloom, new ToneMappingEffect({ mode: ToneMappingMode.NEUTRAL }), hs, bc, vig);
    const masc = new THREE.WebGLRenderTarget(1, 1, { type: THREE.UnsignedByteType, depthBuffer: true });
    composer.addPass(final);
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
    return { composer, dof, final, bloom, hs, bc, vig, acc, quadCam, quadMat, quadScene, tempo, masc, barril };
  }, [gl, scene, cam]);
  useEffect(() => {
    fx.composer.setSize(size.width, size.height);
    fx.masc.setSize(Math.round(size.width * 0.75), Math.round(size.height * 0.75));
  }, [fx, size]);

  useFrame(() => {
    scene.updateMatrixWorld(true);
    const { p, f, d, i: idx } = capa ? { p: PLANO_CAPA, f: 0, d: 1, i: 0 } : planoNo(frame);
    const g: Grade = p.grade ?? {};
    fx.hs.saturation = 0.12 + (g.sat ?? 0);
    fx.bc.contrast = 0.16 + (g.contraste ?? 0);
    fx.bc.brightness = 0.01 + (g.brilho ?? 0) - (g.preto ?? 0);
    fx.vig.darkness = g.vinheta ?? 0.38;
    fx.bloom.intensity = g.bloom ?? 0.8;
    const pc = cam as THREE.PerspectiveCamera;
    const aplicar = (c: CamF) => {
      pc.position.set(...c.pos);
      pc.up.set(0, 1, 0);
      pc.lookAt(new THREE.Vector3(...c.look));
      pc.rotateZ(c.roll ?? 0);
      if (c.yaw) pc.rotateY(c.yaw);
      pc.fov = c.fov;
      pc.near = 0.03;
      pc.far = 1200;
      pc.updateProjectionMatrix();
      pc.updateMatrixWorld(true);
      fx.dof.target = c.foco ? new THREE.Vector3(...c.foco) : null;
      fx.dof.bokehScale = (c.foco ? c.bokeh ?? 3 : 0) * (size.height / 1920);
    };
    const render = () => {
      const mw = Math.round(fx.composer.inputBuffer.width * 0.75),
        mh = Math.round(fx.composer.inputBuffer.height * 0.75);
      if (fx.masc.width !== mw || fx.masc.height !== mh) fx.masc.setSize(mw, mh);
      if (TEMPO.k > 0.001) renderMascara(gl, scene, pc, fx.masc);
      fx.tempo.sync(fx.masc.texture, size.width / size.height);
      fx.barril.sync(LENTE.k, size.width / size.height);
      fx.composer.render();
    };
    const SHUT = 0.75;
    const lo = Math.max(-SHUT / 2, -f);
    const hi = Math.min(SHUT / 2, d - 1 - f);
    const ca = p.cam(f + lo, d),
      cb = p.cam(f + hi, d);
    const V = (a: number[]) => new THREE.Vector3(a[0], a[1], a[2]);
    const da = V(ca.look).sub(V(ca.pos)),
      db = V(cb.look).sub(V(cb.pos));
    const mov = da.angleTo(db) + Math.abs((ca.yaw ?? 0) - (cb.yaw ?? 0)) + V(ca.pos).distanceTo(V(cb.pos)) / Math.max(0.5, da.length()) + Math.abs((ca.roll ?? 0) - (cb.roll ?? 0));
    const forca = (globalThis as { __mb?: number }).__mb;
    const max = p.mb ?? 3;
    const k = forca ?? (mov < 0.008 ? 1 : Math.min(max, Math.max(3, Math.round(mov * 200))));
    void idx;
    if (k === 1 || hi - lo < 0.05) {
      aplicar(p.cam(f, d));
      fx.final.renderToScreen = true;
      render();
      return;
    }
    fx.final.renderToScreen = false;
    const autoClear = gl.autoClear;
    const Wd = fx.composer.inputBuffer.width,
      Ht = fx.composer.inputBuffer.height;
    if (fx.acc.width !== Wd || fx.acc.height !== Ht) fx.acc.setSize(Wd, Ht);
    for (let i = 0; i < k; i++) {
      aplicar(p.cam(f + lo + ((hi - lo) * i) / (k - 1), d));
      render();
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

const Cena: React.FC<{ capa?: boolean; quadros?: number[] }> = ({ capa, quadros }) => {
  const f0 = useCurrentFrame();
  const frame = quadros ? quadros[Math.min(f0, quadros.length - 1)] : f0;
  const { p, f, d, i } = capa ? { p: PLANO_CAPA, f: 0, d: 1, i: 0 } : planoNo(frame);
  zeraTempo();
  return (
    <>
      <group>{p.cena(f, d)}</group>
      <Diretor frame={frame} capa={capa} />
    </>
  );
};

export const Filme5: React.FC<{ comAudio?: boolean; capa?: boolean; legenda?: boolean; rapido?: boolean; quadros?: number[] }> = ({ comAudio = false, capa = false, legenda = true, rapido = false, quadros }) => {
  // rapido: sem borrão de movimento, só para tirar quadros de teste
  if (rapido) (globalThis as { __mb?: number }).__mb = 1;
  const { width, height } = useVideoConfig();
  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      <ComFontes>
      <ThreeCanvas width={width} height={height} shadows flat gl={{ alpha: false, antialias: false, powerPreference: "high-performance" }} camera={{ fov: 40, near: 0.03, far: 1200, position: [0, 5, 0] }}>
        <Cena capa={capa} quadros={quadros} />
      </ThreeCanvas>
      </ComFontes>
      {!capa && legenda && <Legenda />}
      {comAudio && <Audio src={staticFile("chamada/filme_audio.wav")} />}
    </AbsoluteFill>
  );
};

// revisão: o quadro i da composição mostra o quadro quadros[i] do filme (tudo numa página só, sem borrão)
export const Revisa5: React.FC<{ quadros: number[] }> = ({ quadros }) => <Filme5 rapido legenda={false} quadros={quadros} />;
// folha de planos: índice i mostra o plano i em 3 momentos (0 = começo, 1 = meio, 2 = fim), para revisar
export const quadrosRevisao = () => PLANOS.map((p, i) => ({ nome: p.nome, a: INI[i], b: (i < PLANOS.length - 1 ? INI[i + 1] : DURACAO_FILME5) - 1 }));
