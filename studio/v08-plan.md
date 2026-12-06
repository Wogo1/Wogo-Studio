# WOGO v0.8 — plan de mise en ligne (week-end du 2026-12-06)

> Document interne. Ce qui part en ligne, sous quel angle, avec quelles pages. Rédigé le 2026-12-05.

## L'idée de la version

Une version = une idée. **v0.8 : le site porte sa constitution.** Après trois semaines passées à écrire des règles (`studio/rules.md`) et à les éprouver sur planches, le site live passe du mono v0.6 à l'identité : cellules en tête, surfaces qui reculent, Rig partout où un signe apparaît en display, Gerstner, intercalaires.

On ne lance pas « un nouveau site ». On publie **le travail de ces derniers jours comme premier projet du lab** : l'identité est à la fois le sujet et la démonstration. C'est la règle XI (montrer la règle) et le principe produit n° 1 (le process est le produit).

## Ce qui part ce week-end

| Page | Rôle | État |
|---|---|---|
| `index.html` | Porte d'entrée : les cellules, une phrase, ce qui est sur l'établi, puis les projets séparés par des intercalaires | à construire (v0.8) |
| `lab/the-identity.html` | Premier projet : l'identité v0.8, racontée sous un angle | à construire (v0.8) |
| `wogo-brandbook-v4.html` | La référence, liée depuis le projet | draft 0.4, à figer en 1.0 au moment du push |
| `manifesto.html`, `notes.html`, `lab.html` | Portées en v0.8 : un événement (bleu, encre, jaune) + une surface ouverte, pied encre ou fond | portées, vérifiées |

## Les entrées de la home (rien d'inventé)

Chaque entrée = un intercalaire (couleur choisie pour le projet) + une surface ouverte courte. Statut Rig au bout du titre.

1. **Interface — « Rules first, »** L'identité v0.8 : une constitution avant une page. Lien vers `lab/the-identity.html` et le brand book. Statut ouvert : la charte bouge encore.
2. **Code — « One book, five sessions. »** Comment l'identité a été construite : plusieurs sessions Claude en parallèle (direction artistique, brand book, logo, alignements), chacune avec son rôle, qui se passent les décisions. Le process est le produit. Pas de chiffres inventés : on cite ce qui s'est passé.
3. **Matter — « On the bench? »** L'atelier et le homelab arrivent (un meuble, une bidouille). Pas de photo encore : l'entrée annonce la piste, statut `?`.

Pas de client, pas de métrique, pas de témoignage (PRODUCT.md).

## L'angle de chaque projet : l'éditeur

Chaque projet, réflexion ou bidouille passe par l'éditeur (`.claude/skills/wogo-editor/`) avant d'être mis en page. Il fixe : le type (projet, note, établi), le territoire et la couleur de l'intercalaire, **l'idée unique** (l'angle en une phrase), le mot-événement et son statut, le chapeau, le plan photo avec ses légendes mono, ce qu'on ne dit pas.

## Photos

Règle « Images » de la constitution, précisée le 2026-12-05 : du mono par-dessus l'image, c'est tout. Pas de display sur une photo, pas de voile, pas de dégradé. Pour ce lancement, sans photo d'atelier, les images du projet identité sont **des captures du brand book et des planches** : de vraies images du travail.

## Ce qui reste à décider (par l'utilisateur)

- Le nom et l'URL du premier projet (`lab/the-identity.html` proposé).
- Le moment du push (le push est une publication : jamais sans accord explicite).

## État au 2026-12-05 (soir)

- `index.html` v0.8 et `lab/the-identity.html` construits sur `css/wogo.css` + `studio/system.css`, vérifiés desktop, mobile et mouvement réduit. Ancienne home v0.6 gardée hors repo (copie de travail).
- Images du projet : `Assets/lab/identity/01-cover.webp`, `02-passage.webp`, `03-rig.webp`, `04-dividers.webp` (captures du brand book, légendes mono).
- Boucle de critique : un relecteur indépendant a passé les deux pages contre `rules.md` et `PRODUCT.md` (16 points) ; corrigés : textes inexacts (« written first », « type settled », date de la citation), landmarks, titres h2, Matter en filet, défs inutiles.
- L'éditeur est écrit dans `studio/skills/wogo-editor/SKILL.md`, à déplacer dans `.claude/skills/` pour l'activer.

### À trancher avant le push

1. Conflit de règles : l'énoncé du hero (« … high tech & analog. ») porte des signes Rig à 4 unités des cellules, dans leur zone de protection.
2. Ajouter `lab/`, `Assets/lab/`, `css/wogo.css` au commit ; figer le brand book.

## État au 2026-12-05 (nuit)

- Règle du pied (V/X) : le mot-événement pose sur le bord, juste à la limite. `--foot` par mot : `0em` sans jambage, `0.16em` pour une virgule finale, `0.232em` par défaut (jambage). Attention : `--foot: 0` sans unité casse le `calc()` et coupe le mot.
- `manifesto`, `notes`, `lab` portés (script de portage hors repo). Les cinq pages vérifiées desktop 1440, mobile 390, mouvement réduit : pas de débordement, pas deux surfaces de même couleur à la suite, un h1, nav `aria-current`.
- Mobile : listes `.spec` empilées (clé au-dessus, phrase dessous) ; la surface photo d'une capture passe en encre (elle tombait en fond contre une surface fond).
- Outil : `studio/tools/check-page.js` (contrôle débordement / répétition de couleur / pied des mots).

## Plus tard : la planche technique (2026-12-06)

« Pour l'image de l'établi, faudra en refaire un schéma SVG en filaire mis sur le fond de la surface pour faire plus tech, comme des planches d'architecture minimalistes. » Un composant à part : dessin au trait (SVG, encre ou couleur de la surface), cotes en mono, posé directement sur le fond, sans cadre. Servira aux schémas électroniques et aux dessins techniques des bidouilles. En attendant, la photo 01 de l'établi reste la capture SketchUp.
