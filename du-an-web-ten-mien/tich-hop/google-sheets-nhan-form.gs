/**
 * NHẬN FORM BÁO GIÁ TỪ WEBSITE VÀO GOOGLE SHEETS (+ email báo khách mới)
 *
 * Cách cài (khoảng 10 phút):
 * 1. Tạo 1 Google Sheet mới, đặt tên "Khach hang website".
 * 2. Menu Tiện ích mở rộng → Apps Script → xoá code mẫu, dán toàn bộ file này.
 * 3. Sửa 2 dòng CẤU HÌNH bên dưới (SECRET và EMAIL_BAO).
 * 4. Bấm Triển khai → Tùy chọn triển khai mới → Loại: Ứng dụng web
 *      - Thực thi với tư cách: Tôi
 *      - Người có quyền truy cập: Bất kỳ ai
 *    → Triển khai → cấp quyền → sao chép "URL ứng dụng web".
 * 5. Trên Vercel: Project kimgialong → Settings → Environment Variables:
 *      LEAD_WEBHOOK_URL    = URL vừa sao chép
 *      LEAD_WEBHOOK_SECRET = giống hệt SECRET bên dưới
 *    → Redeploy.
 */

// ===== CẤU HÌNH =====
const SECRET = "doi-chuoi-bi-mat-nay";      // chuỗi bất kỳ, khó đoán
const EMAIL_BAO = "";                         // email nhận thông báo khách mới, để trống nếu không cần
// ====================

const COT = ["Thời gian", "Họ tên", "SĐT/Zalo", "Email", "Sản phẩm", "Số lượng", "Ghi chú", "Trang gửi", "Trạng thái"];

function doPost(e) {
  try {
    const d = JSON.parse(e.postData.contents || "{}");
    if (d.secret !== SECRET) return traVe({ ok: false, error: "forbidden" });

    const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheets()[0];
    if (sheet.getLastRow() === 0) {
      sheet.appendRow(COT);
      sheet.setFrozenRows(1);
    }
    // Thêm dấu ' trước để Sheets không tự đổi SĐT thành số / công thức
    const an = (v) => "'" + String(v || "");
    sheet.appendRow([
      new Date(d.thoi_gian || Date.now()),
      an(d.ho_ten), an(d.so_dien_thoai), an(d.email),
      an(d.loai_san_pham), an(d.so_luong), an(d.ghi_chu), an(d.trang),
      "Mới",
    ]);

    if (EMAIL_BAO) {
      MailApp.sendEmail(
        EMAIL_BAO,
        "[Website] Khách mới: " + d.ho_ten + " – " + d.so_dien_thoai,
        "Họ tên: " + d.ho_ten + "\nSĐT/Zalo: " + d.so_dien_thoai + "\nEmail: " + (d.email || "") +
        "\nSản phẩm: " + (d.loai_san_pham || "") + "\nSố lượng: " + (d.so_luong || "") +
        "\nGhi chú: " + (d.ghi_chu || "") + "\n\nXem danh sách: " + SpreadsheetApp.getActiveSpreadsheet().getUrl()
      );
    }
    return traVe({ ok: true });
  } catch (err) {
    return traVe({ ok: false, error: String(err) });
  }
}

function traVe(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}
