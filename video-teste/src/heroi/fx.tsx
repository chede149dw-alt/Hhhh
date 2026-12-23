// Efeitos do filme 3: tempo parado (pós-processo com máscara de quem está "dentro do tempo"),
// chuva, raio, tornado, linhas de vento, bolhas de fôlego, faíscas e o balde de água.
import * as THREE from "three";
import React, { useLayoutEffect, useMemo, useRef } from "react";
import { Effect } from "postprocessing";
import { rng, V3, clamp } from "../bussola/lib/util";

// ---------------- tempo parado ----------------
// k: quanto o mundo está congelado (0..1). A onda: círculo de raio r (tela, altura = 1) centrado em c (uv).
// inv = 0: congelado DENTRO do círculo (o azul se espalha); inv = 1: congelado FORA (a cor volta do centro).
export type EstadoTempo = { k: number; r: number; inv: number; c: [number, number]; anel: number };
export const TEMPO: EstadoTempo = { k: 0, r: 9, inv: 0, c: [0.5, 0.5], anel: 1 };
export function zeraTempo() {
  TEMPO.k = 0;
  TEMPO.r = 9;
  TEMPO.inv = 0;
  TEMPO.c = [0.5, 0.5];
  TEMPO.anel = 1;
}
// atalhos para os planos: congelar a partir de t0 (onda de dur s) e descongelar a partir de t1
export function tempoParado(s: number, t0: number, t1 = 1e9, c: [number, number] = [0.5, 0.5], dur = 0.55, c2?: [number, number]) {
  if (s < t0) return;
  if (s < t1) {
    TEMPO.k = 1;
    TEMPO.inv = 0;
    TEMPO.c = c;
    TEMPO.r = ((s - t0) / dur) * 1.25;
    return;
  }
  TEMPO.k = 1;
  TEMPO.inv = 1;
  TEMPO.c = c2 ?? c;
  TEMPO.r = ((s - t1) / dur) * 1.25;
  if (TEMPO.r > 1.4) TEMPO.k = 0;
}
const fragTempo = /* glsl */ `
uniform sampler2D mascara;
uniform float uK, uR, uInv, uAspecto, uAnel;
uniform vec2 uC;
void mainImage(const in vec4 inputColor, const in vec2 uv, out vec4 outputColor) {
  vec3 col = inputColor.rgb;
  if (uK > 0.001) {
    float d = length((uv - uC) * vec2(uAspecto, 1.0));
    float dentro = 1.0 - smoothstep(uR - 0.025, uR + 0.025, d);
    float zona = mix(dentro, 1.0 - dentro, uInv);
    float vivo = texture2D(mascara, uv).r;
    float a = uK * zona * (1.0 - vivo);
    float l = dot(col, vec3(0.3, 0.55, 0.15));
    vec3 frio = pow(vec3(l), vec3(1.12)) * vec3(0.5, 0.72, 1.3) + vec3(0.004, 0.012, 0.045);
    col = mix(col, frio, a);
    float anel = exp(-pow((d - uR) / 0.016, 2.0)) * uK * uAnel * step(0.004, uR) * (1.0 - smoothstep(1.1, 1.3, uR));
    col += vec3(0.5, 0.85, 1.25) * anel * (1.0 - vivo * 0.8) * 0.9;
  }
  outputColor = vec4(col, inputColor.a);
}`;
export class TempoEffect extends Effect {
  constructor() {
    super("TempoEffect", fragTempo, {
      uniforms: new Map<string, THREE.Uniform>([
        ["mascara", new THREE.Uniform(null)],
        ["uK", new THREE.Uniform(0)],
        ["uR", new THREE.Uniform(9)],
        ["uInv", new THREE.Uniform(0)],
        ["uAspecto", new THREE.Uniform(9 / 16)],
        ["uAnel", new THREE.Uniform(1)],
        ["uC", new THREE.Uniform(new THREE.Vector2(0.5, 0.5))],
      ]),
    });
  }
  sync(mascara: THREE.Texture | null, aspecto: number) {
    const u = this.uniforms;
    u.get("mascara")!.value = mascara;
    u.get("uK")!.value = TEMPO.k;
    u.get("uR")!.value = TEMPO.r;
    u.get("uInv")!.value = TEMPO.inv;
    u.get("uAspecto")!.value = aspecto;
    u.get("uAnel")!.value = TEMPO.anel;
    (u.get("uC")!.value as THREE.Vector2).set(TEMPO.c[0], TEMPO.c[1]);
  }
}
// máscara: quem tem userData.vivo (ou um ancestral com) sai branco, o resto preto
const BRANCO = new THREE.MeshBasicMaterial({ color: "#ffffff", side: THREE.DoubleSide, fog: false });
const PRETO = new THREE.MeshBasicMaterial({ color: "#000000", side: THREE.DoubleSide, fog: false });
export function renderMascara(gl: THREE.WebGLRenderer, scene: THREE.Scene, cam: THREE.Camera, rt: THREE.WebGLRenderTarget) {
  const trocas: [THREE.Mesh, THREE.Material | THREE.Material[]][] = [];
  const rec = (o: THREE.Object3D, vivo: boolean) => {
    if (!o.visible) return;
    const v = vivo || !!o.userData.vivo;
    const m = o as THREE.Mesh;
    if (m.isMesh) {
      trocas.push([m, m.material]);
      m.material = v ? BRANCO : PRETO;
    }
    for (const c of o.children) rec(c, v);
  };
  rec(scene, false);
  const fundo = scene.background,
    nev = scene.fog,
    auto = gl.shadowMap.autoUpdate,
    cc = new THREE.Color(),
    ca = gl.getClearAlpha();
  gl.getClearColor(cc);
  scene.background = null;
  scene.fog = null;
  gl.shadowMap.autoUpdate = false;
  gl.setRenderTarget(rt);
  gl.setClearColor(0x000000, 1);
  gl.clear(true, true, true);
  gl.render(scene, cam);
  gl.setRenderTarget(null);
  gl.setClearColor(cc, ca);
  gl.shadowMap.autoUpdate = auto;
  scene.background = fundo;
  scene.fog = nev;
  for (const [m, mat] of trocas) m.material = mat;
}
// marca um grupo como "dentro do tempo"
export const Vivo: React.FC<{ children: React.ReactNode; on?: boolean }> = ({ children, on = true }) => <group userData={{ vivo: on }}>{children}</group>;

// ---------------- chuva ----------------
// forma: 0 = riscos caindo, 1 = gotas paradas (redondas). tc = tempo da queda (congele passando um tc fixo).
export const Chuva: React.FC<{ c: V3; tam: [number, number, number]; n?: number; tc: number; forma?: number; vel?: number; op?: number; cor?: string; seed?: number; livre?: V3; raioLivre?: number }> = ({ c, tam, n = 2200, tc, forma = 0, vel = 14, op = 0.45, cor = "#a9c6e8", seed = 5, livre, raioLivre = 1.1 }) => {
  const ref = useRef<THREE.InstancedMesh>(null);
  const base = useMemo(() => {
    const r = rng(seed);
    return Array.from({ length: n }, () => [r() - 0.5, r(), r() - 0.5, 0.8 + r() * 0.4] as const);
  }, [n, seed]);
  const geo = useMemo(() => new THREE.SphereGeometry(1, 6, 5), []);
  const mat = useMemo(() => new THREE.MeshStandardMaterial({ color: cor, transparent: true, opacity: op, roughness: 0.05, metalness: 0.1, emissive: new THREE.Color(cor), emissiveIntensity: 0.35, depthWrite: false }), [cor, op]);
  useLayoutEffect(() => {
    const im = ref.current!;
    const m = new THREE.Matrix4(),
      q = new THREE.Quaternion(),
      p = new THREE.Vector3(),
      s = new THREE.Vector3();
    const sx = 0.008 + forma * 0.03,
      sy = 0.28 * (1 - forma) + forma * 0.038;
    for (let i = 0; i < n; i++) {
      const b = base[i];
      const y = ((((b[1] * tam[1] - tc * vel * b[3]) % tam[1]) + tam[1]) % tam[1]) + c[1];
      p.set(c[0] + b[0] * tam[0], y, c[2] + b[2] * tam[2]);
      const perto = livre ? Math.hypot(p.x - livre[0], p.y - livre[1], p.z - livre[2]) < raioLivre : false;
      s.set(perto ? 0 : sx, perto ? 0 : sy, perto ? 0 : sx);
      m.compose(p, q, s);
      im.setMatrixAt(i, m);
    }
    im.instanceMatrix.needsUpdate = true;
  });
  return <instancedMesh ref={ref} args={[geo, mat, n]} frustumCulled={false} />;
};

// ---------------- raio ----------------
export const Raio: React.FC<{ de: V3; ate: V3; op: number; seed?: number; galhos?: number; grossura?: number }> = ({ de, ate, op, seed = 3, galhos = 3, grossura = 0.09 }) => {
  const geo = useMemo(() => {
    const r = rng(seed);
    const A = new THREE.Vector3(...de),
      B = new THREE.Vector3(...ate);
    const linha = (a: THREE.Vector3, b: THREE.Vector3, n: number, amp: number) => {
      const pts: THREE.Vector3[] = [];
      for (let i = 0; i <= n; i++) {
        const p = a.clone().lerp(b, i / n);
        if (i > 0 && i < n) p.add(new THREE.Vector3((r() - 0.5) * amp, (r() - 0.5) * amp * 0.3, (r() - 0.5) * amp));
        pts.push(p);
      }
      return pts;
    };
    const gs: THREE.BufferGeometry[] = [];
    const main = linha(A, B, 14, A.distanceTo(B) * 0.12);
    gs.push(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(main, false, "catmullrom", 0.1), 80, grossura, 5));
    for (let k = 0; k < galhos; k++) {
      const i0 = 2 + Math.floor(r() * 8);
      const a = main[i0];
      const b = a.clone().add(new THREE.Vector3((r() - 0.5) * 12, -6 - r() * 8, (r() - 0.5) * 12));
      gs.push(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(linha(a, b, 6, 3), false, "catmullrom", 0.1), 30, grossura * 0.5, 4));
    }
    gs.forEach((g) => g.deleteAttribute("uv"));
    const out = new THREE.BufferGeometry();
    return { gs, out };
  }, [de, ate, seed, galhos, grossura]);
  const mat = useMemo(() => new THREE.MeshBasicMaterial({ color: "#e4f4ff", transparent: true, toneMapped: false, fog: false, depthWrite: false }), []);
  const glow = useMemo(() => new THREE.MeshBasicMaterial({ color: "#7fb8ff", transparent: true, toneMapped: false, fog: false, depthWrite: false, blending: THREE.AdditiveBlending }), []);
  mat.opacity = clamp(op);
  mat.color.set("#e4f4ff").multiplyScalar(3 + op * 4);
  glow.opacity = clamp(op) * 0.35;
  if (op <= 0.01) return null;
  return (
    <group>
      {geo.gs.map((g, i) => (
        <React.Fragment key={i}>
          <mesh geometry={g} material={mat} />
          <mesh geometry={g} material={glow} scale={1} />
        </React.Fragment>
      ))}
    </group>
  );
};

// ---------------- faíscas ----------------
export const Faiscas: React.FC<{ c: V3; u: number; n?: number; seed?: number; cor?: string; raio?: number }> = ({ c, u, n = 60, seed = 9, cor = "#bfe6ff", raio = 1.4 }) => {
  const ref = useRef<THREE.InstancedMesh>(null);
  const dirs = useMemo(() => {
    const r = rng(seed);
    return Array.from({ length: n }, () => {
      const v = new THREE.Vector3(r() - 0.5, r() * 0.8 - 0.1, r() - 0.5).normalize();
      return { v, s: 0.5 + r() };
    });
  }, [n, seed]);
  const mat = useMemo(() => new THREE.MeshBasicMaterial({ color: cor, toneMapped: false, transparent: true }), [cor]);
  mat.color.set(cor).multiplyScalar(4);
  mat.opacity = clamp(1 - u);
  useLayoutEffect(() => {
    const im = ref.current;
    if (!im) return;
    const m = new THREE.Matrix4(),
      q = new THREE.Quaternion(),
      p = new THREE.Vector3(),
      s = new THREE.Vector3();
    for (let i = 0; i < n; i++) {
      const d = dirs[i];
      const dist = raio * d.s * Math.sqrt(u);
      p.set(c[0] + d.v.x * dist, c[1] + d.v.y * dist - u * u * 0.6, c[2] + d.v.z * dist);
      q.setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.v);
      const l = (0.02 + 0.08 * (1 - u)) * raio;
      s.set(0.008 * raio, l, 0.008 * raio);
      m.compose(p, q, s);
      im.setMatrixAt(i, m);
    }
    im.instanceMatrix.needsUpdate = true;
  });
  if (u <= 0 || u >= 1) return null;
  return (
    <instancedMesh ref={ref} args={[undefined, mat, n]} frustumCulled={false}>
      <boxGeometry args={[1, 1, 1]} />
    </instancedMesh>
  );
};

// ---------------- bolhas de fôlego (7 bolinhas sobre a cabeça) ----------------
// resta: quantas ainda estão cheias (0..7, fracionário: a bolha da vez murcha); op: aparecer/sumir
export const Bolhas: React.FC<{ c: V3; resta: number; op?: number; rotY?: number; tam?: number }> = ({ c, resta, op = 1, rotY = 0, tam = 1 }) => {
  const cheia = useMemo(() => new THREE.MeshStandardMaterial({ color: "#bfefff", emissive: new THREE.Color("#5fd8ff"), emissiveIntensity: 0.9, transparent: true, opacity: 0.85, roughness: 0.05 }), []);
  const vazia = useMemo(() => new THREE.MeshStandardMaterial({ color: "#ffffff", transparent: true, opacity: 0.25, roughness: 0.1 }), []);
  const brilho = useMemo(() => new THREE.MeshBasicMaterial({ color: "#ffffff", transparent: true, opacity: 0.9 }), []);
  cheia.opacity = 0.85 * op;
  vazia.opacity = 0.22 * op;
  brilho.opacity = 0.9 * op;
  if (op <= 0.01) return null;
  return (
    <group position={c} rotation={[0, rotY, 0]} scale={tam} userData={{ vivo: true }}>
      {Array.from({ length: 7 }, (_, i) => {
        const a = ((i - 3) / 3) * 0.9;
        const x = Math.sin(a) * 0.42,
          y = Math.cos(a) * 0.42 - 0.42;
        const f = clamp(resta - i);
        const s = 0.042 + 0.026 * f;
        return (
          <group key={i} position={[x, y, 0]}>
            <mesh material={f > 0.05 ? cheia : vazia} scale={s}>
              <sphereGeometry args={[1, 14, 10]} />
            </mesh>
            {f > 0.05 && (
              <mesh material={brilho} position={[-s * 0.35, s * 0.4, s * 0.8]} scale={s * 0.25}>
                <sphereGeometry args={[1, 8, 6]} />
              </mesh>
            )}
          </group>
        );
      })}
    </group>
  );
};

// ---------------- tornado ----------------
export const TORNADO = { H: 34, r0: 1.6, r1: 13 };
export const raioTornado = (h: number) => TORNADO.r0 + (TORNADO.r1 - TORNADO.r0) * Math.pow(clamp(h / TORNADO.H), 1.4);
// posição de um objeto girando no tornado (fase f0, altura h0) no tempo tt
export function noTornado(base: V3, f0: number, h0: number, tt: number, sobe = 0.4): V3 {
  const h = (h0 + tt * sobe) % (TORNADO.H * 0.85);
  const r = raioTornado(h) * 1.05;
  const a = f0 + tt * (1.8 - h / TORNADO.H);
  return [base[0] + Math.cos(a) * r, base[1] + h, base[2] + Math.sin(a) * r];
}
export const Tornado: React.FC<{ base: V3; tt: number; op?: number; escala?: number; desfaz?: number; n?: number }> = ({ base, tt, op = 1, escala = 1, desfaz = 0, n = 1400 }) => {
  const ref = useRef<THREE.InstancedMesh>(null);
  const refD = useRef<THREE.InstancedMesh>(null);
  const parts = useMemo(() => {
    const r = rng(41);
    return Array.from({ length: n }, () => ({ h: r(), a: r() * Math.PI * 2, rr: 0.85 + r() * 0.3, s: 0.6 + r() * 1.2, v: 0.7 + r() * 0.6 }));
  }, [n]);
  const detritos = useMemo(() => {
    const r = rng(43);
    return Array.from({ length: 220 }, () => ({ h: r(), a: r() * Math.PI * 2, rr: 1.0 + r() * 0.45, s: 0.12 + r() * 0.25, rot: r() * 6 }));
  }, []);
  const geoD = useMemo(() => new THREE.SphereGeometry(1, 7, 5), []);
  const matD = useMemo(() => new THREE.MeshStandardMaterial({ color: "#d8cdb8", transparent: true, opacity: 0.32, roughness: 1, depthWrite: false }), []);
  const matF = useMemo(() => {
    const m = new THREE.MeshStandardMaterial({ roughness: 0.8, vertexColors: false });
    return m;
  }, []);
  const cores = useMemo(() => ["#4f9a4a", "#7fbf5a", "#f2f2ee", "#e8d48a", "#c98a5e"].map((c) => new THREE.Color(c)), []);
  matD.opacity = 0.3 * op * (1 - desfaz);
  useLayoutEffect(() => {
    const im = ref.current!,
      id = refD.current!;
    const m = new THREE.Matrix4(),
      q = new THREE.Quaternion(),
      p = new THREE.Vector3(),
      s = new THREE.Vector3(),
      e = new THREE.Euler();
    const H = TORNADO.H * escala;
    for (let i = 0; i < n; i++) {
      const P = parts[i];
      const h = P.h * H;
      const rr = raioTornado(P.h * TORNADO.H) * escala * P.rr * (1 + desfaz * 2.5);
      const a = P.a + tt * P.v * (2.4 - P.h * 1.2);
      p.set(base[0] + Math.cos(a) * rr, base[1] + h + desfaz * P.h * 6, base[2] + Math.sin(a) * rr);
      const sc = (0.8 + P.h * 2.6) * P.s * escala * (1 - desfaz * 0.6);
      s.set(sc, sc * 0.6, sc);
      m.compose(p, q, s);
      im.setMatrixAt(i, m);
    }
    im.instanceMatrix.needsUpdate = true;
    for (let i = 0; i < detritos.length; i++) {
      const D = detritos[i];
      const h = D.h * H * 0.9;
      const rr = raioTornado(D.h * TORNADO.H) * escala * D.rr * (1 + desfaz * 3);
      const a = D.a + tt * (2.2 - D.h);
      p.set(base[0] + Math.cos(a) * rr, base[1] + h, base[2] + Math.sin(a) * rr);
      e.set(D.rot + tt * 3, D.rot * 2 + tt * 2, 0);
      q.setFromEuler(e);
      const sc = D.s * (1 - desfaz * 0.5);
      s.set(sc, sc * 0.08, sc * 0.7);
      m.compose(p, q, s);
      id.setMatrixAt(i, m);
      id.setColorAt(i, cores[i % cores.length]);
    }
    id.instanceMatrix.needsUpdate = true;
    if (id.instanceColor) id.instanceColor.needsUpdate = true;
    q.identity();
  });
  return (
    <group>
      <instancedMesh ref={ref} args={[geoD, matD, n]} frustumCulled={false} />
      <instancedMesh ref={refD} args={[undefined, matF, 220]} frustumCulled={false} castShadow>
        <boxGeometry args={[1, 1, 1]} />
      </instancedMesh>
    </group>
  );
};

// ---------------- linhas de vento ----------------
// riscos brancos finos atravessando a cena na direção dir (x por padrão)
export const Vento: React.FC<{ c: V3; tam: [number, number, number]; t: number; n?: number; vel?: number; op?: number; dir?: number; seed?: number }> = ({ c, tam, t, n = 40, vel = 18, op = 0.5, dir = 0, seed = 12 }) => {
  const ref = useRef<THREE.InstancedMesh>(null);
  const base = useMemo(() => {
    const r = rng(seed);
    return Array.from({ length: n }, () => ({ x: r(), y: r(), z: r(), l: 1.5 + r() * 3, v: 0.7 + r() * 0.6, w: r() * 6 }));
  }, [n, seed]);
  const mat = useMemo(() => new THREE.MeshBasicMaterial({ color: "#ffffff", transparent: true, depthWrite: false, fog: false }), []);
  mat.opacity = op;
  useLayoutEffect(() => {
    const im = ref.current!;
    const m = new THREE.Matrix4(),
      q = new THREE.Quaternion().setFromEuler(new THREE.Euler(0, dir, Math.PI / 2)),
      p = new THREE.Vector3(),
      s = new THREE.Vector3();
    for (let i = 0; i < n; i++) {
      const b = base[i];
      const u = (((b.x + (t * vel * b.v) / tam[0]) % 1) + 1) % 1;
      const fade = Math.sin(u * Math.PI);
      const lx = (u - 0.5) * tam[0],
        lz = (b.z - 0.5) * tam[2];
      p.set(c[0] + Math.cos(dir) * lx + Math.sin(dir) * lz, c[1] + b.y * tam[1] + Math.sin(t * 3 + b.w) * 0.2, c[2] - Math.sin(dir) * lx + Math.cos(dir) * lz);
      s.set(0.018 * fade + 0.001, b.l * fade, 0.018 * fade + 0.001);
      m.compose(p, q, s);
      im.setMatrixAt(i, m);
    }
    im.instanceMatrix.needsUpdate = true;
  });
  return (
    <instancedMesh ref={ref} args={[undefined, mat, n]} frustumCulled={false}>
      <cylinderGeometry args={[1, 1, 1, 5]} />
    </instancedMesh>
  );
};

// ---------------- água caindo de uma vez (o "balde") ----------------
export const Aguaceiro: React.FC<{ c: V3; u: number }> = ({ c, u }) => {
  const r = useMemo(() => {
    const g = rng(77);
    return Array.from({ length: 70 }, () => ({ x: (g() - 0.5) * 1.6, y: g() * 2.5, z: (g() - 0.5) * 1.6, s: 0.12 + g() * 0.22 }));
  }, []);
  const mat = useMemo(() => new THREE.MeshStandardMaterial({ color: "#bfe2ff", transparent: true, opacity: 0.55, roughness: 0.02, metalness: 0.1, emissive: new THREE.Color("#6fa8d8"), emissiveIntensity: 0.3 }), []);
  if (u <= 0 || u >= 1) return null;
  const queda = u * u * 9;
  return (
    <group position={c}>
      {r.map((g, i) => {
        const y = g.y + 2.6 - queda;
        const chao = y < 0;
        return (
          <mesh key={i} material={mat} position={[g.x * (chao ? 1.8 : 1), Math.max(0.05, y), g.z * (chao ? 1.8 : 1)]} scale={[g.s, chao ? g.s * 0.3 : g.s * 1.8, g.s]}>
            <sphereGeometry args={[1, 8, 6]} />
          </mesh>
        );
      })}
    </group>
  );
};
