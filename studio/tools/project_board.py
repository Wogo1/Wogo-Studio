"""Planche projet : plusieurs variantes d'une seule page projet (l'établi), 4 photos maximum.
Boucle : python3 studio/tools/project_board.py → studio/project-board.html, on regarde, on corrige, on relance.
Les photos manquantes sont des emplacements (placeholders) dessinés en CSS, jamais des images de banque."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'studio' / 'project-board.html'

C = '<span class="rp">,</span>'
D = '<span class="rp rp--dot">.</span>'

# Les quatre photos du projet. La première est réelle ; les autres attendent la prise de vue.
PHOTOS = [
    dict(n='01', src='../Assets/lab/bench/workbench-model.webp', tone='', what='Model', line='Drawn in 3D before the first cut.',
         meta='SketchUp — 1600 × 800 mm', alt='3D model of a mobile workbench: perforated top, open shelves, two tool cases, castors, dimensions in millimetres.'),
    dict(n='02', src=None, tone='ph-a', what='Cut list', line='Every part, before the saw.', meta='Photo to shoot — the sheet, the parts', alt=''),
    dict(n='03', src=None, tone='ph-b', what='Build', line='The carcass, square and glued.', meta='Photo to shoot — assembly', alt=''),
    dict(n='04', src=None, tone='ph-c', what='In use', line='The bench in the workshop.', meta='Photo to shoot — finished, in place', alt=''),
]


def img(p):
    if p['src']:
        return f'<img src="{p["src"]}" alt="{p["alt"]}">'
    return f'<div class="ph {p["tone"]}" role="img" aria-label="Placeholder: {p["what"]}"><span>PHOTO {p["n"]} — {p["what"].upper()} — TO SHOOT</span></div>'


def encart(p, sign='mono'):
    head = f'<span>[{p["n"]}/04]</span><span>{p["what"]}</span><span aria-hidden="true">↘</span>'
    return f'<div class="encart"><p class="encart-head">{head}</p><p>{p["line"]}</p><p class="encart-meta">{p["meta"]}</p></div>'


class Timelines:
    def __init__(self):
        self.names = []

    def new(self):
        n = f'--p{len(self.names) + 1}'
        self.names.append(n)
        return n


TL = Timelines()


def shot(p, inner, cls='', ink_text=False):
    """Une photo pleine page qui se fixe puis recule sous la surface suivante (X)."""
    tl = TL.new()
    return tl, f'''
    <figure class="shot photo {cls}{' ink-text' if ink_text else ''}" style="--tl: {tl}">
      {img(p)}
      {inner}
    </figure>'''


def follows(tl, html):
    """La surface suivante donne la timeline du recul."""
    if not tl:
        return html
    tag_end = html.index('>')
    if 'style="' in html[:tag_end]:
        return html.replace('style="', f'style="view-timeline-name: {tl}; ', 1)
    return html.replace('class="', f'style="view-timeline-name: {tl};" class="', 1)


def event(word, colour, kicker):
    return f'''
    <section class="s g58 ev e-{colour}" style="padding-block-start: 0;">
      <p class="label c1-1" style="padding-block-start: var(--line)">{kicker}</p>
      <h2 class="sg" style="--foot: 0.16em; --fit: 19; --fit-sm: 18">{word}</h2>
    </section>'''


INTRO = '''<p class="lede c3-1">A workbench drawn in 3D before it was built: a perforated top, open shelves sized for two tool cases, castors to move it around the workshop.</p>
      <ul class="spec c3-2-3">
        <li><span>Footprint</span><span class="msg">1600 × 800 mm</span></li>
        <li><span>Carcass</span><span class="msg">600 mm, on a 116 mm base</span></li>
        <li><span>Top frame</span><span class="msg">190 mm deep, open on the sides</span></li>
        <li><span>Bays</span><span class="msg">425, 425, 210 and 429 mm</span></li>
      </ul>'''


def v1():
    """Plein cadre : chaque photo prend l'écran, la légende tient dans un encart centré en bas."""
    out, tl = [event(f'The bench{C}', 'yellow', 'Matter — project 02 — workshop')], None
    for i, p in enumerate(PHOTOS):
        t, h = shot(p, f'<figcaption class="cap-center">{encart(p)}</figcaption>')
        out.append(follows(tl, h) if tl else h)
        tl = t
        if i == 0:
            out.append(follows(tl, f'<section class="s g58 op">\n      <div class="head label c1-1"><h3>The idea</h3><span>Before the saw</span></div>\n      {INTRO}\n    </section>'))
            tl = None
        if i == 2:
            out.append(follows(tl, '<section class="s g58 op op-ink">\n      <p class="lede c3-1">Placeholder text: what the build taught, in three or four lines. One idea, first person.</p>\n    </section>'))
            tl = None
    out.append(follows(tl, '<section class="s g58 op"><p class="label c1-1">End of the project — next: the homelab rack</p></section>'))
    return ''.join(out)


def v2():
    """Photo fixe, encarts qui défilent : la photo reste, des encarts réduits passent dessus."""
    out = [event(f'The bench{C}', 'yellow', 'Matter — project 02 — workshop')]
    sides = ['c3-1', 'c3-3', 'c3-2']
    for i, p in enumerate(PHOTOS):
        cards = [f'<div class="{sides[i % 3]}">{encart(p)}</div>']
        if i == 0:
            cards.append(f'<div class="{sides[(i + 1) % 3]}"><div class="encart"><p class="encart-head"><span>[note]</span><span>Why</span><span aria-hidden="true">*</span></span></p><p>Placeholder: why this bench, in two lines, in your words.</p></div></div>')
        out.append(f'''
    <section class="stage">
      <div class="stage-img photo">{img(p)}</div>
      <div class="stage-cards s g58">{''.join(cards)}</div>
    </section>''')
        if i == 1:
            out.append(f'<section class="s g58 op">\n      <div class="head label c1-1"><h3>The idea</h3><span>Before the saw</span></div>\n      {INTRO}\n    </section>')
    out.append('<section class="s g58 op op-ink"><p class="label c1-1">End of the project — next: the homelab rack</p></section>')
    return ''.join(out)


def v3():
    """Graine (réf. « From a seed ») : une phrase centrée en haut, une en bas, un signe au milieu."""
    out, tl = [event(f'The bench{C}', 'yellow', 'Matter — project 02 — workshop')], None
    for i, p in enumerate(PHOTOS):
        inner = f'''<figcaption class="seed">
        <p class="seed-top">{p["line"]}</p>
        <span class="seed-sign" aria-hidden="true">*</span>
        <p class="seed-bottom">[{p["n"]}/04] {p["what"]}<br>{p["meta"]}</p>
      </figcaption>'''
        t, h = shot(p, inner, cls='rounded-foot')
        out.append(follows(tl, h) if tl else h)
        tl = t
        if i == 1:
            out.append(follows(tl, f'<section class="s g58 op">\n      <div class="head label c1-1"><h3>The idea</h3><span>Before the saw</span></div>\n      {INTRO}\n    </section>'))
            tl = None
    out.append(follows(tl, '<section class="s g58 op op-ink"><p class="label c1-1">End of the project — next: the homelab rack</p></section>'))
    return ''.join(out)


def v4():
    """Plein / réduit : une photo pleine page, puis une photo réduite avec son encart, en alternance."""
    out, tl = [event(f'The bench{C}', 'yellow', 'Matter — project 02 — workshop')], None
    for i, p in enumerate(PHOTOS):
        if i % 2 == 0:
            t, h = shot(p, f'<figcaption class="cap-center">{encart(p)}</figcaption>')
            out.append(follows(tl, h) if tl else h)
            tl = t
        else:
            ground = 'op' if i == 1 else 'op op-ink'
            sec = f'''<section class="s g58 {ground}">
      <figure class="photo photo-object c3-1-2 reduced">{img(p)}</figure>
      <div class="c3-3 reduced-side">{encart(p)}</div>
      {INTRO if i == 1 else '<p class="lede c3-1">Placeholder text: what the build taught, in three or four lines.</p>'}
    </section>'''
            out.append(follows(tl, sec))
            tl = None
    out.append(follows(tl, '<section class="s g58 op"><p class="label c1-1">End of the project — next: the homelab rack</p></section>'))
    return ''.join(out)


def v5():
    """Simple : dans le projet, tout est carré. Photos pleine page empilées (parallaxe standard, sans recul),
    une ligne mono centrée sur un bandeau carré, du texte sur fond entre deux photos."""
    out = [f'''
    <section class="s g58 ev e-yellow square" style="padding-block-start: 0;">
      <p class="label c1-1" style="padding-block-start: var(--line)">Matter — project 02 — workshop</p>
      <h2 class="sg" style="--foot: 0.16em; --fit: 19; --fit-sm: 18">The bench{C}</h2>
    </section>''']
    for i, p in enumerate(PHOTOS):
        out.append(f'''
    <figure class="flat-shot photo">
      {img(p)}
      <figcaption class="flat-cap"><span>[{p["n"]}/04]</span> <span>{p["what"]}</span> <span>— {p["line"]}</span></figcaption>
    </figure>''')
        if i == 0:
            out.append(f'<section class="s g58 op square in-colour">\n      <div class="head label c1-1"><h3>The idea</h3><span>Before the saw</span></div>\n      {INTRO}\n    </section>')
        if i == 2:
            out.append('<section class="s g58 op square in-colour">\n      <p class="lede c3-1">Placeholder text: what the build taught, in three or four lines. One idea, first person.</p>\n    </section>')
    out.append('<section class="s g58 op op-ink square"><p class="label c1-1">End of the project — next: the homelab rack</p></section>')
    return ''.join(out)


VARIANTS = [
    ('5', 'Simple', 'Dans le projet, tout est carré : photos pleine page empilées sans recul, une ligne mono centrée sur un bandeau ; entre deux photos, le texte est posé sur la couleur du projet.', v5),
    ('1', 'Plein cadre', 'Chaque photo prend l\'écran et recule sous la suivante ; la légende tient dans un encart centré en bas.', v1),
    ('2', 'Photo fixe', 'La photo reste en place ; des encarts réduits défilent par-dessus, à gauche, à droite, au centre.', v2),
    ('3', 'Graine', 'D\'après la référence « From a seed » : une ligne centrée en haut, une en bas, un signe au milieu, pied arrondi.', v3),
    ('4', 'Plein / réduit', 'Une photo pleine page, puis une photo réduite à côté de son encart, en alternance.', v4),
]

CSS = '''
  .variant { display: none; }
  :root:has(#v-5:checked) #v5, :root:has(#v-1:checked) #v1, :root:has(#v-2:checked) #v2, :root:has(#v-3:checked) #v3, :root:has(#v-4:checked) #v4 { display: block; }
  .switcher { position: fixed; z-index: 20; inset-block-end: var(--line); inset-inline: 0; display: flex; justify-content: center; pointer-events: none; }
  .switcher .segments { pointer-events: auto; background: var(--ink); color: var(--ground); --on: var(--ink); box-shadow: 0 0 0 0.25rlh var(--ink); --n: 5; }
  .vnote { display: none; }
  :root:has(#v-5:checked) .vnote-5, :root:has(#v-1:checked) .vnote-1, :root:has(#v-2:checked) .vnote-2, :root:has(#v-3:checked) .vnote-3, :root:has(#v-4:checked) .vnote-4 { display: block; }

  /* Emplacements : une photo à prendre, dessinée en hachures, jamais une image de banque. */
  .ph { inline-size: 100%; block-size: 100%; display: grid; place-items: center; font-family: var(--font-mono); font-size: var(--size-text); letter-spacing: 0.06em;
        background: repeating-linear-gradient(135deg, transparent 0 14px, color-mix(in oklch, currentColor 10%, transparent) 14px 15px), var(--ph-bg); color: var(--ph-fg); }
  .ph-a { --ph-bg: oklch(0.86 0.02 75); --ph-fg: var(--ink); }
  .ph-b { --ph-bg: oklch(0.55 0.03 70); --ph-fg: var(--ground); }
  .ph-c { --ph-bg: oklch(0.32 0.02 60); --ph-fg: var(--ground); }
  .ph span { translate: 0 -4rlh; }

  /* La photo pleine page : elle se fixe puis recule (X). */
  .shot { position: sticky; inset-block-start: 0; block-size: 100svh; margin: 0; transform-origin: 50% 0; }
  .shot > img, .shot > .ph { grid-area: 1 / 1; }
  @media (prefers-reduced-motion: no-preference) {
    .shot { animation: recede linear both; animation-timeline: var(--tl); animation-range: entry 0% entry 100%; }
  }
  @media (prefers-reduced-motion: reduce) { .shot { position: relative; } }

  /* Légende recentrée : plus de texte étalé d'un bord à l'autre. */
  .cap-center { grid-area: 1 / 1; z-index: 1; align-self: end; justify-self: center; padding-block-end: calc(var(--block) + var(--radius)); }
  .encart { font-family: var(--font-mono); font-size: var(--size-text); line-height: 1rlh; background: var(--ground); color: var(--ink);
            border-radius: calc(var(--radius) / 2); padding: var(--half) var(--line) var(--line); inline-size: min(36ch, 100%); display: grid; gap: var(--half); text-align: start; }
  .encart p { margin: 0; }
  .encart-head { display: flex; justify-content: space-between; gap: var(--line); text-transform: uppercase; letter-spacing: 0.06em;
                 padding-block-end: var(--half); border-block-end: 1px dashed currentColor; }
  .encart-meta { opacity: 0.65; }

  /* 2 — la scène : photo fixe, encarts qui passent. */
  .stage { position: relative; }
  .stage + *, * + .stage { margin-block-start: calc(-1 * var(--radius)); }
  .stage-cards > :nth-child(2) { grid-row: 2; }
  .stage-img { position: sticky; inset-block-start: 0; block-size: 100svh; border-radius: var(--radius) var(--radius) 0 0; }
  .stage-img > * { grid-area: 1 / 1; }
  .stage-cards { position: relative; background: none; margin-block-start: -100svh; padding-block: 70svh 50svh; row-gap: 80svh; align-items: start; }

  /* 3 — la graine. */
  .rounded-foot { border-radius: var(--radius) var(--radius) calc(var(--radius) * 3) calc(var(--radius) * 3); }
  .seed { grid-area: 1 / 1; z-index: 1; display: grid; grid-template-rows: auto 1fr auto; justify-items: center; text-align: center;
          padding: var(--pair) var(--line) calc(var(--pair) + var(--radius)); font-family: var(--font-mono); font-size: var(--size-text); line-height: 1rlh; color: var(--ground); }
  .seed p { margin: 0; max-inline-size: 36ch; }
  .seed-sign { align-self: center; font-family: var(--font-rig); font-size: 6rem; line-height: 0; -webkit-text-stroke: 0.003em currentColor; translate: 0 0.2em; }
  .shot:has(img) .seed { color: var(--ink); }

  /* 4 — réduit. */
  .reduced { aspect-ratio: 3 / 2; }
  .reduced > * { grid-area: 1 / 1; }
  .reduced-side { align-self: end; }
  .reduced-side .encart { outline: 1px solid currentColor; outline-offset: -1px; }
  .op-ink .reduced-side .encart { background: var(--ink); color: var(--ground); }


  /* 5 — simple : carré dans le projet, parallaxe standard. */
  #v5 { --project: var(--yellow); --project-ink: var(--ink); }
  #v5 .square, #v5 .flat-shot { border-radius: 0; }
  #v5 .in-colour { background: var(--project); color: var(--project-ink); }
  #v5 .in-colour .spec li { border-color: currentColor; }
  #v5 .s.ev { animation: none; }
  .flat-shot { position: sticky; inset-block-start: 0; block-size: 100svh; margin: 0; }
  .flat-shot > img, .flat-shot > .ph { grid-area: 1 / 1; }
  .flat-shot + *, #v5 .square + * { margin-block-start: 0; }
  .flat-cap { grid-area: 1 / 1; z-index: 1; align-self: end; justify-self: center; margin-block-end: calc(var(--block) + var(--line));
              font-family: var(--font-mono); font-size: var(--size-text); line-height: 1rlh; background: var(--ground); color: var(--ink);
              padding: calc(var(--half) / 2) var(--half); max-inline-size: calc(100% - 2 * var(--line)); text-align: center; }
  .flat-cap span:first-child { opacity: 0.6; }
  @media (prefers-reduced-motion: reduce) { .flat-shot { position: relative; } }
  @media (max-width: 760px) { .switcher .segments label { padding-inline: 0.25rlh; letter-spacing: 0; } }
  @container (max-width: 760px) {
    .stage-cards { row-gap: 60svh; }
    .switcher .segments label { padding-inline: var(--half); }
  }
'''


def build():
    variants = ''.join(f'\n  <div class="variant" id="v{k}">{fn()}\n  </div>' for k, _, _, fn in VARIANTS)
    notes = ''.join(f'<p class="lede c3-2-3 vnote vnote-{k}"><b>{k} — {name}.</b> {desc}</p>' for k, name, desc, _ in VARIANTS)
    radios = ''.join(f'<input type="radio" name="v" id="v-{k}"{" checked" if k == "5" else ""}><label for="v-{k}">{k} {name}</label>' for k, name, _, _ in VARIANTS)
    scope = ', '.join(TL.names)
    html = f'''<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Planche — une page projet, quatre variantes — WOGO</title>
  <link rel="preload" href="../Assets/fonts/rethink-sans-latin-wght.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="https://use.typekit.net/uga7qor.css">
  <link rel="stylesheet" href="system.css">
  <link rel="stylesheet" href="../css/wogo.css">
  <style>{CSS}</style>
</head>
<body>
<div class="page"><main style="timeline-scope: {scope};">

  <section class="s g58 op" style="padding-block-start: var(--pair);">
    <p class="label c1-1">Planche — 2026-12-06 — généré par studio/tools/project_board.py</p>
    <div class="head label c1-1"><h1>Une page projet, quatre variantes</h1><span>Sélecteur en bas de l'écran</span></div>
    <p class="lede c3-1">Un intercalaire par projet : c'est l'entrée, dans le lab. Une fois dans le projet, plus de chemises : des photos pleine page qui se fixent et reculent, des encarts réduits. Quatre photos maximum ; seule la 01 existe, les autres sont des emplacements.</p>
    {notes}
    <div class="dividers c1-1">
      <article class="divider v-yellow" style="--i: 0">
        <p class="tab label"><span>Matter</span><span>02</span></p>
        <p class="meta-row label"><span>Project — the entry, as in the lab</span><span>Workshop</span></p>
        <h2 class="voice">The bench{C}</h2>
        <p class="note">A workbench drawn in 3D before it was built.</p>
        <p class="go"><a class="slide label" href="#v1"><span class="knob" aria-hidden="true"><span class="sign">*</span></span><span>Open the project</span></a></p>
      </article>
    </div>
  </section>
{variants}
</main></div>

<div class="switcher"><div class="segments label" role="radiogroup" aria-label="Variante">{radios}</div></div>
</body>
</html>
'''
    OUT.write_text(html)
    print('ok', OUT.relative_to(ROOT), len(TL.names), 'timelines')


if __name__ == '__main__':
    build()
