async () => {
  // Audit typo : où l'encre de chaque texte display se pose par rapport à son bord.
  await document.fonts.ready;
  const freeze = document.createElement('style');
  freeze.textContent = '.s.ev, .flat-shot, .divider, .stage-img, .shot { position: relative !important; inset: auto !important; animation: none !important; }';
  document.head.append(freeze);
  const cv = document.createElement('canvas').getContext('2d');
  const inkOf = (el) => {
    // descente réelle de l'encre sous la ligne de base, glyphe par glyphe, Rig compris (relèvement inclus)
    let maxDesc = 0;
    const walk = (node, cs, off) => {
      for (const n of node.childNodes) {
        if (n.nodeType === 3 && n.textContent.trim()) {
          cv.font = `${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`;
          maxDesc = Math.max(maxDesc, cv.measureText(n.textContent).actualBoundingBoxDescent + off);
        } else if (n.nodeType === 1) {
          const c = getComputedStyle(n);
          const dy = c.position === 'relative' ? (parseFloat(c.top) || 0) : 0;
          walk(n, c, off + dy);
        }
      }
    };
    walk(el, getComputedStyle(el), 0);
    return maxDesc;
  };
  const baseline = (el) => {
    // text-box: trim … alphabetic → le bas de la boîte est la ligne de base de la dernière ligne
    const r = document.createRange(); r.selectNodeContents(el);
    const rects = [...r.getClientRects()];
    const tb = getComputedStyle(el).textBox || '';
    if (tb.includes('alphabetic')) return el.getBoundingClientRect().bottom;
    return null;
  };
  const out = [];
  const name = (el) => (el.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 28);
  // A — mots-événements : l'encre la plus basse doit toucher le haut de la surface suivante (0 à 3 px)
  for (const sg of document.querySelectorAll('.sg')) {
    const sec = sg.closest('section'); const next = sec?.nextElementSibling; if (!next) continue;
    const b = baseline(sg); if (b == null) { out.push(['event', name(sg), 'pas de trim alphabetic']); continue; }
    const ink = b + inkOf(sg);
    const gap = Math.round(next.getBoundingClientRect().top - ink);
    if (gap < -1 || gap > 4) out.push(['event', name(sg), `encre ${gap}px du bord (attendu 0–3)`]);
  }
  // B — tuiles et chemises : étiquette collée en haut, dernier élément posé sur le pied
  for (const t of document.querySelectorAll('.tile, .divider')) {
    const cs = getComputedStyle(t); const r = t.getBoundingClientRect();
    if (r.height === 0) continue;
    const top = r.top + parseFloat(cs.paddingTop), bottom = r.bottom - parseFloat(cs.paddingBottom);
    const kids = [...t.children].filter(k => getComputedStyle(k).position !== 'absolute' && k.getBoundingClientRect().height > 0);
    if (!kids.length) continue;
    const first = kids.reduce((a, k) => k.getBoundingClientRect().top < a.getBoundingClientRect().top ? k : a);
    const last = kids.reduce((a, k) => k.getBoundingClientRect().bottom > a.getBoundingClientRect().bottom ? k : a);
    const dt = Math.round(first.getBoundingClientRect().top - top);
    const db = Math.round(bottom - last.getBoundingClientRect().bottom);
    const crop = last.classList.contains('crop');
    if (Math.abs(dt) > 2) out.push(['tile-top', name(t), `étiquette à ${dt}px du haut`]);
    if (!crop && Math.abs(db) > 2) out.push(['tile-foot', name(t), `dernier élément à ${db}px du pied (${name(last)})`]);
    if (crop) { const g = Math.round(r.bottom - baseline(last)); if (Math.abs(g) > 1) out.push(['tile-crop', name(last), `ligne de base à ${g}px du bord`]); }
  }
  // C — gros texte qui déborde de sa surface ou de l'écran
  const vw = document.documentElement.clientWidth;
  for (const el of document.querySelectorAll('.sg, .voice, .figure, .statement, h1, h2, h3')) {
    const r = el.getBoundingClientRect(); if (!r.width) continue;
    if (r.right > vw + 1) out.push(['overflow', name(el), `déborde de ${Math.round(r.right - vw)}px`]);
  }
  freeze.remove();
  return { page: location.pathname.split('/').pop(), vw, n: out.length, issues: out.slice(0, 40) };
}
