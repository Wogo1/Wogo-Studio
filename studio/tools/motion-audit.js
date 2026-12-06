async () => {
  // Kowalski's rules (.claude/skills/emilkowal-animations), read off the live CSSOM. Run through chrome-devtools evaluate_script.
  // A rule may claim the marketing exception (strategy-marketing-exception) with `--motion: show;`: timing and properties are then not flagged.
  await document.fonts.ready;
  const cheap = /^(transform|translate|rotate|scale|opacity|color|background-color|border-color|outline-color|text-decoration-color|clip-path|filter|fill|stroke|visibility|text-decoration-thickness|text-underline-offset|background-size|background-position)$/;
  const weak = /^(ease|linear|ease-in-out)$/;
  const out = [];
  let sheet = '';
  const flag = (rule, ctx, code, detail) => out.push({ code, sheet, sel: rule.selectorText, media: ctx.join(' & ') || '-', detail });
  const secs = v => v.split(',').map(s => s.trim()).map(s => s.endsWith('ms') ? parseFloat(s) / 1000 : parseFloat(s));
  const walk = (rules, ctx) => {
    for (const r of rules) {
      if (r.media && r.cssRules) { walk(r.cssRules, [...ctx, r.media.mediaText]); continue; }
      if (r.cssRules && !r.selectorText) { walk(r.cssRules, ctx); continue; }
      if (!r.style) continue;
      const st = r.style, show = st.getPropertyValue('--motion').trim() === 'show';
      const gatedMotion = ctx.some(m => m.includes('prefers-reduced-motion: no-preference'));
      const gatedHover = ctx.some(m => m.includes('hover: hover'));
      if (/:hover/.test(r.selectorText) && !gatedHover && (st.transform || st.translate || st.rotate || st.scale || (st.animationName && st.animationName !== 'none') || st.insetInlineStart || st.paddingInlineStart))
        flag(r, ctx, 'hover-ungated', 'movement on :hover outside @media (hover: hover) — interact-touch-hover');
      if (st.animationName && st.animationName !== 'none' && !gatedMotion)
        flag(r, ctx, 'motion-ungated', `animation ${st.animationName} outside prefers-reduced-motion: no-preference — polish-reduced-motion`);
      let items = [];
      if (st.transitionProperty) {
        const props = st.transitionProperty.split(',').map(s => s.trim());
        const durs = secs(st.transitionDuration || '0s');
        const eases = (st.transitionTimingFunction || 'ease').split(/,(?![^(]*\))/).map(s => s.trim());
        items = props.map((p, i) => [p, durs[i % durs.length], eases[i % eases.length]]);
      } else if (st.getPropertyValue('transition')) {
        // A shorthand holding var() leaves the longhands empty in the CSSOM: read the shorthand itself.
        items = st.getPropertyValue('transition').split(/,(?![^(]*\))/).map(t => {
          const w = t.trim().split(/\s+(?![^(]*\))/);
          const d = w.find(x => /^[\d.]+m?s$/.test(x));
          const e = w.find(x => /^(ease|linear|ease-in|ease-out|ease-in-out)$|\(/.test(x)) || 'ease';
          return [w[0], d ? secs(d)[0] : 0, e];
        });
      }
      {
        items.forEach(([p, d, e]) => {
          if (p === 'all') flag(r, ctx, 'transition-all', 'transition: all — name the properties');
          if (!show && d > 0.3) flag(r, ctx, 'too-slow', `${p} ${d}s > 300ms — timing-300ms-max`);
          if (!show && d > 0 && !cheap.test(p)) flag(r, ctx, 'layout-prop', `${p} animates layout — props-transform-opacity`);
          if (d > 0 && weak.test(e)) flag(r, ctx, 'weak-ease', `${p} uses ${e} — ease-custom-curves`);
        });
      }
    }
  };
  for (const sh of document.styleSheets) { sheet = sh.href ? sh.href.split('/').pop() : 'inline'; try { walk(sh.cssRules, []); } catch (e) { /* cross-origin sheet (Typekit) */ } }
  const running = document.getAnimations().map(a => a.animationName || a.transitionProperty).filter(Boolean);
  const count = out.reduce((m, f) => (m[f.sheet + ' ' + f.code] = (m[f.sheet + ' ' + f.code] || 0) + 1, m), {});
  return { page: location.pathname.split('/').pop(), count, running: [...new Set(running)], findings: out };
}
