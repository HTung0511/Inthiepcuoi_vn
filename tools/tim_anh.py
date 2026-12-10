#!/usr/bin/env python3
"""Tìm ảnh đúng mã số mẫu trong file zip của repo.

Cách dùng:
    python3 tools/tim_anh.py HD543
    python3 tools/tim_anh.py DT45
    python3 tools/tim_anh.py --list          # liệt kê tất cả mã
    python3 tools/tim_anh.py HD543 --extract # giải nén ảnh ra _work/

Mã có thể viết liền, có dấu cách, hoặc chỉ phần số (VD: 543, HD543, TN543).
"""
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ZIP = ROOT / "Thiệp_cưới_inthiepcuoihanoi.vn_2027.zip"


def norm(s: str) -> str:
    return "".join(ch for ch in s.upper() if ch.isalnum())


def main() -> int:
    args = [a for a in sys.argv[1:] if a != "--extract"]
    extract = "--extract" in sys.argv
    if not ZIP.exists():
        print(f"Không thấy file zip: {ZIP}", file=sys.stderr)
        return 1
    with zipfile.ZipFile(ZIP) as z:
        names = [n for n in z.namelist() if n.lower().endswith(".jpg")]
        if "--list" in args:
            for n in sorted(names):
                print(n)
            return 0
        if not args:
            print(__doc__)
            return 1
        query = norm(args[0])
        hits = [n for n in names if query in norm(Path(n).name)]
        if not hits:
            print(f"Không tìm thấy ảnh cho mã: {args[0]}", file=sys.stderr)
            print("Các mã có sẵn: chạy với --list", file=sys.stderr)
            return 1
        for h in hits:
            print(h)
            if extract:
                out = ROOT / "_work" / Path(h).name
                out.parent.mkdir(parents=True, exist_ok=True)
                out.write_bytes(z.read(h))
                print(f"  -> đã giải nén: {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
