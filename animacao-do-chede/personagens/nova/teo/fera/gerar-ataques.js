// Vídeo de teste da fera v3: respira, anda, corre e os 6 ataques, na arena do Fosso.
// Uso: node gerar-ataques.js <raiz> <saida.mp4>
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs'); const { execSync } = require('child_process');
const raiz = process.argv[2], saida = process.argv[3], FPS = 30;
(async () => {
  const pasta = fs.mkdtempSync(path.join(require('os').tmpdir(), 'fera-'));
  const b = await chromium.launch(); const p = await b.newPage();
  p.on('pageerror', (e) => console.error('ERRO', e.message)); p.on('console', (m) => console.log(m.text()));
  await p.goto('file://' + path.join(raiz, 'motor/palco.html'));
  for (const s of ['motor/cena.js', 'motor/cinema.js', 'motor/cena3d.js', 'motor/personagem-base.js', 'personagens/nova/cores.js', 'personagens/nova/equipamento.js', 'personagens/nova/teo/teo.js', 'personagens/nova/teo/teo-jogo.js', 'personagens/nova/teo/teo-lobisomem.js', 'personagens/nova/cacadores.js', 'personagens/nova/fosso.js', 'motor/vendor/three-r160.min.js', 'cenarios/valdor-3d.js', 'efeitos/valdor.js', 'efeitos/fera-golpes.js']) await p.addScriptTag({ path: path.join(raiz, s) });
  await p.evaluate(() => document.fonts.load('900 98px Inter'));
  const total = await p.evaluate(() => {
    const M = window.FERA_MOV, D = M.DUR;
    const SEQ = [
      ['RESPIRANDO', 'parada, juba e rabo vivos', 3.0, (t) => M.respira(t, 'frente'), 0],
      ['ANDANDO', 'pernas de lobo, ombros balançando', 3.4, (t) => M.anda(t), -1.8],
      ['CORRENDO', 'quase voando entre os passos', 2.8, (t) => M.corre(t), -3.4],
      ['GARRA', 'preparo lá em cima e corte na diagonal', D.garra + 0.4, (t) => M.garra(Math.min(1, t / D.garra), t), 0],
      ['GARRA DUPLA', 'as duas mãos em X', D.garraDupla + 0.4, (t) => M.garraDupla(Math.min(1, t / D.garraDupla), t), 0],
      ['BOTE', 'agacha, salta e cai com as garras', D.bote + 0.3, (t) => M.bote(Math.min(1, t / D.bote), t), -1.0],
      ['INVESTIDA', 'carga de ombro', D.investida + 0.3, (t) => M.investida(Math.min(1, t / D.investida), t), -1.2],
      ['RUGIDO', 'o grito que treme a arena', D.rugido + 0.3, (t) => M.rugido(Math.min(1, t / D.rugido), t), 0],
      ['PISÃO', 'bate no chão: onda de choque', D.pisao + 0.4, (t) => M.pisao(Math.min(1, t / D.pisao), t), 0],
      ['PRONTA PRA LUTA', '', 2.2, (t) => M.respira(t, 'tq'), 0],
    ];
    let acc = 0; for (const s of SEQ) { s.push(acc); acc += s[2]; }
    window.__SEQ = SEQ; window.__hist = { d: [], e: [] };
    return acc;
  });
  const N = Math.ceil(total * FPS);
  console.log('quadros:', N);
  for (let i0 = 0; i0 < N; i0 += 20) {
    const lote = await p.evaluate(([i0, n, FPS]) => {
      const out = [], SEQ = window.__SEQ, H = window.__hist;
      for (let i = i0; i < Math.min(n, i0 + 20); i++) {
        const t = i / FPS, s = SEQ.find((q) => t >= q[5] && t < q[5] + q[2]) || SEQ[SEQ.length - 1], tl = t - s[5];
        const c = document.createElement('canvas'); c.width = 1080; c.height = 1920; const g = c.getContext('2d');
        const r = s[3](tl), tr = r.tremor || 0;
        g.save(); if (tr) g.translate((Math.random() - 0.5) * 26 * tr, (Math.random() - 0.5) * 26 * tr);
        const cam = Cena3D.camera({ f: 1150, x: 0, y: 1.5, z: 6.6, cy: 960, nevoa: Valdor3D.nevoa(1, false, 'fosso') });
        Valdor3D.desenhar(g, cam, { t, mundo: 'fosso', publico: 0.6 + (tr ? 0.4 : 0) });
        const X = (s[4] + (r.dx || 0) * 0.31), Z = 10.8, q = cam.p(X, 0, Z), alt = 2.6 * q.s, y = q.y - (r.dy || 0) * 0.31 * q.s;
        const rig = window.desenharItem(g, { fabrica: 'criarTeoLobisomem', vista: r.vista, pose: r.pose, expressao: r.expressao }, q.x, y, alt);
        const fx = r.fx || {};
        for (const m of ['d', 'e']) { const pt = rig.pontoMundo('mao_' + m, [0, 0.75]); if ((fx.rastro || []).includes(m)) { H[m].push([pt.x, pt.y]); if (H[m].length > 8) H[m].shift(); FeraFx.rastro(g, H[m]); } else H[m] = []; }
        if (fx.vel) FeraFx.vel(g, q.x, y, fx.vel, alt, -1);
        if (fx.poeira) FeraFx.poeira(g, q.x, q.y, fx.poeira, alt);
        if (fx.onda) FeraFx.onda(g, q.x, q.y, fx.onda, alt);
        if (fx.rugido) { const b0 = rig.pontoMundo('cabeca', [0, -0.3]); FeraFx.rugido(g, b0.x, b0.y, fx.rugido, alt * 0.9, Math.PI); FeraFx.rugido(g, b0.x, b0.y, fx.rugido, alt * 0.9, 0); }
        if (fx.impacto) { const a = r.vista === 'perfil' ? rig.pontoMundo('mao_d', [0, 0.6]) : fx.onda !== undefined ? { x: q.x, y: q.y } : rig.pontoMundo('mao_d', [0, 0.7]); FeraFx.impacto(g, a.x, a.y, fx.impacto, alt); }
        Valdor3D.luz(g, cam, { t, mundo: 'fosso' });
        g.restore();
        // título
        g.save(); g.textAlign = 'center'; g.fillStyle = 'rgba(10,6,4,0.55)'; g.fillRect(0, 120, 1080, s[1] ? 190 : 130);
        g.font = '900 88px Inter'; g.fillStyle = '#FFD27A'; g.fillText(s[0], 540, 215); if (s[1]) { g.font = '700 40px Inter'; g.fillStyle = '#F2E2CC'; g.fillText(s[1], 540, 280); }
        g.restore();
        out.push(c.toDataURL('image/jpeg', 0.88).split(',')[1]);
      }
      return out;
    }, [i0, N, FPS]);
    lote.forEach((q, k) => fs.writeFileSync(path.join(pasta, String(i0 + k).padStart(5, '0') + '.jpg'), Buffer.from(q, 'base64')));
    if (i0 % 200 === 0) console.log('quadro', i0);
  }
  await b.close();
  execSync(`ffmpeg -loglevel error -y -framerate ${FPS} -i ${pasta}/%05d.jpg -c:v libx264 -pix_fmt yuv420p -crf 20 ${saida}`);
  fs.rmSync(pasta, { recursive: true, force: true });
  console.log('Pronto:', saida);
})();
