// Personagem 2D como recorte dentro do mundo 3D (como nos vídeos de referência):
// o desenho é feito num canvas a cada quadro, vira textura de um plano que gira só no eixo vertical pra olhar a câmera.
// Um segundo plano invisível, virado pro sol, projeta a silhueta no chão (sombra comprida e inteira).
import { THREE } from './base.js';

// unidade do desenho 2D: pés em y=0, cabeça perto de y=-1100; 1000 unidades = M metros
export class Recorte {
  constructor(cena, op = {}) {
    this.metros = op.metros ?? 1.55;          // altura em metros de 1000 unidades
    this.w = op.w ?? 1400; this.h = op.h ?? 1500; // área do desenho em unidades (centro embaixo)
    this.res = op.res ?? 1.0;                 // pixels por unidade
    this.estatico = !!op.estatico;
    this.cv = document.createElement('canvas');
    this.cv.width = Math.round(this.w * this.res); this.cv.height = Math.round(this.h * this.res);
    this.ctx = this.cv.getContext('2d');
    this.tex = new THREE.CanvasTexture(this.cv); this.tex.colorSpace = THREE.SRGBColorSpace; this.tex.anisotropy = 8;
    const k = this.metros / 1000;
    const geo = new THREE.PlaneGeometry(this.w * k, this.h * k); geo.translate(0, (this.h * k) / 2 - (op.base ?? 40) * k, 0);
    this.mat = new THREE.MeshBasicMaterial({ map: this.tex, alphaTest: 0.5, side: THREE.DoubleSide, toneMapped: true });
    this.mesh = new THREE.Mesh(geo, this.mat); this.mesh.renderOrder = 2;
    this.dmat = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: this.tex, alphaTest: 0.5, side: THREE.DoubleSide });
    this.sombra = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ colorWrite: false, depthWrite: false, transparent: true, opacity: 0 }));
    this.sombra.customDepthMaterial = this.dmat; this.sombra.castShadow = true;
    this.mesh.castShadow = false; this.mesh.receiveShadow = false;
    this.grupo = new THREE.Group(); this.grupo.add(this.mesh); this.grupo.add(this.sombra);
    cena.add(this.grupo);
    // mancha de contato no chão
    const bc = document.createElement('canvas'); bc.width = bc.height = 128; const bx = bc.getContext('2d');
    const g = bx.createRadialGradient(64, 64, 0, 64, 64, 64); g.addColorStop(0, 'rgba(0,0,0,0.55)'); g.addColorStop(1, 'rgba(0,0,0,0)'); bx.fillStyle = g; bx.fillRect(0, 0, 128, 128);
    this.blob = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(bc), transparent: true, depthWrite: false }));
    this.blob.rotation.x = -Math.PI / 2; this.blob.position.y = 0.01; this.blob.renderOrder = 1;
    cena.add(this.blob);
    this.cor = new THREE.Color('#ffffff');
  }
  // desenhar(ctx): em unidades do desenho, origem nos pés (centro), y pra cima negativo
  atualizar({ x = 0, y = 0, z = 0, cam, sol, desenhar, tom = '#ffffff', espelho = false, visivel = true, blob = 0.9, inclinaCam = 0 }) {
    this.grupo.visible = visivel; this.blob.visible = visivel && blob > 0;
    if (!visivel) return;
    if (desenhar && !(this.estatico && this.desenhado)) {
      const c = this.ctx;
      c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, this.cv.width, this.cv.height);
      c.setTransform(this.res * (espelho ? -1 : 1), 0, 0, this.res, this.cv.width / 2, this.cv.height - 40 * this.res);
      desenhar(c);
      this.tex.needsUpdate = true; this.desenhado = true;
    }
    this.mat.color.set(tom);
    this.grupo.position.set(x, y, z);
    // gira só em Y pra olhar a câmera (e inclina um pouco quando a câmera está bem alta, pra não achatar)
    const dx = cam.position.x - x, dz = cam.position.z - z;
    this.mesh.rotation.order = 'YXZ';
    this.mesh.rotation.y = Math.atan2(dx, dz);
    const alt = Math.atan2(cam.position.y - (y + 0.8), Math.hypot(dx, dz));
    this.mesh.rotation.x = -Math.max(0, alt) * inclinaCam;
    if (sol) { const sx = sol.position.x - sol.target.position.x, sz = sol.position.z - sol.target.position.z; this.sombra.rotation.y = Math.atan2(sx, sz); }
    this.blob.position.set(x, y + 0.012, z); this.blob.scale.set(0.75 * blob, 0.42 * blob, 1);
  }
}
