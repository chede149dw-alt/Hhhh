// Luz de cada momento do filme na vila (céu, sol/lua, névoa, janelas).
import * as THREE from "three";

export type Preset = "aurora" | "dia" | "noite" | "dourado";

export type Pal = {
  top: string;
  mid: string;
  hor: string;
  sunCol: string;
  sunDir: THREE.Vector3;
  fog: string;
  fogNear: number;
  fogFar: number;
  sunLight: string;
  sunI: number;
  hemiSky: string;
  hemiGround: string;
  hemiI: number;
  rim: string;
  rimI: number;
  env: number;
  janela: number; // brilho das janelas das casas
  agua: string;
  nuvem: [string, string, string]; // sombra, meio, lado do sol
  estrelas: number;
  parede: string; // cor da parede de névoa
};

const n = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z).normalize();

export const PRESETS: Record<Preset, Pal> = {
  aurora: {
    top: "#6f78c8",
    mid: "#e99ab4",
    hor: "#ffbe92",
    sunCol: "#ffd6a6",
    sunDir: n(-0.7, 0.26, -0.66),
    fog: "#e6a9a6",
    fogNear: 70,
    fogFar: 340,
    sunLight: "#ffc293",
    sunI: 3.0,
    hemiSky: "#f2b3c9",
    hemiGround: "#6b5266",
    hemiI: 1.05,
    rim: "#a9a3ee",
    rimI: 0.9,
    env: 0.6,
    janela: 1.4,
    agua: "#66a3a3",
    nuvem: ["#b9a9e2", "#f7b4c6", "#ffe0c8"],
    estrelas: 0,
    parede: "#cdb0bd",
  },
  dia: {
    top: "#4a86d6",
    mid: "#8fbfea",
    hor: "#d9ebf2",
    sunCol: "#fff3da",
    sunDir: n(-0.55, 0.62, -0.56),
    fog: "#cfe0ea",
    fogNear: 90,
    fogFar: 420,
    sunLight: "#fff0d8",
    sunI: 3.1,
    hemiSky: "#cfe4ff",
    hemiGround: "#7a8a5c",
    hemiI: 1.15,
    rim: "#ffffff",
    rimI: 0.35,
    env: 0.7,
    janela: 0,
    agua: "#4f9db0",
    nuvem: ["#c3cfe8", "#f4f6fb", "#ffffff"],
    estrelas: 0,
    parede: "#b2bcb4",
  },
  noite: {
    top: "#050920",
    mid: "#111c44",
    hor: "#2a3768",
    sunCol: "#c9d6ff",
    sunDir: n(0.45, 0.45, -0.77),
    fog: "#18203e",
    fogNear: 40,
    fogFar: 280,
    sunLight: "#7f95e8",
    sunI: 1.0,
    hemiSky: "#3a4778",
    hemiGround: "#0d1020",
    hemiI: 0.6,
    rim: "#6f86ff",
    rimI: 0.55,
    env: 0.35,
    janela: 2.4,
    agua: "#1d3550",
    nuvem: ["#151c3c", "#2c3a6a", "#5e72ad"],
    estrelas: 1,
    parede: "#6f7c98",
  },
  dourado: {
    top: "#5a82d2",
    mid: "#ffc489",
    hor: "#ffa65a",
    sunCol: "#ffd28a",
    sunDir: n(-0.7, 0.18, -0.66),
    fog: "#f2b98a",
    fogNear: 80,
    fogFar: 380,
    sunLight: "#ffb064",
    sunI: 3.6,
    hemiSky: "#ffd2a8",
    hemiGround: "#6b5a4a",
    hemiI: 1.0,
    rim: "#ffd9a0",
    rimI: 0.6,
    env: 0.65,
    janela: 0.3,
    agua: "#6aa7a8",
    nuvem: ["#d6a3b8", "#ffc39b", "#fff0c8"],
    estrelas: 0,
    parede: "#e8c0a0",
  },
};
