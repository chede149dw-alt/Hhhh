// Texturas novas do filme 2 (Canvas2D).
import { canvasTex } from "../bussola/lib/tex";
import { rng } from "../bussola/lib/util";

// pedra irregular (base das casas, muros, arco)
function pedras(ctx: CanvasRenderingContext2D, x0: number, y0: number, w: number, h: number, seed: number, tint: [number, number, number], tam = 46) {
  const r = rng(seed);
  ctx.fillStyle = `rgb(${tint[0] * 0.55},${tint[1] * 0.55},${tint[2] * 0.55})`;
  ctx.fillRect(x0, y0, w, h);
  for (let y = y0; y < y0 + h; y += tam * 0.62) {
    let x = x0 - r() * tam;
    while (x < x0 + w) {
      const ww = tam * (0.7 + r() * 0.8);
      const k = 0.82 + r() * 0.3;
      ctx.fillStyle = `rgb(${Math.min(255, tint[0] * k)},${Math.min(255, tint[1] * k)},${Math.min(255, tint[2] * k)})`;
      const rr = 7;
      const xx = x + 2,
        yy = y + 2,
        bw = ww - 4,
        bh = tam * 0.62 - 4;
      ctx.beginPath();
      ctx.moveTo(xx + rr, yy);
      ctx.lineTo(xx + bw - rr, yy);
      ctx.quadraticCurveTo(xx + bw, yy, xx + bw, yy + rr);
      ctx.lineTo(xx + bw, yy + bh - rr);
      ctx.quadraticCurveTo(xx + bw, yy + bh, xx + bw - rr, yy + bh);
      ctx.lineTo(xx + rr, yy + bh);
      ctx.quadraticCurveTo(xx, yy + bh, xx, yy + bh - rr);
      ctx.lineTo(xx, yy + rr);
      ctx.quadraticCurveTo(xx, yy, xx + rr, yy);
      ctx.fill();
      ctx.fillStyle = "rgba(255,255,255,0.12)";
      ctx.fillRect(xx + 3, yy + 2, bw - 6, 4);
      ctx.fillStyle = "rgba(0,0,0,0.12)";
      ctx.fillRect(xx + 3, yy + bh - 5, bw - 6, 4);
      x += ww;
    }
  }
}
export function pedraTex(key: string, tint: [number, number, number], repeat: [number, number], tam = 46) {
  return canvasTex(`pedra-${key}`, 512, 512, (ctx, w, h) => pedras(ctx, 0, 0, w, h, 7, tint, tam), { repeat });
}

// fachada: térreo de pedra, andares de reboco, janelas com veneziana e floreira, porta de madeira
export function fachadaTex(key: string, reboco: string, pedra: [number, number, number], madeira: string, andares: number, porta: boolean, seed = 1) {
  const draw = (emissive: boolean) => (ctx: CanvasRenderingContext2D, w: number, h: number) => {
    const r = rng(seed);
    const fh = h / andares;
    if (emissive) {
      ctx.fillStyle = "#000";
      ctx.fillRect(0, 0, w, h);
    } else {
      ctx.fillStyle = reboco;
      ctx.fillRect(0, 0, w, h);
      for (let i = 0; i < 900; i++) {
        ctx.fillStyle = `rgba(${r() > 0.5 ? 255 : 90},${r() > 0.5 ? 240 : 70},${r() > 0.5 ? 220 : 50},${0.06 * r()})`;
        ctx.fillRect(r() * w, r() * h, 4 + r() * 16, 3 + r() * 10);
      }
      pedras(ctx, 0, h - fh, w, fh, seed + 3, pedra, 40);
      // cunhais de pedra
      for (let y = 0; y < h - fh; y += 34) {
        ctx.fillStyle = `rgb(${pedra[0] * 0.95},${pedra[1] * 0.95},${pedra[2] * 0.95})`;
        ctx.fillRect(0, y, (y / 34) % 2 ? 26 : 40, 30);
        ctx.fillRect(w - ((y / 34) % 2 ? 26 : 40), y, (y / 34) % 2 ? 26 : 40, 30);
      }
      ctx.fillStyle = "rgba(0,0,0,0.25)";
      ctx.fillRect(0, h - fh - 6, w, 8);
    }
    const janela = (cx: number, y: number, ww: number, wh: number) => {
      if (emissive) {
        const g = ctx.createLinearGradient(0, y, 0, y + wh);
        g.addColorStop(0, "#ffcf7a");
        g.addColorStop(1, "#ff9a3a");
        ctx.fillStyle = g;
        ctx.fillRect(cx - ww / 2, y, ww, wh);
        ctx.fillStyle = "#000";
        ctx.fillRect(cx - 3, y, 6, wh);
        ctx.fillRect(cx - ww / 2, y + wh * 0.45, ww, 6);
        return;
      }
      // venezianas abertas
      ctx.fillStyle = madeira;
      ctx.fillRect(cx - ww / 2 - ww * 0.55, y - 4, ww * 0.5, wh + 8);
      ctx.fillRect(cx + ww / 2 + ww * 0.05, y - 4, ww * 0.5, wh + 8);
      ctx.fillStyle = "rgba(0,0,0,0.22)";
      for (let k = 0; k < 6; k++) {
        ctx.fillRect(cx - ww / 2 - ww * 0.55, y + k * (wh / 6) + 4, ww * 0.5, 4);
        ctx.fillRect(cx + ww / 2 + ww * 0.05, y + k * (wh / 6) + 4, ww * 0.5, 4);
      }
      ctx.fillStyle = "#efe6d4";
      ctx.fillRect(cx - ww / 2 - 6, y - 6, ww + 12, wh + 12);
      ctx.fillStyle = "#3d4f63";
      ctx.fillRect(cx - ww / 2, y, ww, wh);
      ctx.fillStyle = "rgba(255,255,255,0.18)";
      ctx.beginPath();
      ctx.moveTo(cx - ww / 2, y + wh);
      ctx.lineTo(cx - ww / 2 + ww * 0.5, y);
      ctx.lineTo(cx - ww / 2 + ww * 0.7, y);
      ctx.lineTo(cx - ww / 2 + ww * 0.2, y + wh);
      ctx.fill();
      ctx.fillStyle = "#efe6d4";
      ctx.fillRect(cx - 3, y, 6, wh);
      ctx.fillRect(cx - ww / 2, y + wh * 0.45, ww, 6);
      // floreira
      ctx.fillStyle = "#6a4a2e";
      ctx.fillRect(cx - ww / 2 - 8, y + wh + 6, ww + 16, 14);
      const flores = ["#e2493c", "#f2c14e", "#e86aa0", "#ffffff"];
      for (let k = 0; k < 7; k++) {
        ctx.fillStyle = "#4f7a3a";
        ctx.beginPath();
        ctx.arc(cx - ww / 2 + (k + 0.5) * (ww / 7), y + wh + 4, 7, 0, 7);
        ctx.fill();
        ctx.fillStyle = flores[Math.floor(r() * flores.length)];
        ctx.beginPath();
        ctx.arc(cx - ww / 2 + (k + 0.5) * (ww / 7) + 2, y + wh, 4, 0, 7);
        ctx.fill();
      }
    };
    for (let f = 0; f < andares; f++) {
      const y0 = f * fh;
      const wh = fh * 0.42,
        ww = w * 0.13;
      const terreo = f === andares - 1;
      if (terreo && porta) {
        if (!emissive) {
          ctx.fillStyle = `rgb(${pedra[0] * 0.75},${pedra[1] * 0.75},${pedra[2] * 0.75})`;
          ctx.beginPath();
          ctx.moveTo(w * 0.4, y0 + fh);
          ctx.lineTo(w * 0.4, y0 + fh * 0.36);
          ctx.arc(w * 0.5, y0 + fh * 0.36, w * 0.1, Math.PI, 0);
          ctx.lineTo(w * 0.6, y0 + fh);
          ctx.fill();
          ctx.fillStyle = madeira;
          ctx.beginPath();
          ctx.moveTo(w * 0.42, y0 + fh);
          ctx.lineTo(w * 0.42, y0 + fh * 0.38);
          ctx.arc(w * 0.5, y0 + fh * 0.38, w * 0.08, Math.PI, 0);
          ctx.lineTo(w * 0.58, y0 + fh);
          ctx.fill();
          ctx.fillStyle = "rgba(0,0,0,0.25)";
          for (const xx of [0.46, 0.5, 0.54]) ctx.fillRect(w * xx - 1, y0 + fh * 0.32, 3, fh * 0.68);
          ctx.fillStyle = "#d8b45a";
          ctx.beginPath();
          ctx.arc(w * 0.555, y0 + fh * 0.7, 5, 0, 7);
          ctx.fill();
        }
        janela(w * 0.22, y0 + fh * 0.3, ww, wh);
        janela(w * 0.78, y0 + fh * 0.3, ww, wh);
      } else {
        const n = w > 400 ? 3 : 2;
        for (let k = 0; k < n; k++) {
          const cx = w * ((k + 0.5) / n);
          if (emissive && r() < 0.35) continue;
          janela(cx, y0 + fh * 0.28, ww, wh);
        }
      }
    }
  };
  return {
    map: canvasTex(`fach-${key}`, 512, 512, draw(false)),
    emissive: canvasTex(`fachE-${key}`, 512, 512, draw(true)),
  };
}

// silhueta de gente (sombra voando / sombra presa no vidro)
export function silhuetaTex(seed: number) {
  return canvasTex(`silh-${seed}`, 128, 256, (ctx, w, h) => {
    ctx.clearRect(0, 0, w, h);
    const r = rng(seed);
    ctx.fillStyle = "#000";
    const cx = w / 2;
    // cabeça quadrada + cabelo
    ctx.fillRect(cx - 22, 16, 44, 42);
    ctx.beginPath();
    ctx.ellipse(cx, 18, 26, 12 + r() * 8, 0, 0, 7);
    ctx.fill();
    ctx.fillRect(cx - 36, 64, 72, 78); // tronco
    const ab = (r() - 0.5) * 0.8;
    ctx.save();
    ctx.translate(cx - 38, 68);
    ctx.rotate(0.3 + ab);
    ctx.fillRect(-16, 0, 30, 76);
    ctx.restore();
    ctx.save();
    ctx.translate(cx + 38, 68);
    ctx.rotate(-0.3 - ab);
    ctx.fillRect(-14, 0, 30, 76);
    ctx.restore();
    ctx.fillRect(cx - 34, 140, 32, 86);
    ctx.fillRect(cx + 2, 140, 32, 86);
  });
}
