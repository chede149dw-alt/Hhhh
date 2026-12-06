// Comparativo do Davi: 2D atual · 2D redesenhado · 3D (protótipo). Uso: node gerar-comparativo.js <raiz> <saida.jpg>
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const raiz = process.argv[2], saida = process.argv[3];
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  p.on('pageerror', (e) => console.error('ERRO', e.message)); p.on('console', (m) => console.log(m.text()));
  await p.goto('file://' + path.join(raiz, 'motor/palco.html'));
  for (const s of ['motor/personagem-base.js', 'personagens/nova/cores.js', 'personagens/nova/equipamento.js', 'personagens/nova/davi/davi.js', 'personagens/nova/davi/davi-jogo.js', 'motor/vendor/three-r160.min.js', 'personagens/nova/davi/davi-3d.js']) await p.addScriptTag({ path: path.join(raiz, s) });
  await p.evaluate(() => document.fonts.load('900 98px Inter'));
  const b64 = await p.evaluate(() => {
    const T = THREE, W = 2600, H = 1700, c = document.getElementById('c'); c.width = W; c.height = H; const g = c.getContext('2d');
    const gr = g.createLinearGradient(0, 0, 0, H); gr.addColorStop(0, '#2A1C18'); gr.addColorStop(1, '#120C0A'); g.fillStyle = gr; g.fillRect(0, 0, W, H);
    // ---------- 3D: cena de estúdio quente (luz de tocha) ----------
    const can = document.createElement('canvas'), rd = new T.WebGLRenderer({ canvas: can, antialias: true, alpha: true, preserveDrawingBuffer: true });
    rd.setSize(700, 1100, false); rd.setPixelRatio(1); rd.outputColorSpace = T.SRGBColorSpace; rd.shadowMap.enabled = true; rd.setClearColor(0, 0);
    const cena = new T.Scene(), cam = new T.PerspectiveCamera(24, 700 / 1100, 0.1, 50);
    const sol = new T.DirectionalLight(0xffc890, 2.6); sol.position.set(2.5, 4, 3); sol.castShadow = true; sol.shadow.mapSize.set(1024, 1024); cena.add(sol);
    const rim = new T.DirectionalLight(0x8ab8ff, 2.2); rim.position.set(-3, 2, -3); cena.add(rim);
    cena.add(new T.HemisphereLight(0xffe0c0, 0x3a2418, 1.0));
    const chao = new T.Mesh(new T.CircleGeometry(1.2, 48), new T.ShadowMaterial({ opacity: 0.45 })); chao.rotation.x = -Math.PI / 2; chao.receiveShadow = true; cena.add(chao);
    const d = Davi3D.criar(); cena.add(d.grupo);
    const foto = (yaw, pose, expr, o = {}) => { d.grupo.rotation.y = yaw; d.pose(pose); d.expressao(expr, o); const v = new T.Vector3(); d.grupo.updateMatrixWorld(true); d.juntas.rosto.getWorldPosition(v);
      const alvo = o.close ? [0, v.y - 0.02, 0] : [0, 0.95, 0], dist = o.close ? 2.3 : 5.6;
      cam.position.set(0, alvo[1] + (o.close ? 0.03 : 0.3), dist); cam.lookAt(...alvo); rd.render(cena, cam); const k = document.createElement('canvas'); k.width = 700; k.height = 1100; k.getContext('2d').drawImage(can, 0, 0); return k; };
    const P0 = { braco_d: 10, braco_e: 10, antebraco_d_x: -10, antebraco_e_x: -10 };
    // ---------- título e colunas ----------
    g.textAlign = 'center'; g.font = '900 64px Inter'; g.fillStyle = '#FFD27A'; g.fillText('DAVI · 3 CAMINHOS', W / 2, 90);
    const col = (x, titulo, sub) => { g.fillStyle = 'rgba(255,255,255,0.05)'; g.beginPath(); g.roundRect(x - 400, 130, 800, 1530, 30); g.fill(); g.font = '900 50px Inter'; g.fillStyle = '#FFFFFF'; g.fillText(titulo, x, 205); g.font = '700 28px Inter'; g.fillStyle = '#E8D2C0'; g.fillText(sub, x, 250); };
    col(450, '1 · 2D ATUAL', 'o boneco de hoje'); col(1300, '2 · 2D REDESENHADO', 'corpo mais comprido, rosto simples'); col(2150, '3 · 3D (NOVO)', 'formas arredondadas, luz de verdade');
    const A = (o = {}, vista = 'frente', pose = 'parado', ex = 'neutro') => ({ fabrica: 'criarDaviArcano', opcoes: o, vista, pose, registroPoses: 'DAVI_JOGO_POSES', expressao: ex });
    const V2 = { altura: 6.9, cabecaLargura: 0.8, olhos: { raio: 0.05, sep: 0.17, iris: 'carvao' }, sobrancelha: { esp: 0.035, tipo: 'reta' }, corpo: { ombro: 0.6, quadril: 0.22 } };
    for (const [x, o] of [[450, {}], [1300, V2]]) {
      window.desenharItem(g, A(o, 'frente'), x - 170, 1180, 820); window.desenharItem(g, A(o, 'tq'), x + 60, 1180, 820); window.desenharItem(g, A(o, 'perfil'), x + 260, 1180, 820);
      ['neutro', 'espanto', 'preocupado', 'determinado'].forEach((ex, i) => { const cx = x - 285 + i * 190; g.save(); g.beginPath(); g.roundRect(cx - 85, 1260, 170, 220, 20); g.clip(); g.fillStyle = '#3A2A24'; g.fillRect(cx - 85, 1260, 170, 220); const al = (o.altura || 5.7), Hh = 150 * al; window.desenharItem(g, A(o, 'frente', 'parado', ex), cx, 1268 + Hh * 1.063, Hh); g.restore(); g.font = '700 22px Inter'; g.fillStyle = '#E8D2C0'; g.fillText(ex, cx, 1515); });
    }
    // 3D: frente, 3/4, perfil + expressões
    const fr = foto(0, P0, 'neutro'), tq = foto(0.7, P0, 'neutro'), pf = foto(1.5, P0, 'neutro');
    g.save(); g.beginPath(); g.roundRect(1750, 130, 800, 1530, 30); g.clip(); [[fr, -235], [tq, 0], [pf, 235]].forEach(([k, dx]) => g.drawImage(k, 2150 + dx - 297, 340, 595, 935)); g.restore();
    ['neutro', 'espanto', 'preocupado', 'determinado'].forEach((ex, i) => { const cx = 2150 - 285 + i * 190, k = foto(0.15, P0, ex, { close: true }); g.save(); g.beginPath(); g.roundRect(cx - 85, 1260, 170, 220, 20); g.clip(); g.fillStyle = '#3A2A24'; g.fillRect(cx - 85, 1260, 170, 220); g.drawImage(k, cx - 140, 1260 - 120, 280, 440); g.restore(); g.font = '700 22px Inter'; g.fillStyle = '#E8D2C0'; g.fillText(ex, cx, 1515); });
    g.font = '700 26px Inter'; g.fillStyle = '#BFA898';
    [[450, 'cabeça grande, juntas aparecendo'], [1300, 'mesma técnica, proporção nova'], [2150, 'luz e sombra reais, gira em qualquer ângulo']].forEach(([x, t]) => g.fillText(t, x, 1600));
    return c.toDataURL('image/jpeg', 0.9).split(',')[1];
  });
  fs.writeFileSync(saida, Buffer.from(b64, 'base64')); await b.close();
})();
