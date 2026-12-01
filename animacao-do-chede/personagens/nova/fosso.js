// VALDOR · Parte 6: personagens novos.
//   criarMae        — a mãe do Davi (vida real): coque, cardigã vinho, óculos. Opções: capacete (o capacete de VR na mão
//                     esquerda) e nota (a nota fiscal de R$ 8.430 na mão direita).
//   criarAnunciador — o locutor do Fosso (dentro do jogo): cartola com faixa dourada, casaco roxo, ombreiras douradas e
//                     um megafone de cristal na mão direita. Opção: brilho (0..1) acende o cristal quando ele fala.
//   criarPublico    — jogadores na arquibancada do Fosso (variante 0..7), sem armas. Usa os caçadores da noite + cores novas.
// Carregar depois de: personagem-base.js, nova/cores.js, nova/equipamento.js, nova/cacadores.js.
(function () {
  Object.assign(Estilo.base, {
    vinhoMae: '#8A3B4A', vinhoMaeEsc: '#5E2632', blusaMae: '#E8DCC8', calcaMae: '#3E4A62',
    roxoAnunciador: '#5A2E8A', roxoAnunciadorEsc: '#3A1E5C', pretoCartola: '#1E1A24',
    azulPublico: '#3A5A9A', azulPublicoEsc: '#26406E', mostardaPublico: '#B8902E', mostardaPublicoEsc: '#86661E',
    verdePublico: '#4E7A3A', verdePublicoEsc: '#34562A', laranjaPublico: '#C0602E', laranjaPublicoEsc: '#8A4220',
  });
  const P = (fn) => { const p = new Path2D(); fn(p); return p; };
  const T = (n) => Estilo.tom(n);
  const fixo = (b, s, l) => ({ base: b, sombra: s, luz: l || b });
  const poses = () => Object.fromEntries(Object.entries(window.POSES_PADRAO).map(([k, v]) => [k, v.angulos]));
  const parte = (def, n) => def.partes.find((q) => q.nome === n);
  function naCabeca(def, fn) {
    const p = parte(def, 'cabeca'); if (!p) return;
    const orig = p.desenhar, r = def.opcoes.cabecaLargura / 2, vista = def.vista;
    p.desenhar = (pc, ...resto) => { orig(pc, ...resto); fn(pc, r, vista); };
  }
  function naMao(def, mao, nome, desenho, frente = false) {
    const m = parte(def, 'mao_' + mao); if (!m) return;
    def.partes.push({ nome, pai: 'mao_' + mao, pivo: [0, 0.1], z: frente ? m.z + 0.004 : m.z - 0.004, desenhar: desenho });
  }

  // ---------------- Mãe ----------------
  window.MAE_OPCOES = {
    nome: 'Mãe do Davi', altura: 5.6, cabecaLargura: 0.9, pele: 'pele4', fatorContorno: 1.35,
    olhos: { raio: 0.064, sep: 0.19, iris: 'irisCastanho', cilios: true }, sobrancelha: { esp: 0.05, tipo: 'arqueada' },
    cabelo: { estilo: 'coque', cor: 'cabNoite', volume: 1.05, prendedor: 'couro' },
    corpo: { ombro: 0.52, quadril: 0.24 },
    top: { tipo: 'cardiga', cor: 'vinhoMae', corInterna: 'blusaMae' },
    calca: { tipo: 'reta', cor: 'calcaMae' },
    calcado: { tipo: 'sapatilha', cor: 'carvao', acento: 'vinhoMaeEsc' },
  };
  window.criarMae = (o = {}, vista = 'frente') => {
    const { capacete, nota, ...resto } = o;
    const def = window.criarPersonagem({ ...window.MAE_OPCOES, ...resto, poses: poses() }, vista);
    // óculos de armação fina
    naCabeca(def, (pc, r, v) => {
      if (v === 'costas') return;
      const dx = v === 'tq' ? 0.07 : v === 'perfil' ? 0.14 : 0, k = v === 'perfil' ? 0.55 : v === 'tq' ? 0.88 : 1, sep = 0.19 * k, y = -0.34;
      const lentes = P((q) => { for (const s of v === 'perfil' ? [1] : [-1, 1]) { q.moveTo(dx + s * sep + 0.1 * k, y); q.ellipse(dx + s * sep, y, 0.1 * k, 0.075, 0, 0, Math.PI * 2); } if (v !== 'perfil') { q.moveTo(dx - sep + 0.1 * k, y - 0.01); q.quadraticCurveTo(dx, y - 0.05, dx + sep - 0.1 * k, y - 0.01); } });
      pc.preencher(lentes, 'rgba(200,225,255,0.12)'); pc.linha(lentes, pc.interno * 1.3, '#3A2A2E');
    });
    // brincos de argola dourada
    naCabeca(def, (pc, r, v) => {
      if (v === 'costas') return;
      const lados = v === 'perfil' ? [-0.04] : v === 'tq' ? [-r * 0.98] : [-r * 1.0, r * 1.0];
      for (const x of lados) pc.linha(P((q) => q.arc(x, -0.13, 0.04, 0, Math.PI * 2)), pc.interno * 1.4, '#E2B44A');
    });
    if (capacete) naMao(def, 'e', 'capacete', (pc) => {
      // capacete de realidade virtual em 3D (efeitos/capacete-3d.js), segurado pela borda de baixo
      const im = window.CapaceteVR && window.CapaceteVR.imagem({ yaw: -0.55, pitch: 0.12, rolo: 0.15, luz: 0.6 });
      if (im) { pc.ctx.save(); pc.ctx.drawImage(im, -0.62, -0.05, 1.24, 1.24); pc.ctx.restore(); return; }
      pc.ctx.save(); pc.ctx.rotate(-0.3);
      pc.linha(P((q) => { q.moveTo(-0.32, 0.25); q.quadraticCurveTo(0, -0.05, 0.32, 0.25); }), pc.interno * 3, '#2A2A32');
      pc.peca(P((q) => q.ellipse(0, 0.42, 0.38, 0.3, 0, 0, Math.PI * 2)), fixo('#3A3C48', '#22232C', '#5A5E70'), { sombra: 0.2 });
      pc.peca(P((q) => q.roundRect(-0.3, 0.38, 0.6, 0.18, 0.08)), fixo('#3EA8FF', '#1E5A9A', '#9EDCFF'), { sombra: 0.1 });
      pc.preencher(P((q) => q.ellipse(-0.12, 0.42, 0.1, 0.03, 0, 0, Math.PI * 2)), 'rgba(255,255,255,0.7)');
      pc.ctx.restore();
    });
    if (nota) naMao(def, 'd', 'nota', (pc) => {
      // nota fiscal comprida, papel branco com linhas e o total em vermelho
      pc.ctx.save(); pc.ctx.rotate(0.15);
      pc.peca(P((q) => { q.moveTo(-0.16, 0.02); q.lineTo(0.16, 0.02); q.lineTo(0.16, 0.62); for (let i = 0; i < 6; i++) q.lineTo(0.16 - (i + 0.5) * 0.053, 0.62 + (i % 2 ? 0 : 0.03)); q.lineTo(-0.16, 0.62); q.closePath(); }), fixo('#F6F3EA', '#CFC8B8'), { sombra: 0.08 });
      pc.linha(P((q) => { for (let i = 0; i < 6; i++) { q.moveTo(-0.11, 0.1 + i * 0.065); q.lineTo(0.11 - (i % 3) * 0.04, 0.1 + i * 0.065); } }), pc.interno * 0.9, 'rgba(70,70,80,0.55)');
      pc.peca(P((q) => q.rect(-0.11, 0.52, 0.22, 0.05)), fixo('#D8434B', '#9A2A30'), { sombra: 0 });
      pc.ctx.restore();
    }, true);
    return def;
  };

  // ---------------- Anunciador do Fosso ----------------
  window.ANUNCIADOR_OPCOES = {
    nome: 'Anunciador NV 35', altura: 6.0, cabecaLargura: 0.9, pele: 'pele2', fatorContorno: 1.35,
    olhos: { raio: 0.066, sep: 0.19, iris: 'irisAmbar' }, sobrancelha: { esp: 0.07, tipo: 'arqueada' },
    cabelo: { estilo: 'liso-lateral', cor: 'cabCobre', volume: 0.8 },
    corpo: { ombro: 0.58, quadril: 0.22 },
    top: { tipo: 'cardiga', cor: 'roxoAnunciador', corInterna: 'linhoEscuro' },
    calca: { tipo: 'reta', cor: 'pretoCartola' },
    calcado: { tipo: 'cano-alto', cor: 'pretoCartola', acento: 'ouroArmadura' },
  };
  window.criarAnunciador = (o = {}, vista = 'frente') => {
    const { brilho = 0, ...resto } = o;
    const def = window.equipar(window.criarPersonagem({ ...window.ANUNCIADOR_OPCOES, ...resto, poses: poses() }, vista), {
      cinto: { cor: 'pretoCartola', fivela: 'ouroArmadura' }, ombreira: { cor: 'ouroArmadura', rebites: 'prata' },
      botas: { cor: 'pretoCartola', cano: 0.5 }, bracadeira: 'ouroArmaduraEsc',
    });
    // bigode enrolado + cartola com faixa dourada
    naCabeca(def, (pc, r, v) => {
      const dx = v === 'tq' ? 0.07 : v === 'perfil' ? 0.14 : 0, k = v === 'perfil' ? 0.6 : v === 'tq' ? 0.86 : 1;
      if (v !== 'costas') pc.peca(P((q) => { for (const s of v === 'perfil' ? [1] : [-1, 1]) { q.moveTo(dx, -0.13); q.quadraticCurveTo(dx + s * 0.14 * k, -0.19, dx + s * 0.24 * k, -0.11); q.quadraticCurveTo(dx + s * 0.28 * k, -0.16, dx + s * 0.25 * k, -0.2); q.quadraticCurveTo(dx + s * 0.32 * k, -0.12, dx + s * 0.22 * k, -0.08); q.quadraticCurveTo(dx + s * 0.12 * k, -0.11, dx, -0.1); q.closePath(); } }), T('cabCobre'), { sombra: 0.1 });
      const top = -0.47 - r * 0.85;
      pc.peca(P((q) => q.ellipse(0, top, r * 1.35, 0.09, 0, 0, Math.PI * 2)), T('pretoCartola'), { sombra: 0.15 });
      pc.peca(P((q) => { q.moveTo(-r * 0.82, top); q.lineTo(-r * 0.76, top - 0.62); q.quadraticCurveTo(0, top - 0.68, r * 0.76, top - 0.62); q.lineTo(r * 0.82, top); q.closePath(); }), T('pretoCartola'), { sombra: 0.2 });
      pc.peca(P((q) => q.rect(-r * 0.81, top - 0.16, r * 1.62, 0.1)), T('ouroArmadura'), { sombra: 0.08 });
      pc.preencher(P((q) => q.roundRect(-r * 0.6, top - 0.6, 0.06, 0.4, 0.03)), 'rgba(255,255,255,0.12)');
    });
    // megafone de cristal na mão direita (boca larga para fora), acende quando ele fala
    naMao(def, 'd', 'megafone', (pc) => {
      const c = pc.ctx; c.save(); c.rotate(-0.25);
      pc.peca(P((q) => q.roundRect(-0.05, -0.05, 0.1, 0.22, 0.03)), T('ouroArmaduraEsc'), { sombra: 0.1 });
      pc.peca(P((q) => { q.moveTo(-0.07, 0.14); q.lineTo(0.07, 0.14); q.lineTo(0.26, 0.72); q.quadraticCurveTo(0, 0.8, -0.26, 0.72); q.closePath(); }), fixo('#8ED8FF', '#3E7AB8', '#D8F4FF'), { sombra: 0.15 });
      pc.peca(P((q) => q.ellipse(0, 0.72, 0.26, 0.07, 0, 0, Math.PI * 2)), T('ouroArmadura'), { sombra: 0.1 });
      pc.preencher(P((q) => q.ellipse(0, 0.72, 0.2, 0.045, 0, 0, Math.PI * 2)), '#CDEFFF');
      pc.linha(P((q) => { q.moveTo(-0.03, 0.2); q.lineTo(-0.12, 0.66); }), pc.interno * 1.2, 'rgba(255,255,255,0.6)');
      if (brilho > 0) pc.preencher(P((q) => q.arc(0, 0.72, 0.45, 0, Math.PI * 2)), `rgba(150,220,255,${0.35 * brilho})`);
      c.restore();
    }, true);
    return def;
  };

  // ---------------- Público do Fosso ----------------
  const VAR_PUBLICO = [
    null, null, null, null, // 0..3 = caçadores da noite sem arma
    { roupa: 'azulPublico', esc: 'azulPublicoEsc', pele: 'pele4' },
    { roupa: 'mostardaPublico', esc: 'mostardaPublicoEsc', pele: 'pele2' },
    { roupa: 'verdePublico', esc: 'verdePublicoEsc', pele: 'pele3' },
    { roupa: 'laranjaPublico', esc: 'laranjaPublicoEsc', pele: 'pele1' },
  ];
  window.criarPublico = (o = {}, vista = 'frente') => {
    const i = (o.variante || 0) % VAR_PUBLICO.length, v = VAR_PUBLICO[i];
    const base = { variante: i % 4, arma: null };
    if (v) Object.assign(base, { pele: v.pele, top: { tipo: 'cardiga', cor: v.roupa, corInterna: v.esc }, nome: 'Jogador' });
    const { variante, ...resto } = o;
    return window.criarCacadorNoite({ ...base, ...resto }, vista);
  };
})();
