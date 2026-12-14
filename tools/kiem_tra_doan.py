#!/usr/bin/env python3
"""Kiểm tra luật Rank Math: mỗi đoạn văn (thẻ <p>, <li>) không quá 120 từ.

Cách dùng:
    python3 tools/kiem_tra_doan.py file.html
    cat mau.txt | python3 tools/kiem_tra_doan.py -

Mặc định giới hạn 120 từ (đổi bằng --max 120).
"""
import re
import sys


def dem_tu(s: str) -> int:
    # bỏ thẻ HTML, gộp khoảng trắng
    s = re.sub(r"<[^>]+>", " ", s)
    return len(s.split())


def main() -> int:
    args = sys.argv[1:]
    max_tu = 120
    if "--max" in args:
        i = args.index("--max")
        max_tu = int(args[i + 1])
        del args[i:i + 2]
    if not args:
        print(__doc__)
        return 1
    data = sys.stdin.read() if args[0] == "-" else open(args[0], encoding="utf-8").read()

    # lấy từng khối <p ...>...</p> và <li>...</li>
    khoi = re.findall(r"<(p|li)\b[^>]*>(.*?)</\1>", data, flags=re.S | re.I)
    loi = 0
    for i, (tag, noi_dung) in enumerate(khoi, 1):
        n = dem_tu(noi_dung)
        trang_thai = "OK " if n <= max_tu else "LỖI"
        if n > max_tu:
            loi += 1
        print(f"{trang_thai} <{tag}> #{i}: {n} từ")
    print(f"\nTổng: {len(khoi)} đoạn | Vượt {max_tu} từ: {loi}")
    return 1 if loi else 0


if __name__ == "__main__":
    raise SystemExit(main())
