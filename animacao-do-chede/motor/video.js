// Monta um episódio: voz, linha do tempo, legendas, quadros e MP4 final.
// Uso: node motor/video.js <roteiro.json> <planos.js> <saida.mp4> [--previa] [--workers 4] [--blocos 60]
//   --som-de <video.mp4>: não renderiza a imagem; só refaz o som (ex.: vozes novas) por cima do vídeo dado.
//   --blocos: divide o render em pedaços salvos em disco; se cair, rodar o mesmo comando continua de onde parou.
//   --previa: voz sintética gratuita (espeak-ng), só para conferir o tempo das cenas.
//   sem --previa: usa a voz final de cada fala (fala.voz_final.arquivo, relativo a audio/<serie>/<ep>/).
// Regras aplicadas: plano de 2 a 3 s; legenda de até 3 palavras; capa nos 2 primeiros segundos; "PARTE X" no fim.
const { chromium } = require('playwright');
const { spawn, execFileSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const args = process.argv.slice(2);
const opt = (n, p) => { const i = args.indexOf('--' + n); return i >= 0 ? args[i + 1] : p; };
const [roteiroArq, planosArq, saida] = args.filter((a, i) => !a.startsWith('--') && !['--workers', '--teste', '--momento', '--blocos', '--som-de'].includes(args[i - 1]));
const WORKERS = +opt('workers', 4);
const FPS = 30;
const raiz = path.resolve(__dirname, '..');
const roteiro = JSON.parse(fs.readFileSync(roteiroArq, 'utf8'));
const nomeEp = path.basename(roteiroArq, '.json');
const serie = path.basename(path.dirname(roteiroArq));
const pastaAudio = path.join(raiz, 'audio', serie, nomeEp, args.includes('--previa') ? 'previa' : 'final');
fs.mkdirSync(pastaAudio, { recursive: true });

const dur = (f) => parseFloat(execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).toString());

// ---------- 1. voz (prévia: espeak-ng) ----------
const VOZES = { narrador: ['-v', 'pt-br', '-p', '45'], mae: ['-v', 'pt-br+f3', '-p', '62'], amigo: ['-v', 'pt-br+m3', '-p', '55'], rafael: ['-v', 'pt-br+m3', '-p', '55'], lucas: ['-v', 'pt-br+m1', '-p', '68'] };
for (const p of roteiro.planos) {
  if (!p.fala) continue;
  const arq = path.join(pastaAudio, p.id + '.wav');
  // voz final (ElevenLabs etc.): arquivo pronto em audio/<serie>/<ep>/<voz_final.arquivo>; a prévia usa espeak-ng
  const final = p.fala.voz_final && path.join(raiz, 'audio', serie, nomeEp, p.fala.voz_final.arquivo);
  if (!args.includes('--previa') && final) {
    if (!fs.existsSync(final)) throw new Error('Falta a voz final de ' + p.id + ': ' + final);
    execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', final, '-ar', '48000', '-ac', '1', arq]);
  } else execFileSync('espeak-ng', [...(VOZES[p.fala.voz] || VOZES.narrador), '-s', String(p.fala.velocidade || 175), '-w', arq, p.fala.texto]);
  // corta o silêncio do fim
  const cortado = arq.replace('.wav', '-c.wav');
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', arq, '-af', 'areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse', cortado]);
  fs.renameSync(cortado, arq);
  p.fala.arquivo = arq;
  p.fala.dur = dur(arq);
  // --sem-robo: fala sem voz final fica muda (só a legenda), no lugar da voz sintética
  if (args.includes('--sem-robo') && !final) execFileSync('ffmpeg', ['-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=mono', '-t', String(p.fala.dur), arq]);
}

// envelope de volume por quadro (sincronia labial)
function envelope(arq) {
  const py = `
import wave, struct, sys, math
w = wave.open(sys.argv[1]); n = w.getnframes(); sr = w.getframerate(); d = w.readframes(n)
a = struct.unpack('<%dh' % n, d); passo = sr // ${FPS}; out = []
for i in range(0, n, passo):
    b = a[i:i+passo]; out.append(math.sqrt(sum(x*x for x in b) / max(1, len(b))) / 32768)
m = max(out) or 1
print(','.join('%.3f' % min(1, v / m * 1.2) for v in out))`;
  return execFileSync('python3', ['-c', py, arq]).toString().trim().split(',').map(Number);
}

// ---------- 2. linha do tempo ----------
const planos = [], falas = [], legendas = [];
let t = 0, fimFalaAnterior = 0;
for (const p of roteiro.planos) {
  const ini = t;
  let fim;
  if (p.fala) {
    const iniFala = Math.max(ini + (p.fala.atraso !== undefined ? p.fala.atraso : p.id === 'capa' ? 0.15 : 0.08), fimFalaAnterior + 0.1);
    const fimFala = iniFala + p.fala.dur;
    falas.push({ id: p.id, voz: p.fala.voz, inicio: iniFala, fim: fimFala, arquivo: p.fala.arquivo, envelope: envelope(p.fala.arquivo) });
    fimFalaAnterior = fimFala;
    fim = p.duracao ? ini + p.duracao : Math.min(ini + 3.0, Math.max(ini + 2.0, fimFala + 0.3));
    // legendas: palavras distribuídas pelo tamanho, em blocos de até 3 (quebra na pontuação)
    if (p.id !== 'capa') {
      const palavras = p.fala.texto.split(/\s+/).filter(Boolean);
      const pesos = palavras.map((w) => w.length + 2), soma = pesos.reduce((a, b) => a + b, 0);
      let tw = iniFala, bloco = [];
      const destaque = new Set((p.destaque || []).map((d) => d.toUpperCase()));
      palavras.forEach((w, i) => {
        const dw = (pesos[i] / soma) * p.fala.dur;
        const txt = w.replace(/\.\.\.$/, '').toUpperCase();
        bloco.push({ texto: txt, destaque: destaque.has(txt.replace(/[.,!?]/g, '')) || destaque.has(txt), inicio: tw });
        tw += dw;
        const quebra = /[.,!?]$/.test(w) || bloco.length === 3 || i === palavras.length - 1;
        if (quebra) { legendas.push({ inicio: bloco[0].inicio, fim: tw, palavras: bloco }); bloco = []; }
      });
    }
  } else {
    fim = ini + (p.duracao || 2.0);
  }
  // batidas de coração do plano (segundos desde o início do plano): sfx { tipo: 'coracao', bpm, bpmFim, de, ate }
  const batidas = [];
  for (const s of p.sfx || []) {
    if (s.tipo !== 'coracao') continue;
    const d = fim - ini, ate = Math.min(d, s.ate === undefined ? d : s.ate);
    for (let b = s.de === undefined ? 0.1 : s.de; b < ate - 0.05;) { batidas.push(+b.toFixed(3)); const bpm = s.bpm + ((s.bpmFim || s.bpm) - s.bpm) * (b / d); b += 60 / bpm; }
  }
  planos.push({ id: p.id, inicio: ini, fim, semLegenda: p.id === 'capa' || p.id === 'parte', semCinema: false, cinema: p.cinema, camera: p.camera, batidas, sfx: p.sfx || [] });
  t = fim;
}
// legendas não passam do fim da fala seguinte nem se sobrepõem
for (let i = 0; i < legendas.length - 1; i++) legendas[i].fim = Math.min(legendas[i].fim + 0.15, legendas[i + 1].inicio);
const total = t;
const nQuadros = Math.round(total * FPS);
const TL = { fps: FPS, total, planos, falas: falas.map(({ arquivo, ...f }) => f), legendas, legendaFaixas: (roteiro.legenda || {}).faixas, legendaEstilo: roteiro.legenda || {} };
fs.writeFileSync(path.join(pastaAudio, 'linha-do-tempo.json'), JSON.stringify({ ...TL, falas: falas.map(({ envelope, ...f }) => f) }, null, 2));
console.log('Duração', total.toFixed(2) + 's,', nQuadros, 'quadros');
for (const p of planos) console.log('  ', p.id.padEnd(12), (p.fim - p.inicio).toFixed(2) + 's');

// ---------- 3. áudio: falas posicionadas + bipe do despertador ----------
const bipe = path.join(pastaAudio, 'sfx-despertador.wav');
const pDesp = planos.find((p) => p.id === 'despertador');
const entradas = [], filtros = [];
falas.forEach((f, i) => { entradas.push('-i', f.arquivo); filtros.push(`[${i}]adelay=${Math.round(f.inicio * 1000)}|${Math.round(f.inicio * 1000)},volume=1.6[f${i}]`); });
let mix = falas.map((_, i) => `[f${i}]`).join('');
if (pDesp) {
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-f', 'lavfi', '-i', `sine=frequency=2200:duration=${(pDesp.fim - pDesp.inicio).toFixed(2)}`, '-af', "volume='if(lt(mod(t,0.25),0.1),0.35,0)':eval=frame", bipe]);
  entradas.push('-i', bipe);
  const k = falas.length;
  filtros.push(`[${k}]adelay=${Math.round(pDesp.inicio * 1000)}|${Math.round(pDesp.inicio * 1000)}[sfx]`);
  mix += '[sfx]';
}
// efeitos sonoros por plano: coracao (batidas), impacto { em }, ronco { de, ate, volume }
const SFX = {
  coracao: "aevalsrc='0.9*sin(2*PI*52*t)*exp(-t*16)+0.65*sin(2*PI*46*(t-0.17))*exp(-(t-0.17)*16)*gte(t,0.17)':d=0.6:s=48000",
  impacto: "aevalsrc='(0.9*sin(2*PI*38*t)+0.6*sin(2*PI*61*t)*exp(-t*6)+0.5*(random(0)*2-1)*exp(-t*14))*exp(-t*3.2)':d=1.4:s=48000,lowpass=f=500",
};
const sfxArq = {};
for (const [nome, src] of Object.entries(SFX)) { sfxArq[nome] = path.join(pastaAudio, `sfx-${nome}.wav`); execFileSync('ffmpeg', ['-v', 'error', '-y', '-f', 'lavfi', '-i', src, sfxArq[nome]]); }
let nSfx = 0;
const addSfx = (arq, t0, vol, extra = '') => { const k = entradas.length / 2; entradas.push('-i', arq); const ms = Math.max(0, Math.round(t0 * 1000)); filtros.push(`[${k}]${extra}adelay=${ms}|${ms},volume=${vol}[x${nSfx}]`); mix += `[x${nSfx++}]`; };
for (const p of planos) {
  for (const b of p.batidas) addSfx(sfxArq.coracao, p.inicio + b, 1.1);
  for (const s of p.sfx) {
    if (s.tipo === 'impacto') addSfx(sfxArq.impacto, p.inicio + (s.em || 0), s.volume || 1.0);
    // efeito sonoro de arquivo (audio/<serie>/<arquivo>), ex.: { "tipo": "arquivo", "arquivo": "sfx/rosnado.mp3", "em": 0.4, "volume": 0.8, "corte": 1.2 }
    if (s.tipo === 'arquivo') {
      const sai = s.sai || 0.2, corte = (s.corte ? `atrim=0:${s.corte},afade=t=out:st=${Math.max(0, s.corte - sai).toFixed(2)}:d=${sai},` : '') + (s.entra ? `afade=t=in:d=${s.entra},` : '');
      addSfx(path.join(raiz, 'audio', serie, s.arquivo), p.inicio + (s.em || 0), s.volume || 1.0, `aresample=48000,aformat=channel_layouts=mono,${corte}`);
    }
    if (s.tipo === 'ronco') {
      const de = s.de || 0, ate = Math.min(p.fim - p.inicio, s.ate === undefined ? p.fim - p.inicio : s.ate), d = ate - de;
      const arq = path.join(pastaAudio, `sfx-ronco-${p.id}.wav`);
      execFileSync('ffmpeg', ['-v', 'error', '-y', '-f', 'lavfi', '-i', `anoisesrc=color=brown:d=${d.toFixed(2)}:a=0.9:r=48000:seed=7`, '-af', `lowpass=f=140,lowpass=f=140,afade=t=in:d=${Math.min(0.4, d / 3).toFixed(2)},afade=t=out:st=${(d - Math.min(0.5, d / 3)).toFixed(2)}:d=${Math.min(0.5, d / 3).toFixed(2)}`, arq]);
      addSfx(arq, p.inicio + de, s.volume || 1.4);
    }
  }
}
// trilha sonora (roteiro.trilha = { arquivo, volume }): abaixa sozinha quando o narrador fala (sidechain)
if (roteiro.trilha && falas.length) {
  const voz = falas.map((_, i) => `[f${i}]`).join('');
  filtros.push(`${voz}amix=inputs=${falas.length}:normalize=0,asplit=2[vz1][vz2]`);
  const k = entradas.length / 2; entradas.push('-i', path.join(raiz, 'audio', serie, roteiro.trilha.arquivo));
  filtros.push(`[${k}]aresample=48000,aformat=channel_layouts=mono,volume=${roteiro.trilha.volume || 0.5},apad[mu]`);
  filtros.push(`[mu][vz2]sidechaincompress=threshold=0.02:ratio=5:attack=15:release=450[mud]`);
  mix = mix.replace(voz, '') + '[vz1][mud]';
}
const n = mix.match(/\[/g).length;
filtros.push(`${mix}amix=inputs=${n}:normalize=0,apad,atrim=0:${total.toFixed(3)},loudnorm=I=-16:TP=-1.5[a]`);
const audioFinal = path.join(pastaAudio, 'mix.wav');
execFileSync('ffmpeg', ['-v', 'error', '-y', ...entradas, '-filter_complex', filtros.join(';'), '-map', '[a]', '-ar', '48000', audioFinal]);

// ---------- 4. quadros em paralelo ----------
const scripts = ['motor/cena.js', 'motor/cena3d.js', 'motor/cinema.js', 'motor/personagem-base.js',
  'personagens/lucas/lucas.js', 'personagens/mae/mae.js', 'personagens/rafael/rafael.js', 'personagens/chede/chede.js', 'personagens/kaik/kaik.js', 'personagens/lia/lia.js', 'efeitos/fenda.js',
  'cenarios/objetos/cama.js', 'cenarios/objetos/despertador.js', 'cenarios/objetos/mochila.js',
  'cenarios/quarto-3d.js', 'cenarios/rua-3d.js', 'cenarios/escola-3d.js', 'cenarios/patio-3d.js',
  'efeitos/invisibilidade.js', 'efeitos/poder-energia.js', 'efeitos/poder-terra.js', 'efeitos/terra-cena.js', 'motor/mao-detalhe.js', ...(roteiro.scripts || []), 'motor/episodio.js', planosArq].map((s) => path.resolve(raiz, s));

const tmp = path.join(pastaAudio, 'partes'); fs.mkdirSync(tmp, { recursive: true });
// blocos pequenos (--blocos N): cada bloco pronto fica salvo em partes/; se o render cair, rodar de novo continua de onde parou
const BLOCOS = Math.max(WORKERS, +opt('blocos', WORKERS));
const arqBloco = (k) => path.join(tmp, `parte-${String(k).padStart(3, '0')}.mp4`);
let feitos = 0;
async function trabalhador(fila, browser) {
  const page = await browser.newPage();
  page.on('pageerror', (e) => { console.error('Erro na página:', e.message); process.exitCode = 1; });
  await page.goto('file://' + path.join(__dirname, 'palco.html'));
  for (const s of scripts) await page.addScriptTag({ path: s });
  await page.evaluate(async (tl) => { await document.fonts.load('900 98px Inter'); Episodio.iniciar(tl); }, TL);
  while (fila.length) {
    const k = fila.shift();
    const ini = Math.floor((nQuadros * k) / BLOCOS), fim = Math.floor((nQuadros * (k + 1)) / BLOCOS);
    const arq = arqBloco(k), arqTmp = arq.replace('.mp4', '.tmp.mp4');
    const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
      '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '19', '-preset', 'veryfast', arqTmp], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let q = ini; q < fim; q++) {
      const b64 = await page.evaluate((q) => { Episodio.quadro(q); return document.getElementById('c').toDataURL('image/jpeg', 0.93).split(',')[1]; }, q);
      if (!ff.stdin.write(Buffer.from(b64, 'base64'))) await new Promise((r) => ff.stdin.once('drain', r));
    }
    ff.stdin.end();
    await new Promise((r, j) => ff.on('close', (c) => (c === 0 ? r() : j(new Error('ffmpeg ' + c)))));
    fs.renameSync(arqTmp, arq);
    feitos++; process.stdout.write(`\r  blocos: ${feitos}/${BLOCOS} `);
  }
  await page.close();
}

// modo teste: um quadro de cada plano numa folha de contato (--teste saida.png [--momento 0.5])
async function teste(png) {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  page.on('pageerror', (e) => console.error('Erro na página:', e.message));
  await page.goto('file://' + path.join(__dirname, 'palco.html'));
  for (const s of scripts) await page.addScriptTag({ path: s });
  await page.evaluate(async (tl) => { await document.fonts.load('900 98px Inter'); Episodio.iniciar(tl); }, TL);
  const m = +opt('momento', 0.5);
  const dir = path.join(tmp, 'teste'); fs.mkdirSync(dir, { recursive: true });
  for (const [i, p] of planos.entries()) {
    const q = Math.floor((p.inicio + (p.fim - p.inicio) * m) * FPS);
    const b64 = await page.evaluate((q) => { Episodio.quadro(q); return document.getElementById('c').toDataURL('image/jpeg', 0.9).split(',')[1]; }, q);
    fs.writeFileSync(path.join(dir, String(i).padStart(2, '0') + '.jpg'), Buffer.from(b64, 'base64'));
  }
  await browser.close();
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-pattern_type', 'glob', '-i', path.join(dir, '*.jpg'), '-vf', `scale=270:480,tile=7x${Math.ceil(planos.length / 7)}:padding=6`, '-frames:v', '1', png]);
  fs.rmSync(dir, { recursive: true, force: true });
  console.log('Folha de teste:', png);
}

(async () => {
  if (opt('teste')) { await teste(opt('teste')); return; }
  // --som-de video.mp4: só troca o som (vozes novas, efeitos, trilha) usando a imagem de um vídeo já renderizado.
  // Funciona quando todos os planos têm "duracao" fixa no roteiro (a linha do tempo não muda com a voz nova).
  if (opt('som-de')) {
    execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', opt('som-de'), '-i', audioFinal, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', saida]);
    console.log('Pronto (só o som trocado):', saida); return;
  }
  const t0 = Date.now();
  const browser = await chromium.launch();
  // blocos de um render antigo com outro tamanho não servem: apaga
  const marca = path.join(tmp, 'blocos.txt'), assinatura = `${BLOCOS} ${nQuadros}`;
  if (!fs.existsSync(marca) || fs.readFileSync(marca, 'utf8') !== assinatura) { for (const f of fs.readdirSync(tmp)) if (f.startsWith('parte-')) fs.rmSync(path.join(tmp, f)); fs.writeFileSync(marca, assinatura); }
  const partes = [...Array(BLOCOS).keys()].map(arqBloco);
  const fila = [...Array(BLOCOS).keys()].filter((k) => !fs.existsSync(arqBloco(k)));
  feitos = BLOCOS - fila.length; if (feitos) console.log(`  continuando: ${feitos}/${BLOCOS} blocos já prontos`);
  await Promise.all([...Array(Math.min(WORKERS, fila.length)).keys()].map(() => trabalhador(fila, browser)));
  await browser.close();
  console.log(`\n  render: ${((Date.now() - t0) / 1000).toFixed(0)}s`);
  const lista = path.join(tmp, 'lista.txt');
  fs.writeFileSync(lista, partes.map((p) => `file '${p}'`).join('\n'));
  fs.mkdirSync(path.dirname(path.resolve(saida)), { recursive: true });
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lista, '-i', audioFinal,
    '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', saida]);
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log('Pronto:', saida);
})();
