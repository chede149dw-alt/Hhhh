// DAVI em 3D (protótipo v2): formas simples e arredondadas, sombra em degraus (toon), contorno escuro de espessura fixa,
// cabeça grande (~4,6 cabeças de altura), casaco azul aberto na frente com bordas douradas, camisa clara, faixa vermelha,
// aba comprida até o joelho, luvas com cristal azul, botas com bico dourado. Só formas do three.js, sem arquivos externos.
// Uso: const d = Davi3D.criar();  cena.add(d.grupo);  d.pose({ braco_d: graus, ... });  d.expressao('espanto');  d.anda(t)
// Juntas (graus, mesmos nomes do boneco 2D): tronco, cabeca, braco_d/e, antebraco_d/e, coxa_d/e, canela_d/e, pe_d/e.
// Sufixos: _x (frente/trás), _y (girar). Sem sufixo = abrir para o lado. Extras: _dy (sobe/desce o quadril), _aba (balanço).
// d.juntas.rosto.getWorldPosition(v) dá o centro da cabeça (para enquadrar closes).
(function () {
  const QUADRIL = 0.78, RC = 0.165, SY = 0.96, SZ = 0.94; // altura do quadril, raio da cabeça e achatamento
  function criar() {
    const T = THREE;
    const degraus = (() => { const d = new Uint8Array([90, 160, 220, 255]); const t = new T.DataTexture(d, 4, 1, T.RedFormat); t.minFilter = t.magFilter = T.NearestFilter; t.needsUpdate = true; return t; })();
    const mat = (cor, extra = {}) => new T.MeshToonMaterial({ color: cor, gradientMap: degraus, ...extra });
    const DUPLO = { side: T.DoubleSide };
    const PELE = mat(0x9a6244), PELE2 = mat(0x84523a), CABELO = mat(0x24212c), CASACO = mat(0x2b4aa6), CASACO_D = mat(0x2b4aa6, DUPLO), CASACO2 = mat(0x21397f, DUPLO),
      FORRO = mat(0x6a1e2a, DUPLO), OURO = mat(0xf0c050), CAMISA = mat(0xf1e8d8), FAIXA = mat(0xa82c34), CALCA = mat(0x302d38),
      BOTA = mat(0x6a4128), SOLA = mat(0xf2eef4), LUVA = mat(0x3e5482);
    const OLHO = new T.MeshBasicMaterial({ color: 0x120e16 }), BRANCO = new T.MeshBasicMaterial({ color: 0xffffff }), BOCA = new T.MeshBasicMaterial({ color: 0x3a1210 }),
      BOCHECHA = new T.MeshBasicMaterial({ color: 0xd9705e, transparent: true, opacity: 0.4, depthWrite: false }), BRILHO = new T.MeshBasicMaterial({ color: 0x8ae0ff }),
      SOBR = new T.MeshBasicMaterial({ color: 0x1c1922 });
    // contorno de espessura fixa: casca por trás empurrada pela normal
    const contorno = new T.ShaderMaterial({ side: T.BackSide, uniforms: { esp: { value: 0.0065 } },
      vertexShader: 'uniform float esp; void main(){ vec4 p = modelViewMatrix * vec4(position, 1.0); vec3 n = normalize(normalMatrix * normal); p.xyz += n * esp; gl_Position = projectionMatrix * p; }',
      fragmentShader: 'void main(){ gl_FragColor = vec4(0.07,0.055,0.1,1.0); }' });
    const malha = (geo, m, pai, pos = [0, 0, 0], rot = [0, 0, 0], esc = [1, 1, 1], borda = true) => {
      const g = new T.Mesh(geo, m); g.position.set(...pos); g.rotation.set(...rot); g.scale.set(...esc); g.castShadow = true; pai.add(g);
      if (borda) g.add(new T.Mesh(geo, contorno));
      return g;
    };
    const cap = (r, L) => new T.CapsuleGeometry(r, L, 8, 20), esf = (r, a = 28, b = 18) => new T.SphereGeometry(r, a, b);
    const junta = (pai, x, y, z) => { const g = new T.Group(); g.position.set(x, y, z); pai.add(g); return g; };
    // filete ao longo de um arco elíptico no plano xz (θ = 0 é a frente, +z)
    const arco = (rx, rz, y, a0, a1, esp, m, pai, borda = false) => {
      const pts = []; for (let i = 0; i <= 48; i++) { const a = a0 + (a1 - a0) * i / 48; pts.push(new T.Vector3(rx * Math.sin(a), y, rz * Math.cos(a))); }
      return malha(new T.TubeGeometry(new T.CatmullRomCurve3(pts), 64, esp, 8, false), m, pai, [0, 0, 0], [0, 0, 0], [1, 1, 1], borda);
    };
    const raiz = new T.Group(), J = {};

    // ---------- quadril e pernas ----------
    J.quadril = junta(raiz, 0, QUADRIL, 0);
    malha(cap(0.15, 0.08), CALCA, J.quadril, [0, 0.03, 0], [0, 0, Math.PI / 2], [1, 1, 0.75]);
    for (const [s, n] of [[-1, 'd'], [1, 'e']]) {
      const c = J['coxa_' + n] = junta(J.quadril, s * 0.09, 0, 0);
      malha(cap(0.078, 0.22), CALCA, c, [0, -0.17, 0]);
      const k = J['canela_' + n] = junta(c, 0, -0.35, 0);
      malha(cap(0.066, 0.16), CALCA, k, [0, -0.1, 0]);
      malha(new T.CylinderGeometry(0.085, 0.078, 0.2, 24), BOTA, k, [0, -0.24, 0.005]);
      malha(new T.TorusGeometry(0.084, 0.014, 8, 28), BOTA, k, [0, -0.14, 0.005], [Math.PI / 2, 0, 0], [1, 1, 1], false);
      const p = J['pe_' + n] = junta(k, 0, -0.36, 0);
      malha(cap(0.072, 0.1), BOTA, p, [0, 0.0, 0.05], [Math.PI / 2, 0, 0], [1, 1, 0.85]);
      malha(cap(0.05, 0.04), OURO, p, [0, 0.005, 0.13], [Math.PI / 2, 0, 0], [1.3, 1, 0.9]);
      malha(new T.BoxGeometry(0.15, 0.03, 0.27), SOLA, p, [0, -0.055, 0.05]);
    }

    // ---------- tronco: camisa por baixo, casaco aberto por cima ----------
    J.tronco = junta(J.quadril, 0, 0.06, 0);
    malha(cap(0.19, 0.2), CAMISA, J.tronco, [0, 0.25, 0], [0, 0, 0], [1.05, 1, 0.8]);
    const VAO = 0.14 * Math.PI; // meia abertura do casaco na frente
    const RX = 0.215, RZ = 0.172;
    { // corpo do casaco (cilindro aberto) + ombros (meia esfera aberta)
      const ge = new T.CylinderGeometry(1, 1.04, 0.34, 40, 1, true, VAO, Math.PI * 2 - VAO * 2); ge.scale(RX, 1, RZ);
      malha(ge, CASACO_D, J.tronco, [0, 0.2, 0]);
      const om = new T.SphereGeometry(1, 40, 16, Math.PI / 2 + VAO * 0.7, Math.PI * 2 - VAO * 1.4, 0, Math.PI / 2); om.scale(RX, 0.16, RZ);
      malha(om, CASACO_D, J.tronco, [0, 0.37, 0]);
      for (const s of [-1, 1]) { // bordas douradas na abertura, de cima até a faixa, com forro vermelho aparecendo
        const a = s * VAO, x = RX * 1.01 * Math.sin(a), z = RZ * 1.01 * Math.cos(a);
        malha(cap(0.014, 0.36), OURO, J.tronco, [x * 0.97, 0.22, z], [0, 0, 0], [1, 1, 1], false);
        malha(new T.BoxGeometry(0.02, 0.3, 0.004), FORRO, J.tronco, [x * 0.9, 0.22, z - 0.004], [0, -a, 0], [1, 1, 1], false);
      }
      for (let i = 0; i < 3; i++) for (const s of [-1, 1]) malha(esf(0.011, 10, 8), OURO, J.tronco, [s * 0.12, 0.33 - i * 0.09, RZ * 0.86], [0, 0, 0], [1, 1, 0.6], false);
      malha(new T.OctahedronGeometry(0.022), BRILHO, J.tronco, [0, 0.47, 0.13], [0, 0, 0], [0.8, 1, 0.5], false); // broche
    }
    // gola alta (azul por fora, vermelho por dentro) com filete dourado
    { malha(new T.CylinderGeometry(0.085, 0.11, 0.1, 28, 1, true, VAO * 1.2, Math.PI * 2 - VAO * 2.4), mat(0x21397f), J.tronco, [0, 0.52, -0.01]);
      malha(new T.CylinderGeometry(0.08, 0.105, 0.098, 28, 1, true, VAO * 1.2, Math.PI * 2 - VAO * 2.4), mat(0x6a1e2a, { side: T.BackSide }), J.tronco, [0, 0.52, -0.01], [0, 0, 0], [1, 1, 1], false);
      arco(0.088, 0.088, 0.57, VAO * 1.2, Math.PI * 2 - VAO * 1.2, 0.007, OURO, J.tronco).position.z = -0.01; }
    // faixa vermelha na cintura com a ponta solta
    arco(RX * 1.03, RZ * 1.06, 0.05, 0, Math.PI * 2, 0.035, FAIXA, J.tronco, true);
    malha(cap(0.022, 0.08), FAIXA, J.tronco, [0.07, -0.04, RZ * 1.05], [0, 0, 0.2]);
    // aba comprida (abre na frente, balança)
    J.aba = junta(J.tronco, 0, 0.04, 0);
    { const ge = new T.CylinderGeometry(1, 1.4, 0.48, 40, 1, true, VAO * 0.8, Math.PI * 2 - VAO * 1.6); ge.translate(0, -0.24, 0); ge.scale(RX * 1.02, 1, RZ * 1.05);
      malha(ge, CASACO2, J.aba);
      arco(RX * 1.43, RZ * 1.47, -0.48, VAO * 0.8, Math.PI * 2 - VAO * 0.8, 0.012, OURO, J.aba);
      for (const s of [-1, 1]) { const a = s * VAO * 0.8;
        const pts = [0, 1].map((k) => new T.Vector3(RX * (1.02 + 0.41 * k) * Math.sin(a), -0.48 * k, RZ * (1.05 + 0.42 * k) * Math.cos(a)));
        malha(new T.TubeGeometry(new T.CatmullRomCurve3(pts), 4, 0.012, 8), OURO, J.aba, [0, 0, 0], [0, 0, 0], [1, 1, 1], false);
        for (let i = 0; i < 3; i++) { const aa = a + s * (0.18 + i * 0.13); malha(new T.OctahedronGeometry(0.014), BRILHO, J.aba, [RX * 1.41 * Math.sin(aa), -0.44, RZ * 1.45 * Math.cos(aa)], [0, aa, 0], [0.7, 1, 0.3], false); } } }

    // ---------- braços ----------
    for (const [s, n] of [[-1, 'd'], [1, 'e']]) {
      const b = J['braco_' + n] = junta(J.tronco, s * 0.245, 0.42, 0);
      malha(esf(0.088), CASACO, b, [0, 0, 0], [0, 0, 0], [1, 0.9, 1]);
      arco(0.088, 0.088, -0.035, 0, Math.PI * 2, 0.01, OURO, b).rotation.z = s * 0.25;
      malha(cap(0.064, 0.14), CASACO, b, [0, -0.13, 0]);
      const a = J['antebraco_' + n] = junta(b, 0, -0.26, 0);
      malha(cap(0.058, 0.12), CASACO, a, [0, -0.1, 0]);
      malha(new T.CylinderGeometry(0.066, 0.07, 0.045, 20), OURO, a, [0, -0.2, 0]);
      const m = J['mao_' + n] = junta(a, 0, -0.25, 0);
      malha(esf(0.062), LUVA, m, [0, -0.02, 0], [0, 0, 0], [0.85, 1.05, 0.72]);
      malha(cap(0.02, 0.04), LUVA, m, [-s * 0.05, 0.0, 0.025], [0, 0, s * 0.6]);
      malha(new T.OctahedronGeometry(0.018), BRILHO, m, [s * 0.05, -0.015, 0], [0, 0, 0], [0.35, 1, 0.7], false);
    }

    // ---------- cabeça ----------
    J.cabeca = junta(J.tronco, 0, 0.55, 0);
    malha(cap(0.052, 0.06), PELE, J.cabeca, [0, 0.03, -0.005], [0, 0, 0], [1, 1, 1], false);
    const CY = 0.2; // centro da cabeça
    malha(esf(RC, 40, 28), PELE, J.cabeca, [0, CY, 0], [0, 0, 0], [1, SY, SZ]);
    malha(esf(RC * 0.75, 24, 16), PELE, J.cabeca, [0, CY - 0.07, -0.005], [0, 0, 0], [1, 0.8, 1]); // bochechas e queixo cheios
    for (const s of [-1, 1]) malha(esf(0.038), PELE, J.cabeca, [s * RC * 0.97, CY - 0.01, -0.01], [0, 0, 0], [0.55, 1, 0.75]);
    const rosto = J.rosto = new T.Group(); rosto.position.set(0, CY, 0); J.cabeca.add(rosto);
    // ponto na superfície do rosto + normal (para colar olhos, boca etc.)
    const sup = (x, y, dz = 0) => { const k = 1 - (x / RC) ** 2 - (y / (RC * SY)) ** 2, z = RC * SZ * Math.sqrt(Math.max(0, k)); const nrm = new T.Vector3(x / RC ** 2, y / (RC * SY) ** 2, z / (RC * SZ) ** 2).normalize(); return { p: [x + nrm.x * dz, y + nrm.y * dz, z + nrm.z * dz], q: new T.Quaternion().setFromUnitVectors(new T.Vector3(0, 0, 1), nrm) }; };
    const cola = (geo, m, x, y, dz, esc) => { const s = sup(x, y, dz), g = malha(geo, m, rosto, s.p, [0, 0, 0], esc, false); g.quaternion.copy(s.q); return g; };
    cola(esf(0.02, 12, 10), PELE2, 0, -0.03, 0.006, [1.1, 0.8, 0.6]); // nariz
    J.olhos = []; J.sobr = []; J.brilhos = [];
    for (const s of [-1, 1]) {
      J.olhos.push(cola(esf(0.026, 20, 14), OLHO, s * 0.062, 0.0, 0.0, [0.8, 1.15, 0.4]));
      J.brilhos.push(cola(esf(0.008, 10, 8), BRANCO, s * 0.062 - 0.008, 0.012, 0.008, [1, 1, 0.4]));
      J.sobr.push(cola(cap(0.0065, 0.04), SOBR, s * 0.064, 0.058, 0.004, [1, 1, 0.5]));
      cola(esf(0.024, 12, 10), BOCHECHA, s * 0.1, -0.045, 0.004, [1, 0.6, 0.2]);
    }
    J.sorriso = cola(new T.TorusGeometry(0.026, 0.0055, 8, 20, Math.PI), BOCA, 0, -0.072, 0.003, [1, 1, 0.6]);
    J.bocaAberta = cola(esf(0.024, 16, 12), BOCA, 0, -0.078, -0.002, [1, 0.8, 0.4]); J.bocaAberta.visible = false;
    // cabelo cacheado: tufos redondos por cima, dos lados e atrás, com franja na testa
    const tufos = [[0, 0.15, -0.01, 0.11], [-0.09, 0.13, 0.02, 0.085], [0.09, 0.13, 0.02, 0.085], [-0.13, 0.06, -0.04, 0.08], [0.13, 0.06, -0.04, 0.08],
      [0, 0.11, -0.1, 0.11], [-0.08, 0.03, -0.12, 0.085], [0.08, 0.03, -0.12, 0.085], [0, -0.03, -0.13, 0.09], [-0.12, -0.02, -0.07, 0.06], [0.12, -0.02, -0.07, 0.06],
      [-0.05, 0.14, 0.08, 0.07], [0.05, 0.14, 0.08, 0.07], [0, 0.12, 0.11, 0.06], [-0.1, 0.1, 0.09, 0.055], [0.1, 0.1, 0.09, 0.055], [0.03, 0.18, 0.03, 0.08], [-0.04, 0.17, -0.05, 0.085]];
    for (const [x, y, z, r] of tufos) malha(esf(r, 14, 10), CABELO, J.cabeca, [x, CY + y, z], [x * 9, y * 7, z * 5], [1, 0.88, 1]);

    const EXPR = {
      neutro: { sb: 0, sbAng: 0, olho: 1, boca: 'sorriso', bocaK: 0.6 },
      feliz: { sb: 0.008, sbAng: 0.12, olho: 0.8, boca: 'sorriso', bocaK: 1.3 },
      espanto: { sb: 0.018, sbAng: 0.05, olho: 1.3, boca: 'aberta', bocaK: 1.3 },
      preocupado: { sb: 0.006, sbAng: 0.4, olho: 1, boca: 'sorriso', bocaK: -0.7 },
      determinado: { sb: -0.008, sbAng: -0.35, olho: 0.78, boca: 'sorriso', bocaK: -0.25 },
      raiva: { sb: -0.012, sbAng: -0.55, olho: 0.75, boca: 'aberta', bocaK: 0.8 },
    };
    const eixoZ = new T.Vector3(0, 0, 1);
    const reposiciona = (m, x, y, dz, rz = 0) => { const s = sup(x, y, dz); m.position.set(...s.p); m.quaternion.copy(s.q).multiply(new T.Quaternion().setFromAxisAngle(eixoZ, rz)); };
    const R = (v) => ((v || 0) * Math.PI) / 180;
    const api = {
      grupo: raiz, juntas: J,
      pose(a = {}) {
        for (const n of ['tronco', 'cabeca']) J[n].rotation.set(R(a[n + '_x']), R(a[n + '_y']), R(a[n]));
        for (const s of ['d', 'e']) {
          const fora = s === 'd' ? -1 : 1; // abrir para o lado (o 'd' fica em -x)
          J['braco_' + s].rotation.set(R(a['braco_' + s + '_x']), R(a['braco_' + s + '_y']), fora * R(a['braco_' + s]));
          J['antebraco_' + s].rotation.set(R(a['antebraco_' + s + '_x']), 0, fora * R(a['antebraco_' + s]));
          J['coxa_' + s].rotation.set(R(a['coxa_' + s + '_x']), 0, fora * R(a['coxa_' + s]));
          J['canela_' + s].rotation.set(R(a['canela_' + s + '_x']), 0, 0);
          J['pe_' + s].rotation.set(R(a['pe_' + s + '_x']), 0, 0);
        }
        J.quadril.position.y = QUADRIL + (a._dy || 0);
        J.aba.rotation.x = R(a._aba);
      },
      // expressão por nome; piscada (0..1), fala (0..1 boca aberta), olhar [dx, dy] em metros no rosto
      expressao(nome = 'neutro', o = {}) {
        const e = EXPR[nome] || EXPR.neutro, pis = o.pisca || 0, fala = o.fala || 0, ol = o.olhar || [0, 0];
        J.sobr.forEach((b, i) => { const s = i ? 1 : -1; reposiciona(b, s * 0.064, 0.058 + e.sb, 0.004, Math.PI / 2 - s * e.sbAng); });
        J.olhos.forEach((m, i) => { const s = i ? 1 : -1; reposiciona(m, s * 0.062 + ol[0], ol[1], 0); m.scale.set(0.8 * e.olho, Math.max(0.08, 1.15 * e.olho * (1 - pis)), 0.4);
          reposiciona(J.brilhos[i], s * 0.062 + ol[0] - 0.008, ol[1] + 0.012, 0.008); J.brilhos[i].visible = pis < 0.5; });
        const aberta = e.boca === 'aberta' || fala > 0.15;
        J.bocaAberta.visible = aberta; J.sorriso.visible = !aberta;
        if (aberta) J.bocaAberta.scale.set(1 + 0.2 * fala, 0.45 + 1.0 * Math.max(fala, e.boca === 'aberta' ? e.bocaK * 0.6 : 0), 0.4);
        else { J.sorriso.scale.set(1, Math.abs(e.bocaK), 0.6); reposiciona(J.sorriso, 0, e.bocaK >= 0 ? -0.066 : -0.086, 0.003, e.bocaK >= 0 ? Math.PI : 0); }
      },
      // ciclo de caminhada (t em segundos)
      anda(t, vel = 1) {
        const f = t * Math.PI * 2 * 1.1 * vel, s = Math.sin(f), c = Math.cos(f);
        api.pose({ coxa_d_x: -26 * s, coxa_e_x: 26 * s, canela_d_x: 32 * Math.max(0, -c), canela_e_x: 32 * Math.max(0, c), pe_d_x: 8 * s, pe_e_x: -8 * s,
          braco_d: 7, braco_e: 7, braco_d_x: 24 * s, braco_e_x: -24 * s, antebraco_d_x: -18, antebraco_e_x: -18, tronco_y: 5 * s, tronco: 1.5 * s, cabeca_y: -3 * s, _dy: -0.02 * Math.abs(c), _aba: -5 * Math.abs(s) });
      },
    };
    api.pose({ braco_d: 8, braco_e: 8, antebraco_d_x: -8, antebraco_e_x: -8 }); api.expressao('neutro');
    return api;
  }
  window.Davi3D = { criar };
})();
