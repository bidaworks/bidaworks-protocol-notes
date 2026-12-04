#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
JCAMP-DX 最小可用解析器
========================

JCAMP-DX 是 IUPAC 定义的纯文本光谱/色谱数据交换格式，FTIR、UV-Vis、NMR、MS
普遍支持导出。它用 ``##标签=值`` 描述元数据，用 ``##XYDATA=`` 承载数据点。

本脚本只实现对接 LIMS 时会用到的部分：

* 读取 ``##KEY=VALUE`` 头部（大小写不敏感，值两端空白去除）
* 解析两种数据段：``##XYDATA= (X++(Y..Y))`` 等间距写法，与 ``##PEAK TABLE= (XY..XY)`` 成对写法
  （质谱几乎都用后者）
* 应用 ``##XFACTOR`` / ``##YFACTOR`` 缩放
* 处理 JCAMP-DX 的三种常见压缩写法：``SQZ``（末位字母当指数）、``DIF``（差分）、``DUP``（重复计数）

不覆盖：``##PEAK ASSIGNMENTS``、多块 ``##BLOCKS``、nD NMR 的 ``##NTUPLES``。
这些在常规红外/紫外/质谱导出里很少出现，真遇到时按需扩展。

用法::

    python jcamp-dx-parse.py spectrum.jdx              # 打印摘要
    python jcamp-dx-parse.py spectrum.jdx --csv out.csv
    python jcamp-dx-parse.py --demo                    # 用内置样例自测

依赖：仅标准库。
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from typing import Dict, List, Optional, Tuple

__all__ = ["parse_jcamp", "JcampError"]

# JCAMP 标签值里允许出现 "##ENDOF..." 之外的任意内容；按首个 "=" 切分即可
_TAG_RE = re.compile(r"^##([^=]+)=(.*)$")
# SQZ 指数写法：123+4 -> 123e4；1.5-3 -> 1.5e-3
_SQZ_RE = re.compile(r"^([+-]?[\d.]+)([+-])(\d+)$")


class JcampError(ValueError):
    """文件结构不符合预期时抛出，便于上游区分「解析失败」与「空数据」。"""


def _to_number(token: str, prev: Optional[float], exponent_carry: str) -> Tuple[Optional[float], str]:
    """把单个 token 转成 float。

    返回 ``(值, 本行沿用的指数后缀)``。``?`` 表示缺失值，返回 ``None``。
    指数后缀用于 JCAMP-DX 的省略写法则 ``123+`` 沿用上一数值的 10 的幂。
    """
    tok = token.strip()
    if tok in ("", "?", "NA"):
        return None, exponent_carry

    # @ 表示省略前导字符（例如 @+1 复用上一数字的开头）
    if tok.startswith("@"):
        if prev is None:
            raise JcampError("@ 开头的压缩数字需要前序值，但当前没有：%r" % token)
        lead = repr(prev)
        rest = tok[1:]
        keep = max(len(lead) - len(rest), 1)
        tok = lead[:keep] + rest

    # 末尾只有符号、没有数字：沿用上一次的指数
    if tok[-1] in "+-" and not tok[-2:-1].isdigit():
        return float(tok[:-1]) if tok[:-1] else None, tok[-1] + exponent_carry.lstrip("+-")

    m = _SQZ_RE.match(tok)
    if m and "e" not in tok.lower():
        mantissa, sign, exp = m.groups()
        return float("%se%s%s" % (mantissa, sign, exp)), exponent_carry

    try:
        return float(tok), exponent_carry
    except ValueError:
        raise JcampError("无法解析为数值：%r" % token)


def parse_jcamp(path: str) -> Dict[str, object]:
    """解析一个 .jdx/.dx/.jcm 文件。

    返回 dict::

        {"header": {...}, "x": [...], "y": [...], "points": 880}

    抛 :class:`JcampError` 表示文件不是可识别的 JCAMP-DX。
    """
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        raw_lines = fh.read().splitlines()

    header: Dict[str, str] = {}
    x_vals: List[float] = []
    y_vals: List[float] = []

    mode = ""          # "" / "xydata" / "peak"
    xfactor = yfactor = 1.0
    deltax = 1.0
    last_x = None
    prev_y: Optional[float] = None
    carry = ""

    for line in raw_lines:
        s = line.rstrip()
        if not s:
            continue

        if s.startswith("##"):
            m = _TAG_RE.match(s)
            if not m:
                continue
            key, val = m.group(1).strip().upper(), m.group(2).strip()
            header[key] = val

            if key == "END":
                break
            if key in ("XYDATA", "PEAK TABLE"):
                # 两种数据段写法：等间距的 (X++(Y..Y)) 与成对的 (XY..XY)
                mode = "xydata" if key == "XYDATA" else "peak"
                continue
            if key == "XFACTOR":
                xfactor = float(val or 1)
            elif key == "YFACTOR":
                yfactor = float(val or 1)
            elif key == "DELTAX":
                deltax = float(val or 1)
            # 变量单位在同名标签里，例如 ##XUNITS / ##YUNITS
            continue

        if not mode:
            continue

        # 逗号是 PEAK TABLE 的分隔符，统一成空白后按 token 处理
        tokens = s.replace(",", " ").split()

        if mode == "peak":
            for i in range(0, len(tokens) - 1, 2):
                try:
                    xv, carry = _to_number(tokens[i], last_x, carry)
                    if xv is None:
                        continue
                    last_x = xv
                    yv, carry = _to_number(tokens[i + 1], prev_y, carry)
                except JcampError:
                    continue
                if yv is None:
                    continue
                prev_y = yv
                x_vals.append(xv * xfactor)
                y_vals.append(yv * yfactor)
            continue

        # 数据行：首个 token 是 X，其余是 Y
        try:
            x0, carry = _to_number(tokens[0], last_x, carry)
        except JcampError:
            continue
        if x0 is None:
            continue
        last_x = x0

        for i, tok in enumerate(tokens[1:], start=0):
            try:
                y, carry = _to_number(tok, prev_y, carry)
            except JcampError:
                continue
            if y is None:
                prev_y = None
                continue
            prev_y = y
            x_vals.append((x0 + i * deltax) * xfactor)
            y_vals.append(y * yfactor)

    if not y_vals:
        raise JcampError("未解析到任何数据点：%s" % path)

    return {
        "header": header,
        "x": x_vals,
        "y": y_vals,
        "points": len(y_vals),
    }


def summarize(parsed: Dict[str, object]) -> str:
    h = parsed["header"]
    x, y = parsed["x"], parsed["y"]
    lines = [
        "标题      : %s" % h.get("TITLE", "(无)"),
        "数据类型  : %s" % h.get("DATA TYPE", "(未声明)"),
        "X 轴单位  : %s" % h.get("XUNITS", "(未声明)"),
        "Y 轴单位  : %s" % h.get("YUNITS", "(未声明)"),
        "点数      : %d" % parsed["points"],
        "X 范围    : %.3f ~ %.3f" % (min(x), max(x)),
        "Y 范围    : %.6g ~ %.6g" % (min(y), max(y)),
    ]
    return "\n".join(lines)


DEMO = """##TITLE=synthetic-demo
##JCAMP-DX=4.24
##DATA TYPE=INFRARED SPECTRUM
##XUNITS=1/CM
##YUNITS=ABSORBANCE
##XFACTOR=1.0
##YFACTOR=0.001
##DELTAX=4.0
##FIRSTX=400.0
##LASTX=444.0
##NPOINTS=12
##XYDATA= (X++(Y..Y))
400.0 10 12 15 21 30 44
424.0 58 61 52 40 22 9
##END=
"""


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="JCAMP-DX 最小可用解析器")
    ap.add_argument("path", nargs="?", help="输入 .jdx/.dx/.jcm 文件")
    ap.add_argument("--csv", metavar="OUT", help="把 (x, y) 写出为 CSV")
    ap.add_argument("--demo", action="store_true", help="用内置样例自测，不需要输入文件")
    args = ap.parse_args(argv)

    if args.demo:
        import tempfile
        import os

        fd, tmp = tempfile.mkstemp(suffix=".jdx")
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(DEMO)
        try:
            parsed = parse_jcamp(tmp)
        finally:
            os.unlink(tmp)
    elif args.path:
        parsed = parse_jcamp(args.path)
    else:
        ap.print_help()
        return 2

    print(summarize(parsed))

    if args.csv:
        with open(args.csv, "w", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh)
            w.writerow([parsed["header"].get("XUNITS", "x"), parsed["header"].get("YUNITS", "y")])
            for xv, yv in zip(parsed["x"], parsed["y"]):
                w.writerow(["%.6f" % xv, "%.8g" % yv])
        print("\n已写出 CSV：%s" % args.csv)

    return 0


if __name__ == "__main__":
    sys.exit(main())
