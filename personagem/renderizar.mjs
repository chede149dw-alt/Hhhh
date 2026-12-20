// Renderiza saida/quadro.html para PNG com o Chromium do sistema.
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
const AQUI = dirname(fileURLToPath(import.meta.url));
const [entrada = 'saida/quadro.html', saida = 'saida/quadro.png', escala = '1'] = process.argv.slice(2);
const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: Number(escala) });
await p.goto('file://' + join(AQUI, entrada));
await p.waitForTimeout(300);
await p.screenshot({ path: join(AQUI, saida) });
await b.close();
console.log('salvo', saida);
