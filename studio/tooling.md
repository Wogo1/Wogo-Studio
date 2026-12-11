# WOGO — Tooling agentique (registre)

> Le repo est le système. Chaque skill, agent ou MCP ajouté ici est une recrue : on note d'où elle vient, à quelle version, pourquoi on l'a prise, et ce qu'on en pense après usage. Une recrue = une version du lab.

---

## Règles de recrutement

1. **CSS natif d'abord.** Toute recrue qui pousse vers React, Framer Motion, Tailwind ou GSAP est filtrée : on garde ses principes, on ignore ses implémentations.
2. **Version figée.** On installe un commit précis, on met à jour volontairement — jamais en automatique.
3. **Lu avant installé.** Pas de skill dont on n'a pas lu le `SKILL.md` et vérifié les scripts.
4. **Un seul directeur artistique actif à la fois.** Deux skills de "goût" en parallèle se contredisent ; on les teste en A/B, pas en cumul.
5. **Verdict obligatoire.** Après deux semaines d'usage : garder, ajuster, ou retirer — et pourquoi.

---

## Recrues actives

| Skill | Source | Version | Rôle | Statut |
|---|---|---|---|---|
| `impeccable` | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | 4.8.0 · `c3bb418` | Directeur design : critique, audit, polish, typeset, colorize, animate | Installé · hook non activé |
| `emilkowal-animations` | [pproenca/dot-skills](https://github.com/pproenca/dot-skills) `.experimental/` | `cf93c57` | Règles de motion (easing, timing, propriétés, reduced-motion) | Installé |
| `chrome-devtools` (MCP) | [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) | `1.12.0` | Les yeux : captures, émulation mobile, traces perf, console | Déclaré dans `.mcp.json` · actif à la prochaine session |

### Notes d'usage

- **Contexte Impeccable** — `PRODUCT.md` (racine) porte la vérité produit lue par impeccable ; `.impeccable/config.json` porte les ignores du détecteur (avec raison). `DESIGN.md` sera écrit quand le brandbook sera validé.
- **Limite connue** — Chrome headless impose un viewport minimum de 500px : les vraies vérifications mobiles passent par le MCP chrome-devtools (émulation d'appareil).

- **impeccable** — le binaire du détecteur est téléchargé au premier appel (checksum vérifiée, dossier `scripts/bin/` gitignoré). Hook per-edit + deep pass au Stop : à activer avec `/impeccable hooks on` quand on attaque le portage du brandbook. Commencer par `/impeccable init` pour lui donner le contexte WOGO.
- **emilkowal-animations** — non officiel (compilation des enseignements d'Emil Kowalski). Ignorer les règles `polish-framer-hook` et la catégorie `tw-` (Tailwind). Les règles `timing-300ms-max` valent pour l'UI, pas pour le motion éditorial du site — voir `strategy-marketing-exception`.

---

## Short-list — prochaines recrues

| Candidat | Source | Pourquoi | Condition |
|---|---|---|---|
| HyperFrames | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Chaque expérience du lab sort aussi en clip vidéo | Dans un dossier `_video/` dédié, version figée (`hyperframes@0.8.81` comme Natura Mater) |
| ~~`taste-skill`~~ | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | Écarté au radar 01 (2026-12-11) : tire au sort palette, typo et layout, pensé pour le SaaS. Seul son vérificateur PASS/WARN/FAIL intéresse | — |
| `motion-design-skill` | [lottiefiles/motion-design-skill](https://github.com/lottiefiles/motion-design-skill) | Direction du motion : personnalité, émotion → geste, chorégraphie (au-delà de Kowalski) | Radar 01 · pour écrire la personnalité motion de WOGO, CSS natif seulement |
| Motion audit | [kylezantos/design-motion-principles](https://github.com/kylezantos/design-motion-principles) | Audit des clichés de motion (Kowalski + Krehel + Tompkins) | Après 2 semaines avec emilkowal-animations |
| `frontend-design` | [anthropics/skills](https://github.com/anthropics/skills) | Porte « plan relu avant le code », liste d'interdits anti-slop | Radar 01 · on lit, on garde la méthode ; sa sœur `web-artifacts-builder` (React) est exclue |
| Arcade | ? | Montage vidéo (à identifier) | Basse priorité |

---

## Agents WOGO (à porter dans le repo)

Décision : les agents vivent **dans le repo** (`.claude/agents/`, `.claude/skills/`), versionnés et publics. Remplace `strategy.md` §6 (« les agents vivent dans Claude Desktop »).

- [x] `da` — directeur artistique de l'exploration (`.claude/skills/da/`, 2026-12-11). Carnet et radars dans `studio/da/`.
- [ ] `front-end-dev` — depuis `studio/agent-front-end-dev.md`
- [ ] `copywriter` — depuis `studio/agent-copywriter.md`
- [ ] `digital-thinker` — depuis `studio/agent-digital-thinker.md`
