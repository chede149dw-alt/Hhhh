// Teste 02: guilda → missão → risada → masmorra de lava → parede que abre o olho → guardião → sombra → golpe → silêncio → gancho.
(function () {
  const C = window.Cenarios, P = window.Protagonista, E = window.Estilo, F = window.Efeitos, U = window.UI;
  const K = window.Pedra, G = window.Guilda, N = window.Figurantes;
  const CAB = window.Protagonista.CENTRO_CABECA;
  const pe = (yCabeca, esc) => yCabeca - CAB * esc;

  // ---------- luzes ----------
  const LUZ_GUILDA = (extra = []) => ({ ambiente: '#5a4038', fontes: [{ x: 700, y: 300, r: 1300, cor: '#ffd9a0', i: 0.85 }, { x: 70, y: 560, r: 420, cor: '#ffb050', i: 0.7 }, { x: 1010, y: 560, r: 420, cor: '#ffb050', i: 0.7 }, ...extra] });
  const LUZ_CAVERNA = (extra = []) => ({ ambiente: '#3a2a4a', fontes: [{ x: -60, y: 700, r: 900, cor: '#ff8a3a', i: 0.9 }, { x: 1140, y: 700, r: 900, cor: '#ff8a3a', i: 0.9 }, { x: 540, y: 1250, r: 1100, cor: '#ffb070', i: 0.8 }, ...extra], neblina: [{ y: 1150, h: 200, cor: '#ff7a3a', a: 0.16 }] });
  const CABECA = { x: 540, y: 760, s: 0.82 }; // onde fica o guardião na caverna
  const olhoMundo = (lado) => [CABECA.x + lado * 275 * CABECA.s, CABECA.y - 40 * CABECA.s];

  // aventureiros da guilda (fila) com seus níveis
  const TURMA = [
    { tipo: 'arqueira', lv: 38, sem: 0 }, { tipo: 'cavaleiro', lv: 57, sem: 1 }, { tipo: 'mago', lv: 44, sem: 2 }, { tipo: 'ladino', lv: 61, sem: 3 }, { tipo: 'monge', lv: 49, sem: 4 },
  ];
  const turmaDeFrente = (ctx, t, a, expr, y = 1540, esc = 0.72, tags = true) => {
    TURMA.forEach((m, i) => {
      const x = 120 + i * 210, ri = expr === 'ri';
      N.desenhar(ctx, { ...m, x, y: y + (i % 2) * 40, escala: esc * (i % 2 ? 1.04 : 1), quadro: a.q + i * 7, expr, pulo: ri ? Math.abs(Math.sin(t * 9 + i)) * 14 : 0, bracos: ri && i % 2 ? [0, 0.6 + Math.sin(t * 9 + i) * 0.15] : expr === 'surpreso' ? [0.5, 0.5] : undefined, borda: '#ffcf8a', bordaForca: 0.35, bordaDir: [1, -1] });
      if (tags) U.etiqueta(ctx, x, y + (i % 2) * 40 - 1120 * esc, m.lv, '', 1.1);
    });
  };
  const andarCostas = (t, vel = 1.7) => {
    const f = t * Math.PI * 2 * vel;
    return {
      pernaE: { quadril: Math.max(0, Math.sin(f)) * 0.18, joelho: Math.max(0, Math.sin(f)) * 0.5 },
      pernaD: { quadril: Math.max(0, -Math.sin(f)) * 0.18, joelho: Math.max(0, -Math.sin(f)) * 0.5 },
      inclina: Math.sin(f) * 0.03, pulo: Math.abs(Math.cos(f)) * 10,
      bracoE: { ombro: 0.1 + Math.sin(f) * 0.08, cotovelo: 0.5, mao: 'bolso' }, bracoD: { ombro: 0.1 - Math.sin(f) * 0.08, cotovelo: 0.5, mao: 'bolso' },
    };
  };
  const papelMissao = (ctx) => G.papel(ctx, 0, 70, 110, 190, { texto: 'Lv ??', selo: '#2a1a1a', linhas: 3, giro: 0.08, cor: '#F7E7B8' });

  window.PLANOS = {
    // 1. close do mais fraco: tédio, etiqueta Lv 1, a guilda rindo desfocada atrás
    gancho: {
      camera: (t, a) => ({ x: 540, y: 960, zoom: a.chave([[0, 1.0], [a.d, 1.08]]) }),
      desenhar(ctx, t, a) {
        a.desfocado((x) => { G.salao(x, t, { destaque: 6 }); turmaDeFrente(x, t, a, 'ri', 1560, 0.8, false); }, 5, 0.1);
        const esc = 2.0, yc = 720;
        P.desenhar(ctx, { x: 540, y: pe(yc, esc), escala: esc, respira: t * 0.35, cabeca: { ...P.EXPRESSOES.tedio, piscar: P.piscar(a.f + 40), olharX: a.chave([[0, 0], [1.2, 0], [1.5, -0.6]]) }, borda: '#ffcf8a', bordaForca: 0.45, bordaDir: [1, -0.6] });
      },
      luz: () => LUZ_GUILDA([{ x: 540, y: 820, r: 1150, cor: '#ffffff', i: 0.75 }]),
      tela(ctx, t) { U.etiqueta(ctx, 540, 190, 1, '???', 2.0, E.clamp(t * 6, 0, 1)); },
    },

    // 2. plano geral do salão: veteranos de costas olhando o quadro, ele no meio, etiquetas de nível
    salao: {
      camera: (t, a) => ({ x: 540, y: a.chave([[0, 980], [a.d, 1020]]), zoom: a.chave([[0, 1.0], [a.d, 1.1]]) }),
      desenhar(ctx, t, a) {
        G.salao(ctx, t, { destaque: 6 });
        TURMA.forEach((m, i) => { const x = 110 + i * 215 + (i >= 2 ? 40 : 0); N.desenhar(ctx, { ...m, x, y: 1740 + (i % 2) * 30, escala: 0.66, costas: true, quadro: a.q + i * 5, borda: '#ffcf8a', bordaForca: 0.3, bordaDir: [1, -1] }); });
        P.desenhar(ctx, { x: 545, y: 1830, escala: 0.5, costas: true, borda: '#ffcf8a', bordaForca: 0.4, bordaDir: [1, -1], respira: t * 0.3 });
      },
      luz: () => LUZ_GUILDA(),
      tela(ctx, t, a) {
        // etiquetas acompanham a câmera aproximada (posições de tela calculadas na mão)
        const z = a.chave([[0, 1.0], [a.d, 1.1]]) * 1.02, cy = a.chave([[0, 980], [a.d, 1020]]);
        const scr = (x, y) => [540 + (x - 540) * z, 960 + (y - cy) * z];
        TURMA.forEach((m, i) => { const x = 110 + i * 215 + (i >= 2 ? 40 : 0); const [sx, sy] = scr(x, 1740 + (i % 2) * 30 - 790); U.etiqueta(ctx, sx, sy, m.lv, '', 1.15, E.clamp((t - 0.1 - i * 0.07) * 8, 0, 1)); });
        const [hx, hy] = scr(545, 1830 - 560); U.etiqueta(ctx, hx, hy, 1, '???', 1.3, E.clamp((t - 0.6) * 8, 0, 1));
        G.feixe(ctx, t, 900, -200, 300, 2400, 0.42, 0.14);
      },
    },

    // 3. a mão dele arranca o papel do quadro
    arranca: {
      camera: (t, a) => ({ x: a.chave([[0, 470], [a.d, 450]]), y: a.chave([[0, 790], [a.d, 820]]), zoom: a.chave([[0, 1.85], [0.9, 1.9], [1.0, 1.98], [a.d, 1.92]], t, E.saida) }),
      tremor: (t) => (t > 0.92 && t < 1.15 ? 0.12 : 0),
      desenhar(ctx, t, a) {
        const rasgou = t > 0.95;
        G.salao(ctx, t, { destaque: rasgou ? -1 : 6, arrancado: rasgou ? 6 : -1 });
        const ombro = a.chave([[0, 2.05], [0.55, 2.78], [0.95, 2.78], [1.25, 2.1]], t, E.suave);
        const cot = a.chave([[0, 0.9], [0.55, 0.33], [0.95, 0.33], [1.25, 0.7]]);
        P.desenhar(ctx, { x: 245, y: 1502, escala: 0.8, costas: true, inclina: a.chave([[0, 0], [0.55, -0.04], [1.0, 0.03]]), bracoD: { ombro, cotovelo: cot, mao: rasgou ? 'punho' : 'aberta' }, bracoE: { ombro: 0.1, cotovelo: 0.3, mao: 'bolso' }, segura: rasgou ? { D: papelMissao } : undefined, borda: '#ffcf8a', bordaForca: 0.4, bordaDir: [1, -1] });
        // lasquinhas de papel no rasgo
        F.detritos(ctx, t - 0.95, 492, 640, '#EFE0BF', 10, 300, 8, 9);
      },
      luz: () => LUZ_GUILDA([{ x: 480, y: 700, r: 500, cor: '#ffe8c0', i: 0.4 }, { x: 245, y: 800, r: 500, cor: '#ffffff', i: 0.45 }]),
    },

    // 4. carta da missão
    missao: {
      camera: (t, a) => ({ x: 540, y: 960, zoom: a.chave([[0, 1.0], [a.d, 1.05]]) }),
      desenhar(ctx, t, a) {
        a.desfocado((x) => G.salao(x, t, { arrancado: 6 }), 7, 0.45);
        P.desenhar(ctx, { x: 170, y: 2420, escala: 1.4, costas: true, borda: '#ffcf8a', bordaForca: 0.4, respira: t * 0.3 });
        F.poeira(ctx, t, 30, '#FFD9A0');
      },
      luz: () => LUZ_GUILDA(),
      tela(ctx, t) { U.cartaMissao(ctx, t - 0.05, 620, 600, 'Guardião\nde Pedra', '??'); },
    },

    // 5. a guilda inteira ri (de frente, apontando)
    risada: {
      camera: (t, a) => ({ x: 540, y: a.chave([[0, 1020], [a.d, 980]]), zoom: a.chave([[0, 1.25], [a.d, 1.35]]) }),
      desenhar(ctx, t, a) {
        a.desfocado((x) => G.salao(x, t, { arrancado: 6 }), 4, 0.15);
        turmaDeFrente(ctx, t, a, 'ri', 1640, 0.85, false);
      },
      luz: () => LUZ_GUILDA([{ x: 540, y: 1000, r: 900, cor: '#ffe3b8', i: 0.5 }]),
    },

    // 6. desce sozinho: caverna de lava, ele pequeno de costas andando
    desce: {
      camera: (t, a) => ({ x: 540, y: a.chave([[0, 880], [a.d, 1040]]), zoom: a.chave([[0, 0.95], [a.d, 1.12]]) }),
      desenhar(ctx, t, a) {
        K.caverna(ctx, t, {});
        const esc = 0.5 - t * 0.03;
        P.desenhar(ctx, { x: 540, y: 1620 - t * 40, escala: esc, costas: true, ...andarCostas(t), borda: '#FF9A3C', bordaForca: 0.55, bordaDir: [0, -1] });
        F.brasas(ctx, t, 40);
      },
      luz: () => LUZ_CAVERNA([{ x: 540, y: 1500, r: 400, cor: '#b070ff', i: 0.35 }]),
    },

    // 7. a parede: cabeça de pedra de olhos fechados, ele minúsculo
    parede: {
      camera: (t, a) => ({ x: 540, y: a.chave([[0, 1000], [a.d, 880]]), zoom: a.chave([[0, 0.95], [a.d, 1.1]]) }),
      desenhar(ctx, t, a) {
        K.caverna(ctx, t, {});
        K.guardiao(ctx, t, CABECA.x, CABECA.y, CABECA.s, { abre: 0, acorda: 0.05 });
        P.desenhar(ctx, { x: 540, y: 1640, escala: 0.42, costas: true, borda: '#FF9A3C', bordaForca: 0.6, bordaDir: [0, -1], respira: t * 0.4 });
        F.poeira(ctx, t, 30, '#FFB070');
      },
      luz: () => LUZ_CAVERNA(),
    },

    // 8. o olho abre (close extremo): racha brilhando, pálpebra de pedra sobe, lascas caem
    olho: {
      camera: (t, a) => { const [ox, oy] = olhoMundo(-1); return { x: ox + 10, y: oy + 20, zoom: a.chave([[0, 3.4], [0.85, 3.3], [1.3, 2.9], [a.d, 2.8]]) }; },
      tremor: (t) => (t > 0.9 ? Math.max(0, 0.8 - (t - 0.9) * 1.2) : t > 0.15 ? 0.05 : 0),
      desenhar(ctx, t, a) {
        K.caverna(ctx, t, {});
        const abre = a.chave([[0.9, 0], [1.3, 1]], t, E.saida);
        K.guardiao(ctx, t, CABECA.x, CABECA.y, CABECA.s, { abre, acorda: a.chave([[0.1, 0.05], [0.9, 0.7], [1.3, 1]]), olhar: [a.chave([[1.3, 0.4], [1.8, -0.2]]), 0.2] });
        const [ox, oy] = olhoMundo(-1);
        F.detritos(ctx, t - 0.92, ox, oy - 40, '#7a6862', 16, 380, 3, 12);
      },
      luz: () => LUZ_CAVERNA(),
    },

    // 9. revelação: câmera abre e sobe, cabeça se ergue e ruge, pedras caindo
    revela: {
      camera: (t, a) => ({ x: 540, y: a.chave([[0, 1180], [a.d, 930]]), zoom: a.chave([[0, 1.25], [a.d, 0.9]]) }),
      tremor: (t) => Math.max(0.06, 0.5 - t * 0.2),
      desenhar(ctx, t, a) {
        K.caverna(ctx, t, {});
        K.guardiao(ctx, t, CABECA.x, CABECA.y, CABECA.s, { abre: 1, acorda: 1, ergue: a.chave([[0, 0], [1.2, 1]]), boca: a.chave([[0.1, 0], [0.5, 1], [1.6, 0.8], [2.2, 0.2]]), bravo: 0.9, olhar: [0, 0.3] });
        for (let k = 0; k < 4; k++) F.detritos(ctx, (t + k * 0.5) % 1.8, 150 + k * 260, 260, '#5a4a46', 6, 120, 10 + k, 16);
        F.fumaca(ctx, t, 160, 1300, '#3a2a26', 8, 200, 3, 90);
        F.fumaca(ctx, t, 920, 1300, '#3a2a26', 8, 200, 7, 90);
        F.aura(ctx, t, 540, 1640, 330, 70, '#9D3BFF', 0.5);
        P.desenhar(ctx, { x: 540, y: 1640, escala: 0.42, costas: true, borda: '#FF9A3C', bordaForca: 0.6, bordaDir: [0, -1], respira: t * 0.4 });
        F.brasas(ctx, t, 30);
      },
      luz: (t, a) => LUZ_CAVERNA([{ x: 540, y: 1100, r: 700, cor: '#ff7a2a', i: a.chave([[0.1, 0], [0.5, 0.7], [2.2, 0.2]]) }]),
    },

    // 10. carta de nível
    level: {
      camera: (t, a) => ({ x: 540, y: 960, zoom: a.chave([[0, 1.0], [a.d, 1.06]]) }),
      desenhar(ctx, t, a) { a.desfocado((x) => { K.caverna(x, t, {}); K.guardiao(x, t, 540, 700, 1.3, { abre: 1, acorda: 1 }); }, 6, 0.1); F.brasas(ctx, t, 40); },
      luz: () => LUZ_CAVERNA(),
      tela(ctx, t) { U.cartaLevel(ctx, t, 540, 640, 80, { barra: 0.78 }); },
    },

    // 11. reação em 3 tempos, luz laranja do guardião
    reacao: {
      camera: (t, a) => ({ x: 540, y: a.chave([[0, 960], [1.0, 960], [1.4, 900]]), zoom: a.chave([[0, 1.0], [1.0, 1.0], [1.4, 1.13]], t, E.saida) }),
      desenhar(ctx, t, a) {
        a.desfocado((x) => { K.caverna(x, t, {}); K.guardiao(x, t, 540, 520, 1.2, { abre: 1, acorda: 1 }); }, 7, 0.15);
        F.brasas(ctx, t, 26);
        let cab;
        if (t < 0.35) cab = { ...P.EXPRESSOES.tedio, piscar: 0 };
        else if (t < 1.0) cab = { ...P.EXPRESSOES.olhaCima, olharY: -1, palpebra: 0.1 };
        else cab = { ...P.EXPRESSOES.sorrisoLado, olharX: 0.2, rot: a.chave([[1.0, 0], [1.25, 0.08]], t, E.saida) };
        const esc = 2.1, yc = 760;
        P.desenhar(ctx, { x: 540, y: pe(yc, esc), escala: esc, cabeca: cab, borda: '#FF9A3C', bordaForca: 0.6, bordaDir: [0, -1], respira: t * 0.4 });
      },
      luz: () => LUZ_CAVERNA([{ x: 540, y: 300, r: 1000, cor: '#ff9a4a', i: 0.4 }, { x: 540, y: 900, r: 950, cor: '#ffffff', i: 0.65 }]),
    },

    // 12. sombra no chão (luz da lava atrás dele) estica pra câmera e abre asas
    sombra: {
      camera: (t, a) => ({ x: 540, y: a.chave([[0, 1100], [a.d, 1150]]), zoom: a.chave([[0, 0.98], [a.d, 1.04]]) }),
      tremor: (t) => (t > 0.5 && t < 1.05 ? 0.1 : 0),
      desenhar(ctx, t, a) {
        K.caverna(ctx, t, { yH: 700, teto: -900 });
        const xPe = 520, yPe = 1080, esc = 0.8;
        const abre = a.chave([[0.45, 0], [1.15, 1]], t, E.estouro);
        const cresce = a.chave([[0, 0.0], [1.3, 1]], t, E.saida);
        const sy = 0.55 + 0.35 * cresce, k = 0.12, sx = 1 + 0.25 * cresce;
        F.silhueta(ctx, (x) => {
          x.save(); x.translate(xPe, yPe); x.transform(sx, 0, k, -sy, 0, 0);
          if (abre > 0.01) { F.asa(x, -110 * esc, -700 * esc, -1, abre, 1.05); F.asa(x, 110 * esc, -700 * esc, 1, abre, 1.05); }
          P.desenhar(x, { x: 0, y: 0, escala: esc, borda: null, bracoE: { ombro: 0.15, cotovelo: 0.2, mao: 'punho' }, bracoD: { ombro: 0.15, cotovelo: 0.2, mao: 'punho' } });
          x.restore();
        }, { cor: '#0E0418', borda: '#9548FF', brilho: 12, alpha: 0.95 });
        if (abre > 0.25) {
          const al = Math.min(1, (abre - 0.25) * 2), hy = CAB * esc;
          for (const lx of [-34, 34]) {
            const lxx = lx * esc * 1.3, ex = xPe + sx * lxx + k * hy, ey = yPe - sy * hy;
            ctx.save(); ctx.globalAlpha = al; ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = '#F2E0FF';
            ctx.beginPath(); ctx.ellipse(ex, ey, 24, 9, lx < 0 ? 0.35 : -0.35, 0, 7); ctx.fill(); ctx.restore();
          }
        }
        F.aura(ctx, t, xPe, yPe, 320, 120, '#9D3BFF', 0.3 + abre * 0.5);
        P.desenhar(ctx, {
          x: xPe, y: yPe, escala: esc, vira: 0.1, respira: t * 0.3,
          cabeca: { ...P.EXPRESSOES.determinado, olharY: 0.6, piscar: P.piscar(a.f, 5) },
          bracoE: { ombro: 0.15, cotovelo: 0.2, mao: 'punho' }, bracoD: { ombro: 0.15, cotovelo: 0.2, mao: 'punho' },
          borda: '#FF9A3C', bordaForca: 0.7, bordaDir: [0, -1],
        });
        F.poeira(ctx, t, 50, '#B06BFF');
      },
      luz: (t, a) => LUZ_CAVERNA([{ x: 520, y: 1600, r: 700, cor: '#9a5aff', i: 0.25 + a.chave([[0.45, 0], [1.1, 0.4]]) }, { x: 520, y: 620, r: 500, cor: '#ffffff', i: 0.45 }]),
    },

    // 13. a sombra se ergue gigante atrás dele, de frente pro guardião
    ergue: {
      camera: (t, a) => ({ x: 540, y: a.chave([[0, 1250], [a.d, 880]]), zoom: a.chave([[0, 1.0], [a.d, 0.9]]) }),
      tremor: (t) => Math.max(0, 0.3 - t * 0.12),
      desenhar(ctx, t, a) {
        K.caverna(ctx, t, {});
        K.guardiao(ctx, t, CABECA.x, CABECA.y - 120, CABECA.s * 0.95, { abre: 1, acorda: 0.8, ergue: 1, olhar: [0, 0.6] });
        const sobe = a.chave([[0, 520], [1.3, 0]], t, E.saida);
        const esc = 1.6, yp = 1700 + sobe;
        const abre = a.chave([[0.2, 0.3], [1.1, 1]], t, E.saida);
        F.silhueta(ctx, (x) => {
          F.asa(x, 540 - 190 * esc, yp - 660 * esc, -1, abre, 1.6); F.asa(x, 540 + 190 * esc, yp - 660 * esc, 1, abre, 1.6);
          P.desenhar(x, { x: 540, y: yp, escala: esc, costas: true, bracoE: { ombro: 0.5, cotovelo: 0.3, mao: 'aberta' }, bracoD: { ombro: 0.5, cotovelo: 0.3, mao: 'aberta' }, borda: null });
        }, { cor: '#14061F', borda: '#9D4DFF', brilho: 14, alpha: 0.92 });
        F.aura(ctx, t, 540, 1700, 520, 110, '#9D3BFF', 0.9);
        P.desenhar(ctx, { x: 540, y: 1700, escala: 0.6, costas: true, borda: '#C08BFF', bordaForca: 0.7, bordaDir: [0, -1] });
        F.circuloMagico(ctx, t, 540, 1700, 260);
        F.poeira(ctx, t, 70, '#B06BFF');
      },
      luz: () => LUZ_CAVERNA([{ x: 540, y: 1200, r: 900, cor: '#9a5aff', i: 0.5, brilho: 0.15 }]),
    },

    // 14. salto: de baixo, ele pula com o braço erguido, rastro roxo
    salto: {
      camera: (t, a) => { const y = 1500 - E.saida(Math.min(1, t / 0.6)) * 420; return { x: 560, y: y - 480 + a.chave([[0, 80], [a.d, 0]]), zoom: a.chave([[0, 1.1], [a.d, 1.25]]), rot: -0.05 }; },
      desenhar(ctx, t, a) {
        K.caverna(ctx, t, { yH: 1560, teto: -500 });
        const sobe = E.saida(Math.min(1, t / 0.6));
        const x = 560, y = 1500 - sobe * 420;
        F.aura(ctx, t, x, y, 900, 220, '#9D3BFF', 0.9);
        F.rastro(ctx, x, 1700, x, y - 300, '#B06BFF', 90, 0.6 * (1 - t));
        P.desenhar(ctx, {
          x, y, escala: 1.0, vira: 0.35, corpoVira: 0.25, inclina: -0.1,
          cabeca: { ...P.EXPRESSOES.bravo, olharY: -0.6, olharX: 0.3 },
          bracoD: { ombro: 3.0, cotovelo: 0.35, mao: 'aberta' }, bracoE: { ombro: -0.5, cotovelo: 0.9, mao: 'punho' },
          pernaE: { quadril: 0.25, joelho: 0.45 }, pernaD: { quadril: -0.15, joelho: 0.3 },
          borda: '#C08BFF', bordaForca: 0.8, bordaDir: [0, -1],
        });
        F.poeira(ctx, t, 60, '#B06BFF');
      },
      luz: (t) => { const y = 1500 - E.saida(Math.min(1, t / 0.6)) * 420; return LUZ_CAVERNA([{ x: 560, y: y - 400, r: 800, cor: '#9a5aff', i: 0.5 }, { x: 560, y: y - 600, r: 600, cor: '#ffffff', i: 0.4 }]); },
    },

    // 15. o golpe: corte em meia-lua, quadro de impacto, faíscas, barra de vida
    golpe: {
      camera: (t, a) => ({ x: 540, y: 820, zoom: a.chave([[0, 1.15], [0.28, 1.25], [0.34, 1.1], [a.d, 1.06]]) }),
      tremor: (t) => (t > 0.3 ? Math.max(0, 1 - (t - 0.3) / 0.7) : 0),
      desenhar(ctx, t, a) {
        K.caverna(ctx, t, {});
        K.guardiao(ctx, t, CABECA.x, CABECA.y, CABECA.s, { abre: 1, acorda: 1, ergue: 1, olhar: t > 0.3 ? [0, 0] : [Math.sin(t * 8) * 0.5, 0], boca: t > 0.3 ? 0.4 : 0 });
        if (t > 0.3) {
          ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.strokeStyle = '#B370FF'; ctx.lineWidth = 16; ctx.lineCap = 'round';
          ctx.globalAlpha = Math.max(0.4, 1 - (t - 0.3));
          ctx.beginPath(); ctx.moveTo(200, 300); ctx.lineTo(900, 1150); ctx.stroke(); ctx.lineWidth = 5; ctx.strokeStyle = '#fff'; ctx.stroke(); ctx.restore();
        }
        F.faiscas(ctx, t - 0.3, 540, 720, '#C58BFF', 40, 1100, 2);
        F.detritos(ctx, t - 0.3, 540, 720, '#6a5a56', 18, 900, 6, 20);
      },
      luz: () => LUZ_CAVERNA(),
      tela(ctx, t) {
        F.corte(ctx, (t - 0.1) / 0.18, 1150, 280, 980, Math.PI * 0.62, Math.PI * 0.5, 190);
        F.quadroImpacto(ctx, (t - 0.3) / 0.1, 540, 900, '#EBD6FF');
        if (t > 0.4) U.barraVida(ctx, t - 0.4, 540, 260, 1, 0, '-9999', { tempoDano: 0.3 });
      },
    },

    // 16. desmorona
    desmorona: {
      camera: (t, a) => ({ x: 540, y: a.chave([[0, 900], [a.d, 1000]]), zoom: a.chave([[0, 0.95], [a.d, 1.02]]) }),
      tremor: (t) => Math.max(0.05, 0.6 - t * 0.3),
      desenhar(ctx, t, a) {
        K.caverna(ctx, t, {});
        C.portaEscura(ctx, t, 540, 780, 0.95, 0, 0);
        K.guardiao(ctx, t, CABECA.x, CABECA.y, CABECA.s, { abre: 1, acorda: 1, ergue: 1, quebra: a.chave([[0.05, 0], [1.9, 1]], t, (u) => u) });
        F.fumaca(ctx, t, 300, 1300, '#4a3a34', 10, 300, 4, 120);
        F.fumaca(ctx, t, 800, 1300, '#4a3a34', 10, 300, 8, 120);
        F.aura(ctx, t, 540, 1640, 330, 70, '#9D3BFF', 0.6);
        P.desenhar(ctx, { x: 540, y: 1640, escala: 0.42, costas: true, borda: '#C08BFF', bordaForca: 0.6, bordaDir: [0, -1] });
        F.fumaca(ctx, t, 540, 1720, '#3a2c28', 12, 160, 11, 130);
      },
      luz: () => LUZ_CAVERNA(),
    },

    // 17. missão completa
    completa: {
      camera: (t, a) => ({ x: 540, y: 960, zoom: a.chave([[0, 1.0], [a.d, 1.12]]) }),
      desenhar(ctx, t, a) { a.desfocado((x) => { K.caverna(x, t, {}); C.portaEscura(x, t, 540, 780, 0.95, 0, 0); }, 7, 0.3); F.poeira(ctx, t, 90, '#FFD36B'); F.brasas(ctx, t, 50); for (let k = 0; k < 10; k++) F.estrela(ctx, 540 + Math.cos(k * 0.63 + t * 0.8) * (330 + k * 12), 660 + Math.sin(k * 0.63 + t * 0.8) * (260 + k * 8), 16 + (k % 3) * 8, 0.5 + 0.5 * Math.sin(t * 6 + k), t + k); },
      luz: () => LUZ_CAVERNA(),
      tela(ctx, t) { U.seloMissao(ctx, t, 540, 660, 'Missão\ncompleta', '+1.200 XP'); },
    },

    // 18. na guilda, silêncio: todo mundo de boca aberta
    silencio: {
      camera: (t, a) => ({ x: 540, y: 1000, zoom: a.chave([[0, 1.3], [a.d, 1.38]]) }),
      desenhar(ctx, t, a) {
        a.desfocado((x) => G.salao(x, t, { arrancado: 6 }), 4, 0.15);
        turmaDeFrente(ctx, t, a, 'surpreso', 1640, 0.85, false);
      },
      luz: () => LUZ_GUILDA([{ x: 540, y: 1000, r: 900, cor: '#ffe3b8', i: 0.45 }]),
    },

    // 19. gancho final: atrás da parede, olhos vermelhos acendendo
    final: {
      camera: (t, a) => ({ x: a.chave([[0, 560], [a.d, 600]]), y: 940, zoom: a.chave([[0, 1.0], [a.d, 1.12]]) }),
      desenhar(ctx, t, a) {
        K.caverna(ctx, t, {});
        C.portaEscura(ctx, t, 420, 820, 1.0, 11, a.chave([[0.5, 0], [2.6, 1]], t, (u) => u));
        F.detritos(ctx, 1.9, 300, 1400, '#5a4a46', 10, 10, 21, 30);
        const esc = 1.9, yc = 700;
        P.desenhar(ctx, {
          x: 800, y: pe(yc, esc), escala: esc, vira: -0.42, corpoVira: -0.5,
          cabeca: { ...P.EXPRESSOES.desconfiado, olharX: -1, piscar: P.piscar(a.f, 3) },
          borda: '#FF3A4A', bordaForca: a.chave([[0.6, 0.1], [2.6, 0.6]]), bordaDir: [-1, 0], respira: t * 0.3,
        });
      },
      luz: (t, a) => ({ ambiente: '#24182e', fontes: [{ x: 420, y: 820, r: 700, cor: '#ff3a4a', i: a.chave([[0.5, 0.1], [2.6, 0.6]]) }, { x: 1140, y: 700, r: 900, cor: '#ff8a3a', i: 0.6 }, { x: 800, y: 760, r: 900, cor: '#ffffff', i: 0.85 }] }),
    },
  };
})();
