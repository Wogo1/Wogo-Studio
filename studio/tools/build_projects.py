"""Pages projet du lab, au modèle « Le projet » (rules.md, 2026-12-06).
Attention (2026-12-11) : le gabarit est en retard sur les pages en ligne (header aux cellules depuis v0.12) ; ne pas régénérer sans l'avoir resynchronisé.
Un projet = un dict : titre, couleur (celle de son intercalaire), quatre photos au plus, deux textes de passage.
python3 studio/tools/build_projects.py → lab/<slug>.html"""
import re
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from foot import foot as foot_of

ROOT = Path(__file__).resolve().parents[2]
PARTS = ROOT / 'studio' / '_parts'

C = '<span class="rp">,</span>'
D = '<span class="rp rp--dot">.</span>'
Q1, Q2 = '<span class="rp rp--quote">“</span>', '<span class="rp rp--quote">”</span>'

COLOURS = {  # couleur du projet → encre du texte posé dessus ; l'encre n'est jamais une surface (2026-12-06)
    'blue': ('var(--blue)', 'var(--ground)'),
    'yellow': ('var(--yellow)', 'var(--ink)'),
}
OTHER = {'blue': 'yellow', 'yellow': 'blue'}  # la fin prend l'autre couleur
KNOB = '<span class="knob" aria-hidden="true"><span class="sign">*</span></span>'


def next_folder(pr, nx):
    """Le fil (studio/da/carnet.md, 2026-12-11) : l'entrée finit sur le dossier de la suivante, puis le retour au Lab."""
    return f'''
  <section class="s g58 op next" aria-labelledby="next">
    <div class="head label c1-1"><h2 id="next">Next</h2><span>From the lab</span></div>
    <div class="dividers c1-1">
      <article class="divider v-{nx["colour"]}" style="--i: {nx["i"]}" data-passage="{nx["slug"]}">
        <p class="tab label"><span>{nx["tab"]}</span><span>{nx["num"]}</span></p>
        <p class="meta-row label"><span>Project</span><span>{nx["meta"]}</span></p>
        <h3 class="voice">{nx["title"]}</h3>
        <p class="note">{nx["note"]}</p>
        <p class="go"><a class="slide label" href="{nx["slug"]}.html">{KNOB}<span>Read the project</span></a></p>
      </article>
    </div>
    <p class="back c1-1"><a class="slide label" href="../lab.html#{pr["slug"]}">{KNOB}<span>Back to the lab</span></a></p>
  </section>'''


def defs():
    d = (PARTS / 'defs.svg').read_text()
    for pat in [r'\s*<clipPath id="cut-a">.*?</clipPath>', r'\s*<clipPath id="cut-b">.*?</clipPath>', r'\s*<g id="o">.*?</g>']:
        d = re.sub(pat, '', d, flags=re.S)
    return d


def photo(p, i, total):
    n = f'[{i:02d}/{total:02d}]'
    if p.get('src'):
        media = f'<img src="{p["src"]}" alt="{p["alt"]}" loading="lazy" width="{p.get("w", 1440)}" height="{p.get("h", 900)}">'
    else:
        media = f'<div class="ph {p["tone"]}" role="img" aria-label="Photo to come: {p["what"]}"><span>Photo {i:02d} — {p["what"]} — to shoot</span></div>'
    screen = ' screen' if p.get('screen') else ''
    return f'''
  <figure class="flat-shot{screen}">
    {media}
    <figcaption class="flat-cap"><span class="n">{n}</span> {p["what"]} — {p["line"]}</figcaption>
  </figure>'''


def page(pr, nx):
    colour, ink = COLOURS[pr['colour']]
    photos = pr['photos']
    total = len(photos)
    cur = ' aria-current="page"'
    nav = ''.join('<a href="../%s"%s>%s</a>' % (h, cur if h == 'lab.html' else '', t)
                  for h, t in [('lab.html', 'Lab'), ('notes.html', 'Notes'), ('manifesto.html', 'Manifesto'), ('wogo-brandbook-v4.html', 'Brand book')])
    order = [photo(photos[0], 1, total), pr['idea']]
    order += [photo(p, i + 2, total) for i, p in enumerate(photos[1:3])]
    order.append(pr['taught'])
    if total > 3:
        order.append(photo(photos[3], 4, total))
    body = '\n'.join(order)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{pr["title_text"]} — WOGO</title>
  <meta name="description" content="{pr["description"]}">
  <link rel="preload" href="../Assets/fonts/rethink-sans-latin-wght.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="https://use.typekit.net/uga7qor.css">
  <link rel="stylesheet" href="../studio/system.css">
  <link rel="stylesheet" href="../css/wogo.css">
  <link rel="stylesheet" href="../css/passage.css">
  <script src="../js/passage.js"></script>
  {(PARTS / 'icon.html').read_text().strip()}
</head>
<body>

{defs()}

<div class="page"><main class="project" style="--project: {colour}; --project-ink: {ink};">

  <section class="s g58 ev e-{pr["colour"]}" style="padding-block-start: 0;" data-passage="{pr["slug"]}" aria-labelledby="title">
    <header class="bar label">
      <a class="name" href="../index.html">WOGO</a>
      <nav aria-label="Main">{nav}</nav>
    </header>
    <h1 class="sg" id="title" style="--foot: {foot_of(re.sub("<[^>]+>", "", pr["title"]))}; --fit: {pr["fit"]}; --fit-sm: {pr["fit_sm"]}">{pr["title"]}</h1>
  </section>
{body}
{next_folder(pr, nx)}

</main>
{(PARTS / 'footer.html').read_text().rstrip().replace('op-ink', 'op-' + OTHER[pr['colour']])}
</div>
</body>
</html>
'''


IDENTITY = dict(
    slug='the-identity', colour='blue', i=0, tab='Interface', num='01', meta='2026-11-06 → 2026-12-06',
    note='Three weeks writing a constitution before drawing a page: twelve rules, a grid of 58 units, a mark in four cells, a typeface for every special character.', title_text='Rules first', title=f'Rules first{C}', fit=19, fit_sm=18,
    description="WOGO's identity, v0.8: a constitution of rules written before any page, then boards to test them, then pages that obey.",
    photos=[
        dict(src='../Assets/lab/identity/01-cover.webp', screen=True, what='Cover', line='the cells lead: one letter per cell, one value each.',
             alt='The cover of the WOGO brand book: four rounded cells, blue W, ink O, yellow G, ground O, beside the line Rules first, pages next.'),
        dict(src='../Assets/lab/identity/03-rig.webp', screen=True, what='Rig', line='every special character in display, and the figures.',
             alt='Three rounded tiles on a dark surface: 24 commits in blue, version 0.8 in yellow, 58 units outlined, the numbers set in halftone Rig digits.'),
        dict(src='../Assets/lab/identity/04-dividers.webp', screen=True, what='Dividers', line='one folder per project, its colour chosen for it.',
             alt='Coloured folders with tabs piled on top of each other: blue Interface, ink Code, yellow Story, Matter, and Thought in front.'),
        dict(src='../Assets/lab/identity/02-passage.webp', screen=True, what='Passage', line='a surface steps back, the next one rises over it.',
             alt='A blue surface, scaled down and darkened, under a light surface rising over it with rounded corners.'),
    ],
    idea=f'''
  <section class="s g58 op in-colour">
    <div class="head label c1-1"><h2>The idea</h2><span>A constitution before a page</span></div>
    <blockquote class="quote c3-1-2">
      <p class="statement">{Q1}Okay{C} now we are holding something real{D}{Q2}</p>
      <p class="label">— My notes, 2026-12-03, translated from French</p>
    </blockquote>
    <p class="lede c3-1">A look came first: a blue cover, halftone punctuation. Then I stopped drawing and wrote a constitution to judge it. From then on, nothing reached a page unless a rule held it.</p>
    <p class="text c3-2">One decision at a time, each one dated and kept in the repository. A typeface for the voice, the system mono for everything else, and Rig's halftone for every special character, numbers included.</p>
  </section>''',
    taught=f'''
  <section class="s g58 op in-colour">
    <div class="head label c1-1"><h2>Written down</h2><span>studio/rules.md</span></div>
    <ul class="spec c3-2-3">
      <li><span>11-06</span><span class="msg">Brand book v3: a blue cover, halftone punctuation.</span></li>
      <li><span>11-17</span><span class="msg">A constitution: twelve rules before any page.</span></li>
      <li><span>11-30</span><span class="msg">Type: Rethink Sans 800, cap heights on the half line. Violet removed.</span></li>
      <li><span>12-02</span><span class="msg">Gerstner's 58 units. Round everywhere, the grid inside.</span></li>
      <li><span>12-03</span><span class="msg">One movement, between surfaces. Every sign in Rig. The cells lead.</span></li>
      <li><span>12-06</span><span class="msg">A whiter ground. Buttons that slide. Projects go square.</span></li>
    </ul>
    <p class="lede c3-1">Set aside, with their reasons: violet, Cabinet Grotesk, the seal, the stacked block, the cut wordmark, elements popping in.</p>
    <p class="c3-1"><a class="slide label" href="../wogo-brandbook-v4.html"><span class="knob" aria-hidden="true"><span class="sign">*</span></span><span>The brand book</span></a></p>
    <p class="c3-2"><a class="slide label" href="../studio/rules.md"><span class="knob" aria-hidden="true"><span class="sign">*</span></span><span>The rules, in French</span></a></p>
  </section>''',
)

BENCH = dict(
    slug='the-bench', colour='yellow', i=2, tab='Matter', num='03', meta='Workshop',
    note='A mobile workbench, drawn in 3D before it was built: a perforated top, shelves sized for the tool cases, castors. The build photos are next.', title_text='The bench', title=f'The bench{C}', fit=19, fit_sm=18,
    description='A mobile workbench for the WOGO workshop, drawn in 3D before it was built.',
    photos=[
        dict(src='../Assets/lab/bench/workbench-model.webp', what='Model', line='drawn in 3D before the first cut.', w=1600, h=1064,
             alt='3D model of a mobile workbench: perforated top, open shelves, two tool cases, castors, dimensions in millimetres.'),
        dict(tone='ph-a', what='Cut list', line='every part, before the saw.'),
        dict(tone='ph-b', what='Build', line='the carcass, assembled.'),
        dict(tone='ph-c', what='In use', line='the bench in the workshop.'),
    ],
    idea='''
  <section class="s g58 op in-colour">
    <div class="head label c1-1"><h2>The idea</h2><span>Before the saw</span></div>
    <p class="lede c3-1">A workbench drawn in 3D before it was built: a perforated top, open shelves sized for two tool cases, castors to move it around the workshop.</p>
    <ul class="spec c3-2-3">
      <li><span>Footprint</span><span class="msg">1600 × 800 mm</span></li>
      <li><span>Carcass</span><span class="msg">600 mm, on a 116 mm base</span></li>
      <li><span>Top frame</span><span class="msg">190 mm deep, open on the sides</span></li>
      <li><span>Bays</span><span class="msg">425, 425, 210 and 429 mm</span></li>
    </ul>
  </section>''',
    taught='''
  <section class="s g58 op in-colour">
    <div class="head label c1-1"><h2>Next on this page</h2><span>In progress</span></div>
    <p class="lede c3-1">The cut list, the build, the bench in use: the photos are still to shoot. This page fills in as they are taken.</p>
  </section>''',
)

if __name__ == '__main__':
    projects = (IDENTITY, BENCH)
    for k, pr in enumerate(projects):
        out = ROOT / 'lab' / f'{pr["slug"]}.html'
        out.write_text(page(pr, projects[(k + 1) % len(projects)]))
        print('ok', out.relative_to(ROOT))
