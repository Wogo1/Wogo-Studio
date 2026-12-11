# Radar 01 — 2026-12-11

> Trois éclaireurs en parallèle (skills et systèmes de design pour agents · motion en CSS natif · studios et labs qui montrent leur process). Vingt-quatre trouvailles ramenées, neuf gardées. Les dates et le support navigateur viennent des éclaireurs : à revérifier avant d'en dépendre.

---

## Ce que le radar dit, en trois lignes

1. **Le passage entre surfaces peut être 100 % CSS partout.** Les animations liées au scroll sont désormais supportées par les trois moteurs. La règle X n'a plus besoin de plan B.
2. **Nos béquilles sont sur la liste anti-slop.** La skill frontend-design d'Anthropic bannit les légendes mono, les filets, le quasi-noir, les marqueurs 01/02/03 et le « WORD — fragment ». WOGO utilise les quatre premiers. Ils ne sont pas faux pour autant, mais chacun doit être un choix écrit, sinon il se lit comme un gabarit.
3. **Personne ne combine tout.** Colophon par projet, statut visible, process brut à côté du récit, agent crédité sans être célébré : chacun de ces gestes existe quelque part, jamais réunis sur un même site. C'est la place à prendre.

---

## Motion

### Scroll-driven, partout
- **Quoi** : `animation-timeline`, `scroll()` et `view()` activés par défaut dans Firefox 159 (oct. 2026, d'après InfoQ). Ils l'étaient déjà dans Chrome 115+ et Safari 26+.
- **Pourquoi c'est du haut du panier** : le motion éditorial n'a plus besoin de JS.
- **Ce que WOGO prend** : refaire le passage entre surfaces sans aucun repli. Pour chaque surface, une timeline `view()` pilote une couleur `@property` et un `clip-path: inset()`, et la surface suivante balaie la précédente.
- **Chantier** : Motion.

### View Transitions entre pages
- **Quoi** : `@view-transition { navigation: auto; }` anime le passage d'une page HTML à une autre, sans JS. Fonctionne dans Chrome et Safari ; dans Firefox, la page change sans transition.
- **Ce que WOGO prend** : l'intercalaire bleu ou jaune de l'accueil grandit jusqu'à devenir le header de l'entrée. Le site devient une seule surface continue. C'est la suite naturelle de la règle X.
- **Chantier** : Motion.

### `sibling-index()` et `text-box-trim`
- **Quoi** : un décalage d'animation sans variable `--i`, et une boîte de ligne coupée au plus près des lettres. Les deux sont disponibles dans les trois moteurs en 2026.
- **Ce que WOGO prend** : `text-box-trim` rend exacte la tuile qui coupe la lettre (la ligne de base posée pile sur le bord), au lieu de la régler à l'œil.
- **Chantier** : Charte.

### motion-design-skill (LottieFiles)
- **Quoi** : une skill de « direction » du motion. Elle couvre les personnalités de mouvement, le lien entre émotion et geste, la chorégraphie, et les animations qui sentent le gabarit. MIT.
- **Pourquoi** : Kowalski enseigne le geste juste, celle-ci la personnalité d'une marque en mouvement. C'est ce qui manque à une marque qui n'a qu'une seule idée de motion.
- **Ce que WOGO prend** : une page « personnalité motion » de WOGO, écrite avec elle.
- **Chantier** : Motion · short-list `tooling.md`.

---

## Système de design pour agents

### frontend-design (Anthropic, `anthropics/skills`)
- **Quoi** : une skill en quatre temps : planifier, relire le plan à la recherche des choix par défaut, construire, critiquer sur captures. Elle s'appuie sur une liste d'interdits très précise.
- **Pourquoi c'est du haut du panier** : elle nomme la cause du slop. Un modèle tire vers le centre probable de ce qu'il a vu, d'où la règle de partir du monde du sujet.
- **Ce que WOGO prend** : la porte « plan relu avant le code », et sa liste d'interdits passée sur notre propre grammaire (voir l'exploration B).
- **Ce qu'on ignore** : sa skill sœur `web-artifacts-builder`, qui impose React, Tailwind et shadcn.

### DESIGN.md (Google Labs, spec « alpha »)
- **Quoi** : un fichier qui vit à côté de CLAUDE.md. De la prose et des tokens YAML en dix sections, avec des liens vers des pages HTML de démonstration.
- **Ce que WOGO prend** : la forme. Les tokens reprennent exactement les custom properties de `css/wogo.css`, chaque règle porte une ligne « pourquoi » (comme le défend TJ Pitre), et les liens pointent vers les planches existantes. Les agents lisent du vrai CSS, pas une description.
- **Note** : `tooling.md` prévoyait déjà un `DESIGN.md` « quand le brandbook sera validé ».

### La boucle de critique à l'aveugle (UI Preview Loop)
- **Quoi** : on capture la page à 375, 768 et 1280 px. Un juge frais ne voit que les captures et la cible, jamais le code, et rend des écarts mesurables (px, couleurs), pas des « ça cloche ». Deux ou trois tours au maximum.
- **Pourquoi** : un agent qui juge son propre travail répond presque toujours oui.
- **Ce que WOGO prend** : c'est l'agent « regard » à créer le jour où une exploration en a vraiment besoin.

---

## Process en public

### Colophon « qui a fait quoi » (Aarron Walter, Robin Sloan)
- **Quoi** : Walter sépare dans son colophon ce qu'il a gardé (concept, palette, typo, hiérarchie) de ce que l'agent a fait (implémentation, suggestions de techniques). Sloan écrit un colophon par projet et explique chaque typo.
- **Ce que WOGO prend** : un colophon par version, « who did what », humain et agents, sobre.
- **Chantier** : Notes.

### Les directions écartées gardées en vue (Codrops, Edoardo Lunardi ; Ink & Switch)
- **Quoi** : Lunardi demande trois directions, en choisit une, et range les perdantes dans une page « playground » au lieu de les jeter ; chaque entrée finit par « Where it still breaks ». Ink & Switch sépare les *essays* (datés, finis) des *lab notebooks* (ouverts).
- **Ce que WOGO prend** : nos planches gardent déjà les variantes. Il manque de les montrer côté site, avec un bloc fixe « where it still breaks ». Le statut Rig (`.` `,` `?`) fait déjà le travail notebook / essay.
- **Chantier** : Notes · Charte.

---

## Mis de côté

- **taste-skill** : un générateur qui tire au sort palette, typo et mise en page parmi des jeux fixes, pensé pour les pages SaaS. Seul son vérificateur PASS/WARN/FAIL dans Chrome sans écran est intéressant. À retirer de la short-list comme « second DA ».
- **Penpot MCP** : utile seulement si on dessine d'abord sur un canevas. Chez nous, le CSS est la source.
- **`corner-shape`** : Chromium seulement, et c'est un ornement.
- **Agent teams, Storybook MCP** : pensés pour des bibliothèques de composants.

## Une piste en passant

**Claude et le traceur (harmonique.one, fév. 2026)** : l'agent écrit un SVG, l'humain le trace, le photographie et renvoie la photo à l'agent. La meilleure trouvaille est un échec de la matière : l'opacité n'existe pas pour un stylo, qui est levé ou posé. C'est exactement la boucle de la guinguette, avec l'impression 3D à la place du traceur. Le titre d'une entrée WOGO serait l'échec du matériau, et la boucle serait dessinée au trait.
