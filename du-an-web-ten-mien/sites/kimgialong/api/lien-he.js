// Nhận form báo giá và chuyển tiếp sang Google Sheets (hoặc dịch vụ khác) qua webhook.
// Cấu hình trên Vercel: Project → Settings → Environment Variables
//   LEAD_WEBHOOK_URL = URL Web App của Google Apps Script (xem tich-hop/google-sheets-nhan-form.gs)
//   LEAD_WEBHOOK_SECRET = chuỗi bí mật bất kỳ, điền giống trong Apps Script

const FIELDS = {
  ho_ten: 100,
  so_dien_thoai: 20,
  email: 120,
  loai_san_pham: 60,
  so_luong: 40,
  ghi_chu: 2000,
  trang: 300,
};

function clean(body) {
  const out = {};
  for (const [key, max] of Object.entries(FIELDS)) {
    out[key] = String(body?.[key] ?? "").trim().slice(0, max);
  }
  return out;
}

module.exports = async function handler(req, res) {
  if (req.method !== "POST") {
    res.setHeader("Allow", "POST");
    return res.status(405).json({ ok: false, error: "method_not_allowed" });
  }

  let body = req.body;
  if (typeof body === "string") {
    try { body = JSON.parse(body); } catch { body = {}; }
  }

  // Bẫy bot: trường ẩn "website" phải để trống
  if (body && body.website) return res.status(200).json({ ok: true });

  const lead = clean(body);
  if (!lead.ho_ten || lead.so_dien_thoai.replace(/\D/g, "").length < 9) {
    return res.status(400).json({ ok: false, error: "invalid" });
  }
  if (lead.email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(lead.email)) {
    return res.status(400).json({ ok: false, error: "invalid_email" });
  }

  const url = process.env.LEAD_WEBHOOK_URL;
  if (!url) {
    console.error("LEAD_WEBHOOK_URL chưa được cấu hình – form chưa lưu được dữ liệu.");
    return res.status(503).json({ ok: false, error: "not_configured" });
  }

  const payload = {
    ...lead,
    thoi_gian: new Date().toISOString(),
    secret: process.env.LEAD_WEBHOOK_SECRET || "",
  };

  try {
    const r = await fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
      redirect: "follow",
    });
    if (!r.ok) throw new Error("webhook status " + r.status);
    // Apps Script luôn trả 200; kiểm tra thêm nội dung { ok: true }
    const text = await r.text();
    let reply = null;
    try { reply = JSON.parse(text); } catch { /* webhook khác có thể không trả JSON */ }
    if (reply && reply.ok === false) throw new Error("webhook từ chối: " + (reply.error || "unknown"));
    return res.status(200).json({ ok: true });
  } catch (err) {
    console.error("Gửi lead thất bại:", err.message);
    return res.status(502).json({ ok: false, error: "forward_failed" });
  }
};
