// VALDOR · capacete de realidade virtual em 3D (three.js), renderizado numa imagem com fundo transparente para usar nas
// cenas 2D (na mão da mãe, na caixa, em close). Casco grafite com verniz, viseira espelhada com reflexo furta-cor,
// faixa de LED azul, fones laterais com anel aceso, aleta no topo, bateria e cabo atrás, forro por dentro.
//   CapaceteVR.imagem({ yaw, pitch, rolo, luz (0..1 LEDs), tam }) → canvas (cacheado por ângulo)
//   CapaceteVR.desenhar(ctx, x, y, largura, o)  — desenha centrado em (x, y)
(function () {
  let R = null; const cache = new Map();
  function montar() {
    const T = THREE, tam = 900;
    const canvas = document.createElement('canvas');
    const renderer = new T.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true });
    renderer.setPixelRatio(1); renderer.setSize(tam, tam, false); renderer.outputColorSpace = T.SRGBColorSpace;
    renderer.toneMapping = T.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.15; renderer.setClearColor(0x000000, 0);
    const cena = new T.Scene(), cam = new T.PerspectiveCamera(26, 1, 0.1, 100); cam.position.set(0, 0.35, 6.2); cam.lookAt(0, 0.05, 0);
    // ambiente de estúdio (caixas de luz) para os reflexos do verniz e da viseira
    { const env = new T.Scene(), ge = new T.SphereGeometry(20, 48, 24), pos = ge.attributes.position, C = new Float32Array(pos.count * 3), c = new T.Color();
      for (let i = 0; i < pos.count; i++) { const y = pos.getY(i) / 20; c.set('#0c0f18').lerp(new T.Color('#5a6680'), Math.max(0, y) ** 0.8).lerp(new T.Color('#20242e'), Math.max(0, -y) * 0.5); C.set([c.r, c.g, c.b], i * 3); }
      ge.setAttribute('color', new T.BufferAttribute(C, 3)); env.add(new T.Mesh(ge, new T.MeshBasicMaterial({ vertexColors: true, side: T.BackSide })));
      const caixa = (w, h, x, y, z, cor, i) => { const m = new T.Mesh(new T.PlaneGeometry(w, h), new T.MeshBasicMaterial({ color: new T.Color(cor).multiplyScalar(i), side: T.DoubleSide })); m.position.set(x, y, z); m.lookAt(0, 0, 0); env.add(m); };
      caixa(16, 5, 0, 12, 2, '#ffffff', 2.6); caixa(5, 12, -12, 3, 4, '#ffe2c4', 1.6); caixa(5, 12, 12, 2, -3, '#a8ccff', 1.9); caixa(18, 3, 0, -8, 8, '#ffffff', 0.35);
      const pm = new T.PMREMGenerator(renderer); cena.environment = pm.fromScene(env, 0.03).texture; }
    const luzA = new T.DirectionalLight(0xffffff, 2.2); luzA.position.set(3, 5, 6); cena.add(luzA);
    const luzB = new T.DirectionalLight(0x8ab8ff, 1.6); luzB.position.set(-5, 2, -4); cena.add(luzB);
    cena.add(new T.AmbientLight(0x404858, 0.6));
    const g = new T.Group(); cena.add(g);
    const casco = new T.MeshPhysicalMaterial({ color: 0xe9ecf3, metalness: 0.05, roughness: 0.3, clearcoat: 1, clearcoatRoughness: 0.06, sheen: 0.4, sheenColor: new T.Color(0xc8d2ff) });
    const casco2 = new T.MeshPhysicalMaterial({ color: 0x2b303b, metalness: 0.45, roughness: 0.3, clearcoat: 1, clearcoatRoughness: 0.12 });
    const acento = new T.MeshPhysicalMaterial({ color: 0x7a5cff, metalness: 0.4, roughness: 0.25, clearcoat: 1 });
    const led = new T.MeshBasicMaterial({ color: 0x6ad8ff, toneMapped: false });
    const visorMat = new T.MeshPhysicalMaterial({ color: 0x0a0e1c, metalness: 0.9, roughness: 0.06, clearcoat: 1, clearcoatRoughness: 0.03, iridescence: 1, iridescenceIOR: 1.5, iridescenceThicknessRange: [250, 700] });
    const tecido = new T.MeshStandardMaterial({ color: 0x14151a, roughness: 1, side: T.BackSide });
    // casco (aberto embaixo) e forro
    const forma = (r, sx, sy, sz) => { const ge = new T.SphereGeometry(r, 96, 64, 0, Math.PI * 2, 0, Math.PI * 0.8); ge.scale(sx, sy, sz); return ge; };
    g.add(new T.Mesh(forma(1, 0.92, 0.98, 1.16), casco));
    g.add(new T.Mesh(forma(0.95, 0.92, 0.98, 1.16), tecido));
    // aba de trás (protege a nuca) e saliência da testa
    { const m = new T.Mesh(new T.SphereGeometry(1.01, 64, 32, Math.PI * 0.15, Math.PI * 0.7, Math.PI * 0.55, Math.PI * 0.3), casco2); m.scale.set(0.93, 0.98, 1.17); m.rotation.y = Math.PI; g.add(m); }
    // aleta no topo, da testa até a nuca, com filete de LED
    { const pts = []; for (let i = 0; i <= 12; i++) { const a = 0.62 + (2.75 - 0.62) * i / 12; pts.push(new T.Vector3(0, 0.98 * Math.sin(a) * 1.0, 1.16 * Math.cos(a) * 1.0)); }
      const curva = new T.CatmullRomCurve3(pts);
      const m = new T.Mesh(new T.TubeGeometry(curva, 80, 0.07, 16, false), casco2); m.scale.set(1.6, 1, 1); g.add(m);
      const pts2 = pts.map((v) => v.clone().multiplyScalar(1.065)); const l = new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts2), 80, 0.02, 8, false), acento); g.add(l); }
    // borda grafite na abertura de baixo
    { const m = new T.Mesh(new T.TorusGeometry(Math.sin(Math.PI * 0.8), 0.05, 12, 96), casco2); m.rotation.x = Math.PI / 2; m.scale.set(0.92, 1.16, 1); m.position.y = 0.98 * Math.cos(Math.PI * 0.8); g.add(m); }
    // viseira: faixa da frente de uma esfera (curvada), com moldura e LED embaixo
    const faixa = (r, pl, tc, tl, mat) => { const ge = new T.SphereGeometry(r, 96, 48, Math.PI / 2 - pl / 2, pl, Math.PI / 2 - tc, tl); ge.scale(0.95, 0.98, 1.18); const m = new T.Mesh(ge, mat); m.position.z = 0.04; return m; };
    g.add(faixa(1.03, 2.2, 0.66, 1.04, casco2));
    g.add(faixa(1.05, 2.0, 0.58, 0.9, visorMat));
    g.add(faixa(1.055, 1.75, -0.34, 0.03, led));
    g.add(faixa(1.045, 2.05, 0.6, 0.02, acento));
    // "nariz" (encaixe embaixo da viseira)
    // fones laterais com anel de LED e logo
    for (const s of [-1, 1]) {
      const fone = new T.Group(); fone.position.set(s * 0.98, -0.12, -0.02); fone.rotation.z = s * Math.PI / 2; g.add(fone);
      fone.add(new T.Mesh(new T.CylinderGeometry(0.42, 0.46, 0.26, 64), casco2));
      const tampa = new T.Mesh(new T.CylinderGeometry(0.33, 0.36, 0.06, 64), casco); tampa.position.y = -0.15; fone.add(tampa);
      const anel = new T.Mesh(new T.TorusGeometry(0.38, 0.025, 12, 64), led); anel.rotation.x = Math.PI / 2; anel.position.y = -0.15; fone.add(anel);
      const v = new T.Mesh(new T.CylinderGeometry(0.12, 0.12, 0.02, 3), acento); v.position.y = -0.19; fone.add(v);
    }
    // bateria atrás e cabo
    { const m = new T.Mesh(new T.CapsuleGeometry(0.22, 0.42, 8, 24), casco2); m.rotation.z = Math.PI / 2; m.position.set(0, -0.15, -1.1); g.add(m);
      const l = new T.Mesh(new T.BoxGeometry(0.5, 0.04, 0.02), led); l.position.set(0, -0.12, -1.33); g.add(l);
      const curva = new T.CatmullRomCurve3([[0.18, -0.28, -1.15], [0.35, -0.8, -1.2], [0.2, -1.3, -0.9], [-0.2, -1.6, -0.6]].map((p) => new T.Vector3(...p)));
      g.add(new T.Mesh(new T.TubeGeometry(curva, 40, 0.035, 8, false), new T.MeshPhysicalMaterial({ color: 0x15161b, roughness: 0.5, clearcoat: 0.6 }))); }
    R = { renderer, canvas, cena, cam, g, led, tam };
  }
  function imagem(o = {}) {
    if (!window.THREE) return null; if (!R) montar();
    const yaw = Math.round((o.yaw || 0) * 50) / 50, pitch = Math.round((o.pitch || 0) * 50) / 50, rolo = Math.round((o.rolo || 0) * 50) / 50, luz = o.luz === undefined ? 1 : Math.round(o.luz * 10) / 10;
    const k = [yaw, pitch, rolo, luz].join('|'); if (cache.has(k)) return cache.get(k);
    R.g.rotation.set(pitch, yaw, rolo, 'YXZ'); R.led.color.set(0x6ad8ff).multiplyScalar(0.25 + 0.75 * luz);
    R.renderer.render(R.cena, R.cam);
    const c = document.createElement('canvas'); c.width = c.height = R.tam; c.getContext('2d').drawImage(R.canvas, 0, 0);
    if (cache.size > 200) cache.clear(); cache.set(k, c); return c;
  }
  function desenhar(ctx, x, y, larg, o = {}) { const im = imagem(o); if (!im) return; ctx.drawImage(im, x - larg / 2, y - larg / 2, larg, larg); }
  window.CapaceteVR = { imagem, desenhar };
})();
