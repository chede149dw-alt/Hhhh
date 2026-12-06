// Pós-processamento "cinema" aplicado ao quadro inteiro (inspirado na referência referencias/videos/ref-cenario-01.mp4):
// cor quente de fim de tarde, brilho (bloom), vinheta, névoa clara e granulado.
// Uso: Cinema.aplicar(ctx, { t, quente: 0..1, bloom: 0..1, vinheta: 0..1, grao: 0..1 })
//      Cinema.desfocar(ctx, canvasOrigem, px) — desenha uma camada desfocada (profundidade de campo)
(function () {
  let grao = null, pequeno = null, pequeno2 = null;
  function texturaGrao() {
    if (grao) return grao;
    grao = document.createElement('canvas'); grao.width = 256; grao.height = 256;
    const g = grao.getContext('2d'), img = g.createImageData(256, 256);
    let s = 12345;
    for (let i = 0; i < img.data.length; i += 4) { s = (s * 1664525 + 1013904223) >>> 0; const v = 96 + (s >>> 24) % 64; img.data[i] = img.data[i + 1] = img.data[i + 2] = v; img.data[i + 3] = 255; }
    g.putImageData(img, 0, 0);
    return grao;
  }

  window.Cinema = {
    aplicar(ctx, o = {}) {
      const c = ctx.canvas, W = c.width, H = c.height, t = o.t || 0;
      ctx.save();
      ctx.setTransform(1, 0, 0, 1, 0, 0);
      // 1. bloom: cópia pequena, só os claros, desfocada, somada com "screen"
      const b = o.bloom === undefined ? 0.5 : o.bloom;
      if (b > 0) {
        if (!pequeno) { pequeno = document.createElement('canvas'); }
        pequeno.width = Math.round(W / 4); pequeno.height = Math.round(H / 4);
        const p = pequeno.getContext('2d');
        p.filter = 'brightness(1.25) contrast(2.2) saturate(1.2) blur(6px)';
        p.drawImage(c, 0, 0, pequeno.width, pequeno.height);
        ctx.globalCompositeOperation = 'screen'; ctx.globalAlpha = 0.32 * b;
        ctx.drawImage(pequeno, 0, 0, W, H);
      }
      // 2. cor quente (luz de cima à esquerda) e sombras um pouco frias
      const q = o.quente === undefined ? 0.6 : o.quente;
      if (q > 0) {
        ctx.globalAlpha = 1;
        ctx.globalCompositeOperation = 'soft-light';
        const g = ctx.createLinearGradient(0, 0, W * 0.6, H);
        g.addColorStop(0, `rgba(255,190,110,${0.55 * q})`);
        g.addColorStop(0.55, `rgba(255,214,170,${0.25 * q})`);
        g.addColorStop(1, `rgba(90,110,190,${0.35 * q})`);
        ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
        // vazamento de luz no canto do sol
        ctx.globalCompositeOperation = 'screen';
        const r = ctx.createRadialGradient(0, 0, 0, 0, 0, W * 0.9);
        r.addColorStop(0, `rgba(255,200,120,${0.22 * q})`); r.addColorStop(1, 'rgba(255,200,120,0)');
        ctx.fillStyle = r; ctx.fillRect(0, 0, W, H);
      }
      // 3. vinheta
      const v = o.vinheta === undefined ? 0.6 : o.vinheta;
      if (v > 0) {
        ctx.globalCompositeOperation = 'multiply'; ctx.globalAlpha = 1;
        const r = ctx.createRadialGradient(W / 2, H * 0.48, H * 0.28, W / 2, H * 0.5, H * 0.75);
        r.addColorStop(0, 'rgba(255,255,255,0)'); r.addColorStop(1, `rgba(60,40,70,${0.55 * v})`);
        ctx.fillStyle = r; ctx.fillRect(0, 0, W, H);
      }
      // 3b. estilo v2 (referências de batalha/3D): contraste e cor por cena, topo e base escurecidos
      const pal = o.paleta, kc = o.contraste === undefined ? 0.6 : o.contraste;
      if (kc > 0) {
        // curva em S: escurece as sombras e clareia os claros (overlay de cinza médio com a própria imagem)
        if (!pequeno2) pequeno2 = document.createElement('canvas');
        pequeno2.width = W; pequeno2.height = H; const p2 = pequeno2.getContext('2d'); p2.filter = `contrast(${1 + 0.12 * kc}) saturate(${1 + 0.14 * kc})`; p2.drawImage(c, 0, 0);
        ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 1; ctx.drawImage(pequeno2, 0, 0);
      }
      const TONS = { quente: ['255,170,90', '40,30,90'], frio: ['170,210,255', '20,30,70'], noite: ['150,180,255', '10,10,40'], fogo: ['255,150,70', '50,10,20'], neutro: ['255,235,210', '30,30,50'] };
      if (pal && TONS[pal]) {
        const [luz, sombra] = TONS[pal];
        ctx.globalCompositeOperation = 'soft-light'; ctx.globalAlpha = 1;
        const gl = ctx.createRadialGradient(W * (o.luzX === undefined ? 0.5 : o.luzX), H * (o.luzY === undefined ? 0.35 : o.luzY), 0, W / 2, H / 2, H * 0.8);
        gl.addColorStop(0, `rgba(${luz},0.45)`); gl.addColorStop(1, `rgba(${sombra},0.55)`); ctx.fillStyle = gl; ctx.fillRect(0, 0, W, H);
      }
      const tb = o.topoBase === undefined ? 0.5 : o.topoBase;
      if (tb > 0) {
        ctx.globalCompositeOperation = 'multiply'; ctx.globalAlpha = 1;
        const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, `rgba(20,14,30,${0.5 * tb})`); g.addColorStop(0.16, 'rgba(255,255,255,0)'); g.addColorStop(0.84, 'rgba(255,255,255,0)'); g.addColorStop(1, `rgba(20,14,30,${0.55 * tb})`);
        ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
      }
      // 4. granulado (muda a cada quadro)
      const gr = o.grao === undefined ? 0.5 : o.grao;
      if (gr > 0) {
        ctx.globalCompositeOperation = 'overlay'; ctx.globalAlpha = 0.12 * gr;
        const pat = ctx.createPattern(texturaGrao(), 'repeat');
        const k = Math.floor(t * 30);
        ctx.translate((k * 73) % 256, (k * 151) % 256);
        ctx.fillStyle = pat; ctx.fillRect(-256, -256, W + 512, H + 512);
      }
      ctx.restore();
    },
    // desenha uma camada inteira desfocada (profundidade de campo), barato: desfoca em 1/4 da resolução
    desfocar(ctx, origem, px, alpha = 1) {
      ctx.save(); ctx.globalAlpha = alpha; // respeita o zoom/giro atual do contexto
      if (px <= 0.3) { ctx.drawImage(origem, 0, 0); ctx.restore(); return; }
      const k = 0.25, a = document.createElement('canvas'); a.width = Math.ceil(origem.width * k); a.height = Math.ceil(origem.height * k);
      const g = a.getContext('2d'); g.filter = `blur(${px * k}px)`; g.drawImage(origem, 0, 0, a.width, a.height);
      ctx.imageSmoothingQuality = 'high'; ctx.drawImage(a, 0, 0, origem.width, origem.height);
      ctx.restore();
    },
    // primeiro plano desfocado (profundidade como nas referências): silhuetas escuras nas bordas da tela.
    // tipo: 'folhas' | 'pedras' | 'grade' | 'tochas'; o.lado: -1 esquerda, 1 direita, 0 os dois; o.forca 0..1; o.cor
    primeiroPlano(ctx, tipo, t = 0, o = {}) {
      const W = ctx.canvas.width, H = ctx.canvas.height, lados = o.lado ? [o.lado] : [-1, 1], cor = o.cor || 'rgba(12,10,14,0.92)', f = o.forca === undefined ? 1 : o.forca;
      this.desfocado(ctx, o.desfoque || 22, (g) => {
        g.fillStyle = cor;
        for (const ld of lados) {
          const x0 = ld < 0 ? 0 : W, dir = -ld;
          if (tipo === 'folhas') for (let i = 0; i < 7; i++) { const y = H * (0.55 + i * 0.07), a = (ld < 0 ? -0.5 : Math.PI + 0.5) + Math.sin(t * 0.8 + i) * 0.05, L = W * (0.32 + 0.06 * (i % 3)) * f; g.save(); g.translate(x0, y); g.rotate(a * dir * -1 + (ld < 0 ? 0 : 0)); g.beginPath(); g.moveTo(0, 0); for (let k = 0; k <= 10; k++) { const s2 = k / 10; g.lineTo(dir * L * s2, -Math.sin(s2 * Math.PI) * 60 - s2 * 40); } for (let k = 10; k >= 0; k--) { const s2 = k / 10; g.lineTo(dir * L * s2, Math.sin(s2 * Math.PI) * 30 - s2 * 40); } g.fill(); g.restore(); }
          if (tipo === 'pedras') { g.beginPath(); g.ellipse(x0, H * 0.98, W * 0.32 * f, H * 0.14 * f, 0, 0, Math.PI * 2); g.fill(); g.beginPath(); g.ellipse(x0 + dir * W * 0.12, H * 1.02, W * 0.22 * f, H * 0.1 * f, 0, 0, Math.PI * 2); g.fill(); }
          if (tipo === 'grade') { for (let i = 0; i < 3; i++) g.fillRect(ld < 0 ? i * 70 : W - (i + 1) * 70, 0, 26, H); g.fillRect(ld < 0 ? 0 : W * 0.7, H * 0.82, W * 0.3, 30); }
          if (tipo === 'tochas') { g.fillRect(ld < 0 ? 30 : W - 70, H * 0.3, 40, H); }
        }
      });
      if (tipo === 'tochas') for (const ld of lados) { const x = ld < 0 ? 50 : W - 50, y = H * 0.3, r = 260 + 30 * Math.sin(t * 9); ctx.save(); ctx.globalCompositeOperation = 'screen'; const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, 'rgba(255,200,120,0.6)'); g.addColorStop(1, 'rgba(255,140,60,0)'); ctx.fillStyle = g; ctx.fillRect(x - r, y - r, r * 2, r * 2); ctx.restore(); }
    },
    // rastro de movimento: desenha a camada (personagem já pintado) repetida para trás, transparente (golpes rápidos)
    eco(ctx, camada, dx, dy, n = 5) {
      ctx.save(); for (let i = n; i >= 1; i--) { ctx.globalAlpha = 0.28 * (1 - i / (n + 1)); ctx.drawImage(camada, -dx * i / n, -dy * i / n); } ctx.restore();
    },
    camada(W, H) { const c = document.createElement('canvas'); c.width = W; c.height = H; return c; },
    // desenha algo desfocado de forma barata: pinta numa camada de 1/4 da resolução, desfoca lá e amplia
    desfocado(ctx, px, desenhar, modo) {
      const W = ctx.canvas.width, H = ctx.canvas.height, k = 0.25;
      const a = document.createElement('canvas'); a.width = Math.ceil(W * k); a.height = Math.ceil(H * k);
      const g = a.getContext('2d'); g.scale(k, k); desenhar(g);
      const b = document.createElement('canvas'); b.width = a.width; b.height = a.height;
      const h = b.getContext('2d'); h.filter = `blur(${Math.max(0.5, px * k)}px)`; h.drawImage(a, 0, 0);
      ctx.save(); if (modo) ctx.globalCompositeOperation = modo; ctx.imageSmoothingQuality = 'high'; ctx.drawImage(b, 0, 0, W, H); ctx.restore();
    },
  };
})();
