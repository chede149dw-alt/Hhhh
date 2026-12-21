// node quadro.mjs <cena> <saida.png> [quadro] [w] [h]
import { createRequire } from 'node:module';
import { servir } from './servidor.mjs';
const { chromium } = createRequire(import.meta.url)('playwright');
const [cena, saida, quadro = '0', w = '1080', h = '1920'] = process.argv.slice(2);
const { servidor, porta } = await servir('/home/user/Hhhh');
const nav = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const pg = await nav.newPage({ viewport: { width: +w, height: +h } });
pg.on('console', (m) => console.log('console:', m.text()));
pg.on('pageerror', (e) => console.log('ERRO:', e.message));
await pg.goto(`http://127.0.0.1:${porta}/motor3d/palco.html?cena=${cena}&w=${w}&h=${h}`);
await pg.waitForFunction(() => window.PRONTO, null, { timeout: 60000 });
const t0 = Date.now();
await pg.evaluate((n) => window.renderFrame(n), +quadro);
console.log('render ms', Date.now() - t0);
await (await pg.$$('canvas')).at(-1).screenshot({ path: saida });
console.log('salvo', saida);
await nav.close(); servidor.close();
