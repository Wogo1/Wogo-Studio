# Références — constitution WOGO

Recherche du 2026-11-17. Base de `studio/rules.md`.
Attention : beaucoup de sites ont refusé la lecture directe ; une partie des faits vient de résumés de recherche. Vérifier avant toute citation publique.

## Systèmes d'identité régis par des règles

| Studio / projet | Règle clé | Transposition front-end |
|---|---|---|
| Experimental Jetset — Whitney « Responsive W » (2013) · [dezeen](https://www.dezeen.com/2013/05/21/whitney-graphic-identity-by-experimental-jetset/) | Le W occupe l'espace laissé par les œuvres | Le contenu impose ses proportions ; la marque se dessine dans le reste (SVG en `cqi`/`cqb`) |
| Karl Gerstner — grille Capital, *Designing Programmes* (1962–64) · [ms-studio](https://ms-studio.net/notes/karl-gerstners-layout-grid/) | 58 unités divisibles en 1 à 6 colonnes | `repeat(58, 1fr)` ; un bloc couvre 8, 10, 13, 18, 28 ou 58 pistes |
| Wim Crouwel — Stedelijk, *Vormgevers* (1968) · [The Foundry](https://www.thefoundrytypes.com/?p=4117) | La grille dessine aussi les lettres | Une unité `--u` pilote pistes, tailles, interlignage, marges |
| Müller-Brockmann — *Grid Systems* (1981) · [Readymag](https://readymag.com/almanac/grid) | Hauteur des champs liée à l'interlignage | Toute mesure verticale = multiple de `rlh` |
| Vignelli / Noorda — NYCTA Standards Manual (1970) · [Standards Manual](https://standardsmanual.com/products/nyctacompactedition) | Modules entiers, bande noire, règles de dérogation | Une bande en tête de section ; « N éléments max » comme règle écrite |
| Pentagram / Scher — The Public Theater (1994–) · [typeroom](https://www.typeroom.eu/article/shakespeare-park) | Une famille, largeurs et tailles mêlées ; une saison = un paramètre | Une fonte variable ; chaque version change un axe |
| Pentagram / Bierut — MIT Media Lab (2014) · [dezeen](https://www.dezeen.com/2014/10/29/pentagram-mit-media-lab-rebrand-visual-identity/) | Grille 7×7 génératrice des glyphes | Marqueurs de section = cellules remplies d'une même grille |
| DIA — Pinterest motion (2022) · [The Brand Identity](https://the-brandidentity.com/project/putting-the-pin-in-pinterest-how-dia-brought-a-bespoke-motion-system-to-the-inspiration-platform) | Un comportement signature physique, la « Push » | Un easing `linear()` nommé, un verbe d'entrée partout |
| Studio Dumbar/DEPT — Instagram (2024) · [designcompass](https://designcompass.org/en/2024/03/19/instagram-motion-system/) | Masse, gravité, départs décalés, « imperfection » | `animation-timeline: view()` + plages décalées par enfant ; `--twist` par élément |
| Base — KANAL–Centre Pompidou (2025–26) · [BP&O](https://bpando.org/2026/02/10/kanal-brussels-museum-branding-by-base/) | Fonte variable qui s'étend et se contracte ; duotone | Axe de largeur lié au scroll ; deux valeurs de couleur par surface |
| OK-RM — UNTITLED art fair (2015) · [It's Nice That](https://www.itsnicethat.com/articles/ok-rm-untitled-art-010216) | Virgule et point comme composants du titre | Ponctuation à rôle grammatical (→ règle VII) |
| Mevis & Van Deursen — Stedelijk « S » (2012) · [Fonts in Use](https://fontsinuse.com/uses/12058/stedelijk-museum-identity-2012) | La marque est un contenant, à échelle maximale | Une fois par page, à `100cqi`, jamais en badge répété |

Contre-exemple : Collins / Dropbox 2017 — le système vit « dans les espaces entre les règles ».

## Éditorial aéré, contraste d'échelle extrême

| Référence | Ce qui marche | Règle suggérée |
|---|---|---|
| NYT Magazine, refonte 2026 (Bichler) · [It's Nice That](https://www.itsnicethat.com/features/gail-bichler-the-new-york-times-magazine-redesign-publication-spotlight-080426) | 7 colonnes + colonne de légende, marge haute ouverte | Légendes dans une piste étroite dédiée ; marge haute ≈ 2× latérale |
| Readymag, gabarits longread · [blog](https://blog.readymag.com/read-me-break-me-recreate-me-how-to-lay-out-a-stunning-longread-with-templates-9e36e7246709/) | Corps sur 8/12, 4 colonnes d'images et notes ; titre parfois plus petit que le corps | Corps `5 / -1`, marge `1 / 5` ; échelle inversée permise |
| Bloomberg Businessweek, ère Turley (2010–14) · [Eye](https://eyemagazine.com/feature/article/taking-care-of-business) | Grille stricte faite pour être cassée ; « moments syncopés » | Une seule échappée par écran |
| Fantastic Man · [Eye](https://eyemagazine.com/feature/article/the-alternative-viewpoint) | Une fonte classique et des filets | Une famille ; hiérarchie par taille, filet, marge |
| The Gentlewoman · [minimalissimo](https://minimalissimo.com/articles/gentlewoman) | Grands chiffres face à des blocs courts | Chiffre en display + légende en texte, rien entre (≥ 8:1) |
| Klim (site Springload) · [Springload](https://springload.co.nz/work/klim) | Principes suisses en CSS grid, spécimens générés | Écrire l'échelle en règles, pas en instances |
| Pentagram — Tablet · [Pentagram](https://www.pentagram.com/work/tablet-2/story) | Grille de blocs + mode héros rare | Deux modes seulement ; la rareté fait l'échelle |
| Are.na Editorial · [are.na](https://www.are.na/editorial) | Une fonte, une colonne, méta sur leur propre ligne | Index en une colonne ; pas de séparateurs en ligne |
| MacGuffin · [magCulture](https://magculture.com/kirstin-algera-ernst-van-der-hoeven-macguffin) | Système lâche : couleur pleine, espace, typo comme forme | Un objet, un geste typographique par page |
| Vignelli Canon · [RIT PDF](https://www.rit.edu/vignellicenter/sites/rit.edu.vignellicenter/files/documents/The%20Vignelli%20Canon.pdf) | Souvent deux tailles par document | 2–3 tailles par page au plus |

Écartés : Apartamento (évite le blanc), site Dinamo (chargé).

## Aéré et tranchant vs vide et fade

- **Tranchant** : vide mesurable (pistes, lignes), chargé face au dense, petit texte serré et précis, un geste sans compromis par page.
- **Fade** : padding autour d'un contenu centré, échelle polie à 1,2–1,5, display timide, rien ne casse la grille, images pour boucher les vides.

## CSS natif — support à novembre 2026 (MDN browser-compat-data)

| Technique | Chrome | Firefox | Safari | Usage WOGO |
|---|---|---|---|---|
| `cqi` / `cqw` | 105 | 110 | 16 | Voix calée sur son bloc |
| `lh` / `rlh` | 109 / 111 | 120 | 16.4 | Rythme vertical |
| `subgrid` | 117 | 71 | 16 | Légendes alignées à travers les blocs |
| `text-wrap: balance` | 130 | 124 | 17.5 | Titres |
| `text-wrap: pretty` | 130 | — | 26 | Corps, amélioration progressive |
| `text-box-trim` | 133 | 154 | 18.2 | Calage optique du display sur la grille |
| `initial-letter` | 110 | — | 9 (`-webkit-`) | Lettrines éventuelles |
| `text-fit` | intent to ship 150 | — | — | `@supports`, repli `cqi` · [guide Chrome](https://developer.chrome.com/docs/modern-web-guidance/guides/visual-design/equal-width-text-lines.md.txt) |
