---
target: brandbook v2
total_score: 17
max_score: 32
na_heuristics: 7,9
p0_count: 0
p1_count: 5
target_identity: "file:/Users/germainozer/Sites/01_web/01_Wogo-studio/wogo-brandbook-v2.html"
target_fingerprint: "sha256:8f8d955ed9fd971dd7f51d53fd2648fe88e89ff8d097c9f6d8be4e9d146e7b1c"
target_path: /Users/germainozer/Sites/01_web/01_Wogo-studio/wogo-brandbook-v2.html
timestamp: 2026-11-06T12-13-02Z
slug: wogo-brandbook-v2-html
---
# Critique — wogo-brandbook-v2.html (2026-11-06)
Method: dual-agent (A: design review · B: detector + headless renders). Overlay skipped (no browser MCP).

## Design Health Score: 17/32 (Acceptable) — n/a: 7, 9
1 Visibility 2 (no TOC/position on ~9000px) · 2 Real world 3 (FR/EN mix) · 3 Control 2 (no anchors, dead #) · 4 Consistency 1 (weights 700/800 vs 900; sidebar 160 vs 200; voice quote; "no JS" vs JS) · 5 Error prevention 1 (buggy spec CSS) · 6 Recognition 3 · 7 n/a · 8 Aesthetic 3 · 9 n/a · 10 Docs 2 (no logo rules)

## Specificity: partly authored, mostly interchangeable
Owned: Rig halftone punctuation, WO/GO split. Template: Swiss mono brutalist brandbook. Baseline "From somewhere high tech & analog" absent.
Detector: 162 findings — undersized-ui-text 89 (--text-xs 10px), low-contrast 43 (--ink-muted 3.16:1, --muted-neg 3.49:1, swatch-var 1.89:1), tiny-text 24, cramped-padding 4 (FP), aphoristic/em-dash (voice, FP). 500px: scrollWidth 831 (+331px), no @media.

## Priority issues
- [P1] Display face fights the logo (Cabinet flourishes, +0.05em tracking) → typeset
- [P1] No motion, no colour despite core ambitions → animate, colorize
- [P1] Spec bugs: unicode-range U+0021-0040 swallows digits; JS wrapper skips nodes after <br> → harden
- [P1] Principles vs implementation: 2 third-party font requests, unused weights, JS dep, 62 inline styles → distill
- [P1] Not responsive; contrast fails AA; no h1/h2 → adapt, audit

## Persona red flags
Peer dev: devtools exposes JS swap, Typekit, digit overlap; no motion. Client: "Learning code" reads junior. Sam: 10px low-contrast, no headings. Casey: overflow from cover.

## Minor
Stale "CLASH DISPLAY" comments; split :root; Rig < 56px reads as debris; invisible spacing bars; double hairline at 08; Wogo vs WOGO.

## Questions
Caps-only display derived from logo construction? Two colours: principle or placeholder for stained glass? Brandbook itself as v0.7 experiment?
