import * as THREE from 'three';
let r, cena, cam;
export async function preparar({ largura, altura }) {
  r = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
  r.setSize(largura, altura); r.shadowMap.enabled = true; document.body.appendChild(r.domElement);
  cena = new THREE.Scene(); cena.background = new THREE.Color('#c9a878');
  cam = new THREE.PerspectiveCamera(35, largura / altura, 0.1, 100); cam.position.set(0, 1.6, 6); cam.lookAt(0, 1, 0);
  const sol = new THREE.DirectionalLight('#ffd7a0', 2.5); sol.position.set(3, 6, 2); sol.castShadow = true; cena.add(sol);
  cena.add(new THREE.HemisphereLight('#bcd0ff', '#806040', 1));
  const b = new THREE.Mesh(new THREE.SphereGeometry(0.5, 48, 32), new THREE.MeshStandardMaterial({ color: '#f0d0b0', roughness: 0.9 }));
  b.position.y = 1.5; b.castShadow = true; cena.add(b);
  const chao = new THREE.Mesh(new THREE.PlaneGeometry(20, 20), new THREE.MeshStandardMaterial({ color: '#b09070' })); chao.rotation.x = -Math.PI / 2; chao.receiveShadow = true; cena.add(chao);
}
export function renderFrame(n) { r.render(cena, cam); }
