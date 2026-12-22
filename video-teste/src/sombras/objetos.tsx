// Objetos de cena do filme 2: guarda-chuva do Caco, carroça de abóboras, lampião e vara do Acendedor,
// vela, manivela da lente.
import * as THREE from "three";
import React, { useMemo } from "react";
import { ESCALA } from "./boneco";
import { plankTex } from "../bussola/lib/tex";
import { Pote } from "./sombras";

const pano = new THREE.MeshStandardMaterial({ color: "#16161c", roughness: 0.7, side: THREE.DoubleSide });
const cabo = new THREE.MeshStandardMaterial({ color: "#5a3a22", roughness: 0.6 });
const metal = new THREE.MeshStandardMaterial({ color: "#8a8a90", metalness: 0.8, roughness: 0.3 });
// guarda-chuva (metros). abre = 0 fechado .. 1 aberto. Origem = cabo (mão), haste para +y.
export const GuardaChuva: React.FC<{ abre?: number; raio?: number }> = ({ abre = 1, raio = 0.75 }) => {
  const geo = useMemo(() => {
    const g = new THREE.ConeGeometry(1, 0.45, 8, 1, true);
    g.translate(0, -0.225, 0);
    return g;
  }, []);
  const r = raio * (0.12 + 0.88 * abre);
  const h = 0.45 + (1 - abre) * 0.6;
  return (
    <group>
      <mesh position={[0, 0.45, 0]} material={cabo}>
        <cylinderGeometry args={[0.012, 0.012, 0.9, 6]} />
      </mesh>
      <mesh position={[0.04, 0.0, 0]} rotation={[0, 0, 0]} material={cabo}>
        <torusGeometry args={[0.04, 0.012, 6, 10, Math.PI]} />
      </mesh>
      <group position={[0, 0.9 + h * 0.5, 0]} scale={[r, h / 0.45, r]}>
        <mesh geometry={geo} material={pano} castShadow />
      </group>
      <mesh position={[0, 0.95 + h * 0.5, 0]} material={metal}>
        <cylinderGeometry args={[0.008, 0.008, 0.14, 4]} />
      </mesh>
    </group>
  );
};
// guarda-chuva na mão do boneco (dentro do grupo da mão, unidades de stud)
export const GuardaChuvaNaMao: React.FC<{ abre?: number; incl?: number }> = ({ abre = 1, incl = 0 }) => (
  <group position={[0, 0.1, 0]} rotation={[Math.PI + incl, 0, 0]} scale={1 / ESCALA}>
    <GuardaChuva abre={abre} />
  </group>
);

// carroça de abóboras (metros); frente = +z
export const Carroca: React.FC<{ roda?: number; perde?: number }> = ({ roda = 0, perde = 0 }) => {
  const mad = useMemo(() => new THREE.MeshStandardMaterial({ map: plankTex([1, 1], 28), roughness: 0.85 }), []);
  const ab = useMemo(() => new THREE.MeshStandardMaterial({ color: "#e8782e", roughness: 0.6 }), []);
  const cabinho = useMemo(() => new THREE.MeshStandardMaterial({ color: "#4f6a2a", roughness: 0.7 }), []);
  const abs = useMemo(() => Array.from({ length: 9 }, (_, i) => ({ x: ((i % 3) - 1) * 0.42, z: (Math.floor(i / 3) - 1) * 0.5, y: 0.95 + (i % 2) * 0.12, s: 0.22 + (i % 3) * 0.03 })), []);
  return (
    <group>
      <mesh position={[0, 0.75, 0]} material={mad} castShadow receiveShadow>
        <boxGeometry args={[1.5, 0.1, 1.9]} />
      </mesh>
      {[-1, 1].map((s) => (
        <mesh key={s} position={[s * 0.75, 0.95, 0]} material={mad} castShadow>
          <boxGeometry args={[0.08, 0.4, 1.9]} />
        </mesh>
      ))}
      {[-1, 1].map((s) => (
        <mesh key={`f${s}`} position={[0, 0.95, s * 0.95]} material={mad} castShadow>
          <boxGeometry args={[1.5, 0.4, 0.08]} />
        </mesh>
      ))}
      {/* timão */}
      <mesh position={[0, 0.62, 1.6]} rotation={[0.12, 0, 0]} material={mad} castShadow>
        <boxGeometry args={[0.1, 0.1, 1.6]} />
      </mesh>
      {[-1, 1].map((s) => (
        <group key={`r${s}`} position={[s * 0.85, 0.42, 0]} rotation={[roda, 0, 0]}>
          <mesh rotation={[0, 0, Math.PI / 2]} material={mad} castShadow>
            <cylinderGeometry args={[0.42, 0.42, 0.1, 14]} />
          </mesh>
          {[0, 1, 2].map((k) => (
            <mesh key={k} rotation={[(k * Math.PI) / 3, 0, 0]} position={[s * 0.06, 0, 0]} material={cabo}>
              <boxGeometry args={[0.04, 0.8, 0.06]} />
            </mesh>
          ))}
        </group>
      ))}
      {abs.map((a, i) => {
        const solta = perde > 0 && i % 3 === 0 ? perde : 0;
        return (
          <group key={i} position={[a.x + solta * (i % 2 ? 1.2 : -1.4), a.y + solta * 1.6 - solta * solta * 2.2, a.z + solta * 1.5]} rotation={[solta * 4, 0, solta * 3]}>
            <mesh material={ab} scale={[1, 0.82, 1]} castShadow>
              <sphereGeometry args={[a.s, 12, 8]} />
            </mesh>
            <mesh position={[0, a.s * 0.85, 0]} material={cabinho}>
              <cylinderGeometry args={[0.025, 0.03, 0.1, 5]} />
            </mesh>
          </group>
        );
      })}
    </group>
  );
};

// lampião do Acendedor (metros, origem = alça). luz fria; prisao = sombrinha presa no vidro
const ferro = new THREE.MeshStandardMaterial({ color: "#1e2026", roughness: 0.45, metalness: 0.7 });
const chamaFria = new THREE.MeshStandardMaterial({ color: "#e8f8ff", emissive: new THREE.Color("#a8e0ff"), emissiveIntensity: 5 });
export const LampiaoAcendedor: React.FC<{ t: number; luz?: number; prisao?: boolean }> = ({ t, luz = 1, prisao = true }) => (
  <group>
    <mesh position={[0, 0.02, 0]} material={ferro}>
      <torusGeometry args={[0.06, 0.009, 6, 12, Math.PI]} />
    </mesh>
    <mesh position={[0, -0.05, 0]} material={ferro}>
      <coneGeometry args={[0.12, 0.08, 6]} />
    </mesh>
    <group position={[0, -0.22, 0]} scale={0.75}>
      <Pote t={t} seed={3} selo={false} aberto={0} />
    </group>
    {!prisao && (
      <mesh position={[0, -0.1, 0]} material={chamaFria}>
        <boxGeometry args={[0.06, 0.1, 0.06]} />
      </mesh>
    )}
    <mesh position={[0, -0.09, 0]} material={chamaFria}>
      <sphereGeometry args={[0.025, 8, 6]} />
    </mesh>
    <mesh position={[0, -0.24, 0]} material={ferro}>
      <cylinderGeometry args={[0.11, 0.11, 0.03, 8]} />
    </mesh>
    {luz > 0 && <pointLight position={[0, -0.1, 0.08]} color="#cfeaff" intensity={luz * 5} distance={7} decay={2} />}
  </group>
);
// na mão do boneco
export const LampiaoNaMao: React.FC<{ t: number; luz?: number }> = ({ t, luz = 1 }) => (
  <group position={[0, -0.4, 0]} scale={1 / ESCALA}>
    <LampiaoAcendedor t={t} luz={luz} />
  </group>
);
// vara de acender (metros): haste comprida com gancho e chaminha na ponta
export const VaraNaMao: React.FC<{ acesa?: number }> = ({ acesa = 1 }) => (
  <group position={[0, -0.1, 0.1]} rotation={[-0.35, 0, 0]} scale={1 / ESCALA}>
    <mesh position={[0, 1.0, 0]} material={cabo}>
      <cylinderGeometry args={[0.018, 0.022, 2.4, 6]} />
    </mesh>
    <mesh position={[0.06, 2.22, 0]} rotation={[0, 0, Math.PI / 2]} material={ferro}>
      <torusGeometry args={[0.06, 0.012, 6, 10, Math.PI]} />
    </mesh>
    {acesa > 0 && (
      <mesh position={[0, 2.26, 0]} material={chamaFria} scale={acesa}>
        <sphereGeometry args={[0.035, 8, 6]} />
      </mesh>
    )}
  </group>
);

// vela (metros, base no chão)
const cera = new THREE.MeshStandardMaterial({ color: "#f3ead6", roughness: 0.6 });
const chamaQuente = new THREE.MeshStandardMaterial({ color: "#fff0c0", emissive: new THREE.Color("#ffb050"), emissiveIntensity: 6 });
export const Vela: React.FC<{ t: number; luz?: number; alt?: number; sombra?: boolean }> = ({ t, luz = 1, alt = 0.16, sombra = true }) => (
  <group>
    <mesh position={[0, 0.015, 0]} material={ferro}>
      <cylinderGeometry args={[0.07, 0.08, 0.03, 10]} />
    </mesh>
    <mesh position={[0, alt / 2 + 0.03, 0]} material={cera}>
      <cylinderGeometry args={[0.025, 0.027, alt, 10]} />
    </mesh>
    <mesh position={[0, alt + 0.06, 0]} material={chamaQuente} scale={[1, 1.6 + Math.sin(t * 17) * 0.15, 1]}>
      <sphereGeometry args={[0.012, 8, 6]} />
    </mesh>
    {luz > 0 && <pointLight position={[0, alt + 0.08, 0]} color="#ffb366" intensity={luz * (2.2 + Math.sin(t * 11) * 0.2)} distance={8} decay={2} castShadow={sombra} shadow-mapSize={[1024, 1024]} shadow-bias={-0.002} />}
  </group>
);
