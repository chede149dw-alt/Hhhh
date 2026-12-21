// Ficha 3D: bode (frente, 3/4, costas) + Brutus
import { THREE, criarPalco } from '../base.js';
import { criarBode, criarBrutus, EXPR } from '../boneco.js';
let P, bodes = [], bru;
export async function preparar(o) {
  P = criarPalco(o);
  const { cena, cam } = P;
  cena.background = new THREE.Color('#b99a72');
  const sol = new THREE.DirectionalLight('#ffd9a8', 2.6); sol.position.set(3, 5, 4); sol.castShadow = true; sol.shadow.mapSize.set(2048, 2048);
  Object.assign(sol.shadow.camera, { left: -4, right: 4, top: 4, bottom: -2 }); cena.add(sol);
  cena.add(new THREE.HemisphereLight('#b8c8ff', '#6a5040', 1.1));
  const chao = new THREE.Mesh(new THREE.PlaneGeometry(30, 30), new THREE.MeshStandardMaterial({ color: '#a08460', roughness: 1 })); chao.rotation.x = -Math.PI / 2; chao.receiveShadow = true; cena.add(chao);
  for (let i = 0; i < 3; i++) { const b = criarBode(); cena.add(b.raiz); bodes.push(b); }
  bru = criarBrutus(); cena.add(bru.raiz);
  cam.fov = 30; cam.aspect = o.largura / o.altura; cam.updateProjectionMatrix();
}
export function renderFrame(n) {
  const bolso = { ombroE: [-0.15, 0, 0.32], cotoveloE: 0.9, ombroD: [-0.15, 0, -0.32], cotoveloD: 0.9, punhoE: [0, 0, -0.3], punhoD: [0, 0, 0.3], maoE: 'bolso', maoD: 'bolso' };
  bodes[0].pose({ x: -1.3, ...bolso, rosto: EXPR.tedio });
  bodes[1].pose({ x: -0.3, giro: 0.7, ...bolso, rosto: EXPR.determinado });
  bodes[2].pose({ x: 0.7, giro: Math.PI, ...bolso, rosto: EXPR.tedio });
  bru.pose({ x: 1.85, giro: -0.3, ombroE: [-0.3, 0, 0.3], cotoveloE: 1.6, ombroD: [-0.6, 0, -0.25], cotoveloD: 1.8, maoE: 'punho', maoD: 'punho', rosto: EXPR.bravo });
  if (n === 1) { P.cam.position.set(-1.3, 1.25, 1.6); P.cam.lookAt(-1.3, 1.15, 0); P.cam.fov = 30; }
  else if (n === 2) { P.cam.position.set(-0.6, 1.0, 3.6); P.cam.lookAt(-0.3, 0.75, 0); P.cam.fov = 30; }
  else { P.cam.position.set(0.25, 1.1, 7.2); P.cam.lookAt(0.25, 0.85, 0); }
  P.cam.updateProjectionMatrix();
  P.render({ quadro: n, vinheta: 0.3 });
}
