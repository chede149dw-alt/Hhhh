// Ficha do capacete VR 3D (5 ângulos). Uso: node gerar-capacete.js <raiz> <saida.jpg>
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const raiz = process.argv[2], saida = process.argv[3];
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  p.on('pageerror', (e) => console.error('ERRO', e.message)); p.on('console', (m) => console.log(m.text()));
  await p.goto('file://' + path.join(raiz, 'motor/palco.html'));
  for (const s of ['motor/vendor/three-r160.min.js', 'efeitos/capacete-3d.js']) await p.addScriptTag({ path: path.join(raiz, s) });
  await p.evaluate(() => document.fonts.load('900 98px Inter'));
  const b64 = await p.evaluate(() => {
    const c = document.getElementById('c'); c.width = 2400; c.height = 900; const g = c.getContext('2d');
    const gr = g.createLinearGradient(0, 0, 0, 900); gr.addColorStop(0, '#1A1E2C'); gr.addColorStop(1, '#0A0C14'); g.fillStyle = gr; g.fillRect(0, 0, 2400, 900);
    [[0, 0, 'FRENTE'], [0.75, 0.1, '3/4'], [1.57, 0, 'LADO'], [2.6, 0.15, 'TRÁS'], [-0.5, -0.35, 'DE CIMA']].forEach(([yaw, pitch, txt], i) => { CapaceteVR.desenhar(g, 240 + i * 480, 430, 520, { yaw, pitch }); g.font = '800 34px Inter'; g.fillStyle = '#BFD8FF'; g.textAlign = 'center'; g.fillText(txt, 240 + i * 480, 820); });
    return c.toDataURL('image/jpeg', 0.92).split(',')[1];
  });
  fs.writeFileSync(saida, Buffer.from(b64, 'base64')); await b.close();
})();
