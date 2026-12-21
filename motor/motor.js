// Núcleo: linha do tempo de planos, câmera, legenda e pós.
// O roteiro (JSON) chega por Motor.configurar(); os desenhos de cada plano ficam em window.PLANOS[id].
// Regras do ref aplicadas aqui:
//  - câmera NUNCA parada: deriva lenta automática (câmera na mão) por cima do movimento do plano;
//  - depois de cada corte a câmera "chega" um pouco deslocada e se acomoda (~0,4 s);
//  - tremida com decaimento nos impactos;
//  - legenda de 2–4 palavras trocando com fade de 2 quadros, palavra-chave em amarelo.
(function () {
  const E = window.Estilo, F = window.Efeitos, U = window.UI;
  const M = { fps: 30, planos: [], inicio: [], total: 0 };

  const ruido1 = (x) => { // ruído suave 1D
    const i = Math.floor(x), f = x - i, s = (n) => { const v = Math.sin(n * 127.1) * 43758.5453; return v - Math.floor(v); };
    const u = f * f * (3 - 2 * f);
    return s(i) * (1 - u) + s(i + 1) * u - 0.5;
  };

  // divide a fala em blocos de 2–4 palavras (como o ref), com tempo proporcional ao tamanho
  function blocosLegenda(fala, dur, inicio = 0.04) {
    if (!fala) return [];
    const pal = fala.split(/\s+/).filter(Boolean);
    const blocos = [];
    let i = 0;
    while (i < pal.length) {
      let n = pal.length - i <= 4 ? pal.length - i : 3;
      // não deixar 1 palavra sozinha no fim
      if (pal.length - i - n === 1) n = 2;
      // quebra em pontuação
      for (let k = 1; k < n; k++) if (/[.,!?:;…]$/.test(pal[i + k - 1]) && k >= 2) { n = k; break; }
      blocos.push(pal.slice(i, i + n).join(' '));
      i += n;
    }
    const pesos = blocos.map((b) => b.length + 6);
    const soma = pesos.reduce((s, v) => s + v, 0);
    let t = inicio;
    const util = Math.max(0.3, dur - inicio - 0.05);
    return blocos.map((b, k) => { const d = (util * pesos[k]) / soma; const o = { texto: b, t0: t, t1: t + d }; t += d; return o; });
  }

  M.configurar = (dados) => {
    M.fps = dados.fps || 30;
    M.planos = dados.planos.map((p) => ({ ...p, dur: Math.max(p.min ?? 0, (p.voz ?? 0) + (p.folga ?? 0.18), p.dur ?? 0) }));
    let t = 0;
    M.inicio = M.planos.map((p) => { const s = t; t += p.dur; return s; });
    M.total = Math.round(t * M.fps);
    M.planos.forEach((p) => { p.blocos = blocosLegenda(p.fala, p.voz ? p.voz + 0.05 : p.dur); });
    return { total: M.total, tempos: M.planos.map((p, i) => ({ id: p.id, inicio: M.inicio[i], dur: p.dur })) };
  };

  // câmera: {x,y} = ponto do mundo no centro da tela, zoom, rot (rad)
  function aplicarCamera(ctx, cam, tGlobal, tLocal, plano) {
    const chega = 1 - E.saida(E.clamp(tLocal / 0.45, 0, 1));
    const sem = M.planos.indexOf(plano) * 13.7;
    const deriva = plano.deriva ?? 1;
    const dx = ruido1(tGlobal * 0.35 + sem) * 22 * deriva + chega * (plano.chegaX ?? 26);
    const dy = ruido1(tGlobal * 0.3 + sem + 50) * 16 * deriva + chega * (plano.chegaY ?? -14);
    const dr = ruido1(tGlobal * 0.25 + sem + 90) * 0.006 * deriva;
    const dz = chega * 0.035;
    const tr = (plano._tremor || 0);
    const sx = tr ? ruido1(tGlobal * 38 + sem) * 60 * tr : 0, sy = tr ? ruido1(tGlobal * 41 + sem + 7) * 60 * tr : 0;
    const z = (cam.zoom ?? 1) * (1 + dz + 0.02 * deriva); // margem pra deriva não mostrar borda
    ctx.translate(540 + sx, 960 + sy);
    ctx.rotate((cam.rot ?? 0) + dr + (tr ? ruido1(tGlobal * 33) * 0.02 * tr : 0));
    ctx.scale(z, z);
    ctx.translate(-(cam.x ?? 540) - dx, -(cam.y ?? 960) - dy);
  }

  // passe de luz: escurece tudo com a cor ambiente (multiply) e abre poças de luz coloridas nas fontes;
  // depois soma um brilho suave nas fontes. L = { ambiente, fontes: [{x, y, r, cor, i, brilho}], neblina: [{y, h, cor, a}] } em coordenadas do mundo.
  M.luz = (ctx, L) => {
    const W = ctx.canvas.width, H = ctx.canvas.height;
    if (!M._luz || M._luz.width !== W) { M._luz = document.createElement('canvas'); M._luz.width = W; M._luz.height = H; }
    const x = M._luz.getContext('2d');
    x.setTransform(1, 0, 0, 1, 0, 0); x.globalCompositeOperation = 'source-over';
    x.fillStyle = L.ambiente ?? '#6a5a78'; x.fillRect(0, 0, W, H);
    x.setTransform(ctx.getTransform()); x.globalCompositeOperation = 'lighter';
    for (const f of L.fontes ?? []) {
      const g = x.createRadialGradient(f.x, f.y, 0, f.x, f.y, f.r);
      g.addColorStop(0, E.mistura(f.cor, f.cor, 0, f.i ?? 1)); g.addColorStop(0.5, E.mistura(f.cor, f.cor, 0, (f.i ?? 1) * 0.45)); g.addColorStop(1, E.mistura(f.cor, f.cor, 0, 0));
      x.fillStyle = g; x.fillRect(f.x - f.r, f.y - f.r, f.r * 2, f.r * 2);
    }
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalCompositeOperation = 'multiply'; ctx.drawImage(M._luz, 0, 0); ctx.restore();
    ctx.save(); ctx.globalCompositeOperation = 'lighter';
    for (const f of L.fontes ?? []) if (f.brilho) E.brilho(ctx, f.x, f.y, f.r * 0.6, f.cor, f.brilho);
    for (const n of L.neblina ?? []) {
      const g = ctx.createLinearGradient(0, n.y - n.h, 0, n.y + n.h);
      g.addColorStop(0, E.mistura(n.cor, n.cor, 0, 0)); g.addColorStop(0.5, E.mistura(n.cor, n.cor, 0, n.a ?? 0.2)); g.addColorStop(1, E.mistura(n.cor, n.cor, 0, 0));
      ctx.fillStyle = g; ctx.fillRect(-3000, n.y - n.h, 8000, n.h * 2);
    }
    ctx.restore();
  };

  M.renderFrame = (q) => {
    const c = document.getElementById('c'), ctx = c.getContext('2d');
    const tg = q / M.fps;
    let i = M.inicio.findIndex((s, k) => tg >= s && tg < s + M.planos[k].dur);
    if (i < 0) i = M.planos.length - 1;
    const plano = M.planos[i], t = tg - M.inicio[i], d = plano.dur;
    const def = window.PLANOS[plano.id];
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over'; ctx.filter = 'none';
    ctx.fillStyle = '#000'; ctx.fillRect(0, 0, 1080, 1920);
    const api = {
      t, d, u: t / d, q, f: Math.round(t * M.fps), tg, plano, E, F, U, P: window.Protagonista,
      // fala ativa neste instante (para mexer a boca de quem fala)
      falando: (margem = 0) => plano.voz && t > 0.05 && t < plano.voz + margem,
      // desenhar direto na tela (sem câmera): HUD, cartas, quadro de impacto
      tela: (fn) => { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); fn(ctx); ctx.restore(); },
      desfocado: (fn, px = 6, escuro = 0) => {
        if (!M._d) { M._d = [document.createElement('canvas'), document.createElement('canvas')]; M._d.forEach((k) => { k.width = 270; k.height = 480; }); }
        const [a, b] = M._d, xa = a.getContext('2d'), xb = b.getContext('2d');
        const T = ctx.getTransform();
        xa.setTransform(1, 0, 0, 1, 0, 0); xa.clearRect(0, 0, 270, 480);
        xa.setTransform(T.a / 4, T.b / 4, T.c / 4, T.d / 4, T.e / 4, T.f / 4);
        fn(xa);
        xb.setTransform(1, 0, 0, 1, 0, 0); xb.clearRect(0, 0, 270, 480); xb.filter = `blur(${px}px)`; xb.drawImage(a, 0, 0); xb.filter = 'none';
        ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.imageSmoothingQuality = 'high'; ctx.drawImage(b, 0, 0, 1080, 1920);
        if (escuro) { ctx.fillStyle = `rgba(6,3,12,${escuro})`; ctx.fillRect(0, 0, 1080, 1920); }
        ctx.restore();
      },
      chave: (pares, tt = t, suav = E.suave) => { // [[t, v], [t, v]...] interpola valores numéricos ou objetos
        if (tt <= pares[0][0]) return pares[0][1];
        for (let k = 0; k < pares.length - 1; k++) {
          const [t0, v0] = pares[k], [t1, v1] = pares[k + 1];
          if (tt <= t1) {
            const u = suav((tt - t0) / (t1 - t0));
            if (typeof v0 === 'number') return E.lerp(v0, v1, u);
            const o = {}; for (const key in v0) o[key] = typeof v0[key] === 'number' ? E.lerp(v0[key], v1[key] ?? v0[key], u) : (u < 0.5 ? v0[key] : v1[key] ?? v0[key]);
            return o;
          }
        }
        return pares[pares.length - 1][1];
      },
    };
    plano._tremor = def.tremor ? def.tremor(t, api) : 0;
    const cam = def.camera ? def.camera(t, api) : {};
    ctx.save();
    aplicarCamera(ctx, cam, tg, t, plano);
    def.desenhar(ctx, t, api);
    if (def.luz) M.luz(ctx, def.luz(t, api));
    if (def.frente) def.frente(ctx, t, api); // primeiro plano (depois da luz, ex.: pedras desfocadas)
    ctx.restore();
    if (def.tela) api.tela((x) => def.tela(x, t, api));
    // pós
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    F.vinheta(ctx, plano.vinheta ?? 0.5);
    F.grao(ctx, q, 0.05);
    // legenda
    if (!plano.semLegenda) {
      const b = plano.blocos.find((k) => t >= k.t0 && t < k.t1) || (t >= (plano.blocos.at(-1)?.t1 ?? 0) && t < d ? plano.blocos.at(-1) : null);
      if (b) {
        const a = E.clamp((t - b.t0) * M.fps / 2, 0, 1);
        U.legenda(ctx, b.texto, plano.destaque || [], a, plano.yLegenda ?? 1000);
      }
    }
    // flash de corte opcional (ref usa em viradas)
    if (plano.flashEntrada && t < 0.12) { ctx.fillStyle = `rgba(255,255,255,${1 - t / 0.12})`; ctx.fillRect(0, 0, 1080, 1920); }
  };

  window.Motor = M;
  window.renderFrame = (q) => M.renderFrame(q);
})();
