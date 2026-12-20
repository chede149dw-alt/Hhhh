// Texturas pintadas em Canvas2D (nada baixado de fora).
import * as THREE from "three";
import { rng } from "./util";

type Draw = (ctx: CanvasRenderingContext2D, w: number, h: number) => void;
const cache = new Map<string, THREE.CanvasTexture>();

export function canvasTex(
  key: string,
  w: number,
  h: number,
  draw: Draw,
  opts: { repeat?: [number, number]; color?: boolean; nearest?: boolean } = {}
) {
  const k = `${key}|${opts.repeat?.join("x") ?? ""}`;
  const hit = cache.get(k);
  if (hit) return hit;
  const c = document.createElement("canvas");
  c.width = w;
  c.height = h;
  const ctx = c.getContext("2d")!;
  draw(ctx, w, h);
  const t = new THREE.CanvasTexture(c);
  if (opts.color !== false) t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 8;
  if (opts.repeat) {
    t.wrapS = t.wrapT = THREE.RepeatWrapping;
    t.repeat.set(opts.repeat[0], opts.repeat[1]);
  }
  if (opts.nearest) {
    t.magFilter = THREE.NearestFilter;
  }
  cache.set(k, t);
  return t;
}

const hsl = (h: number, s: number, l: number) => `hsl(${h},${s}%,${l}%)`;

function speckle(ctx: CanvasRenderingContext2D, w: number, h: number, seed: number, n: number, alpha: number, size = 2) {
  const r = rng(seed);
  for (let i = 0; i < n; i++) {
    const v = r() > 0.5 ? 255 : 0;
    ctx.fillStyle = `rgba(${v},${v},${v},${alpha * r()})`;
    ctx.fillRect(r() * w, r() * h, size * (0.5 + r()), size * (0.5 + r()));
  }
}

// Calçamento de pedras irregulares (voronoi), sem emenda.
export function cobbleTex(repeat: [number, number], tint: [number, number, number] = [214, 196, 168]) {
  return canvasTex(
    `cobble${tint.join()}`,
    512,
    512,
    (ctx, w, h) => {
      const N = 9;
      const cell = w / N;
      const r = rng(11);
      const pts: [number, number, number][] = [];
      for (let j = 0; j < N; j++)
        for (let i = 0; i < N; i++) pts.push([(i + 0.18 + 0.64 * r()) * cell, (j + 0.18 + 0.64 * r()) * cell, r()]);
      const img = ctx.createImageData(w, h);
      for (let y = 0; y < h; y++)
        for (let x = 0; x < w; x++) {
          const cx = Math.floor(x / cell);
          const cy = Math.floor(y / cell);
          let f1 = 1e9,
            f2 = 1e9,
            id = 0;
          for (let dj = -1; dj <= 1; dj++)
            for (let di = -1; di <= 1; di++) {
              const ii = (cx + di + N) % N;
              const jj = (cy + dj + N) % N;
              const p = pts[jj * N + ii];
              const px = p[0] + (cx + di - ii) * cell;
              const py = p[1] + (cy + dj - jj) * cell;
              const d = Math.hypot(x - px, y - py);
              if (d < f1) {
                f2 = f1;
                f1 = d;
                id = jj * N + ii;
              } else if (d < f2) f2 = d;
            }
          const edge = f2 - f1;
          const rv = pts[id][2];
          const l = 0.62 + 0.3 * rv;
          const k = Math.min(1, edge / 16);
          const shade = l * (0.7 + 0.3 * k) * (0.92 + 0.08 * Math.sin(x * 0.9 + y * 0.7));
          const o = (y * w + x) * 4;
          if (edge < 3.2) {
            img.data[o] = 74;
            img.data[o + 1] = 64;
            img.data[o + 2] = 54;
          } else {
            img.data[o] = tint[0] * shade;
            img.data[o + 1] = tint[1] * shade * (0.97 + 0.05 * rv);
            img.data[o + 2] = tint[2] * shade * (0.95 + 0.08 * (1 - rv));
          }
          img.data[o + 3] = 255;
        }
      ctx.putImageData(img, 0, 0);
    },
    { repeat }
  );
}

export function grassTex(repeat: [number, number]) {
  return canvasTex(
    "grass",
    512,
    512,
    (ctx, w, h) => {
      ctx.fillStyle = "#6aa246";
      ctx.fillRect(0, 0, w, h);
      const r = rng(5);
      for (let i = 0; i < 2600; i++) {
        const x = r() * w,
          y = r() * h;
        ctx.strokeStyle = hsl(88 + r() * 22, 45 + r() * 20, 30 + r() * 25);
        ctx.lineWidth = 1 + r() * 2;
        ctx.beginPath();
        ctx.moveTo(x, y);
        ctx.lineTo(x + (r() - 0.5) * 6, y - 4 - r() * 8);
        ctx.stroke();
      }
      speckle(ctx, w, h, 9, 900, 0.12, 3);
    },
    { repeat }
  );
}

export function dirtTex(repeat: [number, number]) {
  return canvasTex(
    "dirt",
    256,
    256,
    (ctx, w, h) => {
      ctx.fillStyle = "#a07a52";
      ctx.fillRect(0, 0, w, h);
      speckle(ctx, w, h, 3, 1600, 0.18, 3);
    },
    { repeat }
  );
}

// Tábuas de madeira, emendas quase pretas.
export function plankTex(repeat: [number, number], base = 32) {
  return canvasTex(
    `plank${base}`,
    512,
    512,
    (ctx, w, h) => {
      const n = 6;
      const ph = h / n;
      const r = rng(21 + base);
      for (let i = 0; i < n; i++) {
        ctx.fillStyle = hsl(base + r() * 6, 42 + r() * 10, 40 + r() * 10);
        ctx.fillRect(0, i * ph, w, ph);
        for (let g = 0; g < 9; g++) {
          ctx.strokeStyle = `rgba(60,30,10,${0.12 + r() * 0.15})`;
          ctx.lineWidth = 1 + r() * 1.5;
          ctx.beginPath();
          const y = i * ph + r() * ph;
          ctx.moveTo(0, y);
          ctx.bezierCurveTo(w * 0.3, y + (r() - 0.5) * 8, w * 0.6, y + (r() - 0.5) * 8, w, y);
          ctx.stroke();
        }
        ctx.fillStyle = "#2a170b";
        ctx.fillRect(0, i * ph, w, 4);
        const cut = r() * w;
        ctx.fillRect(cut, i * ph, 4, ph);
        ctx.fillStyle = "rgba(40,24,12,0.35)";
        ctx.fillRect(cut + 12, i * ph + ph / 2 - 1.5, 3, 3);
        ctx.fillRect(cut - 12, i * ph + ph / 2 - 1.5, 3, 3);
      }
    },
    { repeat }
  );
}

// Parede enxaimel: reboco claro + vigas escuras + janelas. Devolve mapa de cor e de emissão.
export function timberTex(key: string, plaster: string, beam: string, floors: number) {
  const draw = (emissive: boolean) => (ctx: CanvasRenderingContext2D, w: number, h: number) => {
    ctx.fillStyle = emissive ? "#000" : plaster;
    ctx.fillRect(0, 0, w, h);
    if (!emissive) speckle(ctx, w, h, 13, 1400, 0.08, 3);
    const B = 20;
    const fh = h / floors;
    const win = (x: number, y: number, ww: number, wh: number) => {
      if (emissive) {
        const g = ctx.createLinearGradient(0, y, 0, y + wh);
        g.addColorStop(0, "#ffb54a");
        g.addColorStop(1, "#ff8a2a");
        ctx.fillStyle = g;
        ctx.fillRect(x, y, ww, wh);
        ctx.fillStyle = "#000";
        ctx.fillRect(x + ww / 2 - 3, y, 6, wh);
        ctx.fillRect(x, y + wh / 2 - 3, ww, 6);
        return;
      }
      ctx.fillStyle = beam;
      ctx.fillRect(x - 8, y - 8, ww + 16, wh + 16);
      ctx.fillStyle = "#f3c47e";
      ctx.fillRect(x, y, ww, wh);
      ctx.fillStyle = beam;
      ctx.fillRect(x + ww / 2 - 3, y, 6, wh);
      ctx.fillRect(x, y + wh / 2 - 3, ww, 6);
    };
    if (!emissive) {
      ctx.fillStyle = beam;
      ctx.fillRect(0, 0, w, B);
      ctx.fillRect(0, h - B, w, B);
      ctx.fillRect(0, 0, B, h);
      ctx.fillRect(w - B, 0, B, h);
      for (let f = 1; f < floors; f++) ctx.fillRect(0, f * fh - B / 2, w, B);
      for (let f = 0; f < floors; f++) {
        const y0 = f * fh;
        for (const xx of [w * 0.25, w * 0.5, w * 0.75]) ctx.fillRect(xx - B / 2, y0, B, fh);
        ctx.lineWidth = B * 0.8;
        ctx.strokeStyle = beam;
        ctx.beginPath();
        ctx.moveTo(0, y0 + fh);
        ctx.lineTo(w * 0.25, y0);
        ctx.moveTo(w, y0 + fh);
        ctx.lineTo(w * 0.75, y0);
        ctx.stroke();
      }
    }
    for (let f = 0; f < floors; f++) {
      const y0 = f * fh;
      const wh = fh * 0.38;
      const ww = w * 0.12;
      if (f === floors - 1) {
        // térreo: porta + janela
        if (!emissive) {
          ctx.fillStyle = beam;
          ctx.fillRect(w * 0.44, y0 + fh * 0.25, w * 0.12, fh * 0.75);
          ctx.fillStyle = "#5b3a22";
          ctx.fillRect(w * 0.455, y0 + fh * 0.3, w * 0.09, fh * 0.7);
        }
        win(w * 0.3 - ww / 2, y0 + fh * 0.3, ww, wh);
        win(w * 0.7 - ww / 2, y0 + fh * 0.3, ww, wh);
      } else {
        win(w * 0.375 - ww / 2, y0 + fh * 0.3, ww, wh);
        win(w * 0.625 - ww / 2, y0 + fh * 0.3, ww, wh);
      }
    }
  };
  return {
    map: canvasTex(`timber-${key}`, 512, 512, draw(false)),
    emissive: canvasTex(`timberE-${key}`, 512, 512, draw(true)),
  };
}

export function roofTex(key: string, hue: number, sat: number, light: number) {
  return canvasTex(`roof-${key}`, 512, 512, (ctx, w, h) => {
    const rows = 12;
    const rh = h / rows;
    const r = rng(hue * 7 + light);
    for (let j = 0; j < rows; j++) {
      const n = 10;
      const tw = w / n;
      for (let i = -1; i <= n; i++) {
        const x = i * tw + (j % 2 ? tw / 2 : 0);
        ctx.fillStyle = hsl(hue + (r() - 0.5) * 8, sat, light + (r() - 0.5) * 10);
        ctx.beginPath();
        ctx.moveTo(x + 2, j * rh);
        ctx.lineTo(x + tw - 2, j * rh);
        ctx.lineTo(x + tw - 2, j * rh + rh * 0.75);
        ctx.quadraticCurveTo(x + tw / 2, j * rh + rh * 1.15, x + 2, j * rh + rh * 0.75);
        ctx.closePath();
        ctx.fill();
      }
      ctx.fillStyle = "rgba(0,0,0,0.35)";
      ctx.fillRect(0, j * rh + rh - 3, w, 3);
    }
  });
}

export function stoneBlockTex(repeat: [number, number]) {
  return canvasTex(
    "stoneblock",
    512,
    256,
    (ctx, w, h) => {
      ctx.fillStyle = "#4b453d";
      ctx.fillRect(0, 0, w, h);
      const rows = 4;
      const rh = h / rows;
      const r = rng(31);
      for (let j = 0; j < rows; j++) {
        let x = j % 2 ? -40 : 0;
        while (x < w) {
          const bw = 70 + r() * 70;
          ctx.fillStyle = hsl(30 + r() * 15, 10 + r() * 10, 48 + r() * 16);
          ctx.fillRect(x + 3, j * rh + 3, bw - 6, rh - 6);
          x += bw;
        }
      }
      speckle(ctx, w, h, 33, 1200, 0.12, 3);
      // musgo
      for (let i = 0; i < 60; i++) {
        ctx.fillStyle = `rgba(80,120,50,${0.2 + r() * 0.3})`;
        ctx.beginPath();
        ctx.arc(r() * w, h - r() * 40, 4 + r() * 10, 0, 7);
        ctx.fill();
      }
    },
    { repeat }
  );
}

// Mapa de normais de ondulação para a água (ruído suave, sem emenda).
export function waterNormalTex(repeat: [number, number]) {
  return canvasTex(
    "waternormal",
    256,
    256,
    (ctx, w, h) => {
      const H = new Float32Array(w * h);
      const r = rng(77);
      const waves = Array.from({ length: 10 }, () => ({
        kx: Math.round((r() - 0.5) * 10),
        ky: Math.round((r() - 0.5) * 10),
        p: r() * 6.28,
        a: 0.5 + r(),
      }));
      for (let y = 0; y < h; y++)
        for (let x = 0; x < w; x++) {
          let v = 0;
          for (const q of waves) v += q.a * Math.sin(((q.kx * x) / w + (q.ky * y) / h) * 6.283 + q.p);
          H[y * w + x] = v;
        }
      const img = ctx.createImageData(w, h);
      for (let y = 0; y < h; y++)
        for (let x = 0; x < w; x++) {
          const dx = H[y * w + ((x + 1) % w)] - H[y * w + ((x - 1 + w) % w)];
          const dy = H[((y + 1) % h) * w + x] - H[((y - 1 + h) % h) * w + x];
          const s = 0.35;
          const o = (y * w + x) * 4;
          img.data[o] = 128 - dx * s * 40;
          img.data[o + 1] = 128 - dy * s * 40;
          img.data[o + 2] = 255;
          img.data[o + 3] = 255;
        }
      ctx.putImageData(img, 0, 0);
    },
    { repeat, color: false }
  );
}

export function strawTex() {
  return canvasTex(
    "straw",
    256,
    256,
    (ctx, w, h) => {
      ctx.fillStyle = "#dcbc62";
      ctx.fillRect(0, 0, w, h);
      const r = rng(41);
      for (let i = 0; i < 400; i++) {
        ctx.strokeStyle = `rgba(${140 + r() * 60},${100 + r() * 50},30,0.5)`;
        ctx.lineWidth = 1 + r();
        const x = r() * w,
          y = r() * h,
          a = r() > 0.5 ? 0.7 : -0.7;
        ctx.beginPath();
        ctx.moveTo(x, y);
        ctx.lineTo(x + Math.cos(a) * 14, y + Math.sin(a) * 14);
        ctx.stroke();
      }
    },
    { repeat: [2, 2] }
  );
}
