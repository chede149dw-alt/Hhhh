// Cenários fechados do filme 2: quarto, cozinha, sala da lâmpada do Farol e a floresta escura.
import * as THREE from "three";
import React, { useLayoutEffect, useMemo, useRef } from "react";
import { useThree } from "@react-three/fiber";
import { mergeGeometries } from "three/examples/jsm/utils/BufferGeometryUtils.js";
import { canvasTex, plankTex, stoneBlockTex } from "../bussola/lib/tex";
import { rng, V3 } from "../bussola/lib/util";
import { pedraTex } from "./tex2";
import { Pote } from "./sombras";
import { Vela } from "./objetos";

export const AmbienteCor: React.FC<{ cor: string; forca: number }> = ({ cor, forca }) => {
  const { gl, scene } = useThree();
  useLayoutEffect(() => {
    const s = new THREE.Scene();
    s.background = new THREE.Color(cor);
    const pm = new THREE.PMREMGenerator(gl);
    const rt = pm.fromScene(s, 0.04);
    scene.environment = rt.texture;
    scene.environmentIntensity = forca;
    pm.dispose();
    return () => rt.dispose();
  }, [gl, scene, cor, forca]);
  return null;
};
export const Luz: React.FC<{ pos: V3; alvo: V3; cor: string; i: number; tam?: number; sombra?: boolean }> = ({ pos, alvo, cor, i, tam = 6, sombra = true }) => {
  const ref = useRef<THREE.DirectionalLight>(null);
  useLayoutEffect(() => {
    const l = ref.current!;
    l.target.position.set(...alvo);
    l.target.updateMatrixWorld();
    const c = l.shadow.camera as THREE.OrthographicCamera;
    c.left = -tam;
    c.right = tam;
    c.top = tam;
    c.bottom = -tam;
    c.near = 0.5;
    c.far = 60;
    c.updateProjectionMatrix();
    l.shadow.mapSize.set(2048, 2048);
    l.shadow.bias = -0.0005;
    l.shadow.normalBias = 0.02;
  }, [alvo, tam]);
  return <directionalLight ref={ref} position={pos} color={cor} intensity={i} castShadow={sombra} />;
};

function rebocoTex(cor: string, k: string) {
  return canvasTex(`reb2-${k}`, 512, 512, (ctx, w, h) => {
    ctx.fillStyle = cor;
    ctx.fillRect(0, 0, w, h);
    const r = rng(12);
    for (let i = 0; i < 1400; i++) {
      ctx.fillStyle = `rgba(${r() > 0.5 ? 255 : 110},${r() > 0.5 ? 235 : 90},${r() > 0.5 ? 210 : 60},${0.05 * r()})`;
      ctx.fillRect(r() * w, r() * h, 6 + r() * 22, 4 + r() * 14);
    }
  });
}
function colchaTex() {
  return canvasTex("colcha2", 512, 512, (ctx, w, h) => {
    const cores = ["#e2a03a", "#f3ead6", "#5f8f4c", "#d9584a", "#3f7aa8", "#e86aa0"];
    const r = rng(19);
    const n = 6;
    for (let i = 0; i < n; i++)
      for (let j = 0; j < n; j++) {
        ctx.fillStyle = cores[Math.floor(r() * cores.length)];
        ctx.fillRect((i * w) / n, (j * h) / n, w / n, h / n);
        ctx.strokeStyle = "rgba(255,255,255,0.55)";
        ctx.setLineDash([6, 5]);
        ctx.lineWidth = 3;
        ctx.strokeRect((i * w) / n + 5, (j * h) / n + 5, w / n - 10, h / n - 10);
      }
  });
}
const madeiraClara = () => new THREE.MeshStandardMaterial({ map: plankTex([1, 1], 34), roughness: 0.85 });

// sala genérica: chão de tábua, paredes de reboco, teto com vigas. Parede do fundo em z = -fz (vira +z).
const Sala: React.FC<{ lx: number; fz: number; h: number; parede: string; k: string; janela?: { x: number; y: number; w: number; h: number; lado: -1 | 1; z: number }[] }> = ({ lx, fz, h, parede, k, janela = [] }) => {
  const m = useMemo(() => {
    const chao = new THREE.MeshStandardMaterial({ map: plankTex([3, 3], 30), roughness: 0.85 });
    const par = new THREE.MeshStandardMaterial({ map: rebocoTex(parede, k), roughness: 0.95 });
    const viga = new THREE.MeshStandardMaterial({ color: "#5a3a22", roughness: 0.85 });
    return { chao, par, viga };
  }, [parede, k]);
  return (
    <group>
      <mesh rotation={[-Math.PI / 2, 0, 0]} material={m.chao} receiveShadow>
        <planeGeometry args={[lx * 2, fz * 2 + 4]} />
      </mesh>
      <mesh position={[0, h / 2, -fz]} material={m.par} receiveShadow>
        <planeGeometry args={[lx * 2, h]} />
      </mesh>
      {[-1, 1].map((s) => (
        <mesh key={s} position={[s * lx, h / 2, 0]} rotation={[0, -s * Math.PI / 2, 0]} material={m.par} receiveShadow castShadow>
          <planeGeometry args={[fz * 2 + 4, h]} />
        </mesh>
      ))}
      <mesh position={[0, h, 0]} rotation={[Math.PI / 2, 0, 0]} material={m.par}>
        <planeGeometry args={[lx * 2, fz * 2 + 4]} />
      </mesh>
      {[-1, 0, 1].map((i) => (
        <mesh key={`v${i}`} position={[0, h - 0.12, i * fz * 0.6]} material={m.viga} castShadow>
          <boxGeometry args={[lx * 2, 0.22, 0.2]} />
        </mesh>
      ))}
      {/* rodapé */}
      <mesh position={[0, 0.08, -fz + 0.02]} material={m.viga}>
        <boxGeometry args={[lx * 2, 0.16, 0.04]} />
      </mesh>
      {janela.map((j, i) => (
        <group key={`j${i}`} position={[j.lado * (lx - 0.02), j.y, j.z]} rotation={[0, -j.lado * Math.PI / 2, 0]}>
          <mesh>
            <planeGeometry args={[j.w, j.h]} />
            <meshBasicMaterial color="#cfe6ff" toneMapped={false} />
          </mesh>
          <mesh position={[0, 0, 0.03]} material={m.viga}>
            <boxGeometry args={[j.w + 0.16, 0.08, 0.06]} />
          </mesh>
          <mesh position={[0, 0, 0.03]} material={m.viga}>
            <boxGeometry args={[0.06, j.h, 0.06]} />
          </mesh>
        </group>
      ))}
    </group>
  );
};

// ============ QUARTO DA NARA ============
// cama encostada na parede da esquerda; parede do fundo livre para as sombras (z = -2.2)
export const QUARTO_FUNDO = -2.2;
export const Quarto: React.FC<{ t: number; noite?: number }> = ({ t, noite = 0 }) => {
  const mad = useMemo(madeiraClara, []);
  const colcha = useMemo(() => new THREE.MeshStandardMaterial({ map: colchaTex(), roughness: 0.9 }), []);
  const dia = 1 - noite;
  return (
    <group>
      <AmbienteCor cor={noite ? "#2a2440" : "#f3d9b0"} forca={noite ? 0.25 : 0.6} />
      <hemisphereLight args={[noite ? "#5a5a8a" : "#ffe6c4", "#5a4030", noite ? 0.25 : 0.9]} />
      {dia > 0 && <Luz pos={[6, 4.5, 4]} alvo={[0, 0.8, -1]} cor="#ffd9a0" i={3.2 * dia} />}
      <Sala lx={2.6} fz={2.2} h={2.9} parede="#efdcb8" k="quarto" janela={[{ x: 0, y: 1.6, w: 1.0, h: 1.0, lado: 1, z: 0.4 }]} />
      {/* cama */}
      <group position={[-1.6, 0, -0.6]}>
        <mesh position={[0, 0.25, 0]} material={mad} castShadow receiveShadow>
          <boxGeometry args={[1.1, 0.5, 2.1]} />
        </mesh>
        <mesh position={[0, 0.55, 0.05]} material={colcha} castShadow receiveShadow>
          <boxGeometry args={[1.12, 0.14, 1.9]} />
        </mesh>
        <mesh position={[0, 0.68, -0.8]} castShadow>
          <boxGeometry args={[0.8, 0.16, 0.4]} />
          <meshStandardMaterial color="#f7f1e6" roughness={0.9} />
        </mesh>
        <mesh position={[0, 0.7, -1.05]} material={mad} castShadow>
          <boxGeometry args={[1.14, 1.4, 0.08]} />
        </mesh>
      </group>
      {/* criado-mudo com vela */}
      <group position={[-0.7, 0, -1.7]}>
        <mesh position={[0, 0.3, 0]} material={mad} castShadow receiveShadow>
          <boxGeometry args={[0.5, 0.6, 0.45]} />
        </mesh>
        <group position={[0, 0.6, 0]}>
          <Vela t={t} luz={noite} />
        </group>
      </group>
      {/* prateleira com brinquedos */}
      <group position={[1.4, 1.6, -2.1]}>
        <mesh material={mad} castShadow>
          <boxGeometry args={[1.2, 0.05, 0.22]} />
        </mesh>
        {[-0.4, 0, 0.35].map((x, i) => (
          <mesh key={i} position={[x, 0.13, 0]} castShadow>
            <boxGeometry args={[0.16, 0.22, 0.14]} />
            <meshStandardMaterial color={["#d9584a", "#3f7aa8", "#e2a03a"][i]} roughness={0.7} />
          </mesh>
        ))}
      </group>
      {/* tapete */}
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0.4, 0.005, 0.3]} receiveShadow>
        <circleGeometry args={[0.9, 24]} />
        <meshStandardMaterial color="#b85a4a" roughness={1} />
      </mesh>
    </group>
  );
};

// ============ COZINHA ============
// mesa no meio; janelas com venezianas na parede da direita (x = +3.4); parede do fundo z = -3
export const COZ_FUNDO = -3;
export const Cozinha: React.FC<{ t: number; noite?: number; fecha?: number; vela?: number }> = ({ t, noite = 0, fecha = 0, vela = 1 }) => {
  const mad = useMemo(madeiraClara, []);
  const ven = useMemo(() => new THREE.MeshStandardMaterial({ color: "#4f7a5a", roughness: 0.8 }), []);
  const dia = (1 - noite) * (1 - fecha * 0.8);
  return (
    <group>
      <AmbienteCor cor={noite ? "#2a2236" : "#f0d6ae"} forca={noite ? 0.2 : 0.55 * (1 - fecha * 0.6)} />
      <hemisphereLight args={[noite ? "#4a4470" : "#ffe6c4", "#4a3020", noite ? 0.18 : 0.85 * (1 - fecha * 0.6)]} />
      {dia > 0.01 && <Luz pos={[8, 4, 1]} alvo={[0, 0.8, 0]} cor="#ffe0b0" i={3 * dia} />}
      <Sala lx={3.4} fz={3} h={3} parede="#ead2a8" k="coz" janela={[{ x: 0, y: 1.6, w: 0.9, h: 1.0, lado: 1, z: -1.2 }, { x: 0, y: 1.6, w: 0.9, h: 1.0, lado: 1, z: 1.0 }]} />
      {/* venezianas (giram para fechar) */}
      {[-1.2, 1.0].map((z, i) =>
        [-1, 1].map((s) => {
          const a = (1 - fecha) * 1.55;
          return (
            <group key={`${i}${s}`} position={[3.36, 1.6, z + s * 0.47]} rotation={[0, s * a, 0]}>
              <mesh position={[0, 0, -s * 0.235]} material={ven} castShadow>
                <boxGeometry args={[0.04, 1.04, 0.47]} />
              </mesh>
            </group>
          );
        })
      )}
      {/* mesa e cadeiras */}
      <group position={[0, 0, -0.6]}>
        <mesh position={[0, 0.78, 0]} material={mad} castShadow receiveShadow>
          <boxGeometry args={[2.2, 0.08, 1.1]} />
        </mesh>
        {[
          [-1, -1],
          [1, -1],
          [-1, 1],
          [1, 1],
        ].map(([x, z], i) => (
          <mesh key={i} position={[x * 1.0, 0.38, z * 0.45]} material={mad} castShadow>
            <boxGeometry args={[0.08, 0.76, 0.08]} />
          </mesh>
        ))}
        <group position={[0.2, 0.82, 0]}>{vela > 0 && <Vela t={t} luz={vela * Math.max(noite, fecha)} />}</group>
        {/* pratos e pão */}
        {[-0.7, -0.2, 0.4, 0.8].map((x, i) => (
          <mesh key={`p${i}`} position={[x, 0.83, i % 2 ? 0.25 : -0.25]} castShadow>
            <cylinderGeometry args={[0.12, 0.1, 0.02, 14]} />
            <meshStandardMaterial color="#f2ede2" roughness={0.5} />
          </mesh>
        ))}
        <mesh position={[-0.3, 0.88, 0]} scale={[1.4, 0.7, 0.9]} castShadow>
          <sphereGeometry args={[0.12, 12, 8]} />
          <meshStandardMaterial color="#c88a4a" roughness={0.8} />
        </mesh>
      </group>
      {/* fogão a lenha e prateleiras na parede da esquerda */}
      <group position={[-2.9, 0, -1.6]}>
        <mesh position={[0, 0.5, 0]} castShadow receiveShadow>
          <boxGeometry args={[0.9, 1.0, 1.3]} />
          <meshStandardMaterial map={stoneBlockTex([1, 1])} roughness={0.9} />
        </mesh>
        <mesh position={[0.46, 0.4, 0]}>
          <planeGeometry args={[0.01, 0.01]} />
        </mesh>
        <mesh position={[0, 1.8, 0.2]} material={mad} castShadow>
          <boxGeometry args={[0.3, 0.05, 1.8]} />
        </mesh>
        {[-0.6, -0.2, 0.25, 0.65].map((z, i) => (
          <mesh key={i} position={[0, 1.93, z + 0.2]} castShadow>
            <cylinderGeometry args={[0.08, 0.08, 0.2, 10]} />
            <meshStandardMaterial color={["#b8574a", "#d9c08a", "#4f7fa8", "#6c9a52"][i]} roughness={0.6} />
          </mesh>
        ))}
      </group>
      {/* porta de entrada na parede da direita, perto da câmera */}
    </group>
  );
};

// ============ SALA DA LÂMPADA (Farol por dentro) ============
export const LAMP_IN: V3 = [0, 3.0, 0];
export const MANIVELA: V3 = [2.6, 0, 1.4];
const vidroLente = new THREE.MeshPhysicalMaterial({ color: "#e6f6ff", transparent: true, opacity: 0.28, roughness: 0.02, metalness: 0, clearcoat: 1, depthWrite: false, side: THREE.DoubleSide });
const latao = new THREE.MeshStandardMaterial({ color: "#c9a04a", metalness: 0.85, roughness: 0.3 });
const ferroEsc = new THREE.MeshStandardMaterial({ color: "#2a2c33", metalness: 0.7, roughness: 0.4 });
const lampadaMat = new THREE.MeshStandardMaterial({ color: "#ffffff", emissive: new THREE.Color("#dff4ff"), emissiveIntensity: 8 });
export const SalaLampada: React.FC<{ t: number; lampada?: number; giro?: number; lenteVira?: number; trinca?: number; estouro?: number; potes?: number }> = ({ t, lampada = 1, giro = 0, lenteVira = 0, trinca = 0, estouro = 0, potes = 1 }) => {
  const pedra = useMemo(() => new THREE.MeshStandardMaterial({ map: pedraTex("farolIn", [190, 186, 180], [4, 2], 40), roughness: 0.95 }), []);
  const chao = useMemo(() => new THREE.MeshStandardMaterial({ map: stoneBlockTex([6, 6]), roughness: 0.9 }), []);
  const mad = useMemo(madeiraClara, []);
  const anel = useMemo(() => {
    const parts: THREE.BufferGeometry[] = [];
    for (let i = 0; i < 5; i++) {
      const y = -1.0 + i * 0.5;
      const r = 1.12 - Math.abs(i - 2) * 0.05;
      const g = new THREE.TorusGeometry(r, 0.035, 6, 40);
      g.rotateX(Math.PI / 2);
      g.translate(0, y, 0);
      parts.push(g);
    }
    return mergeGeometries(parts)!;
  }, []);
  const L = lampada * (1 - estouro);
  lampadaMat.emissiveIntensity = 8 * L + 0.2;
  const prat: V3[] = useMemo(() => {
    const o: V3[] = [];
    for (let k = 0; k < 2; k++) for (let i = 0; i < 9; i++) o.push([-5.6 + i * 0.32, 1.25 + k * 0.62, -4.0]);
    return o;
  }, []);
  return (
    <group>
      <AmbienteCor cor="#1a2236" forca={0.45} />
      <hemisphereLight args={["#9fb8e0", "#3a3530", 0.85]} />
      {/* luz da lâmpada (fria, forte) */}
      {L > 0.01 && <pointLight position={LAMP_IN} color="#dff2ff" intensity={L * 95} distance={22} decay={2} castShadow shadow-mapSize={[1024, 1024]} shadow-bias={-0.003} />}
      {/* chão e paredes (octógono) */}
      <mesh rotation={[-Math.PI / 2, 0, 0]} material={chao} receiveShadow>
        <circleGeometry args={[7.5, 8]} />
      </mesh>
      {Array.from({ length: 8 }, (_, i) => {
        const a = (i / 8) * Math.PI * 2 + Math.PI / 8;
        const R = 6.7;
        const vidro = i === 0 || i === 1 || i === 7;
        return (
          <group key={i} position={[Math.sin(a) * R, 0, Math.cos(a) * R]} rotation={[0, a + Math.PI, 0]}>
            <mesh position={[0, vidro ? 0.6 : 3.2, 0]} material={pedra} receiveShadow castShadow>
              <planeGeometry args={[5.6, vidro ? 1.2 : 6.4]} />
            </mesh>
            {vidro && (
              <>
                <mesh position={[0, 3.8, -0.05]}>
                  <planeGeometry args={[5.6, 5.2]} />
                  <meshBasicMaterial color="#0c1530" />
                </mesh>
                {[-1.4, 0, 1.4].map((x) => (
                  <mesh key={x} position={[x, 3.8, 0.02]} material={ferroEsc}>
                    <boxGeometry args={[0.08, 5.2, 0.08]} />
                  </mesh>
                ))}
              </>
            )}
          </group>
        );
      })}
      <mesh position={[0, 6.4, 0]} rotation={[Math.PI / 2, 0, 0]}>
        <circleGeometry args={[7.5, 8]} />
        <meshStandardMaterial color="#3a3f4c" roughness={0.9} side={THREE.DoubleSide} />
      </mesh>
      {/* pedestal, lâmpada e lente (gira) */}
      <mesh position={[0, 0.9, 0]} material={ferroEsc} receiveShadow>
        <cylinderGeometry args={[0.28, 0.6, 1.8, 12]} />
      </mesh>
      <mesh position={LAMP_IN} material={lampadaMat} scale={1 + trinca * 0.1 + Math.sin(t * 30) * 0.02 * L}>
        <sphereGeometry args={[0.42, 20, 14]} />
      </mesh>
      {estouro < 0.5 && (
        <group position={LAMP_IN} rotation={[lenteVira * 0.6, giro, lenteVira * 0.2]}>
          <mesh geometry={anel} material={latao} castShadow />
          <mesh material={vidroLente}>
            <cylinderGeometry args={[1.08, 1.08, 2.1, 24, 1, true]} />
          </mesh>
          {/* olho da lente (projeta o facho) */}
          {[0, Math.PI].map((a) => (
            <mesh key={a} rotation={[0, a, 0]} position={[Math.sin(a) * 1.1, 0, Math.cos(a) * 1.1]}>
              <circleGeometry args={[0.45, 20]} />
              <meshStandardMaterial color="#ffffff" emissive="#dff4ff" emissiveIntensity={2.5 * L} transparent opacity={0.6} />
            </mesh>
          ))}
          {[0, 1, 2, 3].map((k) => (
            <mesh key={`b${k}`} rotation={[0, (k * Math.PI) / 2, 0]} position={[0, -1.08, 0]} material={latao}>
              <boxGeometry args={[2.3, 0.07, 0.08]} />
            </mesh>
          ))}
        </group>
      )}
      {/* rachaduras brilhantes na lâmpada */}
      {trinca > 0 && estouro < 0.5 && (
        <group position={LAMP_IN}>
          {Array.from({ length: 7 }, (_, i) => (
            <mesh key={i} rotation={[i * 1.3, i * 0.9, i * 2.1]}>
              <boxGeometry args={[1.25 * trinca, 0.02, 0.02]} />
              <meshBasicMaterial color="#1a1a22" />
            </mesh>
          ))}
        </group>
      )}
      {/* manivela (engrenagem ligada à lente) */}
      <group position={MANIVELA}>
        <mesh position={[0, 0.32, 0]} material={ferroEsc} castShadow>
          <boxGeometry args={[0.4, 0.64, 0.4]} />
        </mesh>
        <group position={[0, 0.76, 0]} rotation={[0, 0, 0]}>
          <group rotation={[0, 0, giro * 3]}>
            <mesh rotation={[Math.PI / 2, 0, 0]} material={latao} castShadow>
              <cylinderGeometry args={[0.32, 0.32, 0.08, 16]} />
            </mesh>
            <mesh position={[0.05, 0.25, 0.06]} material={ferroEsc} castShadow>
              <boxGeometry args={[0.08, 0.42, 0.05]} />
            </mesh>
            <mesh position={[0.05, 0.44, 0.18]} rotation={[Math.PI / 2, 0, 0]} material={mad} castShadow>
              <cylinderGeometry args={[0.035, 0.035, 0.24, 8]} />
            </mesh>
          </group>
        </group>
        <mesh position={[-1.3, 0.76, -0.7]} rotation={[0, -0.5, Math.PI / 2]} material={ferroEsc}>
          <cylinderGeometry args={[0.06, 0.06, 3.0, 6]} />
        </mesh>
      </group>
      {/* prateleiras de potes (parede do fundo à esquerda) */}
      <group>
        {[0, 1].map((k) => (
          <mesh key={k} position={[-4.3, 1.2 + k * 0.62, -4.05]} material={mad} castShadow>
            <boxGeometry args={[3.2, 0.05, 0.35]} />
          </mesh>
        ))}
        {potes > 0 &&
          prat.map((p, i) => (
            <group key={i} position={p}>
              <Pote t={t} seed={i + 3} />
            </group>
          ))}
      </group>
      {/* parede lisa para as sombras (direita do fundo) */}
      <mesh position={[3.6, 3.0, -4.6]} rotation={[0, -0.6, 0]} material={pedra} receiveShadow>
        <planeGeometry args={[5.0, 6.0]} />
      </mesh>
    </group>
  );
};
export const PAREDE_FAROL = { p: [3.6, 0, -4.58] as V3, rotY: -0.6 };

// ============ FLORESTA ESCURA ============
// trilha ao longo de -z; troncos grossos dos dois lados
export const TRONCOS: { x: number; z: number; r: number }[] = (() => {
  const r = rng(77);
  const o: { x: number; z: number; r: number }[] = [];
  for (let z = 6; z > -70; z -= 1.6 + r() * 1.4) {
    for (const s of [-1, 1]) {
      const x = s * (1.8 + r() * 1.6) + Math.sin(z * 0.08) * 1.2;
      o.push({ x, z: z + r(), r: 0.35 + r() * 0.35 });
      if (r() > 0.4) o.push({ x: s * (5 + r() * 7) + Math.sin(z * 0.08) * 1.2, z: z + r() * 2, r: 0.3 + r() * 0.4 });
    }
  }
  return o;
})();
export const trilhaX = (z: number) => Math.sin(z * 0.08) * 1.2;
export const Floresta: React.FC<{ t: number; nevoa?: number }> = ({ nevoa = 1 }) => {
  const g = useMemo(() => {
    const tr: THREE.BufferGeometry[] = [];
    const copa: THREE.BufferGeometry[] = [];
    const r = rng(78);
    for (const T of TRONCOS) {
      const c = new THREE.CylinderGeometry(T.r * 0.8, T.r * 1.15, 9, 9);
      c.translate(T.x, 4.5, T.z);
      tr.push(c);
      // raízes
      for (let k = 0; k < 3; k++) {
        const a = r() * 6.3;
        const rr = new THREE.BoxGeometry(0.18, 0.18, T.r * 1.6);
        rr.rotateY(a);
        rr.translate(T.x + Math.sin(a) * T.r, 0.08, T.z + Math.cos(a) * T.r);
        tr.push(rr);
      }
      const b = new THREE.IcosahedronGeometry(2.6 + r() * 1.4, 1);
      b.translate(T.x + (r() - 0.5) * 2, 9 + r() * 2, T.z + (r() - 0.5) * 2);
      copa.push(b);
    }
    const mg = (p: THREE.BufferGeometry[]) => mergeGeometries(p.map((q) => (q.index ? q.toNonIndexed() : q)))!;
    return { tr: mg(tr), copa: mg(copa) };
  }, []);
  const m = useMemo(
    () => ({
      tronco: new THREE.MeshStandardMaterial({ color: "#7a6656", roughness: 0.95 }),
      copa: new THREE.MeshStandardMaterial({ color: "#14261c", roughness: 1, flatShading: true }),
      chao: new THREE.MeshStandardMaterial({ color: "#2a2620", roughness: 1 }),
      trilha: new THREE.MeshStandardMaterial({ color: "#4a3e30", roughness: 1 }),
    }),
    []
  );
  return (
    <group>
      <AmbienteCor cor="#0a0e18" forca={0.15} />
      <color attach="background" args={["#121a30"]} />
      <fog attach="fog" args={["#16203a", 10, 40 + (1 - nevoa) * 30]} />
      <hemisphereLight args={["#6a7cb0", "#1a1612", 1.1]} />
      <Luz pos={[-14, 26, 10]} alvo={[0, 0, -8]} cor="#a8bcff" i={1.8} tam={22} />
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, -30]} material={m.chao} receiveShadow>
        <planeGeometry args={[80, 120]} />
      </mesh>
      {Array.from({ length: 30 }, (_, i) => {
        const z = 6 - i * 2.6;
        return (
          <mesh key={i} rotation={[-Math.PI / 2, 0, -Math.atan(Math.cos(z * 0.08) * 0.096)]} position={[trilhaX(z), 0.01, z]} material={m.trilha} receiveShadow>
            <planeGeometry args={[1.8, 2.8]} />
          </mesh>
        );
      })}
      <mesh geometry={g.tr} material={m.tronco} castShadow receiveShadow />
      <mesh geometry={g.copa} material={m.copa} />
    </group>
  );
};
