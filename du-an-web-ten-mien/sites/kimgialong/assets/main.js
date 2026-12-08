// ===== THÔNG TIN LIÊN HỆ – điền 1 lần ở đây, các nút gọi/Zalo tự cập nhật =====
const LIEN_HE = {
  hotline: "",   // ví dụ "0901234567"
  zalo: "",      // số Zalo hoặc Zalo OA, ví dụ "0901234567"
};
// ==========================================================================

(function () {
  const toggle = document.querySelector(".nav-toggle");
  const menu = document.getElementById("menu");
  if (toggle && menu) {
    toggle.addEventListener("click", () => {
      const open = menu.classList.toggle("open");
      toggle.setAttribute("aria-expanded", String(open));
    });
    menu.addEventListener("click", (e) => {
      if (e.target.closest("a")) {
        menu.classList.remove("open");
        toggle.setAttribute("aria-expanded", "false");
      }
    });
  }

  const digits = (s) => String(s || "").replace(/[^\d]/g, "");
  if (digits(LIEN_HE.hotline)) {
    document.querySelectorAll(".js-call").forEach((a) => (a.href = "tel:" + digits(LIEN_HE.hotline)));
  }
  if (digits(LIEN_HE.zalo)) {
    document.querySelectorAll(".js-zalo").forEach((a) => {
      a.href = "https://zalo.me/" + digits(LIEN_HE.zalo);
      a.target = "_blank";
      a.rel = "noopener";
    });
  }

  const nam = document.getElementById("nam");
  if (nam) nam.textContent = new Date().getFullYear();

  const form = document.getElementById("form-bao-gia");
  if (!form) return;
  const status = form.querySelector(".form-status");
  const button = form.querySelector('button[type="submit"]');

  const show = (type, msg) => {
    status.className = "form-status " + type;
    status.textContent = msg;
  };

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const data = Object.fromEntries(new FormData(form).entries());
    if (!data.ho_ten.trim()) return show("err", "Vui lòng nhập họ và tên.");
    if (digits(data.so_dien_thoai).length < 9) return show("err", "Vui lòng nhập số điện thoại hợp lệ.");
    if (data.email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(data.email)) return show("err", "Email chưa đúng định dạng.");

    button.disabled = true;
    button.textContent = "Đang gửi…";
    try {
      const res = await fetch("/api/lien-he", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ ...data, trang: location.href }),
      });
      if (!res.ok) throw new Error(String(res.status));
      form.reset();
      show("ok", "Đã nhận yêu cầu! Chuyên viên sẽ liên hệ bạn trong 24 giờ làm việc.");
    } catch (err) {
      const goi = digits(LIEN_HE.hotline) ? " hoặc gọi " + LIEN_HE.hotline : "";
      show("err", "Chưa gửi được. Vui lòng thử lại sau ít phút" + goi + ".");
    } finally {
      button.disabled = false;
      button.textContent = "Gửi yêu cầu báo giá";
    }
  });
})();
