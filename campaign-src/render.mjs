import satori from "satori"; import { Resvg } from "@resvg/resvg-js"; import fs from "fs"; import { card } from "./card.js";
const F = p => fs.readFileSync("node_modules/@fontsource/" + p); const fonts = [];
for (const w of [600, 800]) for (const [s, n] of [["latin", "BVP"], ["vietnamese", "BVPV"]]) fonts.push({ name: n, data: F(`be-vietnam-pro/files/be-vietnam-pro-${s}-${w}-normal.woff`), weight: w, style: "normal" });
const [file, outdir, ...only] = process.argv.slice(2);
const P = JSON.parse(fs.readFileSync(file, "utf8")); fs.mkdirSync(outdir, { recursive: true });
for (const c of P) { if (only.length && !only.includes(c.id)) continue;
  const s = await satori(card(c), { width: 1080, height: 1350, fonts });
  fs.writeFileSync(`${outdir}/${c.id}.png`, new Resvg(s, { fitTo: { mode: "width", value: 1080 } }).render().asPng()); }
console.log("ok", P.length);
