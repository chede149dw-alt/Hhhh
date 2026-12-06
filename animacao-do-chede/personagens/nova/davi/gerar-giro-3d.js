// Clipe curto do Davi 3D: gira, anda e troca de expressão. Uso: node gerar-giro-3d.js <raiz> <pasta_quadros>
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const raiz = process.argv[2], pasta = process.argv[3]; fs.mkdirSync(pasta, { recursive: true });
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  p.on('pageerror', (e) => console.error('ERRO', e.message));
  await p.goto('file://' + path.join(raiz, 'motor/palco.html'));
  for (const s of ['motor/vendor/three-r160.min.js', 'personagens/nova/davi/davi-3d.js']) await p.addScriptTag({ path: path.join(raiz, s) });
  await p.evaluate(() => {
    const T = THREE, W = 720, H = 1280, can = document.createElement('canvas');
    const rd = new T.WebGLRenderer({ canvas: can, antialias: true, preserveDrawingBuffer: true }); rd.setSize(W, H, false); rd.outputColorSpace = T.SRGBColorSpace; rd.shadowMap.enabled = true;
    const cena = new T.Scene(); cena.background = new T.Color(0x2a1c18); cena.fog = new T.Fog(0x2a1c18, 6, 14);
    const cam = new T.PerspectiveCamera(26, W / H, 0.1, 50);
    const sol = new T.DirectionalLight(0xffc890, 2.6); sol.position.set(2.5, 4, 3); sol.castShadow = true; sol.shadow.mapSize.set(1024, 1024); cena.add(sol);
    const rim = new T.DirectionalLight(0x8ab8ff, 2.2); rim.position.set(-3, 2, -3); cena.add(rim); cena.add(new T.HemisphereLight(0xffe0c0, 0x3a2418, 1.0));
    const chao = new T.Mesh(new T.CircleGeometry(6, 64), new T.MeshToonMaterial({ color: 0x4a3226 })); chao.rotation.x = -Math.PI / 2; chao.receiveShadow = true; cena.add(chao);
    const d = Davi3D.criar(); cena.add(d.grupo); d.grupo.traverse((m) => { if (m.isMesh) m.castShadow = true; });
    const ease = (x) => x < 0 ? 0 : x > 1 ? 1 : x * x * (3 - 2 * x), lerp = (a, b, k) => a + (b - a) * k, v = new T.Vector3();
    window.quadro = (t) => {
      const pis = ((t % 2.3) < 0.12) ? 1 : 0;
      if (t < 3) { // giro completo parado
        d.grupo.rotation.y = (t / 3) * Math.PI * 2; d.grupo.position.set(0, 0, 0);
        d.pose({ braco_d: 8, braco_e: 8, antebraco_d_x: -8, antebraco_e_x: -8, _aba: 2 * Math.sin(t * 3) }); d.expressao('feliz', { pisca: pis });
        cam.position.set(0, 1.25, 5.2); cam.lookAt(0, 0.92, 0);
      } else if (t < 6) { // andando, câmera acompanha de lado
        const u = t - 3; d.grupo.rotation.y = 0.55; d.grupo.position.set(Math.sin(0.55) * u * 0.9, 0, Math.cos(0.55) * u * 0.9); d.anda(u); d.expressao('determinado', { pisca: pis });
        cam.position.set(d.grupo.position.x + 2.6, 1.2, d.grupo.position.z + 3.6); cam.lookAt(d.grupo.position.x, 0.95, d.grupo.position.z);
      } else { // close: troca de expressões e fala
        const u = t - 6, ex = ['neutro', 'espanto', 'preocupado', 'determinado', 'feliz'][Math.min(4, Math.floor(u / 0.9))];
        d.grupo.position.set(0, 0, 0); d.grupo.rotation.y = 0.25 + 0.05 * Math.sin(u); d.pose({ braco_d: 8, braco_e: 8, antebraco_d_x: -8, antebraco_e_x: -8, cabeca: 4 * Math.sin(u * 2), cabeca_x: ex === 'preocupado' ? 6 : 0 });
        const fala = ex === 'neutro' || ex === 'determinado' ? Math.max(0, Math.sin(u * 14)) * 0.8 : 0;
        d.expressao(ex, { pisca: pis, fala, olhar: ex === 'preocupado' ? [-0.008, -0.004] : [0, 0] });
        d.grupo.updateMatrixWorld(true); d.juntas.rosto.getWorldPosition(v);
        const k = ease(u / 0.8), dist = lerp(3.2, 1.9, k); cam.position.set(v.x + dist * 0.18, v.y + 0.02, v.z + dist); cam.lookAt(v.x, v.y - lerp(0.25, 0.05, k), v.z);
      }
      rd.render(cena, cam); return can.toDataURL('image/jpeg', 0.92).split(',')[1];
    };
  });
  const N = 30 * 10.5;
  for (let i = 0; i < N; i++) { const b64 = await p.evaluate((t) => window.quadro(t), i / 30); fs.writeFileSync(path.join(pasta, String(i).padStart(4, '0') + '.jpg'), Buffer.from(b64, 'base64')); }
  await b.close();
})();
