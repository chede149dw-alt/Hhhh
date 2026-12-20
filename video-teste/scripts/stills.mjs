// Uso: node scripts/stills.mjs <Composição> <pasta> <quadros,separados> [escala]
import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";
import path from "node:path";
import fs from "node:fs";
const [comp, out, frames, scale = "0.5"] = process.argv.slice(2);
fs.mkdirSync(out, { recursive: true });
const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts") });
const browserExecutable = process.env.CHROME || "/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell";
const composition = await selectComposition({ serveUrl, id: comp, browserExecutable, chromiumOptions: { gl: "swangle" } });
for (const f of frames.split(",").map(Number)) {
  const t = Date.now();
  await renderStill({ composition, serveUrl, frame: f, output: path.join(out, `f${String(f).padStart(3, "0")}.png`), scale: Number(scale), timeoutInMilliseconds: 300000, browserExecutable, chromiumOptions: { gl: "swangle" } });
  console.log(`quadro ${f}: ${((Date.now() - t) / 1000).toFixed(1)} s`);
}
