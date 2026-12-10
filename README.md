# Inthiepcuoi_vn

Kho ảnh mẫu thiệp cưới (70 mẫu) + quy trình điền mô tả sản phẩm.

## Cấu trúc

- `Thiệp_cưới_inthiepcuoihanoi.vn_2027.zip` — ảnh gốc 70 mẫu:
  - `Thiep_Anh_Kim/` — 30 mẫu thiệp Ánh Kim (B2xx, HD5xx, HD705)
  - `Thiep_Gap_3/` — 40 mẫu thiệp Gập 3 (DT, HM, ND)
- `Mau.txt` — mẫu văn bản dùng để điền (tên, Tagline, SKU, URL, SEO title,
  thẻ mô tả, mô tả HTML WordPress). **Chỉ đổi tên mẫu + mô tả sản phẩm.**
- `DANH_MUC_MAU.md` — danh mục đầy đủ 70 mã mẫu kèm tên file ảnh.
- `QUY_TRINH.md` — các bước xử lý khi nhận một mã mẫu.
- `ten-da-dung.md` — sổ tên mẫu đã dùng để chống trùng tên (nhất là các mẫu
  cùng màu sắc).
- `tools/tim_anh.py` — tra ảnh theo mã và giải nén khi cần:

```bash
python3 tools/tim_anh.py HD543          # in đường dẫn ảnh
python3 tools/tim_anh.py DT45 --extract # giải nén ra _work/
python3 tools/tim_anh.py --list         # liệt kê 70 ảnh
```
