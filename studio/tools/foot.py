"""Le pied d'un mot-événement = l'encre la plus basse du mot, mesurée glyphe par glyphe (rules.md V/X).
Mesures du 2026-12-06 (canvas, Rethink Sans 800 et Rig Solid halftone, ramenées à l'em du mot) :
la Rig est à 0,76 em du mot ; le point et le « ? » sont relevés, la virgule non.
python3 studio/tools/foot.py  → réécrit --foot sur chaque .sg des pages du site et du brand book."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

DESCENT = {  # em du mot, sous la ligne de base
    'g': 0.232, 'y': 0.220, 'p': 0.220, 'q': 0.220, 'j': 0.220,
    ',': 0.145,                     # virgule Rig (0,191 × 0,76), non relevée
    '.': 0.013, '?': 0.012,         # point et « ? » Rig, relevés : leur extrusion se pose sur la ligne de base
}
ROUND = set('oOcCeGsSaQdbU0368@')    # dépassement optique des courbes
STROKE = 0.002                      # contour Rig / sécurité d'antialiasing


def foot(text):
    d = max([DESCENT.get(ch, 0.012 if ch in ROUND else 0.0) for ch in text] or [0.0])
    return f'{d + STROKE:.3f}em'


SG = re.compile(r'(<h[12] class="sg"[^>]*?style=")([^"]*)("[^>]*>)(.*?)(</h[12]>)', re.S)


def fix(path):
    t = path.read_text()
    changes = []

    def repl(m):
        text = re.sub(r'<[^>]+>', '', m.group(4))
        style = re.sub(r'--foot:\s*[^;]+;\s*', '', m.group(2))
        f = foot(text)
        changes.append((text, f))
        return f'{m.group(1)}--foot: {f}; {style}{m.group(3)}{m.group(4)}{m.group(5)}'

    t = SG.sub(repl, t)
    path.write_text(t)
    return changes


if __name__ == '__main__':
    for f in ['index.html', 'lab.html', 'notes.html', 'manifesto.html', 'wogo-brandbook-v4.html']:
        for text, ft in fix(ROOT / f):
            print(f'{f:24} {text:14} {ft}')
