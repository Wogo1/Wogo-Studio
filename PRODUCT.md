# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

- **Primary — peers and the creative community.** Designers, makers, developers and curious people who follow experiments in public. They come to see how something was made, not only what it looks like.
- **Secondary — people elsewhere to build things with.** No clients for now (2026-12-08). The lab hopes to start conversations and collaborations beyond Belgium, which is why it stays in English. They should leave wanting to write back.

Vision and tests for every entry: `studio/vision.md`.

## Product Purpose

WOGO is Germain Ozer's creative lab, in public. A place to try things and see what they give: design, code, 3D printing, agentic development, objects and experiences, often several at once. Not a demonstration: entries show what was tried and learned, not what the author can do. Three working lines colour it (`studio/vision.md` §3): *Build Anything Today* (make things, curious and humble about the new powers tools put in our hands and the creativity they unlock), *We The Super Humans* (a window on the future, in the approach rather than on display), and, still on trial, seeing differently and meeting: how we live together and share common space, sometimes with a laugh. Agents and skills versioned in the repo do a growing share of the work; that process is shown when it matters, never as the whole subject.

Success in 12 months: **a recognised signature.** People identify WOGO's visual and editorial language; the lab becomes a reference.

## Positioning

A creative lab first. WOGO is not a portfolio or a blog: the same author writes, designs, directs the agents, prints and builds, and shows the seams. A window on the future runs through the approach (own tools, open source, simple urban modules that bring people together, objects that mock stupidity with a smile), without being shouted. Rich motion and graphic ambition are built with deliberately frugal means (native HTML/CSS, no frameworks): "high tech & analog".

## Operating Context

- Published on GitHub Pages at https://www.wogo-studio.be; weekly iterations, one idea per version (v0.1, v0.2…). v0.13 live (2026-12-06).
- Pages: `index` (entry), `manifesto` (the why), `lab` (prototypes and finished work, fused on purpose), `notes` (short essays), `about` (to come: portrait and the studio's values).
- Agentic system lives in the repo: `.claude/skills/`, `.claude/agents/`, registry in `studio/tooling.md`.
- Internal framing (never shown publicly): Studio delivers, World searches. Four territories — Interface, Code, Story, Matter — plus Thought as the throughline (`studio/pillars.md`).

## Capabilities and Constraints

- Native HTML/CSS only; JS only when truly necessary and simple. Motion is CSS-native first (scroll-driven animations, View Transitions, `@property`, `@starting-style`).
- No build step today.
- Site language: English. Working conversations: English.
- Brandbook v2 (`wogo-brandbook-v2.html`) is a prototype, not validated; the live site is only updated after validation.
- Display typeface on trial: Rethink Sans 800, self-hosted (see `studio/typography.md`; not yet validated). Colour (2026-11-06): black (ink #111) and white (ground #d9d7d1) plus three electric colours, blue oklch(0.50 0.27 266), purple oklch(0.50 0.27 305) at equal value (Albers/Moscoso vibration), yellow oklch(0.88 0.20 95) as signal. Stained-glass direction postponed: too early.
- Open: sidebar width 160 vs 200px; third-party font requests vs the frugality principles.

## Brand Commitments

- Name: **WOGO** (World Of Germain O. — meaning kept internal). Baseline: **"From somewhere high tech & analog"**.
- Logo: `Assets/logo-wogo.svg`, split halftone variants `logo-wogo-wo.svg` / `logo-wogo-go.svg`.
- Halftone punctuation (Rig Solid Bold Halftone) as a signature gesture: special characters follow the same graphic rule as the logo.
- Voice: direct, curious, never polished. First person, no corporate tone, no emoji. Humble: no promise about the future, no lecture.
- Code DNA: `< >` and a `hello, world.` as occasional winks, never as decoration.
- Brandbook principles: Frugal first · Visible process · Grid discipline · Slow iteration · Text over decoration · Post-fossil mindset.
- Long-term direction stated by the owner: a "digi-tech cathedral" — architectural fascination with cathedrals and stained glass (pillars, iconography, detail, coloured light), with no religious meaning.

## Evidence on Hand

- WOGO's own experiments and the brandbook prototypes (v1, v2).
- Homelab and electronics work may be shown publicly (assets not yet in the repo).
- **No client work is to appear publicly for now** (Deerbie, Natura Mater excluded). Do not fabricate case studies, clients, testimonials or metrics.

## Product Principles

0. **A creative lab, not a demo.** An entry tells what was tried. The compass in `studio/vision.md` §6 applies.

1. **The process is the product.** Show how it was made — prompts, agents, versions, failures — as much as the result.
2. **Ambition through constraint.** Spectacular motion and graphics with the leanest possible stack; the constraint is the experiment.
3. **One idea per version.** Each release tests a single concept, visibly.
4. **Signature over trend.** Choices must be recognisably WOGO, not current-template defaults.
5. **Slow, intentional evolution.** Layers are added when they have earned their place.

## Accessibility & Inclusion

Heavy motion must always ship with a designed `prefers-reduced-motion` variant, not a disabled fallback. Standard to target: WCAG 2.2 AA.
