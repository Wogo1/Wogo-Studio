async () => {
  // Planche noir : rejoue une page en variante A (actuel), B (le noir quitte le sol), C (le noir sort de la charte).
  // La variante vient du hash de l'URL : page.html#B
  await document.fonts.ready;
  const v = location.hash.slice(1) || 'A';
  const st = document.createElement('style');
  st.textContent = '.s.ev, .flat-shot, .divider, .stage-img, .shot { position: relative !important; inset: auto !important; animation: none !important; }';
  document.head.append(st);
  if (v === 'A') return v;
  if (v === 'C') document.documentElement.style.setProperty('--ink', 'oklch(0.25 0.10 266)');
  const css = (el) => getComputedStyle(el).backgroundColor;
  const root = getComputedStyle(document.documentElement);
  const colour = { yellow: ['var(--yellow)', 'var(--ink)', 'var(--yellow)'], blue: ['var(--blue)', 'var(--ground)', 'var(--blue)'], ground: ['var(--ground)', 'var(--ink)', 'var(--ink)'] };
  const probe = document.createElement('i'); document.body.append(probe);
  const rgb = (c) => { probe.style.background = c; return getComputedStyle(probe).backgroundColor; };
  const val = { yellow: rgb('var(--yellow)'), blue: rgb('var(--blue)'), ground: rgb('var(--ground)') };
  const edge = (e, dir) => {
    let n = dir < 0 ? e.previousElementSibling : e.nextElementSibling;
    while (n && (getComputedStyle(n).display === 'none' || n.tagName === 'svg')) n = dir < 0 ? n.previousElementSibling : n.nextElementSibling;
    if (!n) return null;
    const d = [...n.querySelectorAll('.divider')];
    return d.length ? (dir < 0 ? d.at(-1) : d[0]) : n;
  };
  const inks = [...document.querySelectorAll('.op-ink, .e-ink, .divider.v-ink')];
  inks.forEach((e) => {
    const near = [edge(e, -1), edge(e, 1)].filter(Boolean).map(css);
    const pick = ['yellow', 'blue', 'ground'].find(k => !near.includes(val[k]));
    const [bg, fg, on] = colour[pick];
    e.style.setProperty('background', bg, 'important');
    e.style.setProperty('color', fg, 'important');
    e.style.setProperty('--on', on);
    e.style.setProperty('outline', pick === 'ground' ? '1px solid var(--ink)' : '0', 'important');
    e.style.setProperty('outline-offset', '-1px');
    e.querySelectorAll('.v-ink').forEach(t => { t.style.background = 'var(--ink)'; t.style.color = 'var(--ground)'; });
  });
  probe.remove();
  return v;
}
