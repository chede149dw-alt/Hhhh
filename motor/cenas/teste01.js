// Planos do teste de estilo 01. Cada plano: camera(t, api), desenhar(ctx, t, api), tela(ctx, t, api) opcional, tremor(t) opcional.
// Linguagem do ref aplicada: corte a cada ~2 s, câmera sempre andando, closes com reação em 3 tempos,
// cartas de jogo com "pop", quadro de impacto + faíscas + tremida, sombra viva com borda brilhante.
(function () {
  const C = window.Cenarios, P = window.Protagonista, E = window.Estilo, F = window.Efeitos, U = window.UI;
  const CAB = -844; // centro da cabeça em relação aos pés (escala 1)
  const pe = (yCabeca, esc) => yCabeca - CAB * esc; // y dos pés para a cabeça ficar em yCabeca

  // caminhada de costas (o ref anda "pra dentro" da cena erguendo as pernas e balançando o corpo)
  const andar = (t, vel = 1.7) => {
    const f = t * Math.PI * 2 * vel;
    return {
      pernaE: { quadril: Math.max(0, Math.sin(f)) * 0.18, joelho: Math.max(0, Math.sin(f)) * 0.5 },
      pernaD: { quadril: Math.max(0, -Math.sin(f)) * 0.18, joelho: Math.max(0, -Math.sin(f)) * 0.5 },
      inclina: Math.sin(f) * 0.03, pulo: Math.abs(Math.cos(f)) * 10,
      bracoE: { ombro: 0.1 + Math.sin(f) * 0.08, cotovelo: 0.5, mao: 'bolso' },
      bracoD: { ombro: 0.1 - Math.sin(f) * 0.08, cotovelo: 0.5, mao: 'bolso' },
    };
  };
  const estrelas = (ctx, t, n = 14, sem = 1) => {
    for (let i = 0; i < n; i++) {
      const r = (Math.sin(i * 12.9 + sem) * 43758.5) % 1, rr = Math.abs(r);
      const lado = i % 2 ? -1 : 1;
      const x = 540 + lado * (300 + rr * 260), y = 120 + ((i * 137) % 1700);
      F.estrela(ctx, x, y, 14 + rr * 22, 0.6 + 0.4 * Math.sin(t * 2 + i), rr);
    }
  };

  window.PLANOS = {
    // 1. Gancho: close com cara de tédio, etiqueta Lv 1, aura fraca
    gancho: {
      camera: (t, a) => ({ x: 540, y: 960, zoom: a.chave([[0, 1.0], [a.d, 1.09]]) }),
      desenhar(ctx, t, a) {
        a.desfocado((x) => C.salao(x, t), 5, 0.35);
        estrelas(ctx, t);
        F.aura(ctx, t, 540, 1980, 1450, 330, '#9D3BFF', 0.75);
        F.poeira(ctx, t, 50);
        const esc = 2.0, yc = 700;
        P.desenhar(ctx, {
          x: 540, y: pe(yc, esc), escala: esc, respira: t * 0.35,
          cabeca: { ...P.EXPRESSOES.tedio, piscar: P.piscar(a.f + 40), olharX: a.chave([[0, 0], [1.2, 0], [1.5, -0.5]]), rot: Math.sin(t * 0.8) * 0.02 },
          borda: '#C08BFF', bordaForca: 0.6,
        });
        U.etiqueta(ctx, 540, yc - 450, 1, '???', 2.1);
      },
    },

    // 2. Corredor: plano geral, ele pequeno de costas andando pra dentro da masmorra
    corredor: {
      camera: (t, a) => ({ x: 540, y: a.chave([[0, 900], [a.d, 1060]]), zoom: a.chave([[0, 1.0], [a.d, 1.16]]) }),
      desenhar(ctx, t, a) {
        C.salao(ctx, t);
        const esc = 0.5 - t * 0.025;
        P.desenhar(ctx, { x: 540, y: 1560 - t * 28, escala: esc, costas: true, ...andar(t), borda: '#C08BFF', bordaForca: 0.5, bordaDir: [0, -1] });
        F.poeira(ctx, t, 40);
      },
    },

    // 3. Carta de missão com "pop" por cima da cena desfocada; ele de costas no canto
    missao: {
      camera: (t, a) => ({ x: 540, y: 960, zoom: a.chave([[0, 1.0], [a.d, 1.05]]) }),
      desenhar(ctx, t, a) {
        a.desfocado((x) => C.salao(x, t), 7, 0.5);
        F.poeira(ctx, t, 40);
        P.desenhar(ctx, { x: 170, y: 2420, escala: 1.4, costas: true, borda: '#C08BFF', bordaForca: 0.5, respira: t * 0.3 });
        U.cartaMissao(ctx, t - 0.05, 620, 600, 'Guardião\nde Pedra', '??');
      },
    },

    // 4. A parede abre o olho: rachadura brilhando cresce, olho abre, lascas caem, tremida
    olho: {
      camera: (t, a) => ({ x: 350, y: a.chave([[0, 860], [1.6, 840]]), zoom: a.chave([[0, 2.6], [0.9, 2.5], [1.4, 2.15], [a.d, 2.05]]) }),
      tremor: (t) => (t > 0.95 ? Math.max(0, 0.9 - (t - 0.95) * 1.4) : t > 0.1 ? 0.06 : 0),
      desenhar(ctx, t, a) {
        C.salao(ctx, t, { tochas: [[30, 760], [1050, 760]] });
        const abre = a.chave([[0.95, 0], [1.35, 1]], t, E.saida);
        C.guardiao(ctx, t, 540, 900, 1, { abre, acorda: a.chave([[0, 0], [0.9, 0.25], [1.3, 1]]), olhar: Math.sin(t * 3) * 10 });
        if (abre < 0.6) F.rachadura(ctx, a.chave([[0.1, 0], [0.9, 1]], t, E.saida), 350, 840, 300, '#FF8A2A', 4, 7);
        F.detritos(ctx, t - 0.95, 350, 800, '#5B5168', 14, 520, 3, 14);
        F.fumaca(ctx, t, 350, 930, '#2A2233', 6, 80, 2, 40);
      },
    },

    // 5. Revelação: rosto gigante de pedra na parede, ele minúsculo na frente. Câmera sobe e abre.
    revela: {
      camera: (t, a) => ({ x: 540, y: a.chave([[0, 1240], [a.d, 930]]), zoom: a.chave([[0, 1.2], [a.d, 0.92]]) }),
      tremor: (t) => Math.max(0.05, 0.35 - t * 0.15),
      desenhar(ctx, t, a) {
        C.salao(ctx, t, { tochas: [[60, 900], [1020, 900]] });
        C.guardiao(ctx, t, 540, 700, 1.05, { abre: 1, acorda: a.chave([[0, 0.6], [1.2, 1]]), olhar: Math.sin(t * 1.5) * 18 });
        for (let k = 0; k < 3; k++) F.detritos(ctx, ((t + k * 0.6) % 1.8), 200 + k * 330, 180, '#4C4358', 6, 120, 10 + k, 16);
        F.fumaca(ctx, t, 140, 1300, '#2A2233', 8, 220, 3, 90);
        F.fumaca(ctx, t, 940, 1300, '#2A2233', 8, 220, 7, 90);
        F.aura(ctx, t, 540, 1640, 330, 70, '#9D3BFF', 0.55);
        P.desenhar(ctx, { x: 540, y: 1640, escala: 0.42, costas: true, borda: '#FF9A3C', bordaForca: 0.6, bordaDir: [0, -1], respira: t * 0.4 });
        F.brasas(ctx, t, 30);
      },
    },

    // 6. Carta de level com barra enchendo, olhos do guardião desfocados atrás
    level: {
      camera: (t, a) => ({ x: 540, y: 960, zoom: a.chave([[0, 1.0], [a.d, 1.06]]) }),
      desenhar(ctx, t, a) {
        a.desfocado((x) => { C.salao(x, t); C.guardiao(x, t, 540, 760, 1.5, { abre: 1, acorda: 1 }); }, 6, 0.35);
        F.brasas(ctx, t, 40);
        U.cartaLevel(ctx, t, 540, 640, 80, { barra: 0.78 });
      },
    },

    // 7. Reação em 3 tempos: olhos sobem → cabeça inclina e meio sorriso → câmera aproxima
    reacao: {
      camera: (t, a) => ({ x: 540, y: a.chave([[0, 960], [1.0, 960], [1.4, 900]]), zoom: a.chave([[0, 1.0], [1.0, 1.0], [1.4, 1.13]], t, E.saida) }),
      desenhar(ctx, t, a) {
        a.desfocado((x) => { C.salao(x, t); C.guardiao(x, t, 540, 600, 1.2, { abre: 1, acorda: 1 }); }, 7, 0.45);
        F.brasas(ctx, t, 26);
        let cab;
        if (t < 0.35) cab = { ...P.EXPRESSOES.tedio, piscar: 0 };
        else if (t < 1.0) cab = { ...P.EXPRESSOES.olhaCima, olharY: -1, palpebra: 0.1 };
        else cab = { ...P.EXPRESSOES.sorrisoLado, olharX: 0.2, rot: a.chave([[1.0, 0], [1.25, 0.08]], t, E.saida) };
        const esc = 2.1, yc = 760;
        P.desenhar(ctx, { x: 540, y: pe(yc, esc), escala: esc, cabeca: cab, borda: '#FF9A3C', bordaForca: 0.55, bordaDir: [-1, 0], respira: t * 0.4 });
        // luz quente do guardião batendo de frente
        ctx.save(); ctx.globalCompositeOperation = 'soft-light'; const gq = ctx.createLinearGradient(0, -200, 0, 1400); gq.addColorStop(0, 'rgba(255,150,70,0.28)'); gq.addColorStop(1, 'rgba(255,150,70,0)'); ctx.fillStyle = gq; ctx.fillRect(-300, -300, 1700, 2600); ctx.restore();
      },
    },

    // 8. A sombra deitada no chão (luz da tocha atrás dele) estica e abre asas, olhos acendem nela
    sombra: {
      camera: (t, a) => ({ x: a.chave([[0, 560], [a.d, 600]]), y: a.chave([[0, 1040], [a.d, 1110]]), zoom: a.chave([[0, 0.96], [a.d, 1.03]]) }),
      tremor: (t) => (t > 0.55 && t < 1.1 ? 0.1 : 0),
      desenhar(ctx, t, a) {
        C.parede(ctx, -500, -500, 1580, 620, { sem: 9 });
        C.chao(ctx, 620, 2600, 540);
        C.tocha(ctx, 170, 330, t, 1.2);
        E.brilho(ctx, 170, 330, 520, '#9D4DFF', 0.35);
        C.nevoa(ctx, t, 660);
        const xPe = 420, yPe = 1090, esc = 0.86;
        const abre = a.chave([[0.45, 0], [1.15, 1]], t, E.estouro);
        const cresce = a.chave([[0, 0.0], [1.3, 1]], t, E.saida);
        const sy = 0.52 + 0.3 * cresce, k = -0.42 - 0.12 * cresce, sx = 1 + 0.25 * cresce;
        F.silhueta(ctx, (x) => {
          x.save(); x.translate(xPe, yPe); x.transform(sx, 0, k, -sy, 0, 0);
          if (abre > 0.01) { F.asa(x, -110 * esc, -700 * esc, -1, abre, 1.05); F.asa(x, 110 * esc, -700 * esc, 1, abre, 1.05); }
          P.desenhar(x, { x: 0, y: 0, escala: esc, vira: 0.25, borda: null, bracoE: { ombro: 0.15, cotovelo: 0.2, mao: 'punho' }, bracoD: { ombro: 0.15, cotovelo: 0.2, mao: 'punho' } });
          x.restore();
        }, { cor: '#0E0418', borda: '#9548FF', brilho: 12, alpha: 0.95 });
        // olhos na cabeça da sombra
        if (abre > 0.25) {
          const al = Math.min(1, (abre - 0.25) * 2), hy = -844 * esc * 1.0;
          for (const lx of [-34, 34]) {
            const lxx = lx * esc * 1.3, ex = xPe + sx * lxx + k * hy, ey = yPe - sy * hy;
            ctx.save(); ctx.globalAlpha = al; ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = '#F2E0FF';
            ctx.beginPath(); ctx.ellipse(ex, ey, 24, 9, lx < 0 ? 0.35 : -0.35, 0, 7); ctx.fill(); ctx.restore();
            E.brilho(ctx, ex, ey, 80, '#B370FF', 0.9 * al);
          }
        }
        F.poeira(ctx, t, 60, '#B06BFF');
        F.aura(ctx, t, xPe, yPe, 320, 120, '#9D3BFF', 0.3 + abre * 0.5);
        P.desenhar(ctx, {
          x: xPe, y: yPe, escala: esc, vira: 0.25, corpoVira: 0.2, respira: t * 0.3,
          cabeca: { ...P.EXPRESSOES.determinado, olharX: 0.6, olharY: 0.5, piscar: P.piscar(a.f, 5) },
          bracoE: { ombro: 0.15, cotovelo: 0.2, mao: 'punho' }, bracoD: { ombro: 0.15, cotovelo: 0.2, mao: 'punho' },
          borda: '#B27BFF', bordaForca: 0.65, bordaDir: [-1, -0.3],
        });
      },
    },

    // 9. A sombra se levanta atrás dele, gigante, com asas e olhos brilhando
    ergue: {
      camera: (t, a) => ({ x: 540, y: a.chave([[0, 1250], [a.d, 880]]), zoom: a.chave([[0, 1.0], [a.d, 0.9]]) }),
      tremor: (t) => Math.max(0, 0.3 - t * 0.12),
      desenhar(ctx, t, a) {
        C.salao(ctx, t, { tochas: [[60, 900], [1020, 900]] });
        C.guardiao(ctx, t, 540, 640, 1.0, { abre: 1, acorda: 0.7 });
        ctx.save(); ctx.fillStyle = 'rgba(20,5,40,0.35)'; ctx.fillRect(-500, -500, 2100, 3000); ctx.restore();
        const sobe = a.chave([[0, 520], [1.3, 0]], t, E.saida);
        const esc = 1.6, yp = 1700 + sobe;
        const abre = a.chave([[0.2, 0.3], [1.1, 1]], t, E.saida);
        F.silhueta(ctx, (x) => {
          P.desenhar(x, { x: 540, y: yp, escala: esc, cabeca: { ...P.EXPRESSOES.bravo }, bracoE: { ombro: 0.5, cotovelo: 0.3, mao: 'aberta' }, bracoD: { ombro: 0.5, cotovelo: 0.3, mao: 'aberta' }, borda: null });
          F.asa(x, 540 - 200 * esc, yp - 640 * esc, -1, abre, 1.5); F.asa(x, 540 + 200 * esc, yp - 640 * esc, 1, abre, 1.5);
        }, { cor: '#14061F', borda: '#9D4DFF', brilho: 14 });
        // olhos da sombra
        const yc = yp + CAB * esc;
        for (const lx of [-33, 33]) {
          const ex = 540 + lx * 1.3 * esc, ey = yc + 14 * 1.3 * esc;
          ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = '#E9D2FF';
          ctx.beginPath(); ctx.ellipse(ex, ey, 22, 9, lx < 0 ? 0.3 : -0.3, 0, 7); ctx.fill(); ctx.restore();
          E.brilho(ctx, ex, ey, 90, '#B370FF', 0.8);
        }
        F.aura(ctx, t, 540, 1700, 520, 110, '#9D3BFF', 0.9);
        P.desenhar(ctx, { x: 540, y: 1700, escala: 0.6, costas: true, borda: '#C08BFF', bordaForca: 0.7, bordaDir: [0, -1] });
        F.circuloMagico(ctx, t, 540, 1700, 260);
        F.poeira(ctx, t, 70, '#B06BFF');
      },
    },

    // 10. O golpe: corte de sombra em arco, quadro de impacto, faíscas, tremida e barra de vida caindo
    golpe: {
      camera: (t, a) => ({ x: 540, y: 800, zoom: a.chave([[0, 1.25], [0.34, 1.35], [0.4, 1.2], [a.d, 1.15]]) }),
      tremor: (t) => (t > 0.36 ? Math.max(0, 1 - (t - 0.36) / 0.7) : 0),
      desenhar(ctx, t, a) {
        C.salao(ctx, t);
        C.guardiao(ctx, t, 540, 760, 1.0, { abre: 1, acorda: 1, olhar: t > 0.36 ? 0 : Math.sin(t * 8) * 20 });
        // cicatriz brilhando no rosto depois do golpe
        if (t > 0.36) {
          ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.strokeStyle = '#B370FF'; ctx.lineWidth = 16; ctx.lineCap = 'round';
          ctx.globalAlpha = Math.max(0.4, 1 - (t - 0.36));
          ctx.beginPath(); ctx.moveTo(190, 420); ctx.lineTo(880, 1100); ctx.stroke(); ctx.lineWidth = 5; ctx.strokeStyle = '#fff'; ctx.stroke(); ctx.restore();
        }
        F.faiscas(ctx, t - 0.36, 540, 760, '#C58BFF', 40, 1100, 2);
        F.detritos(ctx, t - 0.36, 540, 760, '#5B5168', 18, 900, 6, 20);
      },
      tela(ctx, t, a) {
        F.corte(ctx, (t - 0.16) / 0.18, 1150, 280, 980, Math.PI * 0.62, Math.PI * 0.5, 190);
        F.quadroImpacto(ctx, (t - 0.36) / 0.1, 540, 900, '#EBD6FF');
        if (t > 0.45) U.barraVida(ctx, t - 0.45, 540, 260, 1, 0, '-9999', { tempoDano: 0.35 });
      },
    },

    // 11. Desmorona: placas se soltam e caem, fumaça sobe, ele pequeno no meio da poeira
    desmorona: {
      camera: (t, a) => ({ x: 540, y: a.chave([[0, 900], [a.d, 1000]]), zoom: a.chave([[0, 0.95], [a.d, 1.02]]) }),
      tremor: (t) => Math.max(0.05, 0.6 - t * 0.3),
      desenhar(ctx, t, a) {
        C.salao(ctx, t, { tochas: [[60, 900], [1020, 900]] });
        C.portaEscura(ctx, t, 540, 760, 0.95, 0, 0);
        C.guardiao(ctx, t, 540, 720, 1.05, { abre: 1, acorda: 1, quebra: a.chave([[0.05, 0], [1.9, 1]], t, (u) => u) });
        F.fumaca(ctx, t, 300, 1300, '#3A3043', 10, 300, 4, 120);
        F.fumaca(ctx, t, 800, 1300, '#3A3043', 10, 300, 8, 120);
        F.aura(ctx, t, 540, 1640, 330, 70, '#9D3BFF', 0.6);
        P.desenhar(ctx, { x: 540, y: 1640, escala: 0.42, costas: true, borda: '#C08BFF', bordaForca: 0.6, bordaDir: [0, -1] });
        F.fumaca(ctx, t, 540, 1720, '#2C2433', 12, 160, 11, 130);
      },
    },

    // 12. Selo "Missão completa" com brilho dourado
    completa: {
      camera: (t, a) => ({ x: 540, y: 960, zoom: a.chave([[0, 1.0], [a.d, 1.05]]) }),
      desenhar(ctx, t, a) {
        a.desfocado((x) => { C.salao(x, t); C.portaEscura(x, t, 540, 760, 0.95, 0, 0); }, 7, 0.5);
        F.poeira(ctx, t, 70, '#FFD36B');
        U.seloMissao(ctx, t, 540, 660, 'Missão\ncompleta', '+1.200 XP');
      },
    },

    // 13. Gancho final: ele de 3/4 olhando a porta escura; olhos vermelhos acendem lá dentro
    final: {
      camera: (t, a) => ({ x: a.chave([[0, 560], [a.d, 600]]), y: 940, zoom: a.chave([[0, 1.0], [a.d, 1.12]]) }),
      desenhar(ctx, t, a) {
        C.salao(ctx, t, { tochas: [[60, 900], [1020, 900]] });
        C.portaEscura(ctx, t, 420, 820, 1.0, 11, a.chave([[0.5, 0], [2.6, 1]], t, (u) => u));
        // entulho
        F.detritos(ctx, 1.9, 300, 1400, '#4C4358', 10, 10, 21, 30);
        ctx.save(); ctx.fillStyle = 'rgba(5,2,10,0.3)'; ctx.fillRect(-500, -500, 2100, 3000); ctx.restore();
        const esc = 1.9, yc = 700;
        P.desenhar(ctx, {
          x: 800, y: pe(yc, esc), escala: esc, vira: -0.42, corpoVira: -0.5,
          cabeca: { ...P.EXPRESSOES.desconfiado, olharX: -1, piscar: P.piscar(a.f, 3) },
          borda: '#FF3A4A', bordaForca: a.chave([[0.6, 0], [2.6, 0.55]]), bordaDir: [-1, 0], respira: t * 0.3,
        });
      },
    },
  };
})();
