# WOGO — Contexte projet

Document de référence pour les sessions Cowork **et** Claude Code en VSCode. Source de vérité pour « où en est WOGO, sur quoi on travaille, comment on collabore ». À tenir à jour quand un cap est franchi (nouvelle version live, brandbook validé, changement de méthode).

---

## 1. Ce qu'est WOGO

Laboratoire créatif personnel publié sur GitHub Pages. Pas un portfolio, pas un blog — un espace d'expérimentation et de notes publiques sur la création digitale. Construire à l'intersection du storytelling, du design, du front-end et de l'exploration visuelle, en apprenant en public. Le processus compte autant que le résultat.

WOGO s'inscrit dans une réflexion plus large sur la création digitale consciente, dans un contexte post-fossil — d'où l'intérêt pour le minimalisme, la frugalité technique et la sobriété numérique.

---

## 2. État actuel (mai 2026)

- **Version publiée** : v0.6
- **Version en chantier** : v0.7
- **URL** : https://www.wogo-studio.be (CNAME, GitHub Pages)
- **Repo** : `git@github.com:Wogo1/Wogo-Studio.git`
- **Pages live** : `index.html`, `manifesto.html`, `lab.html`, `notes.html`
- **Stylesheet** : `css/style.css` — ~340 lignes, monospace pur
- **Logos** : `Assets/logo-wogo.svg` (complet), `logo-wogo-wo.svg`, `logo-wogo-go.svg` (split décoratif halftone)

Une mise à jour par semaine, un push à la fois. Une version = une idée, un concept, un test.

---

## 3. Stack et philosophie

Stack :
- HTML / CSS natif uniquement, pas de framework
- JS uniquement si vraiment nécessaire et simple
- Monospace système comme typographie de base (Cabinet Grotesk arrivera avec le brandbook v2 si validé)
- Deux couleurs : `--bg #d9d7d1`, `--ink #111`. Pas d'accent. Hiérarchie via opacité et poids.
- Container 1100px · sidebar 160px · stroke 1px · gutter 20px
- Mobile breakpoint à 600px

Principes directeurs : minimalisme technique · évolutivité lente et intentionnelle · transparence du processus · learning in public · construction incrémentale · simplicité radicale · itération visible · versionnage clair · discipline créative.

---

## 4. Brandbook — état prototype

Deux fichiers à la racine :
- `wogo-brandbook-v1.html` — itération précédente, monospace pure
- `wogo-brandbook-v2.html` — direction actuelle, en cours de réflexion

**Le brandbook v2 est un prototype, pas une charte validée.** Les réflexions sur son évolution se font en Cowork. La mise à jour du site live ne se fera **qu'après validation du brandbook**.

Ce que la v2 introduit (à éprouver) :
- **Cabinet Grotesk** (Fontshare, 700/800/900) — typo display pour héros, section statements, pull quotes.
- **Rig Solid Bold Halftone** (Adobe Fonts, kit `uga7qor`) — uniquement pour la ponctuation (`& « » ! ? / [ ] < > . , — ×`), wrappée en `<span class="rp">` et swappée par un petit script JS en fin de page. Geste signature de la v2.
- System monospace pour tout le reste.
- Échelle typo étendue : `--text-xs` 10px → `--text-4xl` 80px.
- Échelle d'espacement : `--space-2xs` 4px → `--space-2xl` 100px.
- Traitement positif / négatif (sections noires avec inversion du logo via `filter:invert(1)`).
- Sidebar à 200px (vs 160 sur le live — à arbitrer au portage).
- Sections : Identity · Colour · Typography · Spacing · Layout · Components · Voice & Tone · Design Principles.
- 6 principes : Frugal first · Visible process · Grid discipline · Slow iteration · Text over decoration · Post-fossil mindset.
- Voice & tone : « Direct. Curious. Never polished. »

---

## 5. Workflow — deux surfaces Claude

**Cowork (claude.ai desktop)** — pour :
- Idéation et direction créative
- Réflexion sur le design (histoire, figures, références, vocabulaire)
- Pensée technologique (sobriété numérique, post-fossil, minimalisme)
- Suivi de projet et planification des versions
- Discussions sur l'évolution du brandbook

**VSCode + Claude Code** — pour :
- Écriture et modification du code
- Commits et `git push`
- Toute opération qui touche `.git/` ou `.gitignore`

Le code et les pushs restent en VSCode. Cowork peut éditer un fichier ponctuellement sur demande explicite, mais ce n'est pas le mode par défaut.

---

## 6. Profil utilisateur

**Front-end dev à part entière.** N'apprend plus à coder ; apprend à utiliser les *outils* et les *méthodes* pour créer de l'impact digital (modern CSS, design systems, animations, automation, agents IA, déploiement, performance). Le rapport avec les agents techniques est celui de praticiens en peer review, pas celui d'un élève à un prof.

Vient également du copywriting — métier d'origine — donc même posture peer-to-peer côté Récit avec le Copywriter.

À privilégier :
- Le pourquoi (technique, historique, philosophique) avant le quoi
- Références éditoriales, design, web — historiques **et** contemporaines
- Code propre avec classes bien nommées
- Direct, sans remplissage
- Discussions au niveau de l'intention et de l'impact, pas de la syntaxe

À éviter : explications des bases, ton condescendant, parachutage de solutions sans tradeoff.

Conversations en anglais (depuis novembre 2026). Site publié en anglais.

---

## 7. Sujets ouverts

- Stratégie pour faire passer le brandbook v2 du prototype à l'implémentation live (probablement v0.7 ou plus tard).
- Tension à arbitrer : Cabinet Grotesk + Rig Solid impliquent deux requêtes externes (Fontshare, Typekit). À mettre en regard des principes 06 « Post-fossil mindset » et 01 « Frugal first » du brandbook lui-même.
- Sidebar 160 vs 200px : aligner ou justifier la divergence ?
- Quelle « idée par version » pour v0.7, v0.8, v0.9 ?
- Le pattern « notes » (`<details>` accordion, marqué « NE PAS TOUCHER » dans le CSS) — exception ou modèle à étendre ?

---

## 8. Liens utiles

- Site live : https://www.wogo-studio.be
- Repo : `git@github.com:Wogo1/Wogo-Studio.git`
- Cabinet Grotesk : https://api.fontshare.com/v2/css?f[]=cabinet-grotesk@700,800,900&display=swap
- Rig Solid Bold Halftone : https://use.typekit.net/uga7qor.css

---

## 9. Relation avec CLAUDE.md

Le `CLAUDE.md` à la racine reste le fichier d'instructions de Claude Code en VSCode. Il sera fait évoluer pour pointer vers ce `wogo.md` quand le moment sera bon. Pour l'instant les deux coexistent ; **en cas de divergence, ce `wogo.md` est la référence la plus à jour**.
