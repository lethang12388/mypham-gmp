# DỰ ÁN TRIỂN KHAI WEBSITE CHO CÁC TÊN MIỀN

> Cách đọc: tài liệu đi theo đúng thứ tự làm. Mỗi giai đoạn có **đầu vào → việc làm → đầu ra (cổng duyệt)**, giống quy trình phát triển sản phẩm: brief → công thức → mẫu thử → test ổn định → sản xuất lô đầu.

---

## 0. Hiện trạng (kiểm tra ngày 08/12/2026)

| Hạng mục | Tình trạng |
|---|---|
| Tên miền đã gắn vào Vercel | `kimgialong.com` (đã xác minh) |
| Nơi quản lý DNS | Cloudflare (nameserver `cullen` / `dell.ns.cloudflare.com`) |
| Website đang chạy trên Vercel | **Chưa có** – tài khoản Vercel chưa có project nào |
| Các tên miền khác | **~30 tên miền** quản lý ở P.A Việt Nam, kiểm kê ngày 28/10/2026 trong tài liệu "Kế hoạch triển khai 30 tên miền". Đã chép vào `danh-muc-ten-mien.csv`; tình trạng lấy theo ngày 28/10, cần kiểm lại |
| Project Vercel cũ | Ngày 28/10 có 5 project (gồm `bio-pama`); ngày 08/12 tài khoản kết nối được có **0 project**. Cần xác nhận đã xoá, hay nằm ở tài khoản/team khác |

---

## 1. Định nghĩa dự án theo 5W1H

| | Câu hỏi | Trả lời cho dự án này |
|---|---|---|
| **What** – Là gì? | Làm gì? | Mỗi tên miền có một website **đúng vai trò**, chạy HTTPS, đo được khách truy cập và nhận được yêu cầu báo giá/đơn hàng. |
| **Why** – Vì sao? | Để được gì? | Tên miền chưa có web giống **vỏ hộp chưa chiết rót**: tốn phí gia hạn mà không bán được. Website là "hồ sơ năng lực" 24/7 cho khách OEM và là nơi khách lẻ kiểm tra độ uy tín (chứng nhận, số công bố). |
| **Who** – Ai làm? | Vai trò | Chủ dự án (anh/chị): duyệt vai trò tên miền, nội dung, hình ảnh. Kỹ thuật (Claude + người hỗ trợ): dựng web, gắn tên miền, đo lường. QA/pháp chế nội bộ: soát câu chữ quảng cáo mỹ phẩm. |
| **When** – Khi nào? | Mốc thời gian | 5 tuần cho tên miền chính, sau đó mỗi tên miền phụ ~1 tuần (xem mục 3). |
| **Where** – Ở đâu? | Hạ tầng | Mã nguồn: repo GitHub này. Chạy web: Vercel. DNS: Cloudflare (giữ nguyên). |
| **How** – Làm thế nào? | Cách làm | Phân vai tên miền → chuẩn bị nội dung → dựng web từ 1 bộ khung dùng chung → gắn tên miền → kiểm thử → go-live → đo và tối ưu hằng tháng. |

---

## 2. Bước 0 – Phân vai cho từng tên miền (làm đầu tiên, quyết định mọi thứ phía sau)

Tư duy giống **xếp danh mục SKU**: mỗi SKU có một vai trò (sản phẩm chủ lực, sản phẩm kéo traffic, sản phẩm phòng vệ giá). Tên miền cũng vậy – có 4 vai trò thường gặp:

| Vai trò | Dùng khi | Ví dụ trong ngành mỹ phẩm | Cần website riêng? |
|---|---|---|---|
| **A. Site thương hiệu / doanh nghiệp** | Tên miền trùng tên công ty | `kimgialong.com` – giới thiệu công ty, nhà máy, chứng nhận | Có – đầy đủ |
| **B. Site gia công OEM/ODM (B2B)** | Muốn tách khách sỉ/thương hiệu đặt gia công | `giacong…com` – quy trình gia công, MOQ, form báo giá | Có – tập trung chuyển đổi |
| **C. Landing sản phẩm / dòng sản phẩm** | Chạy quảng cáo cho 1 dòng (ví dụ serum, kem chống nắng) | `…serum.com` – 1 trang, 1 thông điệp, 1 nút mua/đăng ký | Có – 1 trang |
| **D. Tên miền phòng vệ** | Mua để chống người khác lấy (.vn, .com.vn, gõ sai chính tả) | `kimgialong.vn` → chuyển hướng về `kimgialong.com` | **Không** – chỉ cài chuyển hướng 301 |

**Việc cần làm:** điền cột `vai_tro` trong file [`danh-muc-ten-mien.csv`](danh-muc-ten-mien.csv) cho từng tên miền.
**Cổng duyệt:** mỗi tên miền có đúng 1 vai trò; tên miền vai trò D ghi rõ chuyển về đâu.

---

## 2A. Kiến trúc thương hiệu: Kim Gia Long là mẹ, các thương hiệu khác là con (chốt 08/12/2026)

Mô hình **thương hiệu bảo chứng**: mỗi thương hiệu con có tên, bao bì, khách hàng riêng, nhưng luôn ghi "Một thương hiệu của Kim Gia Long". Nghĩ theo kiểu nhà máy: Kim Gia Long là **nhà máy + phiếu công bố** (nguồn uy tín), mỗi thương hiệu con là **một dòng sản phẩm** dùng chung uy tín đó.

| Tầng | Thương hiệu | Tên miền chính | Website làm gì |
|---|---|---|---|
| **1 – Mẹ** | **Kim Gia Long** | Cần chốt: `kimgialong.com.vn` (chốt cũ 28/10) hay `kimgialong.com` | Hồ sơ công ty, nhà máy, chứng nhận, **danh sách thương hiệu con**, nhận gia công |
| **2 – Con** | Biopama | `biopama.com` | Web thương hiệu con (enzyme sinh học) |
| | Dymod | `dymod.com` | Web thương hiệu con (chăm sóc tóc, kênh salon) |
| | Reagle | `reagle.vn` | Web thương hiệu con (nhãn hiệu đã đăng ký) |
| | Anwany | `anwany.com` | Web thương hiệu con (chăm sóc tóc) |
| | Degate, Anlacos | `degate.vn`, `anlacos.vn` | Landing tối thiểu |
| | Lustac | `lustac.com` | Trang giữ chỗ "Thương hiệu thuộc Kim Gia Long" |
| **3 – B2B** | Kim Gia Long (gia công) | `giacongmyphamtoc.com` + 4 landing ngách | Thu khách đặt gia công, tất cả về **một form** |

**Quy tắc bắt buộc cho mọi web thương hiệu con** (giống quy định nhãn phụ, ghi giống nhau trên mọi sản phẩm):
1. Chân trang ghi: *"[Tên thương hiệu] – Một thương hiệu của Công ty [tên pháp lý Kim Gia Long]"* + link về web Kim Gia Long.
2. Web Kim Gia Long có mục **"Hệ thương hiệu"** dẫn sang từng web con. Liên kết hai chiều giúp Google hiểu các web cùng một chủ, cộng uy tín cho nhau.
3. Dùng chung bộ khung kỹ thuật (cùng repo, mỗi thương hiệu một thư mục `sites/<ten>`), chỉ đổi logo, màu, nội dung.
4. Chung một nơi nhận khách: form của mọi web đổ về cùng 1 Google Sheet, có cột "nguồn = tên miền" để biết thương hiệu nào ra khách.

**Thứ tự ưu tiên:** Kim Gia Long trước. Biopama và các thương hiệu con làm **sau**, khi web mẹ đã chạy.

---

## 3. Lộ trình 5 giai đoạn

### Giai đoạn 1 – Chuẩn bị (Tuần 1) ≈ "viết brief sản phẩm"

| # | Việc làm | Ví dụ cụ thể | Người làm |
|---|---|---|---|
| 1.1 | Kiểm kê tên miền: nơi mua, ngày hết hạn, ai giữ tài khoản | Đăng nhập nhà đăng ký (Mắt Bão / PA / Tenten / Namecheap…) → ghi ngày hết hạn, **bật tự gia hạn** | Chủ dự án |
| 1.2 | Đưa DNS các tên miền về **một nơi** (Cloudflare) | `kimgialong.com` đã ở Cloudflare → làm tương tự cho tên miền còn lại | Kỹ thuật |
| 1.3 | Chốt vai trò từng tên miền (mục 2) | | Chủ dự án |
| 1.4 | Chốt 1 hành động chính cho mỗi site | Site A: "Gửi yêu cầu tư vấn"; Site B: "Nhận báo giá gia công"; Site C: "Mua ngay / Nhắn Zalo" | Chủ dự án |

**Đầu ra:** file danh mục tên miền đã điền đủ + 1 câu mục tiêu cho mỗi site.

### Giai đoạn 2 – Nội dung & hình ảnh (Tuần 2–3) ≈ "chốt công thức"

Danh sách trang tối thiểu cho **site A/B (doanh nghiệp + gia công GMP)**:

| Trang | Nội dung phải có | Tư liệu cần gom |
|---|---|---|
| Trang chủ | Câu định vị 1 dòng + 3 con số năng lực (ví dụ: diện tích nhà xưởng, công suất/tháng, số thương hiệu đã gia công) + nút liên hệ | Ảnh nhà xưởng, logo khách hàng (nếu được phép) |
| Giới thiệu | Lịch sử, đội ngũ R&D, **chứng nhận CGMP-ASEAN**, ISO (nếu có) | Bản scan chứng nhận |
| Năng lực sản xuất | Dây chuyền theo dạng bào chế: kem, gel, serum, lotion, sữa rửa mặt, dầu gội… | Ảnh/video từng dây chuyền |
| Quy trình gia công | 6–8 bước: tư vấn → nghiên cứu công thức → mẫu thử → công bố mỹ phẩm → thiết kế bao bì → sản xuất → giao hàng | Thời gian từng bước, MOQ |
| Sản phẩm / Danh mục | Mỗi sản phẩm: tên, thành phần chính, công dụng, **số phiếu công bố** | Bảng thông tin sản phẩm |
| Liên hệ / Báo giá | Form ngắn (tên, SĐT, loại sản phẩm, số lượng dự kiến), nút Zalo, bản đồ | Hotline, Zalo OA, địa chỉ |
| Chính sách | Bảo mật thông tin, đổi trả (nếu bán lẻ) | |

**Lưu ý pháp lý khi viết nội dung (bắt buộc soát trước khi đăng):**
- Không dùng từ khiến mỹ phẩm bị hiểu như thuốc: *"điều trị", "trị dứt điểm", "đặc trị", "tái tạo tế bào"…* → thay bằng *"hỗ trợ", "giúp da trông…", "dưỡng ẩm"*.
- Công dụng ghi trên web phải khớp với hồ sơ công bố mỹ phẩm đã nộp.
- Nếu web có giỏ hàng/đặt mua trực tuyến: làm thủ tục **thông báo website thương mại điện tử với Bộ Công Thương** (online.gov.vn) trước khi mở bán.

**Đầu ra:** thư mục nội dung (văn bản + ảnh) đã được chủ dự án duyệt.

### Giai đoạn 3 – Dựng web & gắn tên miền (Tuần 3–4) ≈ "làm mẫu thử"

Cách làm kỹ thuật (Claude thực hiện được trong repo này):

```
du-an-web-ten-mien/
└── sites/
    ├── kimgialong/      ← site A, dựng trước
    ├── <ten-mien-2>/    ← dùng lại khung, đổi nội dung + màu
    └── ...
```

- **Một bộ khung dùng chung** cho mọi site (giống dùng chung 1 nền công thức, chỉ đổi hoạt chất & hương): nhanh, đồng bộ, sửa 1 lần áp dụng cho tất cả.
- Mỗi site = **1 project Vercel**, trỏ vào thư mục riêng trong repo. Mỗi lần sửa nội dung và đẩy lên GitHub, Vercel tự cập nhật.

**Các bước gắn `kimgialong.com` (Cloudflare → Vercel):**
1. Tạo project Vercel từ thư mục `sites/kimgialong`.
2. Vào **Vercel → Project → Settings → Domains** → thêm `kimgialong.com` và `www.kimgialong.com`.
3. Vercel hiện ra bản ghi DNS cần tạo (thường là 1 bản ghi **A** cho `@` và 1 bản ghi **CNAME** cho `www`). Lấy **đúng giá trị Vercel hiển thị**.
4. Vào **Cloudflare → DNS** → tạo đúng các bản ghi đó, để chế độ **DNS only (đám mây xám)** để Vercel tự cấp chứng chỉ HTTPS.
5. Chọn 1 bản chính (khuyên dùng `kimgialong.com`), bản còn lại chuyển hướng 301 về bản chính.
6. Chờ 5–30 phút → Vercel báo "Valid Configuration" là xong.

**Tên miền vai trò D (phòng vệ):** không cần project; tạo quy tắc chuyển hướng 301 trên Cloudflare (Rules → Redirect Rules) về site chính.

**Đầu ra:** site chạy được trên tên miền thật, có HTTPS.

### Giai đoạn 4 – Kiểm thử & Go-live (Tuần 5) ≈ "test ổn định, xuất lô đầu"

Checklist trước khi công bố (đánh dấu từng dòng):

- [ ] Mở được cả `https://kimgialong.com` và `https://www.kimgialong.com` (bản phụ tự chuyển về bản chính)
- [ ] Ổ khóa HTTPS hiển thị, không cảnh báo
- [ ] Xem tốt trên điện thoại (khách mỹ phẩm >70% vào từ điện thoại)
- [ ] Gửi thử form báo giá → email/Zalo nhận được trong 1 phút
- [ ] Nút gọi điện / Zalo bấm được trên điện thoại
- [ ] Không còn chữ mẫu, ảnh mẫu
- [ ] Câu chữ đã qua bước soát pháp lý (mục Giai đoạn 2)
- [ ] Gắn Google Analytics 4 + Google Search Console, gửi sơ đồ trang (sitemap)
- [ ] Tạo hồ sơ Google Business (Google Maps) trỏ về website
- [ ] Tốc độ tải trang chủ < 3 giây trên 4G

**Đầu ra:** site công khai + báo cáo checklist.

### Giai đoạn 5 – Vận hành (hằng tháng) ≈ "theo dõi sau bán hàng"

| Việc | Tần suất | Chỉ số theo dõi |
|---|---|---|
| Xem số khách truy cập, số form báo giá | Hằng tuần | Lượt truy cập, tỷ lệ gửi form |
| Đăng 2–4 bài kiến thức (ví dụ: "Quy trình công bố mỹ phẩm mất bao lâu?", "MOQ gia công serum là bao nhiêu?") | Hằng tháng | Số bài, thứ hạng từ khóa |
| Cập nhật sản phẩm / chứng nhận mới | Khi có thay đổi | |
| Kiểm tra hạn tên miền, tự gia hạn | Hằng quý | Không tên miền nào hết hạn |

---

## 4. Thứ tự triển khai các tên miền

1. **Kim Gia Long (thương hiệu mẹ)** – làm trước, đủ 5 giai đoạn, tạo bộ khung chuẩn và mục "Hệ thương hiệu".
2. **Tên miền chỉ chuyển hướng** (`.vn` phụ, tên miền sản phẩm) – cài quy tắc chuyển hướng trên Cloudflare, làm trong 1 buổi.
3. **Cụm B2B gia công** (`giacongmyphamtoc.com` + landing ngách) – dùng lại khung và form của KGL.
4. **Thương hiệu con** (Biopama, Dymod, Reagle, Anwany, Degate, Anlacos) – dùng lại khung, mỗi web ~1 tuần, chủ yếu là thời gian chuẩn bị nội dung. Trang bán hàng chạy quảng cáo vẫn để ở Webcake như kế hoạch 28/10.

---

## 5. Gói hosting & chi phí: Vercel và Netlify (kiểm tra ngày 08/12/2026)

**Hiện trạng:** tài khoản `Lê Thăng's projects` đang ở **gói Hobby (miễn phí)**. Hệ thống thanh toán của Vercel báo tài khoản chưa có gói trả phí.

| Tiêu chí | Hobby (đang dùng) | Pro (đề xuất) |
|---|---|---|
| Giá | 0 đ | 20 USD/tháng (1 người deploy, kèm 20 USD tín dụng sử dụng/tháng) |
| **Dùng cho kinh doanh** | **Không** – điều khoản Vercel: chỉ dùng "cá nhân hoặc phi thương mại"; Vercel có quyền gỡ site không báo trước | **Có** |
| Số website (project) | 200 | Không giới hạn |
| Tên miền / 1 website | 50 | Không giới hạn |
| Băng thông | 100 GB/tháng | 1 TB/tháng, vượt ~0,15 USD/GB |
| Lượt deploy/ngày | 100 | 6.000 |
| Khi vượt giới hạn | Site bị tạm dừng, thường phải chờ 30 ngày | Tính thêm phí theo mức dùng |
| Dùng thử | – | 14 ngày, 1 lần/tài khoản; hết hạn mà không thêm thẻ thì tự về Hobby |

**Kết luận:** giới hạn **số lượng** của Hobby vẫn đủ cho vài chục tên miền. Lý do phải lên **Pro** là **pháp lý/rủi ro**: site doanh nghiệp, gia công, bán hàng là mục đích thương mại. Để ở Hobby thì vi phạm điều khoản, và site có thể bị gỡ đúng lúc đang chạy quảng cáo.

**Ước tính chi phí 1 năm:** 20 USD × 12 = **240 USD/năm** (khoảng 6 triệu đồng) cho **toàn bộ** các website. Không tính phí theo số tên miền. Website giới thiệu doanh nghiệp/landing có lưu lượng vừa phải thường nằm trong phần tín dụng 20 USD đã kèm theo gói.

**Thời điểm nâng cấp:** dựng và chạy thử trên Hobby (Giai đoạn 1–3), **nâng cấp Pro trước khi go-live** (Giai đoạn 4). Như vậy không tốn phí trong lúc chưa có khách truy cập.

**Cách nâng cấp (chủ tài khoản tự làm, cần thẻ Visa/Master quốc tế):** Vercel Dashboard → chọn team → **Settings → Billing** → **Upgrade to Pro** → nhập thẻ.


### 5.1. So sánh với Netlify (repo này đang được nối với 1 site Netlify)

Netlify tính phí theo **credit** (giống "điểm" trả trước). Mỗi việc trừ một số credit (theo tài liệu Netlify, ngày 08/12/2026):

| Việc | Trừ credit |
|---|---|
| 1 GB dữ liệu gửi tới khách xem web | 20 |
| 1 lần đăng bản mới lên web chính thức (deploy) | 15 |
| 10.000 lượt tải (request) | 2 |
| Form liên hệ/báo giá | **Miễn phí, không giới hạn** |

| Tiêu chí | Vercel Hobby | Vercel Pro | Netlify Free | Netlify Personal | Netlify Pro |
|---|---|---|---|---|---|
| Giá/tháng | 0 | 20 USD | 0 | 9 USD | 20 USD |
| Dùng cho kinh doanh | **Không** | Có | Có (điều khoản không cấm) | Có | Có |
| Băng thông có sẵn | 100 GB | 1 TB | 300 credit ≈ tối đa 15 GB | 1.000 credit ≈ tối đa 50 GB | 3.000 credit ≈ tối đa 150 GB |
| Số website | 200 | Không giới hạn | 500 | 500 | 500 |
| Form báo giá có sẵn | Không (phải nối dịch vụ ngoài) | Không (phải nối dịch vụ ngoài) | Có, miễn phí | Có, miễn phí | Có, miễn phí |
| Khi dùng hết | Tạm dừng site | Tính thêm phí | **Tạm dừng TẤT CẢ site** đến tháng sau | Tạm dừng tất cả site, trừ khi bật tự nạp thêm (500 credit = 5 USD) | Như Personal (1.500 credit = 10 USD) |

**Ước tính cho 1 site doanh nghiệp/gia công cỡ vừa** (ước tính của Claude, không phải số của Netlify): khoảng 5.000 lượt xem/tháng, trang khoảng 2 MB → ~10 GB (200 credit), 4 lần cập nhật nội dung (60 credit), lượt tải (~30 credit). Tổng **~290 credit/site/tháng**.
- Netlify Free (300 credit): chỉ vừa đủ **1 site**. Chạy quảng cáo tăng traffic là toàn bộ site tắt.
- Netlify Personal (1.000 credit): khoảng **3 site** cỡ này.
- Vercel Pro (1 TB): dư cho **vài chục site** cỡ này.

**Đề xuất:**
1. **Chọn Vercel Pro (20 USD/tháng)** nếu có từ 3 tên miền có web thật trở lên hoặc sẽ chạy quảng cáo. Lý do: băng thông lớn gấp ~7 lần Netlify Pro cùng giá; vượt mức thì tính thêm phí chứ không tắt site; tên miền `kimgialong.com` đã gắn sẵn ở Vercel. Form báo giá nối qua email hoặc Google Sheets.
2. **Chọn Netlify Personal (9 USD/tháng)** nếu chỉ có 1–2 site, lưu lượng nhỏ và muốn tiết kiệm. Ưu điểm là form báo giá miễn phí có sẵn. Bắt buộc **bật tự nạp credit** để site không bị tắt.
3. **Chỉ dùng 1 nhà cung cấp** để khỏi trả phí 2 nơi. Nếu chọn Vercel thì ngắt kết nối Netlify với repo này (site Netlify `friendly-mochi-6e499e`), và ngược lại.

---

## 6. Site `kimgialong.com` – đang dựng (bắt đầu 08/12/2026)

**Quyết định đã chốt:** dùng **Vercel Pro**. Dựng `kimgialong.com` trước, vai trò **A + B** (giới thiệu doanh nghiệp + nhận gia công OEM/ODM). Nếu vai trò khác, báo để chỉnh.

**Mã nguồn:** `sites/kimgialong/`. Đây là site tĩnh (HTML/CSS) nên tải nhanh, không cần build và gần như không tốn tài nguyên.

| File | Dùng để |
|---|---|
| `index.html` | Trang chủ: dịch vụ, sản phẩm gia công, quy trình 8 bước, năng lực, hỏi đáp, form báo giá |
| `chinh-sach-bao-mat.html` | Chính sách bảo mật (cần có khi thu thập SĐT khách) |
| `assets/main.js` | **Điền hotline và Zalo ở đầu file.** Nút gọi/Zalo trên toàn site tự cập nhật |
| `api/lien-he.js` | Nhận form báo giá, chuyển vào Google Sheets |
| `../../tich-hop/google-sheets-nhan-form.gs` | Đoạn mã dán vào Google Sheets để nhận khách, có hướng dẫn cài 10 phút ngay trong file |

**Việc cần điền trước go-live** (các ô **màu vàng** trên web nháp):
- [ ] Số liệu nổi bật: số năm kinh nghiệm, số thương hiệu đã gia công, công suất/tháng
- [ ] Thời gian từng bước trong quy trình 8 bước; MOQ; thời gian làm mẫu
- [ ] Địa chỉ nhà máy, diện tích, số người R&D, các dạng bào chế sản xuất được
- [ ] Tên chứng nhận thực tế (chỉ ghi chứng nhận đã có giấy)
- [ ] Hotline/Zalo, email, địa chỉ; tên pháp lý công ty, mã số thuế
- [ ] Ảnh nhà xưởng thật (thay hình minh hoạ chai lọ)
- [ ] Cài Google Sheets nhận form, rồi điền `LEAD_WEBHOOK_URL` + `LEAD_WEBHOOK_SECRET` trên Vercel

**Khi go-live:**
1. Xoá dải "Bản nháp" và dòng `noindex` trong 3 file HTML; mở `robots.txt` theo hướng dẫn trong file.
2. Nâng cấp Vercel Pro (mục 5).
3. Gắn tên miền vào project, tạo bản ghi DNS trên Cloudflare theo giá trị Vercel đưa ra (mục 3 – Giai đoạn 3), chọn chế độ *DNS only*.
4. Chạy checklist Giai đoạn 4.

---

## 7. Việc anh/chị cần cung cấp để bắt đầu

1. ~~Danh sách tên miền~~ → đã có ~30 tên miền từ kế hoạch 28/10, xem `danh-muc-ten-mien.csv`.
2. ~~Vai trò tên miền~~ → đã chốt kiến trúc mẹ–con (mục 2A).
3. **Chốt tên miền chính của Kim Gia Long:** `kimgialong.com.vn` (như chốt 28/10) hay chuyển sang `kimgialong.com`.
4. Tư liệu cho web Kim Gia Long: logo, ảnh nhà xưởng, chứng nhận, hotline/Zalo, email nhận báo giá, tên pháp lý + MST.
5. Mỗi thương hiệu con: logo + 1 câu mô tả (dùng cho mục "Hệ thương hiệu").
