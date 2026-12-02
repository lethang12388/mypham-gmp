import { illus } from "./illus.js";
export const THEME = {
  TOC: { name: "CHĂM SÓC TÓC TẠI NHÀ", c: "#17605C", c2: "#7CCBC3", tint: "#E2F2EF", acc: "#E0A43A" },
  DD: { name: "BIOPAMA · HIỂU VỀ DINH DƯỠNG", c: "#466F27", c2: "#B5D99A", tint: "#ECF4E3", acc: "#E0A43A" },
  SK: { name: "BIOPAMA · SỐNG KHỎE BỐN PHƯƠNG", c: "#1D5687", c2: "#8CC2EE", tint: "#E4EFF9", acc: "#F08A4B" },
  TH: { name: "BIOPAMA · TINH HOA SỐNG KHOẺ", c: "#5E3770", c2: "#CDA7DD", tint: "#F1E8F5", acc: "#D9A441" },
};
const INK = "#22252A", CREAM = "#FFFDF8";
function h(type, style, ...children) {
  const kids = children.flat().filter(x => x !== null && x !== undefined && x !== false);
  return { type, props: { style: { display: "flex", ...style }, children: kids.length === 1 ? kids[0] : kids } };
}
const img = (src, w, hgt) => ({ type: "img", props: { src, width: w, height: hgt, style: { width: w, height: hgt } } });
function hookSize(n) { return n <= 34 ? 88 : n <= 48 ? 80 : n <= 64 ? 72 : n <= 80 ? 64 : 58; }
const q = s => s.replace(/"([^"]*)"/g, "“$1”");
export function card(c) {
  const T = THEME[c.page];
  const svg = illus(c.icon, T.c, T.c2);
  const uri = "data:image/svg+xml;base64," + Buffer.from(svg).toString("base64");
  const src = c.src.length > 72 ? c.src.slice(0, 70) + "…" : c.src;
  return h("div", { width: 1080, height: 1350, background: CREAM, flexDirection: "column", fontFamily: "BVP, BVPV", color: INK },
    h("div", { height: 118, background: T.c, alignItems: "center", justifyContent: "space-between", padding: "0 56px" },
      h("div", { alignItems: "center" },
        h("div", { width: 26, height: 26, borderRadius: 13, background: T.acc, marginRight: 14 }),
        h("div", { fontSize: 31, fontWeight: 800, letterSpacing: 2, color: "#FFFFFF" }, T.name)),
      h("div", { background: "#FFFFFF", color: T.c, fontSize: 30, fontWeight: 800, padding: "8px 24px", borderRadius: 32 }, `NGÀY ${c.d}/30`)),
    h("div", { padding: "34px 56px 0 56px", alignItems: "flex-start", justifyContent: "space-between" },
      h("div", { flexDirection: "column", width: 560 },
        h("div", { alignSelf: "flex-start", background: T.tint, color: T.c, fontSize: 28, fontWeight: 800, letterSpacing: 2, padding: "8px 20px", borderRadius: 12 }, c.label),
        h("div", { marginTop: 26, fontSize: 40, fontWeight: 800, color: T.c, lineHeight: 1.2 }, "Bạn có biết…"),
        h("div", { marginTop: 14, fontSize: 34, fontWeight: 600, color: "#4A4F57", lineHeight: 1.32 }, q(c.title))),
      img(uri, 400, 400)),
    h("div", { flexGrow: 1 }),
    h("div", { padding: "0 56px", fontSize: hookSize(c.hook.length), fontWeight: 800, lineHeight: 1.16, color: INK }, q(c.hook)),
    h("div", { flexGrow: 1 }),
    h("div", { margin: "0 56px", background: T.tint, borderRadius: 26, borderLeft: `12px solid ${T.c}`, padding: "24px 32px", flexDirection: "column" },
      h("div", { fontSize: 26, fontWeight: 800, color: T.c, letterSpacing: 2, marginBottom: 8 }, "ĐIỀU NÊN BIẾT"),
      h("div", { fontSize: 38, fontWeight: 600, lineHeight: 1.28 }, q(c.fact))),
    h("div", { margin: "22px 56px 26px 56px", fontSize: 24, fontWeight: 600, color: "#7A7F86", lineHeight: 1.3 }, "Nguồn: " + q(src)),
    h("div", { height: 96, background: T.c, alignItems: "center", justifyContent: "space-between", padding: "0 56px" },
      h("div", { fontSize: 29, fontWeight: 800, color: "#FFFFFF" }, "Theo dõi trang để hiểu sâu hơn mỗi ngày"),
      h("div", { fontSize: 27, fontWeight: 600, color: "#FFFFFF", opacity: 0.85 }, "Lưu · Chia sẻ")));
}
