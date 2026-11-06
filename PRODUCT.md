# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

- **Primary — peers and the creative community.** Designers, front-end developers, makers and digital craftspeople who follow experiments in public. They come to see how something was made, not only what it looks like.
- **Secondary — prospective clients.** Brands and small companies looking for a studio that delivers web, content and automation with a point of view. They should leave sensing that the thinking behind the lab is what carries the delivery.

## Product Purpose

WOGO is Germain Ozer's public creative lab, halfway between a creative book and an experimentation notebook. It explores the digital crafts (interface, code, storytelling, hardware) through an agentic process: agents and skills versioned in the repo do a growing share of the work, and that process is part of what is shown.

Success in 12 months: **a recognised signature.** People identify WOGO's visual and editorial language; the lab becomes a reference.

## Positioning

Every delivery carries a point of view. WOGO is not a portfolio or a blog: the same author writes the copy, designs the system, codes it natively, builds the hardware and orchestrates the agents, and shows the seams. Rich motion and graphic ambition are built with deliberately frugal means (native HTML/CSS, no frameworks): "high tech & analog".

## Operating Context

- Published on GitHub Pages at https://www.wogo-studio.be; weekly iterations, one idea per version (v0.1, v0.2…). Currently v0.6 live, v0.7 in progress.
- Pages: `index` (entry), `manifesto` (the why), `lab` (prototypes and finished work, fused on purpose), `notes` (short essays, Copywriter agent).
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
- Voice: direct, curious, never polished. First person, no corporate tone, no emoji.
- Brandbook principles: Frugal first · Visible process · Grid discipline · Slow iteration · Text over decoration · Post-fossil mindset.
- Long-term direction stated by the owner: a "digi-tech cathedral" — architectural fascination with cathedrals and stained glass (pillars, iconography, detail, coloured light), with no religious meaning.

## Evidence on Hand

- WOGO's own experiments and the brandbook prototypes (v1, v2).
- Homelab and electronics work may be shown publicly (assets not yet in the repo).
- **No client work is to appear publicly for now** (Deerbie, Natura Mater excluded). Do not fabricate case studies, clients, testimonials or metrics.

## Product Principles

1. **The process is the product.** Show how it was made — prompts, agents, versions, failures — as much as the result.
2. **Ambition through constraint.** Spectacular motion and graphics with the leanest possible stack; the constraint is the experiment.
3. **One idea per version.** Each release tests a single concept, visibly.
4. **Signature over trend.** Choices must be recognisably WOGO, not current-template defaults.
5. **Slow, intentional evolution.** Layers are added when they have earned their place.

## Accessibility & Inclusion

Heavy motion must always ship with a designed `prefers-reduced-motion` variant, not a disabled fallback. Standard to target: WCAG 2.2 AA.
