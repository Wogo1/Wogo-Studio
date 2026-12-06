"""Le favicon en fichiers, depuis la grille de pixels studio/_parts/icon-pixels.svg (rules.md, le favicon :
2 × 2 cellules de 7, chaque lettre sur 5 × 5). Safari ne lit pas un favicon SVG : il lui faut l'ICO et l'icône Apple.

python3 studio/tools/favicon.py → favicon.svg, favicon.ico (16, 32, 48), apple-touch-icon.png (180)"""
import re
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
GROUND = '#fdfdfd'  # le blanc presque pur (2026-12-06)

svg = (ROOT / 'studio' / '_parts' / 'icon-pixels.svg').read_text().strip()
(ROOT / 'favicon.svg').write_text(svg + '\n')

rects = [tuple(m.groups()) for m in re.finditer(
    r'<rect x="(\d+)" y="(\d+)" width="(\d+)" height="(\d+)" fill="(#[0-9a-fA-F]{6})"/>', svg)]


def render(size, pad=0, bg=None):
    grid = 16
    inner = size - 2 * pad
    scale = inner / grid
    im = Image.new('RGBA', (size, size), bg or (0, 0, 0, 0))
    big = Image.new('RGBA', (grid * 32, grid * 32), (0, 0, 0, 0))
    for x, y, w, h, fill in rects:
        rgb = tuple(int(fill[i:i + 2], 16) for i in (1, 3, 5))
        big.paste(rgb + (255,), (int(x) * 32, int(y) * 32, (int(x) + int(w)) * 32, (int(y) + int(h)) * 32))
    resample = Image.NEAREST if scale == int(scale) else Image.LANCZOS
    im.alpha_composite(big.resize((inner, inner), resample), (pad, pad))
    return im


render(48).save(ROOT / 'favicon.ico', sizes=[(16, 16), (32, 32), (48, 48)], append_images=[render(16), render(32)])
render(180, pad=18, bg=GROUND).convert('RGB').save(ROOT / 'apple-touch-icon.png')
print('ok favicon.svg favicon.ico apple-touch-icon.png', len(rects), 'pixels')
