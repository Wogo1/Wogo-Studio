"""Les chiffres des widgets, lus dans git et dans le dépôt (rules.md, « Widget » : une donnée vraie du site).
Chaque nombre porte un data-w="clé" dans le HTML ; ce script réécrit son contenu, rien d'autre.

python3 studio/tools/widgets.py          → l'état de HEAD
python3 studio/tools/widgets.py v0.10    → juste avant de committer la version annoncée (commits + 1, sortie aujourd'hui)
"""
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_projects import IDENTITY, BENCH

ROOT = Path(__file__).resolve().parents[2]
PAGES = ['index.html', 'wogo-brandbook-v4.html']


def git(*args):
    return subprocess.run(['git', '-C', str(ROOT), *args], capture_output=True, text=True, check=True).stdout.strip()


def version_of(subject):
    m = re.match(r'(v\d+(?:\.\d+)+)', subject)
    return m.group(1) if m else subject.split(' ')[0]


def values(upcoming=None):
    today = date.today()
    count = int(git('rev-list', '--count', 'HEAD'))
    first = git('log', '--reverse', '--format=%ad', '--date=short').splitlines()[0]
    h, d, subject = git('log', '-1', '--format=%h|%ad|%s', '--date=short').split('|', 2)
    if upcoming:
        count += 1
        version, last, out = upcoming, f'this commit — {upcoming}', today
    else:
        version, last, out = version_of(subject), f'{h} — {version_of(subject)}', date.fromisoformat(d)
    v = {
        'today': today.isoformat(),
        'week': str(today.isocalendar()[1]),
        'release': f'{version} out today' if out == today else f'{version} out {out:%m-%d}',
        'commits': str(count),
        'since': first,
        'last': last,
        'last-date': f'{out:%m-%d}',
        'boards': str(len(list((ROOT / 'studio').glob('*board*.html')))),
    }
    for pr in (IDENTITY, BENCH):
        taken = sum(1 for p in pr['photos'] if p.get('src'))
        v[f'photos-{pr["slug"]}'] = f'{taken} of {len(pr["photos"])} photos'
    return v


def fill(path, v):
    t = path.read_text()
    changes = []

    def repl(m):
        key, old = m.group(2), m.group(3)
        new = v.get(key, old)
        if new != old:
            changes.append((key, old, new))
        return f'{m.group(1)}{new}{m.group(4)}'

    t = re.sub(r'(data-w="([^"]+)"[^>]*>)([^<]*)(<)', repl, t)
    path.write_text(t)
    return changes


if __name__ == '__main__':
    v = values(sys.argv[1] if len(sys.argv) > 1 else None)
    for page in PAGES:
        for key, old, new in fill(ROOT / page, v):
            print(f'{page:24} {key:22} {old} → {new}')
