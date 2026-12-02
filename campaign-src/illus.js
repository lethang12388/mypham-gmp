// 3D-style SVG illustrations (glossy gradients, soft shadows). viewBox 0 0 400 400.
const defs = (c, c2) => `
<defs>
 <radialGradient id="g" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="#FFFFFF" stop-opacity=".95"/><stop offset=".25" stop-color="${c2}"/><stop offset="1" stop-color="${c}"/></radialGradient>
 <linearGradient id="l" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="${c2}"/><stop offset="1" stop-color="${c}"/></linearGradient>
 <radialGradient id="sh" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#000" stop-opacity=".22"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
 <radialGradient id="bg" cx="50%" cy="45%" r="60%"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="${c2}" stop-opacity=".35"/></radialGradient>
</defs>`;
const shadow = (y = 350, w = 120) => `<ellipse cx="200" cy="${y}" rx="${w}" ry="18" fill="url(#sh)"/>`;
const hl = (x, y, rx, ry, rot = -30) => `<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="#fff" opacity=".55" transform="rotate(${rot} ${x} ${y})"/>`;

const ICON = {
  drop: () => `${shadow(355, 90)}<path d="M200 50 C200 50 290 170 290 240 A90 90 0 0 1 110 240 C110 170 200 50 200 50Z" fill="url(#g)"/>${hl(165, 215, 22, 48)}<circle cx="232" cy="285" r="10" fill="#fff" opacity=".5"/>
    <path d="M300 90 C300 90 330 130 330 152 A30 30 0 0 1 270 152 C270 130 300 90 300 90Z" fill="url(#g)" opacity=".85"/>`,
  water: () => `${shadow(360, 100)}<path d="M120 80 L280 80 L262 340 Q260 352 248 352 L152 352 Q140 352 138 340 Z" fill="#fff" opacity=".55" stroke="url(#l)" stroke-width="6"/>
    <path d="M128 170 Q200 150 272 170 L262 340 Q260 352 248 352 L152 352 Q140 352 138 340 Z" fill="url(#l)" opacity=".85"/>${hl(160, 250, 12, 60, 0)}
    <circle cx="190" cy="240" r="9" fill="#fff" opacity=".7"/><circle cx="225" cy="290" r="6" fill="#fff" opacity=".7"/><circle cx="210" cy="205" r="5" fill="#fff" opacity=".7"/>`,
  hair: () => `${shadow(362, 110)}<path d="M120 360 C150 260 260 200 230 40" stroke="url(#l)" stroke-width="54" fill="none" stroke-linecap="round"/>
    ${[0, 1, 2, 3, 4, 5].map(i => { const t = i / 6; const x = 128 + t * 108 + (i % 2) * 6, y = 330 - t * 270; return `<path d="M${x - 26} ${y + 6} q26 -26 52 0" stroke="#fff" stroke-width="6" fill="none" opacity=".75"/>`; }).join("")}
    ${hl(170, 230, 8, 70, 30)}`,
  follicle: () => `${shadow(365, 130)}<rect x="60" y="120" width="280" height="230" rx="40" fill="url(#bg)" stroke="url(#l)" stroke-width="6"/>
    <path d="M60 170 Q200 150 340 170" stroke="url(#l)" stroke-width="10" fill="none"/>
    <ellipse cx="200" cy="300" rx="34" ry="40" fill="url(#g)"/><path d="M200 262 L200 40" stroke="url(#l)" stroke-width="26" stroke-linecap="round"/>
    <path d="M140 300 C150 240 168 200 176 168" stroke="url(#l)" stroke-width="8" fill="none" opacity=".6"/><path d="M260 300 C250 240 232 200 224 168" stroke="url(#l)" stroke-width="8" fill="none" opacity=".6"/>${hl(188, 290, 8, 16, 0)}`,
  bottle: () => `${shadow(362, 95)}<rect x="168" y="40" width="64" height="50" rx="10" fill="url(#l)"/><rect x="186" y="20" width="28" height="28" rx="6" fill="url(#l)"/>
    <path d="M130 120 Q130 88 165 88 L235 88 Q270 88 270 120 L270 330 Q270 352 248 352 L152 352 Q130 352 130 330Z" fill="url(#g)"/>
    <rect x="152" y="180" width="96" height="110" rx="14" fill="#fff" opacity=".85"/><rect x="168" y="204" width="64" height="10" rx="5" fill="url(#l)"/><rect x="168" y="226" width="48" height="8" rx="4" fill="url(#l)" opacity=".6"/><rect x="168" y="246" width="56" height="8" rx="4" fill="url(#l)" opacity=".6"/>${hl(150, 150, 10, 40, 0)}`,
  leaf: () => `${shadow(360, 110)}<path d="M90 320 C90 160 200 70 330 60 C330 190 250 320 90 320Z" fill="url(#g)"/><path d="M95 315 C160 240 230 160 320 70" stroke="#fff" stroke-width="7" fill="none" opacity=".8"/>
    ${[0, 1, 2, 3].map(i => `<path d="M${140 + i * 42} ${268 - i * 46} l${30 - i * 3} -4" stroke="#fff" stroke-width="5" opacity=".6"/><path d="M${140 + i * 42} ${268 - i * 46} l-4 ${-30 + i * 3}" stroke="#fff" stroke-width="5" opacity=".6"/>`).join("")}${hl(180, 210, 14, 50, 45)}`,
  brain: () => `${shadow(355, 120)}<path d="M200 80 C150 60 95 90 95 140 C60 160 62 220 95 238 C92 290 150 320 200 300 C250 320 308 290 305 238 C338 220 340 160 305 140 C305 90 250 60 200 80Z" fill="url(#g)"/>
    <path d="M200 84 L200 296" stroke="#fff" stroke-width="6" opacity=".7"/><path d="M130 140 q30 20 0 40 q-28 20 6 46" stroke="#fff" stroke-width="6" fill="none" opacity=".6"/><path d="M270 140 q-30 20 0 40 q28 20 -6 46" stroke="#fff" stroke-width="6" fill="none" opacity=".6"/>${hl(140, 120, 22, 12)}`,
  bone: () => `${shadow(355, 130)}<g transform="rotate(-35 200 200)"><rect x="150" y="95" width="100" height="210" rx="40" fill="url(#l)"/>
    <circle cx="160" cy="95" r="48" fill="url(#g)"/><circle cx="240" cy="95" r="48" fill="url(#g)"/><circle cx="160" cy="305" r="48" fill="url(#g)"/><circle cx="240" cy="305" r="48" fill="url(#g)"/>${hl(170, 180, 10, 60, 0)}</g>`,
  gut: () => `${shadow(360, 120)}<path d="M120 100 Q120 70 160 70 L240 70 Q280 70 280 100" stroke="url(#l)" stroke-width="40" fill="none" stroke-linecap="round"/>
    <path d="M280 100 L280 300 Q280 330 250 330 L150 330 Q120 330 120 300 L120 100" stroke="url(#l)" stroke-width="40" fill="none"/>
    <path d="M160 140 q40 -20 80 0 q-40 25 -80 0 M160 200 q40 -20 80 0 q-40 25 -80 0 M160 260 q40 -20 80 0" stroke="url(#g)" stroke-width="26" fill="none" stroke-linecap="round"/>${hl(120, 200, 6, 60, 0)}`,
  liver: () => `${shadow(350, 130)}<path d="M70 170 C70 110 160 90 250 100 C320 108 345 150 330 190 C300 250 200 300 140 300 C95 300 70 240 70 170Z" fill="url(#g)"/>
    <path d="M235 105 C230 170 210 240 160 298" stroke="#fff" stroke-width="6" fill="none" opacity=".6"/>${hl(130, 150, 30, 14, -15)}`,
  kidney: () => `${shadow(355, 120)}<path d="M150 70 C90 70 70 140 80 200 C90 270 140 320 180 300 C210 285 200 250 185 230 C170 210 170 190 185 170 C200 150 215 120 200 95 C190 78 172 70 150 70Z" fill="url(#g)"/>
    <path d="M250 70 C310 70 330 140 320 200 C310 270 260 320 220 300 C190 285 200 250 215 230 C230 210 230 190 215 170 C200 150 185 120 200 95 C210 78 228 70 250 70Z" fill="url(#g)" opacity=".9"/>${hl(120, 140, 14, 36, 10)}`,
  heart: () => `${shadow(360, 110)}<path d="M200 330 C80 250 60 190 60 150 C60 100 100 70 140 70 C170 70 190 90 200 110 C210 90 230 70 260 70 C300 70 340 100 340 150 C340 190 320 250 200 330Z" fill="url(#g)"/>${hl(120, 130, 26, 16)}
    <path d="M90 200 L150 200 L170 160 L200 240 L225 180 L245 200 L310 200" stroke="#fff" stroke-width="8" fill="none" stroke-linejoin="round" opacity=".85"/>`,
  lungs: () => `${shadow(360, 120)}<path d="M200 60 L200 170" stroke="url(#l)" stroke-width="18" stroke-linecap="round"/><path d="M200 160 L160 190 M200 160 L240 190" stroke="url(#l)" stroke-width="12" stroke-linecap="round"/>
    <path d="M175 120 C110 110 70 200 80 280 C86 330 130 340 160 320 C180 305 180 270 180 230Z" fill="url(#g)"/><path d="M225 120 C290 110 330 200 320 280 C314 330 270 340 240 320 C220 305 220 270 220 230Z" fill="url(#g)"/>${hl(115, 220, 10, 40, 10)}${hl(285, 220, 10, 40, -10)}`,
  pill: () => `${shadow(355, 120)}<g transform="rotate(-40 200 200)"><rect x="90" y="150" width="220" height="100" rx="50" fill="#fff"/><path d="M200 150 L260 150 A50 50 0 0 1 260 250 L200 250Z" fill="url(#g)"/><path d="M140 150 L200 150 L200 250 L140 250 A50 50 0 0 1 140 150Z" fill="#F4F1EC"/>${hl(160, 175, 40, 8, 0)}</g>
    <circle cx="300" cy="300" r="34" fill="url(#g)"/><circle cx="110" cy="110" r="22" fill="url(#g)" opacity=".8"/>`,
  moon: () => `${shadow(360, 100)}<path d="M250 70 A140 140 0 1 0 330 250 A110 110 0 1 1 250 70Z" fill="url(#g)"/>${hl(140, 170, 16, 40, 20)}
    <path d="M300 90 l8 18 l18 8 l-18 8 l-8 18 l-8 -18 l-18 -8 l18 -8Z" fill="url(#l)"/><circle cx="330" cy="170" r="7" fill="url(#l)"/>`,
  shield: () => `${shadow(362, 100)}<path d="M200 50 L310 90 L310 190 C310 270 250 320 200 345 C150 320 90 270 90 190 L90 90Z" fill="url(#g)"/>
    <path d="M150 195 L188 232 L258 160" stroke="#fff" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round"/>${hl(140, 130, 14, 36, 10)}`,
  eye: () => `${shadow(330, 130)}<path d="M50 200 Q200 70 350 200 Q200 330 50 200Z" fill="#fff" stroke="url(#l)" stroke-width="8"/><circle cx="200" cy="200" r="72" fill="url(#g)"/><circle cx="200" cy="200" r="30" fill="#1E1E1E" opacity=".85"/><circle cx="180" cy="180" r="14" fill="#fff"/>`,
  bowl: () => `${shadow(355, 130)}<path d="M70 190 L330 190 C330 280 270 330 200 330 C130 330 70 280 70 190Z" fill="url(#g)"/><ellipse cx="200" cy="190" rx="130" ry="26" fill="url(#l)"/>
    <circle cx="160" cy="175" r="26" fill="#fff" opacity=".9"/><circle cx="215" cy="168" r="22" fill="#F2C14E"/><circle cx="255" cy="180" r="20" fill="#7CB342"/><path d="M230 120 L300 60 M250 130 L320 75" stroke="url(#l)" stroke-width="9" stroke-linecap="round"/>${hl(120, 250, 10, 30, 30)}`,
  dna: () => `${shadow(360, 90)}${[...Array(9)].map((_, i) => { const y = 60 + i * 34, x = 60 * Math.sin(i * 0.8); return `<line x1="${200 - x}" y1="${y}" x2="${200 + x}" y2="${y}" stroke="url(#l)" stroke-width="6" opacity=".7"/><circle cx="${200 - x}" cy="${y}" r="16" fill="url(#g)"/><circle cx="${200 + x}" cy="${y}" r="16" fill="url(#g)"/>`; }).join("")}`,
  clock: () => `${shadow(360, 110)}<circle cx="200" cy="200" r="140" fill="url(#g)"/><circle cx="200" cy="200" r="112" fill="#fff" opacity=".9"/><path d="M200 200 L200 120 M200 200 L258 230" stroke="url(#l)" stroke-width="14" stroke-linecap="round"/><circle cx="200" cy="200" r="12" fill="url(#l)"/>
    ${[...Array(12)].map((_, i) => { const a = i * Math.PI / 6; return `<circle cx="${200 + 96 * Math.sin(a)}" cy="${200 - 96 * Math.cos(a)}" r="5" fill="url(#l)"/>`; }).join("")}`,
  scale: () => `${shadow(360, 120)}<rect x="185" y="90" width="30" height="230" rx="10" fill="url(#l)"/><rect x="130" y="320" width="140" height="24" rx="12" fill="url(#l)"/><rect x="70" y="100" width="260" height="16" rx="8" fill="url(#l)"/>
    <path d="M80 116 L50 220 L130 220Z M320 116 L290 220 L370 220Z" stroke="url(#l)" stroke-width="4" fill="none"/><ellipse cx="90" cy="222" rx="50" ry="14" fill="url(#g)"/><ellipse cx="330" cy="222" rx="50" ry="14" fill="url(#g)"/><circle cx="200" cy="90" r="20" fill="url(#g)"/>`,
  flask: () => `${shadow(360, 110)}<path d="M170 60 L230 60 L230 150 L310 310 Q320 340 290 340 L110 340 Q80 340 90 310 L170 150Z" fill="#fff" opacity=".6" stroke="url(#l)" stroke-width="7"/>
    <path d="M140 230 L260 230 L310 310 Q320 340 290 340 L110 340 Q80 340 90 310Z" fill="url(#g)"/><circle cx="170" cy="290" r="12" fill="#fff" opacity=".7"/><circle cx="215" cy="265" r="8" fill="#fff" opacity=".7"/><rect x="160" y="50" width="80" height="16" rx="8" fill="url(#l)"/>`,
  sun: () => `${shadow(365, 100)}<circle cx="200" cy="200" r="90" fill="url(#g)"/>${[...Array(12)].map((_, i) => { const a = i * Math.PI / 6; return `<line x1="${200 + 120 * Math.cos(a)}" y1="${200 + 120 * Math.sin(a)}" x2="${200 + 160 * Math.cos(a)}" y2="${200 + 160 * Math.sin(a)}" stroke="url(#l)" stroke-width="14" stroke-linecap="round"/>`; }).join("")}${hl(170, 165, 26, 14)}`,
  joint: () => `${shadow(362, 120)}<rect x="160" y="40" width="80" height="140" rx="30" fill="url(#l)"/><ellipse cx="200" cy="185" rx="70" ry="40" fill="url(#g)"/><rect x="160" y="220" width="80" height="140" rx="30" fill="url(#l)"/><ellipse cx="200" cy="222" rx="70" ry="30" fill="url(#g)"/>
    <ellipse cx="200" cy="204" rx="58" ry="8" fill="#fff" opacity=".9"/>${hl(180, 100, 8, 40, 0)}`,
  muscle: () => `${shadow(360, 130)}<path d="M80 300 C80 220 120 200 160 200 C150 150 160 90 210 80 C250 72 260 110 240 130 C230 140 215 140 205 150 C250 160 300 180 320 230 C335 270 320 300 290 300Z" fill="url(#g)"/>${hl(260, 220, 30, 14, 20)}`,
};
export function illus(key, c, c2) {
  const body = (ICON[key] || ICON.drop)();
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">${defs(c, c2)}<circle cx="200" cy="200" r="190" fill="url(#bg)"/>${body}</svg>`;
}
export const ICONS = Object.keys(ICON);
