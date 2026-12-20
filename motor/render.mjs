// Renderiza um episódio: node render.mjs cenas/teste01.json [--amostra] [--quadros 10,20] [--sem-audio]
//  1) voz de prévia (espeak-ng) por plano → mede a duração → o plano dura o tempo da fala
//  2) Chromium desenha cada quadro no canvas (4 abas em paralelo) → JPEG → ffmpeg
//  3) mistura voz + efeitos sonoros + trilha (sons.py) e junta com o vídeo
import { createRequire } from 'node:module';
import { dirname, join, resolve, basename } from 'node:path';
import { fileURLToPath } from 'node:url';
import { execFileSync, spawnSync } from 'node:child_process';
import fs from 'node:fs';
const { chromium } = createRequire(import.meta.url)('playwright');
const AQUI = dirname(fileURLToPath(import.meta.url));

const args = process.argv.slice(2);
const arqJson = resolve(args[0]);
const nome = basename(arqJson, '.json');
const amostra = args.includes('--amostra');
const iq = args.indexOf('--quadros');
const quadrosPedidos = iq >= 0 ? args[iq + 1].split(',').map(Number) : null;
const ABAS = 4;
const dados = JSON.parse(fs.readFileSync(arqJson, 'utf8'));
const OBRA = join(AQUI, 'obra', nome);
fs.mkdirSync(join(OBRA, 'voz'), { recursive: true });

const dur = (f) => Number(execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).toString().trim());

// 1) voz
for (const [i, p] of dados.planos.entries()) {
  if (!p.fala) continue;
  const wav = join(OBRA, 'voz', `${String(i).padStart(2, '0')}_${p.id}.wav`);
  if (!fs.existsSync(wav) || fs.statSync(wav).mtimeMs < fs.statSync(arqJson).mtimeMs) {
    const bruto = wav.replace('.wav', '_bruto.wav');
    execFileSync('espeak-ng', ['-v', dados.voz?.espeak ?? 'pt-br', '-s', String(dados.voz?.velocidade ?? 175), '-p', String(dados.voz?.tom ?? 40), '-w', bruto, p.fala]);
    // corta silêncio do começo/fim e põe em 48 kHz
    execFileSync('ffmpeg', ['-y', '-v', 'error', '-i', bruto, '-af', 'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse', '-ar', '48000', '-ac', '1', wav]);
    fs.unlinkSync(bruto);
  }
  p.voz = dur(wav);
  p.arqVoz = wav;
}

// 2) vídeo
const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
async function aba() {
  const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  pg.on('pageerror', (e) => console.error('ERRO NA PÁGINA:', e.message));
  pg.on('console', (m) => { if (m.type() === 'error') console.error('console:', m.text()); });
  await pg.goto('file://' + join(AQUI, 'palco.html') + '?cena=' + nome + '.js');
  await pg.waitForFunction('window.PRONTO === true', null, { timeout: 20000 });
  const info = await pg.evaluate((d) => window.Motor.configurar(d), dados);
  return { pg, info };
}
const quadroJpg = (pg, q, qual = 0.9) => pg.evaluate(([n, k]) => { window.renderFrame(n); return document.getElementById('c').toDataURL('image/jpeg', k).split(',')[1]; }, [q, qual]);

const { pg: pg0, info } = await aba();
fs.writeFileSync(join(OBRA, 'tempos.json'), JSON.stringify(info, null, 1));
console.log('quadros:', info.total, '(' + (info.total / dados.fps).toFixed(1) + ' s)');

if (amostra || quadrosPedidos) {
  const dir = join(OBRA, 'amostra'); fs.mkdirSync(dir, { recursive: true });
  const lista = quadrosPedidos ?? info.tempos.flatMap((t) => [0.25, 0.7].map((u) => Math.round((t.inicio + t.dur * u) * dados.fps)));
  for (const q of lista) fs.writeFileSync(join(dir, `q${String(q).padStart(4, '0')}.jpg`), Buffer.from(await quadroJpg(pg0, q), 'base64'));
  console.log('amostra em', dir, lista.join(','));
  await b.close();
  process.exit(0);
}

const dirQ = join(OBRA, 'quadros'); fs.rmSync(dirQ, { recursive: true, force: true }); fs.mkdirSync(dirQ, { recursive: true });
const abas = [pg0, ...(await Promise.all(Array.from({ length: ABAS - 1 }, aba))).map((a) => a.pg)];
let feitos = 0; const t0 = Date.now();
await Promise.all(abas.map(async (pg, k) => {
  for (let q = k; q < info.total; q += ABAS) {
    fs.writeFileSync(join(dirQ, `${String(q).padStart(5, '0')}.jpg`), Buffer.from(await quadroJpg(pg, q), 'base64'));
    if (++feitos % 60 === 0) console.log(`  ${feitos}/${info.total}  ${((Date.now() - t0) / feitos).toFixed(0)} ms/quadro`);
  }
}));
await b.close();
const mudo = join(OBRA, 'mudo.mp4');
execFileSync('ffmpeg', ['-y', '-v', 'error', '-framerate', String(dados.fps), '-i', join(dirQ, '%05d.jpg'), '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-pix_fmt', 'yuv420p', mudo]);

// 3) áudio: sons.py monta a mixagem a partir dos tempos
const tempos = info.tempos.map((t, i) => ({ ...t, voz: dados.planos[i].arqVoz ?? null, sons: dados.planos[i].sons ?? [] }));
fs.writeFileSync(join(OBRA, 'mixagem.json'), JSON.stringify({ total: info.total / dados.fps, planos: tempos, trilha: dados.trilha ?? 'sombria' }, null, 1));
let final = mudo;
if (!args.includes('--sem-audio')) {
  const r = spawnSync('python3', [join(AQUI, 'sons.py'), join(OBRA, 'mixagem.json'), join(OBRA, 'audio.wav')], { stdio: 'inherit' });
  if (r.status === 0) {
    final = join(AQUI, '..', 'videos', nome + '.mp4');
    fs.mkdirSync(dirname(final), { recursive: true });
    execFileSync('ffmpeg', ['-y', '-v', 'error', '-i', mudo, '-i', join(OBRA, 'audio.wav'), '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', final]);
  }
}
console.log('pronto:', final);
