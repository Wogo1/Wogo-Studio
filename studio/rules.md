# WOGO — Constitution, V1

V1 — 2026-12-11. Ce fichier ne garde que ce qui est décidé. Les dates, les citations, les essais écartés et le chemin qui y a mené sont dans `studio/rules-history.md` ; les explorations en cours dans `studio/da/carnet.md`.
Les règles précèdent les pages. Une page qui viole une règle est fausse, même si elle est belle.

Direction : éditorial, très aéré, contraste d'échelle extrême. Peu de moyens, écarts immenses.

---

## I. Le viewport est le format

- Pas de container, pas de `max-width` de page. L'écran est traité comme une affiche.
- Grille de Gerstner : entre les marges, **58 unités**, gouttière de 2 unités. Les divisions en 1 à 6 colonnes tombent sur les mêmes unités (58, 2 × 28, 3 × 18, 4 × 13, 5 × 10, 6 × 8).
- La marge est une colonne de mesure, 1/14 de l'écran (`--col`). Elle règle les marges, l'échelle typo et les espacements ; les blocs se placent en unités.
- La longueur de ligne est tenue par la grille, jamais par un conteneur centré.

```css
--col: calc(100cqi / 14);
grid-template-columns: var(--col) repeat(58, minmax(0, 1fr)) var(--col);
```

## II. Une seule unité gouverne tout

- Deux mesures : `--col` à l'horizontale, `1rlh` à la verticale (texte 15/24 px, 1 ligne = 24 px). Tout vide est un nombre entier de colonnes ou de lignes, ou une demi-ligne.
- Dans une section : ½ ligne (filets de liste), 1 ligne (légende → objet), 2 lignes (couverture), 4 lignes (blocs).
- Entre sections : tête = 2 colonnes arrondies à la ligne, au moins 6 lignes ; pied = 1 colonne, au moins 4 lignes. Le filet appartient à la section qui commence.
- L'air (IV) : pied de 5 colonnes, au moins 8 lignes.
- Les espaces autour du display se mesurent **à l'encre** (`text-box: trim-both cap alphabetic`), jamais à la boîte de ligne. Une ligne display dans une liste filetée : 2 lignes au-dessus de la capitale, 2 sous la ligne de base.
- Le display n'est pas tenu à la ligne de base ; le texte qui suit l'est.
- Les planchers protègent le mobile : la colonne rétrécit, l'air non.

## III. Trois tailles, très éloignées

L'échelle s'écrit en hauteurs de capitale, calées sur la demi-ligne (capitale de Rethink = 0,70 em). Tokens dans `system.css`.

| Marche | Capitale | Corps à 1440 | Interlignage | Approche |
|---|---|---|---|---|
| Texte | mono 15/24 | 15 px | 1 ligne | 0 (étiquettes en capitales : +0,06 em) |
| Énoncé | col × 0,47, à ½ ligne, plancher 1,5 ligne | 68,6 px | capitale + 1 ligne | 0 |
| Chiffre | col × 0,94, à ½ ligne, plancher 2,5 lignes | 137,1 px | capitale + 1 ligne | −0,01 em (chiffres seuls : −0,035 em) |
| Voix | calée sur son bloc et l'écran | 250–290 px | 0,84 | −0,01 em |

- **La voix** : `min(fit × 1cqi, 62svh / lignes)` (64svh sur les planches). Jamais plus haute que l'écran, jamais à la ligne par accident. Des blocs de même largeur partagent le même `--fit`.
- **Le chiffre** : une seule taille par grille de tuiles, pour que les capitales s'alignent.
- **Une approche par marche**, pour toutes les lettres de la ligne, lettres Rig comprises. On n'ouvre jamais l'espace autour de la seule lettre Rig.
- **Le débord optique** : le display sort de la colonne de `--hang: −0,045em`, pour que le fût tombe sur la grille.
- `--col` est une `@property <length>` : tout objet lit la colonne de la page, pas la sienne.
- Pas d'échelle modulaire douce : le contraste vient des marches sautées. Une surface n'emploie que deux des trois tailles.
- **L'échelle inversée** est permise : le titre à la taille du texte, le vide porte le poids (c'est le hero, X).

**Les chiffres**
- En display, une quantité qui compte (commits, version, poids, unités) est en chiffres Rig (`.rnum`), seulement en taille chiffre, dans une tuile ou une échelle. Ce qui identifie (hash, date, version dans un tableau) reste en mono.
- Une seule grille de tuiles à chiffres Rig par surface. Une tuile qui a un chiffre Rig ne porte pas de lettres du nom en Rig.
- Une unité ou un préfixe n'est jamais en display : mono, taille texte, capitales, le haut de sa capitale sur le haut de la capitale du chiffre, à ½ ligne de lui (`.unit`). « v0.7 » s'écrit `v` + `0.7`.
- Sous un chiffre à jambage, la légende recule de la profondeur du jambage arrondie à la demi-ligne.

## IV. L'air est chargé

- Le vide se mesure (II) et fait toujours face à quelque chose de dense : un mot géant, une légende serrée, un filet.
- Le haut d'une section vaut au moins deux fois la marge latérale.
- Un vide qui n'est qu'un padding autour d'un contenu centré est interdit.

## V. Grille stricte, rupture unique

- Le texte obéit à la grille sans exception. **Un seul élément par écran** en sort : pleine largeur, débord hors marge.
- Le mot d'une surface-événement n'est jamais coupé par le bord : son encre la plus basse se pose à **2 lignes** au-dessus du haut de la surface qui suit (dans un projet, du bas de la surface). Le pied se calcule glyphe par glyphe (`studio/tools/foot.py`), il ne se devine pas.

## VI. Le petit texte fait la structure, le grand porte la voix

- Légendes, métadonnées, numéros, dates, versions : en mono, taille texte, dans une colonne de marge.
- **Pas de surtitre** : jamais de petite ligne en capitales au-dessus d'un titre, d'un énoncé ou d'un mot. Le titre arrive seul. Les étiquettes de tuile, de widget et d'intercalaire restent : elles nomment l'objet.
- Rien entre le petit et le grand. Les chiffres importants sont des objets display, avec une seule ligne de légende.

## VII. Les signes sont en Rig

La Rig Solid halftone porte tout ce qui n'est ni une lettre ni un chiffre, dans tout texte display (voix, mot, énoncé, chiffre). Dans le mono, jamais : texte courant, étiquettes, méta et barre gardent leurs signes mono.

- **Le statut** : chaque surface se termine sur un signe Rig, le dernier de son titre display. `,` ouvert, en cours ; `.` fait, livré ; `?` une piste. Une fois par surface ; une surface sans titre display n'en porte pas.
- **Les guillemets** : toute voix empruntée posée en display est encadrée de guillemets Rig (`.rp--quote`, 1,25 em, relevés de 0,06 em). L'ouvrant est suspendu dans la marge (−0,42 em, jamais plus de ¾ de colonne sur écran étroit).
- **Le nom** : WOGO s'écrit en Rig (`.wogo`) dans tout texte qui n'est pas en mono, toujours en entier. Les attributs (`alt`, `aria-label`, `<title>`) restent du texte.
- **Les lettres du nom** : en taille voix, les `o` et les `w` d'un mot passent en Rig, là où le mot les contient. Le `g` minuscule reste en Rethink (limite connue). En capitales, O, W et G passent en Rig (`.rg--cap`, W à 0,95 em ; approches O 0,027 / 0,035 em, W 0,005 / 0,02 em). Jamais en taille énoncé ni en texte.
- **Les chiffres** : voir III. Le point décimal d'un chiffre Rig est un chiffre, pas un statut.
- **La graisse** : chaque signe Rig reçoit un contour de sa propre encre, 0,003 em (`-webkit-text-stroke`).
- **La couleur** : la Rig prend toujours l'encre de la typo. C'est la surface qui crée le contraste.

Calages (mesurés, pas à l'œil ; détail dans `rules-history.md`) :

| Signe | Classe | Corps | Calage |
|---|---|---|---|
| Virgule | `.rp` | 0,76 em | hauteur de la virgule de Rethink |
| Point | `.rp--dot` | 0,76 em | l'extrusion sur la ligne de base |
| ? et autres signes | `.rp--q`, `.rp--sign` | 0,95 em | hauteur de capitale |
| O minuscule | `.rg` | 0,684 em | relevé de 0,0915 em ; approches 0,016 / 0,022 em |
| W minuscule | `.rg--w` | 0,673 em | relevé de 0,098 em ; approches 0 / 0,015 em |
| Capitales, nom, chiffres | `.rg--cap`, `.wogo`, `.rnum` | 0,953 em | relevés de 0,0966 em ; chiffres +0,02 em |

## VIII. La couleur est une surface

- Palette : le sol (blanc neige), l'encre, le bleu, le jaune. Au plus deux valeurs par fond : un fond, une encre. Aucun glyphe n'a de couleur propre.
- Le bleu et le jaune n'existent qu'en fond plein : jamais en accent de texte, jamais en bordure.
- **Une exception par page** : le bouton de l'action principale (`.slide--key`) prend l'autre couleur du système, bleu sur le sol et sur le jaune, jaune sur le bleu.
- **L'encre n'est jamais une surface** : elle reste pour le texte, la cellule O, les tuiles et les widgets.
- **Le blanc entre deux couleurs** : couleur, sol, couleur, sol. Deux surfaces qui se suivent n'ont jamais la même couleur ; deux surfaces ouvertes à la suite se fondent en une feuille de sol (`.op + .op`). Le pied de page prend la couleur que la page n'a pas en dernier.

**La couleur suit la sorte de chose** (les trois sortes de IX)
- **Feuille** : une feuille colorée par écran, au plus.
- **Objet** : une couleur par objet, chaque valeur au plus une fois par groupe, l'encre comprise. La limite d'une feuille par écran ne vaut pas pour les objets. Les objets sont séparés par ½ ligne de sol.
- **Structure** : toujours à l'encre.
- **Widget** : une tuile qui montre une donnée vraie du site, avec ses boutons ; monochrome. Un fond (bleu, jaune, encre, ou sol avec filet) et tout son texte, chiffres Rig compris, à l'encre ou au sol selon ce fond. Dans une grille, l'encre et le filet peuvent revenir ; le bleu et le jaune une fois. Sur le sol, une tuile sol prend un filet. Pas de widget de progression pour l'instant.

**Les intercalaires de projets** : la couleur se choisit pour le projet (l'éditeur la propose), jamais la même que l'intercalaire voisin. Par défaut, selon le territoire :

| Territoire | Couleur |
|---|---|
| Interface | bleu |
| Code | tuile encre ; intercalaire sol avec filet |
| Story | jaune |
| Matter | sol avec filet |
| Thought | sol, filet en pointillé |

## IX. Le trait est la structure visible

- Filets d'1 px à l'encre, horizontaux d'abord. Pas d'ombres. Un bloc se délimite par un filet ou par du vide, jamais par une boîte.
- **L'arrondi partout, la grille dedans.** Un seul rayon, `--radius: 1rlh`, sauf les cellules du logo : 12,5 % de leur côté. L'arrondi n'entre jamais dans la grille.
  - **Feuille** — une surface pleine largeur ; coins supérieurs arrondis ; elles se posent l'une sur l'autre (X).
  - **Objet** — posé sur une feuille, du vide autour (tuile, widget, intercalaire, bouton, cellules du logo) ; arrondi sur ses quatre coins.
  - **Structure** — filets, tableaux, étiquettes, dates ; ses traits restent droits.

**Les objets**
- Retrait : **1,5 ligne** (`--inset`), mesuré à l'encre. Les intercalaires gardent leur display sur les colonnes de la page.
- Tuiles séparées par ½ ligne. Intercalaires collants (`position: sticky`), empilés comme un index à onglets, sans script.
- **Plus d'air en haut qu'en bas** : l'étiquette tient le haut, tout le reste est calé en bas. Les intercalaires aussi : numéro et note de pied en haut, voix et note en bas.
- **Deux groupes, deux écarts** : 2 lignes au moins entre l'en-tête et le corps, 1 ligne dans le corps. Rythme d'une tuile courte : 1,5 · 2 · 1 · 1 · 1,5. Une légende qui passe à la ligne s'équilibre, et un tiret reste au bout de la ligne qu'il ferme. Dans le lecteur : ½ ligne entre deux étiquettes de piste, 2 lignes entre la dernière et le bouton.
- La coupe du jambage par le bord bas d'une tuile : une fois par page, la ligne de base posée sur le bord.

**Le bouton** (`.slide`), l'interrupteur (`.switch`), le sélecteur (`.segments`) sont des objets, pas du texte : ils ne se calent jamais sur la boîte d'une ligne.
- **Plein** : la pilule prend la couleur du texte, l'étiquette celle de la surface ; l'astérisque tourne dans un disque de la couleur de la surface, comme une touche. La clé (VIII) prend l'autre couleur.
- L'interrupteur et le sélecteur sont pleins eux aussi : le rail dans la couleur du texte ; le disque de l'interrupteur et la pastille du sélecteur dans la couleur de la surface. L'état se lit à la position.
- Hauteur 2 lignes ; disque (`--knob`) 1,5 ligne, à ¼ de ligne du bord ; rayon = demi-hauteur.
- Dedans : 1 ligne entre le disque et l'étiquette, 1 ligne jusqu'au bout. Dans un sélecteur, 1 ligne de chaque côté du texte d'un segment ; dans un interrupteur, 1 ligne entre le rail et son étiquette.
- Autour : l'air se mesure au contour du bouton, jamais à son texte. 1 ligne entre le texte qui précède et le bouton (2 dans le lecteur), le retrait de l'objet jusqu'au bord de la tuile. Le paragraphe qui porte un bouton n'est pas rogné (`text-box`).

## X. Un seul mouvement : le passage entre surfaces

Le mouvement ne fait pas apparaître les éléments : il se joue **entre deux surfaces**, en CSS natif ; un script seulement quand le CSS ne peut pas savoir (quel lien a été cliqué, la lumière du hero).

**Dans une page : le recul.** Une surface-événement reste fixée, puis recule sous la surface qui la suit : 0,9, plus sombre, coins arrondis. Deux sortes de surfaces alternent :
- **Surface-événement** — un écran (`100svh`), un seul mot supergraphic entier (V), couleur pleine bleue ou jaune. Elle se fixe, puis recule.
- **Surface ouverte** — sur le sol, au moins `120svh` sur ordinateur ; elle défile comme du papier et porte le texte et les tuiles. Les tuiles ne vivent que là.
- Toujours un défilement simple entre deux reculs.

**D'une page à l'autre : la montée.** View Transitions entre documents (`css/passage.css`, `js/passage.js`) : la page quitte en reculant, la suivante monte par-dessus, coins supérieurs arrondis, sur le sol. Quand un dossier mène à une entrée, c'est le dossier qui s'ouvre en page.

**Le hero** : la première surface de l'accueil est sur le sol. Elle porte les cellules en tête, seul display de l'écran, et une légende en mono (l'échelle inversée, III), sans signe Rig. Elle se fixe et recule comme les autres. C'est la seule exception à « une couleur, un mot ».

**Ce qui bouge aussi, et rien d'autre**
- **L'astérisque** d'un bouton tourne (un tour en 12 s) autour du centre de son encre (0,228 em, 0,452 em) ; quand le bouton glisse ou bascule, il roule d'un tour ; au survol, il file en ligne droite au bout du mot, disque et étiquette échangent leurs côtés. Transforms seulement, 300 ms, pression à 0,97.
- **Les liens** : dans la barre et le pied, le trait se dessine depuis la gauche et repart par la droite ; dans le texte, le lien garde son trait au repos et le trait passe une fois.
- **Le curseur** : la flèche dessinée dans les cellules du favicon, encre sur halo blanc ; bleue sur ce qui se clique.
- **La ponctuation** : le signe Rig d'un mot display arrive en dernier, en roulant depuis la droite.
- **La lumière du hero** (dérogation v0.11, accueil seulement) : l'extrusion du logo bouge comme l'ombre d'une lumière (`js/hero-light.js`). Intro : les cellules se déplient, le soleil se lève, la légende et le chapeau montent ligne à ligne. Le pointeur est la lumière, seulement au-dessus des quatre cellules ; hors du bloc, le logo revient au dessin. Au défilement, le soleil se couche.

Le survol ne joue qu'avec un vrai pointeur (`hover: hover` et `pointer: fine`). Chaque règle de mouvement passe `studio/tools/motion-audit.js` avant d'arriver sur une page.
**Mouvement réduit** : rien n'est fixé, rien ne passe. Chaque surface chevauche la précédente d'un rayon : l'état final, en place.

## XI. Montrer la règle, pas l'inventaire

- Le brand book ne montre ni nuanciers, ni rampes typographiques, ni galeries de composants. Chaque règle est démontrée par une surface qui l'applique.
- Chaque surface montre son objet, pas son énoncé. Le brand book est lui-même une page du site.

## XII. Une dérogation par version

Chaque version a le droit de changer **un seul paramètre** du système (un axe de la fonte, la couleur de surface, le verbe du mouvement). La dérogation est écrite dans le changelog de la version, et ici tant qu'elle vaut.

---

## Le logo

Le logo (contour + extrusion halftone) est de la famille de la Rig. Il ne remplit jamais la page, il se décline. Toutes les versions sortent de `Assets/logo-wogo.svg` ; rien n'est redessiné, sauf le favicon. **Deux choses, rien d'autre :**

1. **Les cellules**, en tête. Les quatre lettres, une par case, en carré 2 × 2, ½ ligne de sol entre les cases. Couverture, hero, barre, avatar.
   - **vitrail** : W bleu, O encre, G jaune, O sol avec filet. Sur une surface de la couleur d'une case, cette case prend un filet de l'encre de la surface ;
   - **une surface** : les quatre cases à l'encre.
   - Lisibles jusqu'à 128 px ; en dessous, les lettres partent, les couleurs restent un signe.
2. **Le mot**, en signature : les quatre lettres côte à côte, monochromes (`currentColor`), en pied de page et en colophon. 6 colonnes en colophon, 2 au minimum avec sa trame. Zone de protection : la moitié de sa hauteur. Sous 160 px de large, le trait remplace la trame.

- **Le favicon** : les cellules en pixels, 2 × 2 cases de 7 px, chaque lettre sur 5 × 5 pixels. Le seul dessin nouveau.
- **Le monogramme** : le O seul dans une tuile, à partir de 48 px. Ce n'est pas le favicon.
- Les cellules une fois par page, en tête ; le mot une fois, en pied ou en colophon.
- Son champ : aucun signe Rig dans le même bloc que les cellules ou le mot.
- Jamais coupé, rogné ou tranché par un bord.

## Images

- Sur une image, seulement du mono à la taille texte : légende, coordonnée, date, matériau, version. Jamais de display, jamais de Rig.
- Sur une photo, le texte est blanc, porté par un dégradé sombre sur le bas (45 % de la hauteur, jusqu'à 60 % de noir) et une ombre douce sur la lettre. Une ligne, centrée en bas : `[01/04] Quoi — une phrase.`
- Sur une photo-objet, le mono se pose au retrait : une ligne en haut, une à trois en bas.
- Une photo est un objet (arrondie, sur une surface ouverte) ou une surface entière (bord à bord). Jamais deux photos-surfaces à la suite, sauf dans un projet.
- De vraies images du travail : photos d'atelier, captures de planches, de pages, d'écrans. Jamais d'illustration ni de banque d'images.
- Une capture réduite à la largeur d'un téléphone passe sa légende sous l'image (`.screen`).

## Le projet

- Dans le lab et sur l'accueil, chaque projet est **un** intercalaire : sa chemise, sa couleur, son mot, une ligne. Jamais d'image dans la chemise, jamais d'intercalaire dans un projet.
- Dans le projet, rien n'est arrondi : le projet est une feuille posée à plat. Parallaxe standard : chaque photo pleine page se fixe, la suivante glisse par-dessus ; pas de recul, pas de jeu de coins.
- Quatre photos au plus. Une photo qui manque est un emplacement hachuré « to shoot ».
- Entre les photos, le texte se pose sur la couleur du projet.
- Ordre : mot (couleur du projet) → photo 01 → l'idée → photos 02 et 03 → ce que ça a appris → photo 04 → le dossier de l'entrée suivante et le retour au Lab, sur le sol → le pied dans l'autre couleur.
- Les pages se génèrent avec `studio/tools/build_projects.py`.

## Familles

- Deux familles au plus, plus la Rig : display Rethink Sans 800, texte le mono du système, signes la Rig Solid halftone.
- La hiérarchie vient de la taille, du filet et du vide, jamais d'une soupe de graisses.

## Questions ouvertes

1. Le `g` minuscule dans les mots en voix : W et O en Rig, G non.
2. La baseline « From somewhere high tech & analog. » est gardée, mais jugée perfectible.
3. La voix de Rethink tient-elle à 20–30 cqi ? Toujours à tester.
4. La direction du bouton retour du navigateur (le passage rejoue une montée).
