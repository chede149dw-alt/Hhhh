// Prévia do cenário da cidade de Valdor de dia (Parte 6). Uso: node gerar-cidade.js <raiz> <saida.jpg>
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const raiz = process.argv[2], saida = process.argv[3];
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }); const p = await b.newPage();
  p.on('pageerror', (e) => console.error('ERRO', e.message)); p.on('console', (m) => console.log(m.text()));
  await p.goto('file://' + path.join(raiz, 'motor/palco.html'));
  for (const s of ['motor/cena.js', 'motor/cinema.js', 'motor/cena3d.js', 'motor/personagem-base.js', 'personagens/nova/cores.js', 'personagens/nova/equipamento.js', 'personagens/nova/davi/davi.js', 'personagens/nova/davi/davi-jogo.js', 'personagens/nova/teo/teo.js', 'personagens/nova/teo/teo-jogo.js', 'personagens/nova/teo/teo-fera.js', 'personagens/nova/teo/teo-lobisomem.js', 'personagens/nova/cacadores.js', 'personagens/nova/fosso.js', 'motor/vendor/three-r160.min.js', 'cenarios/valdor-3d.js', 'efeitos/valdor.js']) await p.addScriptTag({ path: path.join(raiz, s) });
  await p.evaluate(() => document.fonts.load('900 98px Inter'));
  const b64 = await p.evaluate(() => {
    const V = Valdor3D;
    const quadro = (camO, chars = []) => {
      const c = document.createElement('canvas'); c.width = 1080; c.height = 1920; const g = c.getContext('2d');
      const cam = Cena3D.camera({ f: 1150, x: 0, y: 1.6, z: 0, cy: 860, nevoa: V.nevoa(0, true, 'cidade'), ...camO });
      V.desenhar(g, cam, { t: 2, dia: true, mundo: 'cidade' });
      for (const [item, X, Z, alt] of chars) Cena3D.personagem(g, cam, item, X, Z, alt);
      V.luz(g, cam, { t: 2, dia: true, mundo: 'cidade' });
      return c;
    };
    const davi = { fabrica: 'criarDaviJogo', vista: 'costas', pose: 'parado', registroPoses: 'DAVI_JOGO_POSES' };
    const pub = (v, vista = 'tq') => ({ fabrica: 'criarPublico', opcoes: { variante: v }, vista, pose: 'parado' });
    const Q = [
      [quadro({}, [[pub(4), -1.6, 9, 1.8], [pub(6, 'frente'), 2.0, 14, 1.8], [davi, 0.2, 4.5, 1.75]]), '1. Rua principal'],
      [quadro({ x: 1.2, y: 1.6, z: 3, yaw: -0.5, f: 950 }), '2. Feira e cartazes'],
      [quadro({ x: 1.0, y: 1.6, z: 30, yaw: 1.5708, f: 900, cy: 760 }), '3. O beco e o bueiro'],
      [quadro({ x: 0.5, y: 0.6, z: -4, cy: 1150, yaw: -0.05, f: 1000 }), '4. Câmera baixa'],
    ];
    const S = document.getElementById('c'); S.width = 2400; S.height = 1250; const s = S.getContext('2d');
    s.fillStyle = '#16202E'; s.fillRect(0, 0, 2400, 1250);
    s.font = '900 60px Inter'; s.fillStyle = '#FFD27A'; s.textAlign = 'left'; s.fillText('VALDOR · CIDADE DE DIA (PARTE 6)', 40, 80);
    s.font = '700 28px Inter'; s.fillStyle = '#DCE6F4'; s.fillText('Rua de pedra, casas enxaimel, feira, bandeirinhas, cartazes do homem-fera e o beco com o bueiro · proposta', 40, 122);
    Q.forEach(([c, txt], i) => { const x = 40 + i * 590, y = 150, w = 560, h = 996; s.drawImage(c, x, y, w, h); s.strokeStyle = 'rgba(255,210,120,0.7)'; s.lineWidth = 3; s.strokeRect(x, y, w, h); s.font = '800 28px Inter'; s.fillStyle = '#FFFFFF'; s.textAlign = 'center'; s.fillText(txt, x + w / 2, y + h + 44); });
    window.__q = Q.map(([c]) => c.toDataURL('image/jpeg', 0.9).split(',')[1]);
    return S.toDataURL('image/jpeg', 0.9).split(',')[1];
  });
  fs.writeFileSync(saida, Buffer.from(b64, 'base64'));
  const qs = await p.evaluate(() => window.__q); qs.forEach((q, i) => fs.writeFileSync(saida.replace('.jpg', `-${i + 1}.jpg`), Buffer.from(q, 'base64')));
  await b.close();
})();
