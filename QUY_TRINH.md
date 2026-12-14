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

## Lưu ý cần xác nhận khi làm mẫu Gập 3 đầu tiên

- `Mau.txt` hiện là mẫu **Thiệp Ánh Kim** (giá <100 thiệp: 320k; in ảnh
  1000đ/1c, in sơ đồ 300đ/1c, in mặt ngoài 300đ/1c, phong bì 1000đ/1c).
  Với Thiệp Gập 3, cấu trúc thiệp và giá có thể khác — khi nhận mã Gập 3
  đầu tiên sẽ hỏi lại giá/cấu trúc trước khi chốt, trừ khi người dùng bảo
  giữ nguyên như mẫu.
