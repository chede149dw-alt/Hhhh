// Gera um PNG de um quadro de uma cena: node quadro.mjs cena.js saida.png [quadro] [escala]
import { createRequire } from 'node:module';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
const { chromium } = createRequire(import.meta.url)('playwright');
const AQUI = dirname(fileURLToPath(import.meta.url));
const [cena, saida, quadro = '0', escala = '1'] = process.argv.slice(2);
const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
const p = await b.newPage({ deviceScaleFactor: Number(escala) });
p.on('pageerror', (e) => console.error('ERRO NA PÁGINA:', e.message));
p.on('console', (m) => { if (m.type() === 'error') console.error('console:', m.text()); });
await p.goto('file://' + join(AQUI, 'palco.html') + '?cena=' + cena);
await p.waitForFunction('window.PRONTO === true', null, { timeout: 20000 });
const [w, h] = await p.evaluate(() => [document.getElementById('c').width, document.getElementById('c').height]);
await p.setViewportSize({ width: w, height: h });
await p.evaluate((n) => window.renderFrame(n), Number(quadro));
await p.screenshot({ path: resolve(saida) });
await b.close();
console.log('salvo', saida);
