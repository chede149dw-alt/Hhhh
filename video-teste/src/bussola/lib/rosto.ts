// Rostos 2D pintados na frente da cabeça-cubo. Cada expressão vira uma textura (com cache).
import { canvasTex } from "./tex";

export type Olhos = "normal" | "bolinha" | "fechado" | "feliz" | "determinado" | "baixo" | "semi" | "branco";
export type Boca = "reta" | "sorriso" | "o" | "aberta" | "tremida" | "fechadaTriste" | "nenhuma";
export type Sobrancelha = "normal" | "alta" | "brava" | "triste" | "nenhuma";

export type Expr = {
  olhos: Olhos;
  boca: Boca;
  sob: Sobrancelha;
  suor?: boolean;
  lagrima?: boolean;
  raiva?: boolean;
  corado?: boolean;
  olharX?: number; // -1..1 (pupila para os lados)
  olharY?: number; // -1..1 (pupila para baixo = +)
  barba?: string; // cor da barba pintada (Guardião)
  sobCor?: string; // cor da sobrancelha
  sobGrossa?: boolean;
  pisca?: boolean; // piscadela: o olho direito (na imagem) fecha em arco
};

const S = 512;
const INK = "#1b1210";

function eye(ctx: CanvasRenderingContext2D, cx: number, cy: number, e: Expr, side: number) {
  const ox = (e.olharX ?? 0) * 10;
  const oy = (e.olharY ?? 0) * 10;
  ctx.lineCap = "round";
  ctx.lineJoin = "round";
  switch (e.olhos) {
    case "bolinha": {
      ctx.fillStyle = "#fff";
      ctx.strokeStyle = INK;
      ctx.lineWidth = 9;
      ctx.beginPath();
      ctx.arc(cx, cy, 40, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
      ctx.fillStyle = INK;
      ctx.beginPath();
      ctx.arc(cx + ox * 1.4, cy + oy * 1.4, 11, 0, Math.PI * 2);
      ctx.fill();
      break;
    }
    case "branco": {
      // olho sem pupila: anel escuro borrado e miolo branco
      const g = ctx.createRadialGradient(cx, cy, 20, cx, cy, 50);
      g.addColorStop(0, "rgba(30,40,52,0.95)");
      g.addColorStop(0.7, "rgba(40,52,66,0.55)");
      g.addColorStop(1, "rgba(60,70,90,0)");
      ctx.fillStyle = g;
      ctx.beginPath();
      ctx.arc(cx, cy, 50, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = "#ffffff";
      ctx.beginPath();
      ctx.ellipse(cx, cy, 25, 33, 0, 0, Math.PI * 2);
      ctx.fill();
      break;
    }
    case "fechado": {
      ctx.strokeStyle = INK;
      ctx.lineWidth = 11;
      ctx.beginPath();
      ctx.moveTo(cx - 28, cy + 2);
      ctx.quadraticCurveTo(cx, cy + 12, cx + 28, cy + 2);
      ctx.stroke();
      break;
    }
    case "feliz": {
      ctx.strokeStyle = INK;
      ctx.lineWidth = 11;
      ctx.beginPath();
      ctx.moveTo(cx - 28, cy + 8);
      ctx.quadraticCurveTo(cx, cy - 22, cx + 28, cy + 8);
      ctx.stroke();
      break;
    }
    default: {
      // oval preto com brilho branco; "determinado" e "semi" cortam o topo
      ctx.save();
      if (e.olhos === "determinado" || e.olhos === "semi") {
        ctx.beginPath();
        const cut = e.olhos === "semi" ? 6 : -8;
        // corte inclinado para dentro (cara de foco)
        ctx.moveTo(cx - 60, cy + cut + (side > 0 ? 14 : -4));
        ctx.lineTo(cx + 60, cy + cut + (side > 0 ? -4 : 14));
        ctx.lineTo(cx + 60, cy + 80);
        ctx.lineTo(cx - 60, cy + 80);
        ctx.closePath();
        ctx.clip();
      }
      const ry = e.olhos === "baixo" ? 30 : 36;
      ctx.fillStyle = INK;
      ctx.beginPath();
      ctx.ellipse(cx + ox, cy + oy, 28, ry * 1.12, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = "#fff";
      ctx.beginPath();
      ctx.arc(cx + ox - 8, cy + oy - 13, 9.5, 0, Math.PI * 2);
      ctx.fill();
      ctx.beginPath();
      ctx.arc(cx + ox + 8, cy + oy + 12, 4, 0, Math.PI * 2);
      ctx.fill();
      ctx.restore();
      if (e.olhos === "determinado" || e.olhos === "semi") {
        ctx.strokeStyle = INK;
        ctx.lineWidth = 9;
        ctx.beginPath();
        const cut = e.olhos === "semi" ? 6 : -8;
        ctx.moveTo(cx - 30, cy + cut + (side > 0 ? 10 : -1));
        ctx.lineTo(cx + 30, cy + cut + (side > 0 ? -1 : 10));
        ctx.stroke();
      }
    }
  }
}

function brow(ctx: CanvasRenderingContext2D, cx: number, cy: number, e: Expr, side: number) {
  if (e.sob === "nenhuma") return;
  ctx.strokeStyle = e.sobCor ?? INK;
  ctx.lineWidth = e.sobGrossa ? 22 : 10;
  ctx.lineCap = "round";
  const y = cy - 66;
  ctx.beginPath();
  // side: -1 olho esquerdo (na imagem), +1 direito. "dentro" = perto do nariz.
  const inX = cx - side * 30;
  const outX = cx + side * 30;
  let inY = y,
    outY = y;
  if (e.sob === "alta") {
    inY = y - 16;
    outY = y - 12;
  }
  if (e.sob === "brava") {
    inY = y + 14;
    outY = y - 10;
  }
  if (e.sob === "triste") {
    inY = y - 12;
    outY = y + 8;
  }
  ctx.moveTo(outX, outY);
  ctx.quadraticCurveTo(cx, Math.min(inY, outY) - 8, inX, inY);
  ctx.stroke();
}

function mouth(ctx: CanvasRenderingContext2D, e: Expr) {
  const cx = S / 2,
    cy = 352;
  ctx.strokeStyle = INK;
  ctx.fillStyle = INK;
  ctx.lineWidth = 9;
  ctx.lineCap = "round";
  ctx.lineJoin = "round";
  switch (e.boca) {
    case "reta":
      ctx.beginPath();
      ctx.moveTo(cx - 22, cy);
      ctx.lineTo(cx + 22, cy);
      ctx.stroke();
      break;
    case "sorriso":
      ctx.beginPath();
      ctx.moveTo(cx - 34, cy - 8);
      ctx.quadraticCurveTo(cx, cy + 26, cx + 34, cy - 8);
      ctx.stroke();
      break;
    case "fechadaTriste":
      ctx.beginPath();
      ctx.moveTo(cx - 26, cy + 8);
      ctx.quadraticCurveTo(cx, cy - 12, cx + 26, cy + 8);
      ctx.stroke();
      break;
    case "o":
      ctx.beginPath();
      ctx.ellipse(cx, cy + 4, 17, 22, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = "#e0505a";
      ctx.beginPath();
      ctx.ellipse(cx, cy + 15, 9, 7, 0, 0, Math.PI * 2);
      ctx.fill();
      break;
    case "aberta":
      ctx.beginPath();
      ctx.moveTo(cx - 34, cy - 8);
      ctx.lineTo(cx + 34, cy - 8);
      ctx.quadraticCurveTo(cx + 30, cy + 40, cx, cy + 40);
      ctx.quadraticCurveTo(cx - 30, cy + 40, cx - 34, cy - 8);
      ctx.fill();
      ctx.fillStyle = "#e0505a";
      ctx.beginPath();
      ctx.ellipse(cx, cy + 28, 18, 9, 0, 0, Math.PI * 2);
      ctx.fill();
      break;
    case "tremida": {
      ctx.lineWidth = 7;
      ctx.beginPath();
      const n = 6;
      for (let i = 0; i <= n; i++) {
        const x = cx - 30 + (60 * i) / n;
        const y = cy + (i % 2 ? -7 : 5);
        if (i === 0) ctx.moveTo(x, y);
        else ctx.lineTo(x, y);
      }
      ctx.stroke();
      break;
    }
  }
}

function sweat(ctx: CanvasRenderingContext2D) {
  const x = 372,
    y = 150;
  ctx.fillStyle = "#4fb4ff";
  ctx.strokeStyle = "#1d5fa8";
  ctx.lineWidth = 5;
  ctx.beginPath();
  ctx.moveTo(x, y - 34);
  ctx.bezierCurveTo(x + 22, y - 4, x + 24, y + 20, x, y + 22);
  ctx.bezierCurveTo(x - 24, y + 20, x - 22, y - 4, x, y - 34);
  ctx.fill();
  ctx.stroke();
  ctx.fillStyle = "rgba(255,255,255,0.85)";
  ctx.beginPath();
  ctx.ellipse(x - 7, y + 4, 4, 8, 0.3, 0, 7);
  ctx.fill();
}

function tear(ctx: CanvasRenderingContext2D, cx: number, cy: number) {
  ctx.fillStyle = "#58b8ff";
  ctx.strokeStyle = "#1d5fa8";
  ctx.lineWidth = 4;
  ctx.beginPath();
  ctx.moveTo(cx - 8, cy + 28);
  ctx.lineTo(cx + 8, cy + 28);
  ctx.lineTo(cx + 9, cy + 110);
  ctx.quadraticCurveTo(cx, cy + 128, cx - 9, cy + 110);
  ctx.closePath();
  ctx.fill();
  ctx.stroke();
}

function anger(ctx: CanvasRenderingContext2D) {
  const x = 380,
    y = 120;
  ctx.strokeStyle = "#e0262e";
  ctx.lineWidth = 10;
  ctx.lineCap = "round";
  for (const [dx, dy] of [
    [-1, -1],
    [1, -1],
    [1, 1],
    [-1, 1],
  ]) {
    ctx.beginPath();
    ctx.moveTo(x + dx * 8, y + dy * 22);
    ctx.quadraticCurveTo(x + dx * 8, y + dy * 8, x + dx * 22, y + dy * 8);
    ctx.stroke();
  }
}

function beard(ctx: CanvasRenderingContext2D, color: string) {
  ctx.fillStyle = color;
  ctx.beginPath();
  ctx.moveTo(40, 280);
  ctx.quadraticCurveTo(70, 330, 150, 318);
  ctx.quadraticCurveTo(256, 300, 362, 318);
  ctx.quadraticCurveTo(442, 330, 472, 280);
  ctx.lineTo(512, 512);
  ctx.lineTo(0, 512);
  ctx.closePath();
  ctx.fill();
  // bigode
  ctx.beginPath();
  ctx.moveTo(256, 318);
  ctx.quadraticCurveTo(200, 300, 168, 345);
  ctx.quadraticCurveTo(220, 332, 256, 340);
  ctx.quadraticCurveTo(292, 332, 344, 345);
  ctx.quadraticCurveTo(312, 300, 256, 318);
  ctx.fill();
  ctx.strokeStyle = "rgba(120,120,130,0.5)";
  ctx.lineWidth = 3;
  for (let i = 0; i < 14; i++) {
    const x = 70 + i * 28;
    ctx.beginPath();
    ctx.moveTo(x, 360 + (i % 3) * 10);
    ctx.lineTo(x + 6, 470);
    ctx.stroke();
  }
}

export function exprKey(e: Expr) {
  return JSON.stringify(e);
}

export function faceTex(e: Expr) {
  return canvasTex(`face-${exprKey(e)}`, S, S, (ctx) => {
    ctx.clearRect(0, 0, S, S);
    if (e.corado) {
      ctx.fillStyle = "rgba(255,110,120,0.35)";
      for (const x of [140, 372]) {
        ctx.beginPath();
        ctx.ellipse(x, 318, 34, 18, 0, 0, 7);
        ctx.fill();
      }
    }
    if (e.barba) beard(ctx, e.barba);
    const L = 186,
      R = 326,
      Y = 252;
    eye(ctx, L, Y, e, -1);
    eye(ctx, R, Y, e.pisca ? { ...e, olhos: "feliz" } : e, 1);
    brow(ctx, L, Y, e, -1);
    brow(ctx, R, Y, e, 1);
    if (e.barba) {
      // boca escura dentro da barba
      if (e.boca !== "nenhuma") {
        ctx.save();
        ctx.translate(0, 16);
        mouth(ctx, e);
        ctx.restore();
      }
    } else mouth(ctx, e);
    if (e.lagrima) tear(ctx, R, Y);
    if (e.suor) sweat(ctx);
    if (e.raiva) anger(ctx);
  });
}
