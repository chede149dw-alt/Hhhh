// Servidor estático mínimo (módulos ES não carregam por file://)
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
const TIPOS = { '.js': 'text/javascript', '.mjs': 'text/javascript', '.html': 'text/html', '.png': 'image/png', '.jpg': 'image/jpeg', '.json': 'application/json', '.wav': 'audio/wav' };
export function servir(raiz, porta = 0) {
  return new Promise((ok) => {
    const s = http.createServer((req, res) => {
      const p = path.join(raiz, decodeURIComponent(req.url.split('?')[0]));
      if (!p.startsWith(raiz) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { res.writeHead(404); return res.end(); }
      res.writeHead(200, { 'Content-Type': TIPOS[path.extname(p)] || 'application/octet-stream' });
      fs.createReadStream(p).pipe(res);
    });
    s.listen(porta, '127.0.0.1', () => ok({ servidor: s, porta: s.address().port }));
  });
}
