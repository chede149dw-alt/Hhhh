// Multidão instanciada do filme 2: Apagados (cinza, sem sombra, carregando potes) que ganham cor.
import * as THREE from "three";
import React, { useLayoutEffect, useMemo } from "react";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";
import { cabeloMultidao } from "../bussola/lib/cabelo";
import { faceTex, Expr } from "../bussola/lib/rosto";
import { rng } from "../bussola/lib/util";

export type Pessoa = { shirt: THREE.Color; pants: THREE.Color; skin: THREE.Color; hair: THREE.Color; tipo: number; s: number; ph: number };
export type Estado = {
  x: number;
  y: number;
  z: number;
  rot: number;
  passo?: number; // fase da caminhada
  pote?: boolean;
  cor?: number; // 0 = Apagado (cinza), 1 = cor normal
  rosto?: number; // 0 vazio, 1 susto, 2 feliz, 3 olhos fechados
  bracosCima?: number;
  inclina?: number;
  some?: boolean;
};
const SH = ["#b8574a", "#d9a441", "#4f7fa8", "#6c9a52", "#8a5a9c", "#d0c3a4", "#9b4436", "#3f6b72", "#c97f3a"];
const SK = ["#e7b07a", "#d99a68", "#c78456", "#f0c393", "#a8693f"];
const HR = ["#2b1a10", "#4a2a16", "#6b3a1f", "#1b1b1b", "#a36a2c", "#d9c08a", "#c8c4be"];
export function gerarPessoas(n: number, seed: number): Pessoa[] {
  const r = rng(seed);
  return Array.from({ length: n }, () => ({
    shirt: new THREE.Color(SH[Math.floor(r() * SH.length)]),
    pants: new THREE.Color(["#4b3a2a", "#3d4a5c", "#5b4632", "#2f3a2f", "#6a4a5a"][Math.floor(r() * 5)]),
    skin: new THREE.Color(SK[Math.floor(r() * SK.length)]),
    hair: new THREE.Color(HR[Math.floor(r() * HR.length)]),
    tipo: [0, 1, 0, 2, 1, 0][Math.floor(r() * 6)],
    s: 0.9 + r() * 0.18,
    ph: r() * 6.28,
  }));
}
const ROSTOS: Expr[] = [
  { olhos: "semi", boca: "nenhuma", sob: "nenhuma" },
  { olhos: "bolinha", boca: "o", sob: "alta" },
  { olhos: "feliz", boca: "aberta", sob: "alta" },
  { olhos: "fechado", boca: "reta", sob: "normal" },
];
const Z0 = new THREE.Matrix4().makeScale(0, 0, 0);
const cinza = (c: THREE.Color, k: number, out: THREE.Color) => {
  const l = c.r * 0.3 + c.g * 0.55 + c.b * 0.15;
  const g = l * 0.5 + 0.3;
  out.setRGB(g * 0.93 + (c.r - g * 0.93) * k, g * 0.95 + (c.g - g * 0.95) * k, g + (c.b - g) * k);
  return out;
};
export const Povo: React.FC<{ pessoas: Pessoa[]; t: number; estado: (i: number, t: number, p: Pessoa) => Estado; sombra?: boolean }> = ({ pessoas, t, estado, sombra = false }) => {
  const N = pessoas.length;
  const parts = useMemo(() => {
    const g = (w: number, h: number, d: number) => new RoundedBoxGeometry(w, h, d, 2, 0.06);
    const m = () => new THREE.MeshStandardMaterial({ roughness: 0.8 });
    const im = (geo: THREE.BufferGeometry, mt: THREE.Material) => new THREE.InstancedMesh(geo, mt, N);
    const o: Record<string, THREE.InstancedMesh> = {
      legL: im(g(0.98, 2, 1), m()),
      legR: im(g(0.98, 2, 1), m()),
      torso: im(g(2, 2, 1), m()),
      armL: im(g(0.98, 2, 0.98), m()),
      armR: im(g(0.98, 2, 0.98), m()),
      head: im(g(1.25, 1.2, 1.25), m()),
      pote: im(new THREE.CylinderGeometry(0.45, 0.42, 1.1, 12, 1, true), new THREE.MeshPhysicalMaterial({ color: "#d8eef2", transparent: true, opacity: 0.35, roughness: 0.05, clearcoat: 1, depthWrite: false, side: THREE.DoubleSide })),
      tampa: im(new THREE.CylinderGeometry(0.48, 0.48, 0.16, 12), new THREE.MeshStandardMaterial({ color: "#5a4632", roughness: 0.8 })),
      presa: im(new THREE.BoxGeometry(0.34, 0.7, 0.05), new THREE.MeshBasicMaterial({ color: "#050508" })),
      brilho: im(new THREE.SphereGeometry(0.12, 6, 4), new THREE.MeshBasicMaterial({ color: new THREE.Color(1.6, 2.0, 2.4), toneMapped: false })),
    };
    for (let k = 0; k < 3; k++) o[`hair${k}`] = im(cabeloMultidao(k, 60 + k), new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.6, side: THREE.DoubleSide }));
    ROSTOS.forEach((e, k) => {
      o[`face${k}`] = im(new THREE.PlaneGeometry(1.16, 1.12), new THREE.MeshStandardMaterial({ map: faceTex(e), transparent: true, roughness: 0.6, polygonOffset: true, polygonOffsetFactor: -2 }));
    });
    Object.values(o).forEach((x) => {
      x.castShadow = false;
      x.receiveShadow = true;
      x.frustumCulled = false;
    });
    return o;
  }, [N]);
  parts.legL.castShadow = parts.legR.castShadow = parts.torso.castShadow = parts.head.castShadow = parts.armL.castShadow = parts.armR.castShadow = sombra;
  useLayoutEffect(() => {
    const M = new THREE.Matrix4(),
      T = new THREE.Matrix4(),
      R = new THREE.Matrix4(),
      P = new THREE.Matrix4(),
      base = new THREE.Matrix4();
    const q = new THREE.Quaternion(),
      Y = new THREE.Vector3(0, 1, 0);
    const c = new THREE.Color();
    pessoas.forEach((p, i) => {
      const e = estado(i, t, p);
      if (e.some) {
        Object.values(parts).forEach((im) => im.setMatrixAt(i, Z0));
        return;
      }
      q.setFromAxisAngle(Y, e.rot);
      const sw = e.passo === undefined ? 0 : Math.sin(e.passo) * 0.45;
      const bob = e.passo === undefined ? 0 : Math.abs(Math.cos(e.passo)) * 0.1;
      base.compose(new THREE.Vector3(e.x, e.y, e.z), q, new THREE.Vector3(0.3 * p.s, 0.3 * p.s, 0.3 * p.s));
      const lean = e.inclina ?? 0;
      const put = (im: THREE.InstancedMesh, x: number, y: number, z: number, rx = 0, pivotY = 0) => {
        T.makeTranslation(x, y + bob, z);
        R.makeRotationX(rx);
        P.makeTranslation(0, -pivotY, 0);
        M.copy(base).multiply(T).multiply(R).multiply(P);
        im.setMatrixAt(i, M);
      };
      const upper = (im: THREE.InstancedMesh, x: number, y: number, z: number, rx = 0, pivotY = 0) => {
        T.makeTranslation(0, 2 + bob, 0);
        R.makeRotationX(lean);
        const T2 = new THREE.Matrix4().makeTranslation(x, y - 2, z);
        const R2 = new THREE.Matrix4().makeRotationX(rx);
        P.makeTranslation(0, -pivotY, 0);
        M.copy(base).multiply(T).multiply(R).multiply(T2).multiply(R2).multiply(P);
        im.setMatrixAt(i, M);
      };
      put(parts.legL, -0.5, 2, 0, sw, 1);
      put(parts.legR, 0.5, 2, 0, -sw, 1);
      upper(parts.torso, 0, 3, 0);
      const cima = e.bracosCima ?? 0;
      const aL = e.pote ? -1.2 : cima ? -2.8 * cima + Math.sin(t * 9 + p.ph) * 0.2 : -sw * 0.8;
      const aR = e.pote ? -1.2 : cima ? -2.6 * cima + Math.sin(t * 9 + p.ph + 1) * 0.2 : sw * 0.8;
      upper(parts.armL, -1.5, 3.9, 0, aL, 0.9);
      upper(parts.armR, 1.5, 3.9, 0, aR, 0.9);
      upper(parts.head, 0, 4.66, 0);
      for (let k = 0; k < 3; k++) {
        if (k === p.tipo) upper(parts[`hair${k}`], 0, 4.66, 0);
        else parts[`hair${k}`].setMatrixAt(i, Z0);
      }
      const rosto = e.rosto ?? 0;
      for (let k = 0; k < ROSTOS.length; k++) {
        if (k === rosto) upper(parts[`face${k}`], 0, 4.66, 0.628);
        else parts[`face${k}`].setMatrixAt(i, Z0);
      }
      if (e.pote) {
        upper(parts.pote, 0, 2.95, 1.75);
        upper(parts.tampa, 0, 3.55, 1.75);
        const bate = Math.sin(t * 7 + p.ph * 3) * 0.06;
        upper(parts.presa, bate, 2.95, 1.75);
        upper(parts.brilho, 0, 3.0, 1.75);
      } else {
        parts.pote.setMatrixAt(i, Z0);
        parts.tampa.setMatrixAt(i, Z0);
        parts.presa.setMatrixAt(i, Z0);
        parts.brilho.setMatrixAt(i, Z0);
      }
      const k = e.cor ?? 0;
      parts.legL.setColorAt(i, cinza(p.pants, k, c));
      parts.legR.setColorAt(i, c);
      parts.torso.setColorAt(i, cinza(p.shirt, k, c));
      parts.armL.setColorAt(i, c);
      parts.armR.setColorAt(i, c);
      parts.head.setColorAt(i, cinza(p.skin, k, c));
      for (let h = 0; h < 3; h++) parts[`hair${h}`].setColorAt(i, cinza(p.hair, k, c));
    });
    Object.values(parts).forEach((im) => {
      im.instanceMatrix.needsUpdate = true;
      if (im.instanceColor) im.instanceColor.needsUpdate = true;
    });
  }, [t, parts, pessoas, estado]);
  return (
    <group>
      {Object.entries(parts).map(([k, im]) => (
        <primitive key={k} object={im} />
      ))}
    </group>
  );
};
