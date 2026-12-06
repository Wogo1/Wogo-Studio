/* WOGO v0.11 — the hero light (rules.md, X, dérogation v0.11). The faces stay the vector letters; only the halftone extrusion follows a light: the pointer over the four cells, the intro sun, the sunset on scroll. Off the cells, the drawn logo comes back. */
(() => {
  const html = document.documentElement;
  if (!html.classList.contains('light-pre') || !window.gsap || !window.SplitText) { html.classList.remove('light-pre'); return; }
  const { gsap, SplitText } = window;
  gsap.registerPlugin(SplitText);
  const q = new URLSearchParams(location.search);
  const num = k => (q.has(k) ? parseFloat(q.get(k)) : NaN);
  const FREEZE = num('t'), FORCE_S = num('s'), LX = num('lx'), LY = num('ly');
  const KEEP_LIVE = q.has('live'), COMPARE = q.has('cmp');

  // Logo units: the line weight of the drawing, the pitch of its halftone screen, the extrusion it was drawn with.
  const STROKE = 3.45, PITCH = 3.47, VB_Y = -46.4, VB = 260;
  const REST = { w: [16.4, 17.2], o1: [20.4, 20.4], g: [21.4, 21.4], o2: [20.4, 20.4] };
  const FACES = { w: [1], o1: [1, 2], g: [1], o2: [1, 2] };

  const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
  const smooth = (a, b, v) => { const t = clamp((v - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
  const wrap = a => Math.atan2(Math.sin(a), Math.cos(a));

  function parse(d) {
    const tok = d.match(/[a-zA-Z]|-?(?:\d*\.\d+|\d+\.?)(?:e-?\d+)?/g);
    const loops = [];
    let i = 0, cmd = '', x = 0, y = 0, sx = 0, sy = 0, c2x = 0, c2y = 0, prevC = false, cur = null;
    const n = () => parseFloat(tok[i++]);
    const isNum = () => i < tok.length && !/[a-zA-Z]/.test(tok[i]);
    const cubic = (x1, y1, x2, y2, x3, y3) => {
      for (let k = 1; k <= 18; k++) {
        const t = k / 18, m = 1 - t;
        cur.push([m * m * m * x + 3 * m * m * t * x1 + 3 * m * t * t * x2 + t * t * t * x3, m * m * m * y + 3 * m * m * t * y1 + 3 * m * t * t * y2 + t * t * t * y3]);
      }
      c2x = x2; c2y = y2; x = x3; y = y3;
    };
    while (i < tok.length) {
      if (!isNum()) cmd = tok[i++];
      const rel = cmd === cmd.toLowerCase(), C = cmd.toUpperCase(), ox = rel ? x : 0, oy = rel ? y : 0;
      let wasC = false;
      if (C === 'M') { x = ox + n(); y = oy + n(); sx = x; sy = y; cur = [[x, y]]; loops.push(cur); cmd = rel ? 'l' : 'L'; }
      else if (C === 'L') { x = ox + n(); y = oy + n(); cur.push([x, y]); }
      else if (C === 'H') { x = ox + n(); cur.push([x, y]); }
      else if (C === 'V') { y = oy + n(); cur.push([x, y]); }
      else if (C === 'C') { const a = [ox + n(), oy + n(), ox + n(), oy + n(), ox + n(), oy + n()]; cubic(...a); wasC = true; }
      else if (C === 'S') { const x1 = prevC ? 2 * x - c2x : x, y1 = prevC ? 2 * y - c2y : y; const a = [ox + n(), oy + n(), ox + n(), oy + n()]; cubic(x1, y1, ...a); wasC = true; }
      else if (C === 'Z') { x = sx; y = sy; }
      prevC = wasC;
    }
    return loops.map(L => {
      const out = [];
      for (const p of L) { const l = out[out.length - 1]; if (!l || Math.hypot(p[0] - l[0], p[1] - l[1]) > 1e-3) out.push(p); }
      const f = out[0], l = out[out.length - 1];
      if (Math.hypot(f[0] - l[0], f[1] - l[1]) < 1e-3) out.pop();
      return out;
    });
  }
  const inPoly = (p, P) => {
    let c = false;
    for (let i = 0, j = P.length - 1; i < P.length; j = i++) {
      if ((P[i][1] > p[1]) !== (P[j][1] > p[1]) && p[0] < (P[j][0] - P[i][0]) * (p[1] - P[i][1]) / (P[j][1] - P[i][1]) + P[i][0]) c = !c;
    }
    return c;
  };

  function letter(id) {
    const subs = document.getElementById(id + '-line').getAttribute('d').match(/M[^M]+/g);
    const faceD = FACES[id].map(k => subs[k]).join('');
    const pts = parse(faceD);
    let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
    const loops = pts.map((P, k) => {
      const hole = pts.some((M, j) => j !== k && inPoly(P[0], M));
      let A = 0;
      for (let i = 0; i < P.length; i++) { const a = P[i], b = P[(i + 1) % P.length]; A += a[0] * b[1] - b[0] * a[1]; }
      const sign = Math.sign(A) * (hole ? -1 : 1);
      const edges = P.map((a, i) => {
        const b = P[(i + 1) % P.length], ex = b[0] - a[0], ey = b[1] - a[1], len = Math.hypot(ex, ey);
        x0 = Math.min(x0, a[0]); y0 = Math.min(y0, a[1]); x1 = Math.max(x1, a[0]); y1 = Math.max(y1, a[1]);
        return { ax: a[0], ay: a[1], bx: b[0], by: b[1], ex, ey, nx: sign * ey / len, ny: -sign * ex / len, mx: (a[0] + b[0]) / 2, my: (a[1] + b[1]) / 2 };
      });
      edges.forEach((e, i) => {
        const p = edges[(i - 1 + edges.length) % edges.length];
        e.sharp = p.nx * e.nx + p.ny * e.ny < Math.cos(0.35);
      });
      return edges;
    });
    return { id, path: new Path2D(faceD), loops, rest: REST[id], box: [x0, y0, x1, y1], cx: (x0 + x1) / 2, cy: (y0 + y1) / 2 };
  }

  // Draw one letter. The walls are swept along d (logo units) and printed like the drawing: solid in the letter's ink,
  // opened by a square halftone screen where they turn from the light, hollow where the light never reaches.
  // The light sits LIT radians from the sweep: in the drawing, walls facing down are lit, walls facing right are screened.
  const LIT = 0.9, GRAD = 1.8, HOLLOW = -0.2;
  function draw(ctx, L, d, ints, bg, ink) {
    const [d0, d1] = d, len = Math.hypot(d0, d1);
    if (len > 0.08) {
      const dx = d0 / len, dy = d1 / len, strips = [];
      const lx = Math.cos(LIT) * dx - Math.sin(LIT) * dy, ly = Math.sin(LIT) * dx + Math.cos(LIT) * dy;
      for (const E of L.loops) {
        const n = E.length, vis = E.map(e => e.nx * d0 + e.ny * d1 > 1e-6);
        const start = vis.indexOf(false);
        if (start < 0) continue;
        for (let k = 0; k < n;) {
          if (!vis[(start + k) % n]) { k++; continue; }
          const s = [];
          while (k < n && vis[(start + k) % n]) { s.push(E[(start + k) % n]); k++; }
          let key = 0;
          for (const e of s) key += e.mx * dx + e.my * dy;
          s.key = key / s.length;
          strips.push(s);
        }
      }
      strips.sort((a, b) => a.key - b.key);
      const [bx0, by0, bx1, by1] = L.box;
      const pr = [bx0 * lx + by0 * ly, bx1 * lx + by0 * ly, bx0 * lx + by1 * ly, bx1 * lx + by1 * ly];
      const pmin = Math.min(...pr), pspan = Math.max(...pr) - pmin;
      const quad = e => { ctx.moveTo(e.ax, e.ay); ctx.lineTo(e.bx, e.by); ctx.lineTo(e.bx + d0, e.by + d1); ctx.lineTo(e.ax + d0, e.ay + d1); ctx.closePath(); };
      for (const s of strips) {
        ctx.beginPath();
        for (const e of s) quad(e);
        ctx.fillStyle = ink; ctx.fill();
        const hollow = [];
        ctx.beginPath();
        for (const e of s) {
          const lit = e.nx * lx + e.ny * ly;
          if (lit < HOLLOW + (ints - 1) * 0.5) { hollow.push(e); continue; }
          const base = ((0.35 - lit) / 0.55) * ints + (ints - 1) * 0.3;
          if (base + GRAD * 0.5 <= 0.03) continue;
          const det = e.ex * d1 - e.ey * d0;
          if (Math.abs(det) < 1e-6) continue;
          const gx0 = Math.floor(Math.min(e.ax, e.bx, e.ax + d0, e.bx + d0) / PITCH), gx1 = Math.ceil(Math.max(e.ax, e.bx, e.ax + d0, e.bx + d0) / PITCH);
          const gy0 = Math.floor(Math.min(e.ay, e.by, e.ay + d1, e.by + d1) / PITCH), gy1 = Math.ceil(Math.max(e.ay, e.by, e.ay + d1, e.by + d1) / PITCH);
          for (let gx = gx0; gx <= gx1; gx++) for (let gy = gy0 + ((gx + gy0) & 1); gy <= gy1; gy += 2) {
            const cx = (gx + 0.5) * PITCH, cy = (gy + 0.5) * PITCH, rx = cx - e.ax, ry = cy - e.ay;
            const u = (rx * d1 - ry * d0) / det, t = (e.ex * ry - e.ey * rx) / det;
            if (u < 0 || u >= 1 || t < 0 || t > 1) continue;
            const k = base + GRAD * ((cx * lx + cy * ly - pmin) / pspan - 0.5);
            if (k <= 0.03) continue;
            const sz = PITCH * Math.min(1.5, Math.sqrt(2 * k));
            if (sz < 0.75) continue;
            ctx.rect(cx - sz / 2, cy - sz / 2, sz, sz);
          }
        }
        for (const e of hollow) quad(e);
        ctx.fillStyle = bg; ctx.fill();
        const f = s[0], l = s[s.length - 1];
        ctx.beginPath();
        ctx.moveTo(f.ax, f.ay); ctx.lineTo(f.ax + d0, f.ay + d1);
        for (const e of s) ctx.lineTo(e.bx + d0, e.by + d1);
        ctx.lineTo(l.bx, l.by);
        for (let j = 1; j < s.length; j++) if (s[j].sharp) { ctx.moveTo(s[j].ax, s[j].ay); ctx.lineTo(s[j].ax + d0, s[j].ay + d1); }
        ctx.lineWidth = STROKE; ctx.lineJoin = 'round'; ctx.lineCap = 'round'; ctx.strokeStyle = ink; ctx.stroke();
      }
    }
    ctx.lineJoin = 'miter'; ctx.miterLimit = 4; ctx.lineWidth = 2 * STROKE; ctx.strokeStyle = ink;
    ctx.stroke(L.path);
    ctx.fillStyle = bg; ctx.fill(L.path, 'evenodd');
  }

  function main() {
    const hero = document.querySelector('.hero');
    const cells = hero ? [...hero.querySelectorAll('.cells > div')] : [];
    if (cells.length !== 4) { html.classList.remove('light-pre'); return; }
    html.classList.add('light-on');

    const T = cells.map((el, i) => {
      const svg = el.querySelector('svg');
      const id = svg.querySelector('use').getAttribute('href').slice(3);
      const L = letter(id);
      const canvas = document.createElement('canvas');
      canvas.setAttribute('aria-hidden', 'true');
      el.append(canvas);
      const cs = getComputedStyle(el);
      const a0 = Math.atan2(L.rest[1], L.rest[0]), l0 = Math.hypot(...L.rest);
      return {
        el, svg, L, canvas, ctx: canvas.getContext('2d'), i,
        vx: parseFloat(svg.getAttribute('viewBox')), bg: cs.backgroundColor, ink: cs.color,
        a0, l0, a: a0, l: l0, va: 0, vl: 0, intro: { p: 0 }, live: false, geo: null,
      };
    });
    if (COMPARE) T.forEach(t => { t.svg.style.cssText = 'opacity:.5;z-index:3;transition:none'; });

    let dpr = 1;
    function layout() {
      dpr = Math.min(devicePixelRatio || 1, 2);
      T.forEach(t => {
        const w = t.el.clientWidth, pad = parseFloat(getComputedStyle(t.el).paddingLeft);
        const k = (w - 2 * pad) / VB;
        t.canvas.width = Math.round(w * dpr); t.canvas.height = Math.round(w * dpr);
        t.geo = { w, k, ox: pad - t.vx * k, oy: pad - VB_Y * k, fx: (pad + (t.L.cx - t.vx) * k) / w, fy: (pad + (t.L.cy - VB_Y) * k) / w };
      });
      dirty = true;
    }
    let dirty = true;

    // The light. Pointer, forced position, or nothing (the drawn rest).
    const light = { on: false, x: 0, y: 0, touchTimer: 0 };
    const block = hero.querySelector('.cells');
    const inHero = (x, y) => { const r = block.getBoundingClientRect(); return x >= r.left && x <= r.right && y >= r.top && y <= r.bottom; };
    if (!isNaN(LX)) {
      light.on = true;
    } else {
      addEventListener('pointermove', e => { light.on = inHero(e.clientX, e.clientY); light.x = e.clientX; light.y = e.clientY; clearTimeout(light.touchTimer); }, { passive: true });
      addEventListener('pointerdown', e => { if (inHero(e.clientX, e.clientY)) { light.on = true; light.x = e.clientX; light.y = e.clientY; } }, { passive: true });
      addEventListener('pointerup', e => { if (e.pointerType !== 'mouse') light.touchTimer = setTimeout(() => { light.on = false; }, 900); }, { passive: true });
      document.documentElement.addEventListener('pointerleave', () => { light.on = false; });
      addEventListener('blur', () => { light.on = false; });
    }

    // Intro.
    const tl = gsap.timeline({ paused: true });
    const origins = ['100% 100%', '0% 100%', '100% 0%', '0% 0%'];
    const clipFrom = ['inset(100% 0% 0% 100% round 12.5%)', 'inset(100% 100% 0% 0% round 12.5%)', 'inset(0% 0% 100% 100% round 12.5%)', 'inset(0% 100% 100% 0% round 12.5%)'];
    T.forEach((t, i) => {
      tl.fromTo(t.el, { clipPath: clipFrom[i], scale: 0.93, transformOrigin: origins[i] },
        { clipPath: 'inset(0% 0% 0% 0% round 12.5%)', scale: 1, duration: 1.15, ease: 'expo.out', clearProps: 'clipPath,transform,transformOrigin' }, 0.12 + i * 0.07);
      tl.to(t.intro, { p: 1, duration: 2.25, ease: 'none' }, 0.55 + i * 0.075);
    });
    const angEase = gsap.parseEase('back.inOut(1.25)'), growEase = gsap.parseEase('power3.out');
    const SWING = 2.55;
    function introState(t) {
      const p = t.intro.p;
      const a = t.a0 + SWING * (1 - angEase(p));
      const bump = Math.pow(Math.sin(Math.PI * clamp(p / 0.88, 0, 1)), 2);
      const l = t.l0 * growEase(clamp(p / 0.42, 0, 1)) * (1 + 1.15 * bump);
      return [a, l, 1 + 0.4 * bump];
    }

    const intro = hero.querySelector('.intro'), barEl = hero.querySelector('.bar');
    gsap.set([intro, barEl], { autoAlpha: 1 });
    const bar = hero.querySelectorAll('.bar > a, .bar nav a');
    const statement = SplitText.create(hero.querySelector('.statement'), { type: 'lines', mask: 'lines' });
    const lede = SplitText.create(hero.querySelector('.lede'), { type: 'lines', mask: 'lines' });
    tl.from(bar, { yPercent: -120, autoAlpha: 0, duration: 0.9, ease: 'expo.out', stagger: 0.045 }, 0.25);
    tl.from(statement.lines, { yPercent: 112, duration: 1.25, ease: 'expo.out', stagger: 0.085 }, 1.2);
    tl.from(lede.lines, { yPercent: 112, duration: 1.05, ease: 'expo.out', stagger: 0.05 }, 1.62);
    const END = tl.duration();
    tl.call(() => { statement.revert(); lede.revert(); }, null, END);

    html.classList.remove('light-pre');
    layout();
    { const ro = new ResizeObserver(layout); ro.observe(hero); ro.observe(cells[0]); }

    const params = !isNaN(FORCE_S) || !isNaN(LX);
    let introDone = false;
    if (!isNaN(FREEZE) || params) {
      const at = isNaN(FREEZE) ? END : FREEZE;
      tl.seek(at, false);
      if (at >= END) { introDone = true; statement.revert(); lede.revert(); }
    } else {
      tl.eventCallback('onComplete', () => { introDone = true; });
      tl.play(0);
    }
    if (!isNaN(FORCE_S)) scrollTo(0, FORCE_S * innerHeight);

    let last = performance.now();
    function frame() {
      const now = performance.now(), dt = Math.min((now - last) / 1000, 1 / 30); last = now;
      const sp = clamp(scrollY / innerHeight, 0, 1.3);
      if (sp > 1.25 && introDone) return;
      const set = smooth(0, 0.8, sp);
      let active = !introDone || set > 0.0005 || light.on || KEEP_LIVE || COMPARE;
      const states = T.map(t => {
        let a, l, ints;
        if (!introDone && t.intro.p < 1) {
          [a, l, ints] = introState(t);
          t.a = a; t.l = l; t.va = 0; t.vl = 0;
        } else {
          let ta = t.a0, tlen = t.l0;
          if (light.on) {
            const r = t.el.getBoundingClientRect();
            const hr = hero.getBoundingClientRect();
            const lx = isNaN(LX) ? light.x : hr.left + LX * hr.width, ly = isNaN(LY) ? light.y : hr.top + LY * hr.height;
            const vx = r.left + t.geo.fx * r.width - lx, vy = r.top + t.geo.fy * r.height - ly;
            const dist = Math.hypot(vx, vy) / r.width;
            ta = Math.atan2(vy, vx);
            tlen = t.l0 * clamp(0.42 + 0.62 * dist, 0.42, 2.7) * smooth(0.04, 0.42, dist);
          }
          if (isNaN(FREEZE) && !params) {
            const k = 58 - t.i * 7, c = 2 * Math.sqrt(k) * 0.78;
            const da = wrap(ta - t.a);
            t.va += (k * da - c * t.va) * dt; t.a += t.va * dt;
            t.vl += (k * (tlen - t.l) - c * t.vl) * dt; t.l += t.vl * dt;
          } else { t.a = ta; t.l = tlen; }
          a = t.a; l = t.l; ints = clamp(0.8 + 0.2 * (l / t.l0), 0.75, 1.3);
          if (Math.abs(wrap(t.a - t.a0)) > 0.002 || Math.abs(t.l - t.l0) > 0.04 || Math.abs(t.va) > 0.01 || Math.abs(t.vl) > 0.05) active = true;
        }
        if (set > 0) {
          a += wrap(0.08 - a) * Math.min(1, set * 1.25);
          l = l * (1 + 3.4 * set) + 6 * set;
          ints *= 1 + 0.5 * set;
        }
        return [Math.cos(a) * l, Math.sin(a) * l, ints];
      });
      T.forEach((t, i) => {
        if (t.live !== active) { t.live = active; t.el.classList.toggle('live', active); }
        if (!active && !dirty) return;
        const { ctx, geo } = t;
        ctx.setTransform(1, 0, 0, 1, 0, 0);
        ctx.clearRect(0, 0, t.canvas.width, t.canvas.height);
        ctx.setTransform(dpr * geo.k, 0, 0, dpr * geo.k, dpr * geo.ox, dpr * geo.oy);
        const [dx, dy, ints] = states[i];
        draw(ctx, t.L, [dx, dy], ints, t.bg, t.ink);
      });
      dirty = false;
    }
    gsap.ticker.add(frame);
    frame();
  }

  const go = () => (document.fonts ? document.fonts.ready : Promise.resolve()).then(main).catch(() => html.classList.remove('light-pre', 'light-on'));
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go); else go();
})();
