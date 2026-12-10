#!/usr/bin/env python3
"""看文本是 CRLF 还是 LF，也可以统一成一种。默认只看。"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def count(data: bytes) -> tuple[int, int, int]:
    crlf = data.count(b"\r\n")
    lf = data.count(b"\n") - crlf
    cr = data.count(b"\r") - crlf
    return crlf, lf, cr


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="检查或统一换行。默认不改文件。")
    parser.add_argument("file", type=Path)
    parser.add_argument("--to", choices=["lf", "crlf"], default=None)
    parser.add_argument("-o", "--output", type=Path, default=None)
    args = parser.parse_args(argv)
    path = args.file.expanduser().resolve()
    if not path.is_file():
        print(f"文件不存在：{path}", file=sys.stderr)
        return 2
    data = path.read_bytes()
    if b"\0" in data[:4096]:
        print("看起来像二进制，不处理。", file=sys.stderr)
        return 2
    crlf, lf, cr = count(data)
    sys.stdout.reconfigure(encoding="utf-8")
    print(f"CRLF {crlf}  LF {lf}  单独 CR {cr}")
    if crlf and lf:
        print("两种换行混在一起。")
    if not args.to:
        print("没有改文件。要统一就加 --to lf 或 --to crlf，并指定 -o。")
        return 0
    if args.output is None:
        print("指定 -o，不覆盖原文件。", file=sys.stderr)
        return 2
    dest = args.output.expanduser().resolve()
    if dest == path:
        print("不要覆盖原文件。", file=sys.stderr)
        return 2
    text = data.replace(b"\r\n", b"\n").replace(b"\r", b"\n")
    if args.to == "crlf":
        text = text.replace(b"\n", b"\r\n")
    dest.write_bytes(text)
    print(f"写入 {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
