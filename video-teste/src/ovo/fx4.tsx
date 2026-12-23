// Efeitos do filme 4: congelar (bloco de gelo), onda de congelamento, sopro, onda de choque, vórtice,
// raios de luz, notas musicais, mapa na casca, ovo vermelho, quarto, vara de pesca.
import * as THREE from "three";
import React, { useMemo } from "react";
import { canvasTex, plankTex } from "../bussola/lib/tex";
import { rng, V3, clamp } from "../bussola/lib/util";
import { M } from "./feras";

const add = (a: V3, b: V3): V3 => [a[0] + b[0], a[1] + b[1], a[2] + b[2]];

// bloco de gelo em volta de algo (u: 0..1 cresce de baixo para cima; quebra: 0..1 estilhaça)
let _geloMat: THREE.MeshPhysicalMaterial | null = null;
const geloMat = () =>
  (_geloMat ??= new THREE.MeshPhysicalMaterial({ color: "#bfefff", roughness: 0.08, metalness: 0, transmission: 0, transparent: true, opacity: 0.55, emissive: new THREE.Color("#3fa8ff"), emissiveIntensity: 0.25, clearcoat: 1, depthWrite: false }));
export const BlocoGelo: React.FC<{ p: V3; tam: V3; u: number; quebra?: number; seed?: number }> = ({ p, tam, u, quebra = 0, seed = 1 }) => {
  const cacos = useMemo(() => {
    const r = rng(seed);
    return Array.from({ length: 14 }, () => ({ o: [r() - 0.5, r(), r() - 0.5] as V3, v: [(r() - 0.5) * 2, r() * 1.5 + 0.5, (r() - 0.5) * 2] as V3, s: 0.12 + r() * 0.15, rot: r() * 6 }));
  }, [seed]);
  if (u <= 0) return null;
  if (quebra > 0) {
    if (quebra >= 1) return null;
    return (
      <group position={p}>
        {cacos.map((c, i) => (
          <mesh key={i} position={[c.o[0] * tam[0] + c.v[0] * quebra * 1.5, c.o[1] * tam[1] + c.v[1] * quebra * 1.5 - quebra * quebra * 2, c.o[2] * tam[2] + c.v[2] * quebra * 1.5]} rotation={[c.rot + quebra * 6, c.rot, 0]} scale={c.s * (1 - quebra * 0.5)} material={geloMat()}>
            <octahedronGeometry args={[1, 0]} />
          </mesh>
        ))}
      </group>
    );
  }
  const h = tam[1] * clamp(u);
  return (
    <group position={p}>
      <mesh position={[0, h / 2, 0]} scale={[tam[0], h, tam[2]]} material={geloMat()} renderOrder={5}>
        <icosahedronGeometry args={[0.62, 1]} />
      </mesh>
      {[0, 1, 2, 3, 4].map((k) => (
        <mesh key={k} position={[Math.cos(k * 1.3) * tam[0] * 0.45, h * (0.3 + (k % 3) * 0.2), Math.sin(k * 1.3) * tam[2] * 0.45]} rotation={[Math.cos(k) * 0.6, k, Math.sin(k) * 0.6]} material={geloMat()} renderOrder={5}>
          <coneGeometry args={[0.08 * tam[0], 0.45 * tam[1] * clamp(u), 5]} />
        </mesh>
      ))}
    </group>
  );
};
// onda de gelo no chão (anel que se expande)
export const OndaGelo: React.FC<{ c: V3; r: number; op?: number }> = ({ c, r, op = 1 }) => {
  if (r <= 0 || op <= 0) return null;
  return (
    <group position={add(c, [0, 0.05, 0])}>
      <mesh rotation={[-Math.PI / 2, 0, 0]}>
        <ringGeometry args={[Math.max(0, r - 2.5), r, 64]} />
        <meshBasicMaterial color={new THREE.Color(1.4, 2.4, 3.2)} transparent opacity={0.8 * op} depthWrite={false} toneMapped={false} side={THREE.DoubleSide} />
      </mesh>
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.02, 0]}>
        <circleGeometry args={[Math.max(0.01, r - 1), 64]} />
        <meshStandardMaterial color="#cfefff" roughness={0.1} metalness={0.2} transparent opacity={0.55 * op} depthWrite={false} />
      </mesh>
    </group>
  );
};
// sopro gelado: cone de partículas azuis saindo de "de" na direção "dir"
export const Sopro: React.FC<{ de: V3; dir: V3; u: number; t: number; comp?: number; larg?: number; n?: number }> = ({ de, dir, u, t, comp = 30, larg = 9, n = 260 }) => {
  const base = useMemo(() => {
    const r = rng(77);
    return Array.from({ length: n }, () => [r(), (r() - 0.5) * 2, (r() - 0.5) * 2, 0.5 + r()] as const);
  }, [n]);
  const L = Math.hypot(dir[0], dir[1], dir[2]) || 1;
  const d = new THREE.Vector3(dir[0] / L, dir[1] / L, dir[2] / L);
  const lado = new THREE.Vector3().crossVectors(d, new THREE.Vector3(0, 1, 0)).normalize();
  const cima = new THREE.Vector3().crossVectors(lado, d).normalize();
  if (u <= 0 || u >= 1) return null;
  const fade = Math.sin(u * Math.PI);
  return (
    <group>
      {base.map((b, i) => {
        const k = (b[0] + t * 1.6 * b[3]) % 1;
        const dist = k * comp * Math.min(1, u * 3);
        const w = (0.3 + k) * larg * 0.5;
        const p = new THREE.Vector3(...de).addScaledVector(d, dist).addScaledVector(lado, b[1] * w).addScaledVector(cima, b[2] * w * 0.6);
        return (
          <mesh key={i} position={p} scale={0.06 + k * 0.32}>
            <icosahedronGeometry args={[1, 1]} />
            <meshBasicMaterial color={new THREE.Color(0.9, 1.6, 2.4)} transparent opacity={0.35 * fade * (1 - k)} depthWrite={false} toneMapped={false} />
          </mesh>
        );
      })}
    </group>
  );
};
// onda de choque: anel brilhante vertical/horizontal
export const Choque: React.FC<{ c: V3; u: number; raio?: number; cor?: string; rot?: V3; espessura?: number }> = ({ c, u, raio = 20, cor = "#bff6ff", rot = [-Math.PI / 2, 0, 0], espessura = 0.12 }) => {
  if (u <= 0 || u >= 1) return null;
  const r = raio * (1 - Math.pow(1 - u, 2.2));
  return (
    <mesh position={c} rotation={rot}>
      <ringGeometry args={[r * (1 - espessura), r, 96]} />
      <meshBasicMaterial color={new THREE.Color(cor).multiplyScalar(2.2)} transparent opacity={(1 - u) * 0.9} depthWrite={false} toneMapped={false} side={THREE.DoubleSide} blending={THREE.AdditiveBlending} />
    </mesh>
  );
};
// vórtice: espiral de faixas de luz sendo sugadas para o ponto c
export const Vortice: React.FC<{ c: V3; t: number; forca: number; raio?: number; cor1?: string; cor2?: string }> = ({ c, t, forca, raio = 40, cor1 = "#3dff9a", cor2 = "#9a5aff" }) => {
  const fitas = useMemo(() => {
    const r = rng(55);
    return Array.from({ length: 170 }, (_, i) => ({ a: r() * Math.PI * 2, k: r(), h: (r() - 0.2) * 0.6, cor: i % 2 ? cor1 : cor2 }));
  }, [cor1, cor2]);
  if (forca <= 0) return null;
  return (
    <group position={c}>
      {fitas.map((f, i) => {
        const u = (f.k + t * 0.9) % 1; // 0 longe → 1 no centro
        const rr = raio * (1 - u) * (1 - u) + 0.1;
        const a = f.a + u * 7;
        return (
          <mesh key={i} position={[Math.cos(a) * rr, f.h * rr + 0.2, Math.sin(a) * rr]} rotation={[0, -a, 0]} scale={[0.06 + rr * 0.01, 0.06 + rr * 0.006, 1.2 + rr * 0.35]}>
            <boxGeometry args={[1, 1, 1]} />
            <meshBasicMaterial color={new THREE.Color(f.cor).multiplyScalar(2.5)} transparent opacity={forca * Math.min(1, u * 4) * 0.8} depthWrite={false} toneMapped={false} blending={THREE.AdditiveBlending} />
          </mesh>
        );
      })}
    </group>
  );
};
// raios de luz saindo de um ponto (explosão de luz do ovo)
export const RaiosLuz: React.FC<{ c: V3; u: number; n?: number; comp?: number; cor?: string; giro?: number }> = ({ c, u, n = 14, comp = 6, cor = "#ffd88a", giro = 0 }) => {
  const d = useMemo(() => {
    const r = rng(66);
    return Array.from({ length: n }, () => ({ a: r() * Math.PI * 2, b: (r() - 0.5) * 2.2, l: 0.5 + r() * 0.8, w: 0.04 + r() * 0.08 }));
  }, [n]);
  if (u <= 0) return null;
  return (
    <group position={c} rotation={[0, giro, 0]}>
      {d.map((k, i) => (
        <group key={i} rotation={[k.b, k.a, 0]}>
          <mesh position={[0, 0, (comp * k.l * u) / 2]} rotation={[Math.PI / 2, 0, 0]}>
            <cylinderGeometry args={[k.w * 0.2, k.w * u * 2, comp * k.l * u, 6, 1, true]} />
            <meshBasicMaterial color={new THREE.Color(cor).multiplyScalar(1.6)} transparent opacity={0.3 * Math.min(1, u * 2)} depthWrite={false} toneMapped={false} blending={THREE.AdditiveBlending} side={THREE.DoubleSide} />
          </mesh>
        </group>
      ))}
    </group>
  );
};
// notas musicais flutuando
const tNota = () =>
  canvasTex("o-nota", 128, 128, (ctx, w, h) => {
    ctx.clearRect(0, 0, w, h);
    ctx.fillStyle = "#fff";
    ctx.strokeStyle = "#fff";
    ctx.lineWidth = 10;
    ctx.beginPath();
    ctx.ellipse(w * 0.35, h * 0.75, 22, 16, -0.4, 0, 7);
    ctx.fill();
    ctx.beginPath();
    ctx.moveTo(w * 0.5, h * 0.72);
    ctx.lineTo(w * 0.5, h * 0.15);
    ctx.lineTo(w * 0.8, h * 0.28);
    ctx.stroke();
  });
export const Notas: React.FC<{ c: V3; t: number; n?: number; cor?: string }> = ({ c, t, n = 6, cor = "#ffe766" }) => {
  const m = useMemo(() => new THREE.MeshBasicMaterial({ map: tNota(), transparent: true, depthWrite: false, side: THREE.DoubleSide }), []);
  m.color.set(cor);
  return (
    <group position={c}>
      {Array.from({ length: n }, (_, i) => {
        const u = (t * 0.7 + i / n) % 1;
        return (
          <mesh key={i} position={[Math.sin(i * 2.1 + t * 2) * 0.3 + (i % 2 ? 0.2 : -0.2), u * 1.1, Math.cos(i * 1.3) * 0.15]} scale={0.18 * Math.sin(u * Math.PI)} material={m}>
            <planeGeometry args={[1, 1]} />
          </mesh>
        );
      })}
    </group>
  );
};
// pedaço de casca com mapa desenhado (brilha por dentro)
const tMapa = () =>
  canvasTex("o-mapa", 512, 512, (ctx, w, h) => {
    ctx.fillStyle = "#3a2a1e";
    ctx.fillRect(0, 0, w, h);
    ctx.strokeStyle = "#ffd36a";
    ctx.fillStyle = "#ffd36a";
    ctx.shadowColor = "#ffb03a";
    ctx.shadowBlur = 14;
    ctx.lineWidth = 6;
    // montanhas
    for (let i = 0; i < 4; i++) {
      const x = 80 + i * 60;
      ctx.beginPath();
      ctx.moveTo(x - 30, 150);
      ctx.lineTo(x, 95);
      ctx.lineTo(x + 30, 150);
      ctx.stroke();
    }
    // lago
    ctx.beginPath();
    ctx.ellipse(380, 130, 70, 40, 0, 0, 7);
    ctx.stroke();
    // casinhas da vila
    for (let i = 0; i < 6; i++) {
      const x = 150 + (i % 3) * 70,
        y = 250 + Math.floor(i / 3) * 50;
      ctx.strokeRect(x, y, 34, 24);
      ctx.beginPath();
      ctx.moveTo(x - 4, y);
      ctx.lineTo(x + 17, y - 18);
      ctx.lineTo(x + 38, y);
      ctx.stroke();
    }
    // trilha pontilhada descendo até o ovo
    ctx.setLineDash([14, 12]);
    ctx.beginPath();
    ctx.moveTo(250, 340);
    ctx.quadraticCurveTo(200, 400, 256, 440);
    ctx.stroke();
    ctx.setLineDash([]);
    // ovo marcado em vermelho
    ctx.strokeStyle = "#ff3a3a";
    ctx.shadowColor = "#ff2020";
    ctx.lineWidth = 8;
    ctx.beginPath();
    ctx.ellipse(256, 455, 22, 30, 0, 0, 7);
    ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(220, 420);
    ctx.lineTo(292, 492);
    ctx.moveTo(292, 420);
    ctx.lineTo(220, 492);
    ctx.stroke();
  });
export const CascaMapa: React.FC<{ brilho?: number; vermelho?: number }> = ({ brilho = 1, vermelho = 1 }) => {
  const m = useMemo(() => new THREE.MeshStandardMaterial({ map: tMapa(), emissiveMap: tMapa(), emissive: new THREE.Color("#ffffff"), roughness: 0.9, side: THREE.DoubleSide }), []);
  m.emissiveIntensity = 0.4 + brilho * 1.2;
  void vermelho;
  return (
    <group>
      {/* casca curva (pedaço de esfera) com o mapa no lado de dentro */}
      {/* centrada na origem, lado de dentro (com o mapa) virado para +z */}
      <group position={[0, 0, 0.5]} rotation={[0, Math.PI / 2, 0]}>
      <mesh material={m}>
        <sphereGeometry args={[0.5, 24, 16, Math.PI * 0.6, Math.PI * 0.8, Math.PI * 0.25, Math.PI * 0.5]} />
      </mesh>
      <mesh scale={1.02}>
        <sphereGeometry args={[0.5, 24, 16, Math.PI * 0.6, Math.PI * 0.8, Math.PI * 0.25, Math.PI * 0.5]} />
        <meshStandardMaterial color="#7a7c84" roughness={0.95} side={THREE.BackSide} />
      </mesh>
      </group>
      <pointLight position={[0, 0, 0.6]} color="#ffc86a" intensity={3 * brilho} distance={3} decay={2} />
    </group>
  );
};
// ovo vermelho escuro (cliffhanger) com olho que abre
export const OvoVermelho: React.FC<{ racha: number; olho: number; t: number }> = ({ racha, olho, t }) => {
  const mats = useMemo(() => {
    const tex = canvasTex("o-ovo-verm", 512, 256, (ctx, w, h) => {
      ctx.fillStyle = "#1a0a0e";
      ctx.fillRect(0, 0, w, h);
      const r = rng(12);
      for (let i = 0; i < 1800; i++) {
        ctx.fillStyle = `rgba(${120 + r() * 80},20,30,${0.15 * r()})`;
        ctx.fillRect(r() * w, r() * h, 3 + r() * 10, 3 + r() * 10);
      }
    });
    const rach = canvasTex("o-ovo-verm-r", 512, 256, (ctx, w, h) => {
      ctx.fillStyle = "#000";
      ctx.fillRect(0, 0, w, h);
      ctx.strokeStyle = "#fff";
      ctx.lineWidth = 6;
      const r = rng(13);
      for (let i = 0; i < 9; i++) {
        let x = w * 0.25 + (r() - 0.5) * 120,
          y = h * 0.5;
        ctx.beginPath();
        ctx.moveTo(x, y);
        for (let k = 0; k < 6; k++) {
          x += (r() - 0.5) * 70;
          y += (r() - 0.5) * 60;
          ctx.lineTo(x, y);
        }
        ctx.stroke();
      }
    });
    return {
      casca: new THREE.MeshStandardMaterial({ map: tex, roughness: 0.6, metalness: 0.2 }),
      racha: new THREE.MeshBasicMaterial({ alphaMap: rach, transparent: true, depthWrite: false, toneMapped: false, color: new THREE.Color(4, 0.4, 0.3) }),
    };
  }, []);
  mats.racha.opacity = clamp(racha);
  const pulso = 1 + Math.sin(t * 6) * 0.15;
  return (
    <group>
      <mesh scale={[1, 1.3, 1]} position={[0, 1.3, 0]} material={mats.casca} castShadow>
        <sphereGeometry args={[1, 32, 24]} />
      </mesh>
      {racha > 0 && (
        <mesh scale={[1.005, 1.305, 1.005]} position={[0, 1.3, 0]} material={mats.racha}>
          <sphereGeometry args={[1, 32, 24]} />
        </mesh>
      )}
      {/* olho vermelho por trás da rachadura */}
      {olho > 0 && (
        <group position={[0, 1.45, 0.98]}>
          <mesh scale={[0.34, 0.16 * olho, 0.05]}>
            <sphereGeometry args={[1, 20, 12]} />
            <meshBasicMaterial color={new THREE.Color(5, 0.8, 0.3).multiplyScalar(pulso)} toneMapped={false} />
          </mesh>
          <mesh position={[0, 0, 0.04]} scale={[0.05, 0.14 * olho, 0.02]}>
            <sphereGeometry args={[1, 12, 8]} />
            <meshBasicMaterial color="#000" />
          </mesh>
        </group>
      )}
      <pointLight position={[0, 1.4, 1.6]} color="#ff2a2a" intensity={(4 + olho * 20) * pulso} distance={10} decay={2} />
    </group>
  );
};
// caverna sob a vila (para o ovo vermelho)
export const Caverna: React.FC = () => (
  <group>
    <mesh position={[0, 4, 0]}>
      <sphereGeometry args={[9, 24, 16]} />
      <meshStandardMaterial color="#2a2028" roughness={0.95} side={THREE.BackSide} flatShading />
    </mesh>
    {Array.from({ length: 22 }, (_, i) => {
      const a = (i / 22) * Math.PI * 2;
      const r = 5 + (i % 3);
      return (
        <mesh key={i} position={[Math.cos(a) * r, 11 - (i % 4) * 0.6, Math.sin(a) * r]} rotation={[Math.PI, 0, 0]} material={M("#3a2a30", 0.9)}>
          <coneGeometry args={[0.35, 2.4 + (i % 3), 5]} />
        </mesh>
      );
    })}
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, 0]} material={M("#3a2e30", 0.95)} receiveShadow>
      <circleGeometry args={[9, 32]} />
    </mesh>
  </group>
);
// quarto de madeira (para "dormia abraçado nele")
export const Quarto: React.FC<{ t: number }> = ({ t }) => {
  const m = useMemo(() => new THREE.MeshStandardMaterial({ map: plankTex([3, 2], 30), color: "#9a6a42", roughness: 0.85, side: THREE.DoubleSide }), []);
  return (
    <group>
      <mesh position={[0, 0, 0]} rotation={[-Math.PI / 2, 0, 0]} material={m} receiveShadow>
        <planeGeometry args={[6, 6]} />
      </mesh>
      <mesh position={[0, 1.6, -2]} material={m} receiveShadow>
        <planeGeometry args={[6, 3.2]} />
      </mesh>
      <mesh position={[-2.6, 1.6, 0]} rotation={[0, Math.PI / 2, 0]} material={m} receiveShadow>
        <planeGeometry args={[6, 3.2]} />
      </mesh>
      <mesh position={[2.6, 1.6, 0]} rotation={[0, -Math.PI / 2, 0]} material={m} receiveShadow>
        <planeGeometry args={[6, 3.2]} />
      </mesh>
      {/* janela com noite e neve */}
      <mesh position={[0.9, 1.8, -1.98]}>
        <planeGeometry args={[1.0, 0.8]} />
        <meshBasicMaterial color="#1a2a5a" />
      </mesh>
      <mesh position={[0.9, 1.8, -1.97]} material={M("#5a3a22", 0.9)}>
        <boxGeometry args={[1.1, 0.06, 0.04]} />
      </mesh>
      {/* cama */}
      <mesh position={[-0.7, 0.25, -0.9]} material={M("#6a4428", 0.9)} castShadow receiveShadow>
        <boxGeometry args={[1.3, 0.5, 2.2]} />
      </mesh>
      <mesh position={[-0.7, 0.55, -1.75]} material={M("#f4f0e8", 0.9)} castShadow>
        <boxGeometry args={[1.0, 0.2, 0.45]} />
      </mesh>
      {/* lareira com fogo */}
      <mesh position={[1.9, 0.6, -1.6]} material={M("#6a6a70", 0.9)} castShadow>
        <boxGeometry args={[1.1, 1.2, 0.6]} />
      </mesh>
      <mesh position={[1.9, 0.45, -1.29]}>
        <planeGeometry args={[0.6, 0.5]} />
        <meshBasicMaterial color={new THREE.Color(3, 1.4, 0.4).multiplyScalar(0.9 + Math.sin(t * 13) * 0.1)} toneMapped={false} />
      </mesh>
      <pointLight position={[1.9, 0.7, -0.9]} color="#ffa04a" intensity={7 + Math.sin(t * 17) * 1} distance={7} decay={2} castShadow />
    </group>
  );
};
// edredom (esconde as pernas retas de quem está deitado)
export const Edredom: React.FC<{ p: V3; r?: number }> = ({ p, r = 0 }) => (
  <mesh position={p} rotation={[0, r, 0]} material={M("#c8433a", 0.95)} castShadow receiveShadow>
    <boxGeometry args={[1.25, 0.32, 1.5]} />
  </mesh>
);
// vara de pesca (na mão; ponta segue +y local)
export const Vara: React.FC = () => (
  <group>
    <mesh position={[0, 0.7, 0]} material={M("#6a4428", 0.8)}>
      <cylinderGeometry args={[0.012, 0.02, 1.4, 6]} />
    </mesh>
    <mesh position={[0, 0.1, 0.03]} rotation={[Math.PI / 2, 0, 0]} material={M("#3a3a40", 0.5, undefined, 1, 0.6)}>
      <cylinderGeometry args={[0.04, 0.04, 0.04, 10]} />
    </mesh>
  </group>
);
export const Linha: React.FC<{ de: V3; ate: V3 }> = ({ de, ate }) => {
  const g = useMemo(() => new THREE.BufferGeometry(), []);
  g.setFromPoints([new THREE.Vector3(...de), new THREE.Vector3(...ate)]);
  return (
    <lineSegments geometry={g}>
      <lineBasicMaterial color="#f4f0e8" />
    </lineSegments>
  );
};
// buraco no gelo (pesca)
export const BuracoGelo: React.FC<{ p: V3; r?: number }> = ({ p, r = 0.45 }) => (
  <group position={p}>
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.07, 0]}>
      <circleGeometry args={[r, 24]} />
      <meshStandardMaterial color="#06121e" roughness={0.7} metalness={0} />
    </mesh>
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.08, 0]}>
      <ringGeometry args={[r, r + 0.12, 24]} />
      <meshStandardMaterial color="#eef8ff" roughness={0.6} />
    </mesh>
  </group>
);
// chapeuzinho (no ovo, para a piada da pesca)
export const Chapeuzinho: React.FC = () => (
  <group>
    <mesh position={[0, 0.06, 0]} material={M("#e8433a", 0.9)}>
      <coneGeometry args={[0.16, 0.26, 12]} />
    </mesh>
    <mesh position={[0, 0.2, 0]} material={M("#ffffff", 1)}>
      <icosahedronGeometry args={[0.05, 1]} />
    </mesh>
  </group>
);
