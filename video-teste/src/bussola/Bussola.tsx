// A bússola de latão com visor de número (turquesa).
import * as THREE from "three";
import React, { useMemo } from "react";
import { canvasTex } from "./lib/tex";

const R = 0.16;

function dialTex() {
  return canvasTex("dial", 512, 512, (ctx, w) => {
    const c = w / 2;
    const g = ctx.createRadialGradient(c, c, 20, c, c, c);
    g.addColorStop(0, "#f7ecd2");
    g.addColorStop(1, "#d9c497");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, w, w);
    ctx.strokeStyle = "#5a3d1e";
    for (let i = 0; i < 64; i++) {
      const a = (i / 64) * Math.PI * 2;
      const L = i % 8 === 0 ? 34 : 16;
      ctx.lineWidth = i % 8 === 0 ? 6 : 3;
      ctx.beginPath();
      ctx.moveTo(c + Math.cos(a) * (c - 12), c + Math.sin(a) * (c - 12));
      ctx.lineTo(c + Math.cos(a) * (c - 12 - L), c + Math.sin(a) * (c - 12 - L));
      ctx.stroke();
    }
    ctx.fillStyle = "#3a2410";
    ctx.font = "bold 58px serif";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    const L = [
      ["N", 0, -1],
      ["L", 1, 0],
      ["S", 0, 1],
      ["O", -1, 0],
    ] as const;
    for (const [t, x, y] of L) ctx.fillText(t, c + x * (c - 82), c + y * (c - 82));
    // rosa dos ventos discreta
    ctx.fillStyle = "rgba(90,60,30,0.25)";
    ctx.beginPath();
    for (let i = 0; i < 8; i++) {
      const a = (i / 8) * Math.PI * 2 - Math.PI / 2;
      const rr = i % 2 ? 60 : 150;
      ctx.lineTo(c + Math.cos(a) * rr, c + Math.sin(a) * rr);
    }
    ctx.fill();
  });
}

// Visor: fundo petróleo com ondas gravadas + dígitos brilhando.
export function displayTex(text: string, on: number) {
  const k = `${text}|${on.toFixed(2)}`;
  return canvasTex(`disp-${k}`, 512, 192, (ctx, w, h) => {
    ctx.fillStyle = "#04191c";
    ctx.fillRect(0, 0, w, h);
    ctx.strokeStyle = `rgba(40,170,180,${0.25 + on * 0.2})`;
    ctx.lineWidth = 2;
    for (let j = 0; j < 7; j++) {
      ctx.beginPath();
      for (let x = 0; x <= w; x += 8) {
        const y = 16 + j * 27 + Math.sin(x * 0.035 + j * 1.7) * 6;
        if (x === 0) ctx.moveTo(x, y);
        else ctx.lineTo(x, y);
      }
      ctx.stroke();
    }
    if (on > 0) {
      let fs = 150;
      ctx.font = `bold ${fs}px 'DejaVu Sans', sans-serif`;
      while (ctx.measureText(text).width > w * 0.88 && fs > 40) {
        fs -= 6;
        ctx.font = `bold ${fs}px 'DejaVu Sans', sans-serif`;
      }
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.shadowColor = `rgba(90,255,255,${on})`;
      ctx.shadowBlur = 38;
      ctx.fillStyle = `rgba(150,255,255,${on})`;
      ctx.fillText(text, w / 2, h / 2 + 8);
      ctx.shadowBlur = 12;
      ctx.fillStyle = `rgba(230,255,255,${on})`;
      ctx.fillText(text, w / 2, h / 2 + 8);
    }
    ctx.strokeStyle = "#8a6a2e";
    ctx.lineWidth = 10;
    ctx.strokeRect(0, 0, w, h);
  });
}

export const Bussola: React.FC<{
  texto: string;
  brilho: number; // 0..1 (visor aceso)
  agulha: number; // ângulo da agulha
  groupRef?: React.RefObject<THREE.Group | null>;
}> = ({ texto, brilho, agulha, groupRef }) => {
  const m = useMemo(
    () => ({
      brass: new THREE.MeshStandardMaterial({ color: "#c99a44", metalness: 0.85, roughness: 0.32 }),
      brassDark: new THREE.MeshStandardMaterial({ color: "#8a6526", metalness: 0.8, roughness: 0.4 }),
      dial: new THREE.MeshStandardMaterial({ map: dialTex(), roughness: 0.6 }),
      red: new THREE.MeshStandardMaterial({ color: "#c8322c", roughness: 0.5 }),
      white: new THREE.MeshStandardMaterial({ color: "#f2efe6", roughness: 0.5 }),
      glass: new THREE.MeshPhysicalMaterial({ color: "#ffffff", transparent: true, opacity: 0.1, roughness: 0.05, metalness: 0, envMapIntensity: 0.6 }),
    }),
    []
  );
  const disp = useMemo(() => new THREE.MeshStandardMaterial({ roughness: 0.4, emissive: new THREE.Color("#ffffff") }), []);
  const t = displayTex(texto, brilho);
  disp.map = t;
  disp.emissiveMap = t;
  disp.emissiveIntensity = 0.35 + brilho * 1.5;
  disp.needsUpdate = true;
  return (
    // eixo da bússola = +z local (o mostrador olha para +z)
    <group ref={groupRef}>
      <mesh material={m.brass} rotation={[Math.PI / 2, 0, 0]} castShadow>
        <cylinderGeometry args={[R, R * 1.02, 0.05, 48]} />
      </mesh>
      <mesh material={m.brassDark} position={[0, 0, 0.026]}>
        <torusGeometry args={[R * 0.97, 0.012, 10, 48]} />
      </mesh>
      <mesh material={m.dial} position={[0, 0, 0.026]}>
        <circleGeometry args={[R * 0.9, 48]} />
      </mesh>
      {/* visor */}
      <mesh material={disp} position={[0, -0.078, 0.028]}>
        <planeGeometry args={[0.15, 0.056]} />
      </mesh>
      {/* agulha */}
      <group position={[0, 0.03, 0.034]} rotation={[0, 0, agulha]}>
        <mesh material={m.red} position={[0, 0.037, 0]}>
          <coneGeometry args={[0.012, 0.074, 4]} />
        </mesh>
        <mesh material={m.white} position={[0, -0.03, 0]} rotation={[0, 0, Math.PI]}>
          <coneGeometry args={[0.012, 0.06, 4]} />
        </mesh>
        <mesh material={m.brass} rotation={[Math.PI / 2, 0, 0]}>
          <cylinderGeometry args={[0.012, 0.012, 0.01, 12]} />
        </mesh>
      </group>
      <mesh material={m.glass} position={[0, 0, 0.042]}>
        <circleGeometry args={[R * 0.93, 48]} />
      </mesh>
      {/* argola de bolso */}
      <mesh material={m.brass} position={[0, R + 0.03, 0]}>
        <torusGeometry args={[0.028, 0.009, 8, 20]} />
      </mesh>
      <mesh material={m.brass} position={[0, R + 0.005, 0]}>
        <cylinderGeometry args={[0.014, 0.014, 0.025, 10]} />
      </mesh>
    </group>
  );
};
