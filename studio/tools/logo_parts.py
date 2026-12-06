"""Derive the logo's parts from Assets/logo-wogo.svg, for studio/logo-board.html.

Outputs one SVG fragment of <path id="…"> definitions:
  w-line, w-dots, o1-line, o1-dots, g-line, g-dots, o2-line, o2-dots
      each letter split into its outline and its halftone dots (subpaths under 4.5 units = dots)
  mx-led, mx-screen
      the whole mark resampled on a grid of 8-unit cells: each cell measures the ink it holds;
      led = lit square above a threshold, screen = square sized by coverage
  mx-stack, mx-stack-screen
      the same, WO over GO
  px-o
      the hand-drawn 8 × 8 pixel O (the favicon): a 7 × 7 ring and its depth in half-dots

Usage:
  python3 studio/tools/logo_parts.py [--step 8] [--threshold 0.22] > parts.svg
"""

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "Assets" / "logo-wogo.svg"
LETTERS = ["w", "o1", "g", "o2"]
ARGC = {"M": 2, "L": 2, "H": 1, "V": 1, "C": 6, "S": 4, "Q": 4, "T": 2, "Z": 0}
DOT_MAX = 4.5


def tokens(d):
    return re.findall(r"[A-Za-z]|-?(?:\d+\.?\d*|\.\d+)", d)


def flatten(d, steps=8):
    """Absolute polylines for every subpath; cubic curves sampled in `steps` segments."""
    toks, i, cmd = tokens(d), 0, None
    x = y = sx = sy = 0.0
    cx2 = cy2 = None
    polys, cur = [], []
    while i < len(toks):
        if toks[i].isalpha():
            cmd = toks[i]
            i += 1
        up, rel = cmd.upper(), cmd.islower()
        if up == "Z":
            if cur:
                polys.append(cur)
            cur, x, y = [], sx, sy
            continue
        a = [float(v) for v in toks[i:i + ARGC[up]]]
        i += ARGC[up]
        ox, oy = (x, y) if rel else (0.0, 0.0)
        if up == "M":
            if cur:
                polys.append(cur)
            x, y = ox + a[0], oy + a[1]
            sx, sy, cur = x, y, [(x, y)]
            cmd = "l" if rel else "L"
        elif up == "L":
            x, y = ox + a[0], oy + a[1]
            cur.append((x, y))
        elif up == "H":
            x = (x if rel else 0.0) + a[0]
            cur.append((x, y))
        elif up == "V":
            y = (y if rel else 0.0) + a[0]
            cur.append((x, y))
        elif up in "CS":
            if up == "C":
                p1 = (ox + a[0], oy + a[1])
                p2, p3 = (ox + a[2], oy + a[3]), (ox + a[4], oy + a[5])
            else:
                p1 = (2 * x - cx2, 2 * y - cy2) if cx2 is not None else (x, y)
                p2, p3 = (ox + a[0], oy + a[1]), (ox + a[2], oy + a[3])
            p0 = (x, y)
            for k in range(1, steps + 1):
                t = k / steps
                mt = 1 - t
                cur.append((
                    mt**3 * p0[0] + 3 * mt * mt * t * p1[0] + 3 * mt * t * t * p2[0] + t**3 * p3[0],
                    mt**3 * p0[1] + 3 * mt * mt * t * p1[1] + 3 * mt * t * t * p2[1] + t**3 * p3[1],
                ))
            x, y = p3
            cx2, cy2 = p2
            continue
        cx2 = cy2 = None
    if cur:
        polys.append(cur)
    return polys


def split_letter(d):
    line, dots = [], []
    for sub in (s for s in re.split(r"(?=M)", d) if s.strip()):
        pts = [p for poly in flatten(sub) for p in poly]
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        (dots if max(max(xs) - min(xs), max(ys) - min(ys)) <= DOT_MAX else line).append(sub)
    return "".join(line), "".join(dots)


def coverage(d_list, x0, width, height, step, sub=6):
    """Nonzero fill, scanline by scanline, averaged over sub × sub samples per cell."""
    edges = []
    for d in d_list:
        for poly in flatten(d):
            for (ax, ay), (bx, by) in zip(poly, poly[1:] + poly[:1]):
                if ay != by:
                    edges.append((ax - x0, ay, bx - x0, by))
    cols, rows = int(width // step), int(height // step)
    grid = [[0] * cols for _ in range(rows)]
    for r in range(rows):
        for sy in range(sub):
            yy = (r + (sy + 0.5) / sub) * step
            hits = []
            for ax, ay, bx, by in edges:
                if (ay <= yy < by) or (by <= yy < ay):
                    hits.append((ax + (yy - ay) * (bx - ax) / (by - ay), 1 if by > ay else -1))
            hits.sort()
            for q in range(cols):
                for sx in range(sub):
                    xx = (q + (sx + 0.5) / sub) * step
                    wind = sum(w for hx, w in hits if hx < xx)
                    if wind:
                        grid[r][q] += 1
    n = sub * sub
    return [(q, r, grid[r][q] / n) for r in range(rows) for q in range(cols)]


def num(v):
    return ("%.2f" % v).rstrip("0").rstrip(".")


def led(cells, threshold, gap=0.18, dy=0):
    s = 1 - gap
    return "".join(
        f"M{num(q + gap / 2)} {num(r + gap / 2 + dy)}h{num(s)}v{num(s)}h-{num(s)}z"
        for q, r, v in cells if v > threshold
    )


def screen(cells, floor=0.06, dy=0):
    out = []
    for q, r, v in cells:
        if v <= floor:
            continue
        s = min(1, v ** 0.5 * 1.15) * 0.92
        o = (1 - s) / 2
        out.append(f"M{num(q + o)} {num(r + o + dy)}h{num(s)}v{num(s)}h-{num(s)}z")
    return "".join(out)


PIXEL_O = ["..###..", ".#####.", "##...##", "##...##", "##...##", ".#####.", "..###.."]


def pixel_o():
    face = {(c, r) for r, row in enumerate(PIXEL_O) for c, ch in enumerate(row) if ch == "#"}
    d = "".join(f"M{c + 0.04} {r + 0.04}h0.92v0.92h-0.92z" for c, r in sorted(face))
    depth = "".join(
        f"M{c + 1.27} {r + 1.27}h0.46v0.46h-0.46z" for c, r in sorted(face) if (c + 1, r + 1) not in face
    )
    return d + depth


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--step", type=float, default=8)
    ap.add_argument("--threshold", type=float, default=0.22)
    args = ap.parse_args()

    paths = re.findall(r'<path[^>]*d="([^"]+)"', SOURCE.read_text())
    letters = dict(zip(LETTERS, paths))
    out = []
    for name in LETTERS:
        line, dots = split_letter(letters[name])
        out.append(f'<path id="{name}-line" d="{line}"/><path id="{name}-dots" d="{dots}"/>')

    full = coverage(paths, 0, 728.19, 167.19, args.step)
    wo = coverage([letters["w"], letters["o1"]], 0, 394.7, 167.19, args.step)
    go = coverage([letters["g"], letters["o2"]], 400.2, 328, 167.19, args.step)
    gap_rows = int(167.19 // args.step) + 2
    out.append(f'<path id="mx-led" d="{led(full, args.threshold)}"/>')
    out.append(f'<path id="mx-screen" d="{screen(full)}"/>')
    out.append(f'<path id="mx-stack" d="{led(wo, args.threshold)}{led(go, args.threshold, dy=gap_rows)}"/>')
    out.append(f'<path id="mx-stack-screen" d="{screen(wo)}{screen(go, dy=gap_rows)}"/>')
    out.append(f'<path id="px-o" d="{pixel_o()}"/>')
    print("\n".join(out))


if __name__ == "__main__":
    main()
