import { THREE, criarPalco } from '../base.js';
import { criarArena } from '../arena.js';
import { Recorte } from '../recorte.js';
import { desenhar as desenharP, figurante, BRUTUS } from '../elenco.js';
let brutus;
let P, A, bode, plateia = [];
export async function preparar(o) {
  P = criarPalco(o);
  A = criarArena(P.cena);
  bode = new Recorte(P.cena, { metros: 1.5 });
  brutus = new Recorte(P.cena, { metros: 1.5, w: 1600, h: 1600 });
  let k = 0;
  for (let fila = 0; fila < 3; fila++) for (let i = 0; i < 26; i++) {
    const a = (i / 26) * Math.PI * 2 + fila * 0.12, r = A.raioPlateia(fila);
    const rc = new Recorte(P.cena, { metros: 1.5, res: 0.35, estatico: true });
    plateia.push({ rc, x: Math.sin(a) * r, z: Math.cos(a) * r, y: A.alturaPlateia(fila), sem: ++k });
  }
}
export function renderFrame(n) {
  const { cam } = P;
  if (n === 0) { cam.fov = 40; cam.position.set(2.5, 7.5, 9); cam.lookAt(0, 0.5, 0); }
  else { cam.fov = 32; cam.position.set(0.3, 1.25, 3.6); cam.lookAt(0, 1.0, 0); }
  cam.updateProjectionMatrix();
  A.atualizar(n / 30);
  const Pr = window.Protagonista;
  bode.atualizar({ x: 0, z: 0, cam, sol: A.sol, desenhar: (c) => Pr.desenhar(c, { cabeca: { ...Pr.EXPRESSOES.tedio }, borda: null }) });
  for (const p of plateia) p.rc.atualizar({ x: p.x, y: p.y, z: p.z, cam, sol: A.sol, blob: 0, desenhar: (c) => desenharP(c, figurante(p.sem)) });
  brutus.atualizar({ x: 1.3, z: -0.6, cam, sol: A.sol, desenhar: (c) => desenharP(c, { ...BRUTUS, vira: -0.5 }) });
  P.render({ quadro: n, abertura: n === 0 ? 0 : 0.004, foco: 3.6, maxDesfoque: 0.01 });
}
