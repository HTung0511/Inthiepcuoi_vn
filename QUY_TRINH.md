# Quy trình làm 1 mẫu (theo yêu cầu)

1. **Nhận mã số mẫu** từ người dùng (ví dụ: `HD543`, `DT45`, `HM120`…).
2. **Tìm ảnh đúng mã** trong `Thiệp_cưới_inthiepcuoihanoi.vn_2027.zip`
   (Thiệp Ánh Kim hoặc Thiệp Gập 3) bằng `tools/tim_anh.py <mã>`.
3. **Xem ảnh thật** — kiểm tra: màu nền/chủ đạo, hoa/lá/hoạ tiết, chữ
   (monogram, Save the Date, Thank You…), kiểu thiệp (gập 3 phủ lớp ánh kim),
   phong cách (Châu Âu tối giản, vintage, hiện đại…).
4. **Điền vào `Mau.txt` — chỉ đổi tên mẫu + mô tả sản phẩm**, giữ nguyên
   cấu trúc, thứ tự mục, HTML và các dòng giá/dịch vụ đi kèm:
   - Dòng 1 / SKU: `Thiệp <Loại> <Tên phân biệt> <Mã>`
   - Tagline: 2–3 từ tiếng Anh, **khác nhau cho từng mẫu**
   - URL: slug không dấu của tên đầy đủ, đúng thư mục loại thiệp
     (`thiep-anh-kim` / `thiep-gap-3` — xác nhận khi làm mẫu Gập 3 đầu tiên)
   - Tiêu đề SEO: tên đầy đủ + `New 2027-2028`
   - Thẻ mô tả + đoạn mô tả dài: mô tả đúng màu sắc/hoạ tiết/cấu trúc
     nhìn thấy trong ảnh, chất liệu giấy, dịch vụ in/đính kèm
   - HTML: giữ nguyên `<section>`/style; chỉ đổi tên in đậm, cụm trong
     ngoặc, câu mô tả và tiêu đề `<h3>` theo tên mẫu
5. **Chống trùng tên:** các mẫu cùng màu sắc phải đặt tên phân biệt khác
   nhau (khác hoa/hoạ tiết, khác tính từ màu, khác Tagline). Mỗi tên đã dùng
   được ghi vào `ten-da-dung.md` và kiểm tra trước khi chốt.
6. **Xuất kết quả trực tiếp trong chat** (người dùng copy vào WordPress).
   KHÔNG ghi nội dung mẫu ra file trong workspace — quá dài. Workspace chỉ
   giữ: `Mau.txt` (mẫu gốc), `DANH_MUC_MAU.md`, `QUY_TRINH.md`,
   `ten-da-dung.md` (chỉ 1 dòng/mẫu: mã + tên + tagline + màu).

## Mẫu tham chiếu đã đối chiếu với ảnh

- `HD543 TN543` — nền kem, hoa mẫu đơn + lá vàng gold vẽ nét, monogram
  H&N, Save the Date, gập 3 phủ lớp ánh kim, Châu Âu tối giản → tên mẫu trong
  `Mau.txt`: *Thiệp Ánh Kim Hoa Mẫu Đơn Kem HD543 TN543*, Tagline *Quiet Bloom*.
  Mô tả trong `Mau.txt` khớp ảnh thật.

## Hai bộ mẫu — dùng đúng bộ theo mã

### A. Thiệp Ánh Kim (`Mau.txt`)
- Giá <100 thiệp: **320k**; in ảnh 1000đ, in sơ đồ 300đ, in mặt ngoài 300đ,
  phong bì 1000đ.
- HTML khung nền kem `#FDFBF7`, viền `#EADBC8`, chữ `#333333`, tiêu đề `#8C6239`.
- Mô tả phải có: "gập 3 được phủ lớp ánh kim" + "giấy ánh kim cao cấp 200–230gsm".
- URL: `/bo-suu-tap/thiep-anh-kim/...`

### B. Thiệp Gập 3 tầm trung 2027–2028 (40 mẫu, KHÔNG ÁNH KIM)
Template chuẩn: xem `Mau_Gap3.txt`.
- **Không được nhắc "ánh kim"**, không nhắc 200–230gsm.
- Giá trọn gói <100 thiệp: **300.000đ**; in ảnh cưới 1.000đ/chiếc, in sơ đồ
  chỉ đường 300đ/chiếc, in thông tin mặt ngoài 300đ/chiếc, phong bì đồng bộ
  1.000đ/chiếc.
- HTML khung nền xanh `#f4f8fc`, viền `#c9dcf0`, chữ `#334155`, tiêu đề
  `#0f4c81`, box lưu ý viền trái `#1e5a96`, kết bằng câu cam kết chỉnh sửa
  miễn phí.
- Giọng mô tả: "mẫu thiệp cưới giá rẻ với tone màu …, kết hợp cùng họa tiết …",
  "có thể in thêm tên dâu rể ở mặt ngoài", "bộ sưu tập cưới 2027–2028 của
  In Thiệp Cưới Hà Nội".
- Đặt tên theo `TU_VUNG_DAT_TEN.md`: gọi đúng loài hoa/hoạ tiết + màu theo
  ngôn ngữ thiết kế (Trắng Ngà, Vàng Champagne, Xanh Sage, Đỏ Đô, Hồng Phấn…),
  công thức `Thiệp Gập 3 <Tên/hoa> <Tone màu> <MÃ>`. Dùng kho 40 tên dự phòng
  trong file đó, gạch tên đã dùng.
- URL: xác nhận slug thư mục (`thiep-gap-3`).

### Quy trình chung cho cả hai bộ
1. Nhận mã → `python3 tools/tim_anh.py <mã> --extract`.
2. Xem ảnh: màu nền/chủ đạo, hoa/hoạ tiết, chữ, kiểu gập, phong cách.
3. Điền: tên sản phẩm + SKU + Tagline + URL + SEO title + thẻ mô tả + HTML
   mô tả ngắn theo đúng bộ (A hoặc B).
4. **Chỉ đổi tên mẫu và mô tả sản phẩm** — không đổi cấu trúc/style.
   - **LUẬT RANK MATH: mỗi đoạn văn ≤ 120 từ.** Đoạn giới thiệu giữ **một `<p>`
     duy nhất** — KHÔNG tách thành nhiều đoạn (làm xấu bố cục). Mục tiêu
     100–118 từ; nếu vượt thì rút gọn câu chữ, gộp ý, bỏ từ đệm.
     Tự kiểm bằng `python3 tools/kiem_tra_doan.py <file.html>` (hoặc `-` để
     đọc stdin) trước khi xuất ra chat.
5. **Xuất trực tiếp ra chat (không ghi file kết quả) — ĐÚNG 4 PHẦN, mỗi phần
   một khối text riêng để người dùng copy:**
   1. **Tên mẫu thiệp** — `Thiệp Gập 3 <Tên/hoa> <Tone màu> <MÃ>`
   2. **Tiêu đề SEO** — `<Tên mẫu> <MÃ> HOT New 2027-2028>` (có chữ HOT)
   3. **Thẻ mô tả** — 1 đoạn text, ~100–110 từ
   4. **Mô tả ngắn và những lưu ý — HTML WordPress** — đúng template bộ
      (xanh `#f4f8fc` cho Gập 3, kem `#FDFBF7` cho Ánh Kim), đoạn giới thiệu
      **1 `<p>` duy nhất ≤ 120 từ**.
   KHÔNG xuất SKU / Tagline / URL nữa (trừ khi người dùng yêu cầu lại).
6. Ghi 1 dòng vào `ten-da-dung.md`; các mẫu cùng màu phải khác tên + tagline.
