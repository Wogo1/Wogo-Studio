# WOGO — Constitution, l'historique

Archive figée le 2026-12-11, au passage à la V1. C'est la constitution telle qu'elle s'est écrite, de v0.1 à v0.18 : chaque décision avec sa date, la phrase qui l'a tranchée, les essais écartés. La règle en vigueur est dans `studio/rules.md` ; ici, on vient chercher pourquoi.

Brouillon v0.1 — 2026-11-17. Remplace la logique « inventaire de tokens » du brandbook v3.
Les règles précèdent les pages. Une page qui viole une règle est fausse, même si elle est belle.
Sources et références : `studio/references.md`.

Direction : éditorial, très aéré, contraste d'échelle extrême. Peu de moyens, écarts immenses.

---

## I. Le viewport est le format

Pas de container, pas de `max-width` de page. L'écran est traité comme une affiche.
Grille de Gerstner (adoptée le 2026-12-02, planche `grid-board.html`, remplace les 12 colonnes) : entre les marges, **58 unités**, gouttière de 2 unités. Les divisions 1, 2, 3, 4, 5 et 6 colonnes tombent toutes sur les mêmes unités (58, 2 × 28, 3 × 18, 4 × 13, 5 × 10, 6 × 8), si bien qu'un bloc à trois colonnes et un bloc à cinq gardent des bords communs.
La marge reste une colonne de mesure (1/14 de l'écran) : les marges, l'échelle typo et les espacements, déjà validés, ne changent pas. Seul le placement des blocs passe en unités.
La longueur de ligne du texte courant est tenue par la grille, pas par un conteneur centré.
Les planches faites avant le 2026-12-02 restent sur 12 colonnes (archives) ; le brand book v4 est le premier construit sur 58.

```css
--col: calc(100cqi / 14);   /* mesure : marges, échelle typo, espacements */
/* placement : grid-template-columns: var(--col) repeat(58, minmax(0, 1fr)) var(--col); */
```

## II. Une seule unité gouverne tout

Deux mesures seulement : `--col` à l'horizontale, `1rlh` à la verticale (texte 15/24px → 1 ligne = 24px).
Tout vide est un nombre entier de colonnes ou de lignes. Aucun `padding: 40px`.
La typo display est un multiple de la grille (Crouwel), pas une échelle à part.

**Espacements (validés sur planche, 2026-11-17)**
- Horizontal : marge = 1 colonne de mesure. Entre les marges, la gouttière de Gerstner (2 unités) sépare les colonnes ; jamais de `gap` arbitraire.
- Vertical, dans une section : ½ ligne (filets de liste), 1 ligne (légende → objet), 2 lignes (couverture), 4 lignes (blocs).
- Vertical, entre sections : tête = 2 colonnes arrondies à la ligne, au moins 6 lignes ; pied = 1 colonne, au moins 4 lignes. Le filet appartient à la section qui commence.
- L'air (IV) : pied de 5 colonnes, au moins 8 lignes.
- Les espaces autour du display se mesurent **à l'encre** : de la hauteur de capitale et de la ligne de base, jamais de la boîte de ligne (`text-box: trim-both cap alphabetic`). Une ligne display dans une liste filetée : 2 lignes au-dessus de la capitale, 2 lignes sous la ligne de base.
- Le rythme repart à chaque section : le display est rogné optiquement (`text-box`) et n'est pas tenu à la ligne de base ; le texte qui suit l'est.
- Les planchers protègent le mobile : la colonne y rétrécit, l'air non.

## III. Trois tailles, très éloignées

Échelle finale (2026-11-30, planche `type-board.html`, tokens dans `system.css`). Plus aucune taille display écrite à la main sur une planche.

**L'échelle s'écrit en hauteurs de capitale, calées sur la demi-ligne.** La capitale de Rethink vaut 0,70 em : une capitale de n lignes donne un corps de n / 0,7. La capitale tombe sur la grille, donc tout espace mesuré à l'encre reste un nombre entier de demi-lignes (Crouwel : la typo est un multiple de la grille).

| Marche | Capitale | Corps à 1440 | Interlignage | Approche |
|---|---|---|---|---|
| Texte | mono 15/24 | 15px | 1 ligne | 0 (étiquettes en capitales : +0,06 em) |
| Énoncé | col × 0,47, arrondie à ½ ligne, plancher 1,5 ligne | 68,6px (capitale 2 lignes) | capitale + 1 ligne | 0 |
| Chiffre | col × 0,94, arrondie à ½ ligne, plancher 2,5 lignes | 137,1px (capitale 4 lignes) | capitale + 1 ligne | −0,01 em (chiffres seuls : −0,035 em) |
| Voix | calée sur son bloc et l'écran | 250–290px | 0,84 | −0,01 em |

- **Rapports** à 1440 : énoncé 4,6 × texte, chiffre 9,1 ×, voix ≈ 19 ×. Le chiffre tient le 1:8 de la voix ; l'énoncé est volontairement sous ce seuil.
- **La voix** est calée sur deux bornes : la largeur de son bloc **et** la hauteur de l'écran (`min(fit × 1cqi, 64svh / lignes)`). Elle ne dépasse jamais l'écran en hauteur et ne passe jamais à la ligne par accident. Des blocs de même largeur partagent le même `--fit` : les cinq intercalaires ont le même corps, quel que soit le mot.
- **Le chiffre** est la voix à l'échelle d'une tuile : une seule taille pour toutes les tuiles d'une grille, pour que les capitales s'alignent d'une tuile à l'autre.
- **Une approche par marche, pour toutes les lettres de la ligne, lettres Rig comprises.** Elle est fixée là où les lettres Rig se lisent comme des lettres du mot (planche 4b) : à −0,01 em pour la voix et le chiffre. Plus serré, ce sont les lettres de Rethink qui se touchent entre elles (« ay », « nd ») ; plus lâche, le mot flotte. On n'ouvre jamais l'espace autour de la seule lettre Rig (essai rejeté le 2026-11-30).
- **Le débord optique** : les capitales de Rethink ont 0,047 em d'approche. Le display la sort de la colonne (`--hang: −0,045em`) pour que le fût, pas l'approche, tombe sur la grille.
- `--col` est déclarée en `@property <length>` : elle se calcule une fois sur la section et descend en pixels ; une tuile ou un intercalaire lit la colonne de la page, pas la sienne.

**Les chiffres**
- Rethink n'a que des chiffres tabulaires : tous à 0,56 em de large, sans jeu proportionnel (`pnum` absent). Le 1 en souffre le plus (0,069 em d'approche à gauche). Un chiffre fait uniquement de chiffres (`.figure--num` : 48, 24, 0.7) se serre à −0,035 em quand il est en Rethink : leur chasse fixe ouvre des trous, on ne compense pas glyphe par glyphe.
- **Les chiffres display sont en Rig** (amendé le 2026-12-03, règle C de `page-rhythm.html` ; remplace « les chiffres ne portent jamais de lettre Rig ») : une quantité qui compte, en taille chiffre — commits, version, poids, unités, dans une tuile ou dans une échelle — prend les chiffres halftone de la Rig (`.rnum`). Ce sont des capitales : calées comme `.rg--cap` (corps 0,953 em, relevées de 0,0966 em), approche +0,02 em. Les chiffres du texte, des étiquettes, des tableaux, les dates et les hash restent en mono ou en Rethink. En taille énoncé et en texte, jamais : l'extrusion fait tache.
- **Risque tableau de bord** : si tout est chiffre, plus rien n'est événement. Sur une surface, une seule grille de tuiles porte des chiffres Rig ; une tuile qui a un chiffre Rig ne porte pas de lettres du nom en Rig.
- **Ce qui compte** (poids, nombre de commits, version) est en display. **Ce qui identifie** (hash, date, version dans un tableau) reste en mono.
- Une unité ou un préfixe n'est jamais en display : mono, taille texte, capitales, le haut de sa capitale sur le haut de la capitale du chiffre, à ½ ligne du chiffre (classe `.unit`). « 48 KB » s'écrit `48` + `KB` ; « v0.7 » s'écrit `v` + `0.7`.
- Sous un chiffre à jambage, la légende recule de la profondeur du jambage arrondie à la demi-ligne.

Pas d'échelle modulaire douce (1,25 · 1,5) : le contraste vient des marches sautées.
Une surface n'emploie que deux des trois tailles. Variante permise : **l'échelle inversée** — titre à la taille du texte, le vide porte le poids.

## IV. L'air est chargé

Le vide se mesure (règle II) et fait toujours face à quelque chose de dense : un mot géant, une légende serrée, un filet.
Marges verticales > marges horizontales : le haut d'une section vaut au moins deux fois la marge latérale.
Un vide qui n'est qu'un padding autour d'un contenu centré est interdit.

## V. Grille stricte, rupture unique

Le texte obéit à la grille sans exception. **Un seul élément par écran** a le droit d'en sortir : pleine largeur, débord hors marge, mot coupé par le bord.
Sans grille stricte, la rupture ne se voit pas. Sans rupture, la grille ne se sent pas.
Le mot d'une surface-événement n'est jamais coupé par le bord (2026-12-05, « je n'aime pas le texte coupé comme ça ») : il pose sur le bord, juste à la limite : son encre la plus basse (jambage, virgule, ou ligne de base s'il n'en a pas) touche le bord sans être rognée (« je préfère qu'il pose sur le bottom juste à la limite »). Le bord, c'est le haut de la surface qui suit (un rayon au-dessus du pied). Le pied se calcule, il ne se devine pas (2026-12-06) : l'encre la plus basse du mot, glyphe par glyphe — courbes 0,012 em, point et « ? » Rig 0,013 em, virgule Rig 0,145 em, y et p 0,22 em, g 0,232 em (`studio/tools/foot.py`). Dans un projet, sans recouvrement, le pied ne compte pas le rayon. **Révisé le 2026-12-06 (v0.13, « le texte de manifesto est toujours collé au bottom »)** : le mot ne touche plus le bord ; son encre la plus basse se pose à **2 lignes** au-dessus du haut de la surface qui suit (dans un projet, du bas de la surface). Le pied se calcule toujours de la même façon.

## VI. Le petit texte fait la structure, le grand porte la voix

Légendes, métadonnées, numéros, dates, versions : en mono, dans une colonne de marge dédiée, toujours à la taille Texte.

**Pas de surtitre** (2026-12-06, interdit) : jamais de petite ligne en capitales posée au-dessus d'un titre, d'un énoncé ou d'un mot supergraphic (« A creative lab, in public — v0.8 », « 02 — Karl Gerstner… »). Ce projet est aussi une exploration front-end contre le slop, et ce surtitre est « la pire signature IA possible ». Le titre arrive seul. Ce que disait le surtitre va ailleurs (l'en-tête mono de la section qui suit, un widget) ou disparaît. Les étiquettes de tuile, de widget et d'intercalaire restent : elles nomment l'objet, elles ne coiffent pas un titre.
Rien entre le petit et le grand. Les chiffres importants sont des objets display, accompagnés d'une seule ligne de légende.

## VII. La ponctuation a une grammaire

La ponctuation Rig Solid halftone est un **événement**, pas un ornement. Une fois par surface, à l'endroit qui compte.
Elle porte un sens lié au processus :
- `,` — ouvert, en cours, en chantier ;
- `.` — clos, publié, livré ;
- `?` — question ouverte, piste.

Exemple : « v0.7, » en chantier, « v0.6. » publiée.

Calage (2026-11-30) : chaque signe se cale sur le signe de Rethink qu'il remplace.
- Virgule (`.rp`) : 0,76 em, la virgule Rig prend la hauteur de celle de Rethink (0,268 em).
- Point (`.rp.rp--dot`) : même corps, relevé pour que l'extrusion, et non la face, tombe sur la ligne de base.
- Point d'interrogation (`.rp.rp--q`) : c'est un signe de la hauteur de capitale, à 0,95 em, l'extrusion sur la ligne de base.

**Les lettres du nom** (2026-11-30). En taille voix, les `o` et les `w` passent en Rig halftone : le nom WOGO traverse les titres. Le `g` reste en Rethink, parce que la Rig n'a que des capitales et que son G se lit comme une capitale.
- Calage mesuré sur les deux faces, pas à l'œil (relevé 2026-11-30). La Rig est une face posée sur la ligne de base plus une extrusion dessous. Son volume entier entre dans la minuscule de Rethink, puis il est relevé pour que l'extrusion tombe là où tombe la lettre de Rethink.
  - **O** (`.rg`) : volume 0,760 em → o de Rethink avec son débordement (0,520 em) : corps 0,684 em, relevé de 0,0915 em.
  - **W** (`.rg.rg--w`) : volume 0,737 em → w de Rethink (0,496 em, sans débordement) : corps 0,673 em, relevé de 0,098 em. Le W de la Rig déborde à gauche (−0,017 em une fois mis à l'échelle).
  - **Espacement** : la lettre Rig part des approches de la lettre de Rethink qu'elle remplace, pas d'une lettre moyenne : un o rond en a moins qu'un n droit (0,016 em), un w diagonal déborde. S'y ajoute un peu d'air à droite, du côté de l'extrusion, qui comble le blanc que la forme de Rethink laisserait. Valeurs retenues (planche 4b, réglage C) : O 0,016 em à gauche, 0,022 em à droite ; W 0 à gauche, 0,015 em à droite ; en capitales O 0,027/0,035 em, W 0,005/0,02 em. L'approche de la ligne s'applique ensuite à la lettre Rig comme aux autres : c'est le mot entier qui trouve son espacement, jamais la lettre Rig seule.
- En capitales, la règle s'applique aussi, et le `G` y entre : le volume tient dans la capitale de Rethink avec son débordement (0,724 em → corps 0,953 em, classe `.rg--cap` ; W en capitale : 0,95 em).
- Limite connue : en minuscules, le `g` casse la cohérence (W et O en Rig, G non). L'idée est gardée, la solution reste à trouver.
- Jamais en taille énoncé ni en texte : l'extrusion devient une tache.
- ~~Un seul type d'événement par objet~~ : remplacé le 2026-12-03 par « tout caractère spécial est en Rig » (plus bas). Reste : les lettres du nom (o, w) ne se mêlent pas à des chiffres Rig dans la même tuile.

Application (planche `widget-board.html`) : les lettres apparaissent là où le mot les contient, rien n'est forcé. « C**o**de », « St**o**ry », « Th**o**ught », mais « Interface » et « Matter » restent sans événement. « sh**ow**s » porte les deux lettres d'un coup.

**Les chiffres** (2026-12-03). Troisième emploi de la Rig, à côté de la ponctuation et des lettres du nom : les chiffres display des tuiles (voir III). « 24 » commits, « 0.8 » de version, « 58 » unités. Le point décimal d'un chiffre Rig est un chiffre, pas un signe de statut : il ne dit ni « clos » ni « ouvert ».

**La graisse** (2026-12-03, `rig-weight-board.html`, variante B). La Rig est plus claire que Rethink 800 : chaque signe Rig (lettres `.rg`, ponctuation `.rp`, chiffres `.rnum`) reçoit un contour de sa propre encre, 0,003 em de la ligne (`-webkit-text-stroke`, divisé par l'échelle du signe). Toute la forme grossit d'environ 0,0015 em de chaque côté, contour, extrusion et points compris ; c'est moins d'un demi-pixel même en taille voix, donc les approches relevées restent telles quelles. La ponctuation le reçoit aussi, par cohérence : même face, même écart de graisse.

**Tout caractère spécial est en Rig** (principe, 2026-12-03 : « il doit s'afficher en Rig, c'est tout, comme à chaque fois qu'un caractère spécial apparaît »). Dans tout texte display — voix, mot supergraphic, énoncé, chiffre —, chaque caractère qui n'est ni une lettre ni un chiffre est en Rig : ponctuation, guillemets, signes (`= + × / & % @ #`…), point décimal. Le nom WOGO aussi, à toutes les tailles. Il n'y a plus de signe display en Rethink. Calage : virgule et point (`.rp`, `.rp--dot`) mesurés ; point d'interrogation (`.rp--q`) et guillemets (`.rp--quote`) mesurés ; les autres signes prennent le calage du point d'interrogation (`.rp--sign`), une approximation à mesurer signe par signe.
- Ce principe remplace « un seul événement Rig par objet » pour la ponctuation : un signe display est toujours en Rig, quel que soit l'objet. Les deux limites qui restent : les chiffres Rig seulement en taille chiffre dans les tuiles (III), et le champ propre du logo (aucun signe Rig dans le même bloc).
- **Pas dans le mono** (tranché le 2026-12-03 : « pas dans le mono évidemment »). La ponctuation, les signes et le nom WOGO restent en mono dans le texte courant, les étiquettes, le méta et la barre. Pas d'exception.

**Le statut** (règle A, retenue le 2026-12-03, `page-rhythm.html`). Chaque surface se termine sur un signe Rig qui dit son état : le dernier signe de son titre display.
- `,` — ouvert, en cours ;
- `.` — fait, livré ;
- `?` — une piste, une question.
Une fois par surface. Une surface sans titre display (une surface ouverte qui commence par son méta) n'en porte pas : son méta est en mono, et le mono garde ses signes. 

**Les guillemets** (retenus le 2026-12-03, règle B de `page-rhythm.html`, « les guillemets étaient cools aussi »). Toute voix empruntée posée en display (énoncé ou voix) est encadrée de guillemets Rig : une ligne de journal, une parole citée. Réglage du DA (`.rp.rp--quote`) : corps 1,25 em, plus grand que le point d'interrogation, relevé de 0,06 em. Le guillemet ouvrant est suspendu dans la marge (−0,42 em), pour que les mots restent sur la grille ; sur écran étroit, jamais plus de trois quarts de colonne. Les citations du texte courant gardent les guillemets du mono.

**Le nom** (2026-12-03, corrigé le même jour : « oui WOGO en Rig partout, même dans le texte, sauf en mono évidemment »). WOGO s'écrit en Rig dans tout texte qui n'est pas en mono : voix, mots-événements, énoncés, chiffres, titres. Dans le mono — texte courant, étiquettes, méta, barre —, il reste en mono comme le reste. Classe `.wogo` : les quatre capitales de la Rig, calées dans la hauteur de capitale de la ligne (corps 0,953 em, relevées de 0,0966 em, comme `.rg--cap`), avec le contour de graisse. Le nom n'est pas un événement. On écrit toujours le mot entier, jamais lettre par lettre ; les attributs (`alt`, `aria-label`, `<title>`) restent du texte.

**Couleur** : la Rig (ponctuation, lettres du nom, chiffres, guillemets, nom, logo) prend toujours l'encre de la typo. C'est la surface qui crée le contraste.

## VIII. La couleur est une surface

Palette (révisée 2026-11-30) : sol blanc neige légèrement froid (`oklch(0.958 0.006 240)`, ex-beige `#d9d7d1`), encre, bleu, jaune. **Le violet est retiré** : la vibration bleu/violet ne fait plus partie du système.

Bleu et jaune n'existent qu'en fond plein. Jamais en pastille, jamais en accent de texte, jamais en bordure. **Une exception, une fois par page** (2026-12-11, v0.18, planche `button-board.html`, « B partout et C une fois par page ») : le bouton de l'action principale (`.slide--key`) prend l'autre couleur du système, bleu sur le sol et sur le jaune, jaune sur le bleu. Comme les autres ruptures, il n'en existe qu'un par page.
Au plus deux valeurs par fond : un fond, une encre.
Aucun glyphe n'a de couleur propre, Rig compris (tranché le 2026-11-30).

**La couleur suit la sorte de chose** (amendement adopté le 2026-12-02 ; mêmes trois sortes que la règle IX).
- **Feuille** (pleine largeur) : une feuille colorée par écran, au plus.
- **Objet** : une couleur par objet, chaque valeur au plus une fois par groupe, l'encre comprise (tranché le 2026-12-02 : « non, une fois ») (pile d'intercalaires, grille de tuiles). La limite d'une surface par écran ne s'applique pas aux objets. Les objets restent séparés par ½ ligne de sol, le premier plomb.
- **Structure** : toujours à l'encre, jamais colorée.
- **Widget** (2026-12-06, planche `widgets-live-board.html` ; « j'aimais bien les widgets avec l'encre noire ou blanche suivant le fond ») : une tuile qui montre une donnée vraie du site, avec ses boutons. Monochrome : une seule couleur de fond (bleu, jaune, encre, ou sol avec filet), et tout son texte, chiffres Rig compris, prend l'encre ou le sol selon ce fond. Dans une grille de widgets, l'encre et le filet peuvent revenir plusieurs fois ; le bleu et le jaune restent une fois par groupe. Pas de widget de progression pour l'instant (« pas très précis »).

**Deux surfaces qui se suivent n'ont jamais la même couleur** (2026-12-03, « attention à deux surfaces qui se répètent directement en terme de couleur, ça n'est pas bon »). Vaut pour toute jointure : événement → ouverte, ouverte → événement, et deux surfaces ouvertes à la suite. 

**L'encre n'est jamais une surface** (2026-12-06, planche `black-board.html`, variante B : « je crois que le noir ne doit pas être une couleur de sol… sur les photos je préfère vraiment du texte blanc et les surfaces noires de la charte sont celles que j'aime le moins »). L'encre reste pour le texte, la cellule O, les tuiles et les widgets ; plus jamais une feuille pleine page, ni un intercalaire. Les surfaces colorées sont bleues ou jaunes.

**Toujours le blanc entre deux couleurs** (2026-12-06, « un passage par le blanc entre chaque surface de couleur ») : couleur, sol, couleur, sol. Deux surfaces ouvertes qui se suivent se fondent en une seule feuille de sol, sans couture (`.op + .op`). Le pied de page prend la couleur que la page n'a pas en dernier (`.op-blue`, `.op-yellow`). Ce qui se trouvait sur une surface encre entre deux couleurs passe sur le sol voisin ; une tuile sol y prend un filet.

**Les intercalaires de projets** (2026-12-05) : sur la home et dans le lab, chaque projet est un intercalaire, et sa couleur se choisit pour le projet (« la couleur qui s'applique le mieux à chaque projet »), pas seulement par territoire. C'est l'éditeur (`.claude/skills/wogo-editor`) qui la propose. Contrainte : jamais la même couleur que l'intercalaire voisin. Le tableau ci-dessous reste la valeur par défaut des territoires.

La couleur d'un objet est fixée par son territoire, la même sur toutes les pages :

| Territoire | Couleur |
|---|---|
| Interface | bleu |
| Code | encre (tuile) ; intercalaire sol avec filet, l'encre n'étant plus une surface (2026-12-06) |
| Story | jaune |
| Matter | sol, avec un filet |
| Thought | sol, filet en pointillé (le fil, pas un territoire) |

Référence : `widget-board.html` (draft 0.2) et le bloc B de `edge-air-board.html`.

## IX. Le trait est la structure visible

Filets d'1px à l'encre, horizontaux d'abord (`border-block`). Ils dessinent la grille au lieu de la cacher.
Pas d'ombres. Au niveau de la page, un bloc se délimite par un filet ou par du vide, jamais par une boîte.
C'est le germe des plombs du vitrail : plus tard, la couleur pourra n'exister qu'à l'intérieur des cellules fermées par le trait.

**L'arrondi partout, la grille dedans** (révisé le 2026-12-02, planche `decisions-board.html` ; remplace « carré au bord, arrondi en l'air », adopté le même jour puis abandonné). Trois sortes de choses, toutes arrondies au même rayon :
- **Feuille** — une surface pleine largeur (couverture, section, aplat). Coins supérieurs arrondis. Les feuilles se posent l'une sur l'autre : chacune monte par-dessus la précédente, et le contenu de celle qui part ralentit et s'efface (parallaxe, défilement CSS). C'est le passage d'une surface à une autre, et ce qui donne le rythme. Référence : « Rules first » puis la feuille suivante.
- **Objet** — posé sur une feuille, du vide autour (tuile, widget, intercalaire, talon de ticket, bloc du logo). Arrondi sur ses quatre coins. Référence : les chemises à onglets et les widgets de `widget-board.html` (draft 0.2).
- **Structure** — filets, tableaux, étiquettes, dates. Elle se range dans un objet (un tableau devient un widget) ; ses propres traits restent droits.

L'arrondi n'entre jamais dans la grille : le contenu d'une feuille ou d'un objet reste aligné sur les 58 unités. Contre-épreuves écartées : les intercalaires en bandes carrées (`widget-board-swiss.html`) et les surfaces carrées bord à bord (`edge-air-board.html`).

Détails de l'objet (planche `widget-board.html`) :
- Un seul rayon, pris sur la ligne : `--radius: 1rlh` (24px). Exception : le bloc du logo, une icône dont le rayon est une part de son côté (voir « Le logo »).
- Les tuiles se posent sur les 12 colonnes, séparées par ½ ligne. Toujours pas d'ombre.
- Intercalaires : feuilles collantes (`position: sticky`) qui s'empilent comme un index à onglets ; les onglets restent lisibles. Aucun script.
- Dans un objet arrondi, le retrait vaut **1,5 ligne** (`--inset: 1.5rlh`, révisé le 2026-12-06 : « faut vraiment leur donner de l'air » ; il égalait le rayon, 1 ligne), mesuré à l'encre (`text-box` sur chaque enfant) : la distance entre le bord et la capitale d'une étiquette est une ligne et demie. Le rayon reste à 1 ligne : le contenu se tient plus loin du bord que la courbe. Les intercalaires font exception à l'horizontale : leur contenu display reste sur les colonnes de la page.
- Mono en capitales espacées (`.label`) pour les étiquettes techniques : statut, onglets, tickets.
- **Plus d'air en haut qu'en bas** (2026-12-03, « attention aux grands vides dans le bas des tuiles »). Dans une tuile, l'étiquette tient le haut ; tout le reste est calé vers le bas, et le vide se met entre les deux. Jamais de grand vide sous le contenu. La coupe du jambage par le bord bas d'une tuile (validée, une fois par page) en est le cas extrême. Les intercalaires suivent la même règle : numéro et note de pied en haut, voix et note en bas.
- **Trois groupes, deux écarts** (2026-12-06, « les alignements sont un peu hasardeux… bizarre sur le widget bleu »). Une tuile se lit en deux groupes : l'en-tête (l'étiquette) et le corps (chiffre, légende, liste, puis l'action). **2 lignes entre l'en-tête et le corps**, au moins, même quand la tuile est courte et que le vide du haut disparaît ; **1 ligne dans le corps**. Le bouton reste près de la légende qu'il prolonge (révisé le 2026-12-06 : « c'était mieux avant avec le bloc plus proche du bouton »). Le retrait (1,5 ligne) borde le tout. Rythme d'une tuile courte : 1,5 · 2 · 1 · 1 · 1,5. Exception : dans le lecteur, centré, la piste et son bouton gardent 2 lignes. Une légende qui passe à la ligne s'équilibre (`text-wrap: balance`), et un tiret reste au bout de la ligne qu'il ferme.

**Le bouton** (2026-12-06, « les éléments s'empilent de trop près, il faut faire respirer tout ça »). Bouton glissant (`.slide`), interrupteur (`.switch`) et sélecteur (`.segments`) sont des objets à part entière, pas du texte : ils ont leurs propres mesures et ne se calent jamais sur la boîte d'une ligne de texte.
- **Plein** (2026-12-11, v0.18) : la pilule prend la couleur du texte, l'étiquette celle de la surface ; l'astérisque tourne dans un disque de la couleur de la surface, comme une touche. Plus de contour.
- **Hauteur : 2 lignes** (48px). La pastille (`--knob`) fait 1,5 ligne, posée à ¼ de ligne du contour (`--knob-inset`) ; le rayon est la demi-hauteur, soit 1 ligne.
- **Dedans** : l'étiquette est à 1 ligne de la pastille et à 1 ligne du bout (la demi-hauteur du bouton : son rayon). Au survol, pastille et étiquette échangent leurs côtés, les mesures restent les mêmes. Dans un sélecteur, chaque segment a 1 ligne de chaque côté de son texte. Dans un interrupteur, 1 ligne entre le rail et son étiquette.
- **Autour** : l'air se mesure **au contour** du bouton, jamais à son texte. **1 ligne** entre l'encre du texte qui précède et le contour (2 dans le lecteur) ; le retrait de l'objet (1,5 ligne) entre le contour et le bord de la tuile. Le paragraphe qui porte un bouton n'est pas rogné (`text-box`) : sinon sa boîte se réduit à la capitale, le bouton déborde, et il ne reste que 8px.
- Une étiquette de piste au-dessus d'un bouton (lecteur) se rogne à l'encre : ½ ligne entre deux étiquettes, 2 lignes entre la dernière et le bouton.

## X. Un seul mouvement : le passage entre surfaces

Validé le 2026-12-03 (planches `motion-board.html`, `page-board.html`, et la référence `page-rhythm.html`). Le mouvement ne fait pas apparaître les éléments : il se joue **entre deux surfaces**, au défilement, en CSS natif (`animation-timeline`, `view()`), sans script.

**Le verbe : le recul (passage B).** Une surface-événement reste fixée à l'écran, puis recule sous la surface qui la suit : plus petite (0,9), plus sombre, ses coins s'arrondissent. Elle est pilotée par l'entrée de la surface suivante.

**Le rythme : deux sortes de surfaces qui alternent.** L'enchaînement systématique des passages est trop (« too much ») : il faut au moins une surface fixe entre deux passages animés, pour que le contenu respire.
- **Surface-événement** — exactement un écran (`100svh`), coupée par ses bords. Elle porte un seul mot supergraphic, entier, posé à 2 lignes du bord bas, mesurées à son encre la plus basse (révisé le 2026-12-06) ; jamais coupé par le bord (2026-12-05, « je n'aime pas le texte coupé comme ça »). Couleur pleine (bleu ou jaune ; une par écran, VIII ; l'encre n'est plus une surface depuis le 2026-12-06). Elle se fixe, puis recule.
- **Surface ouverte** — sur le sol, au moins `120svh` sur ordinateur. Elle défile normalement, sans animation, comme du papier. Elle porte le texte et les tuiles.
- Toujours un défilement simple entre deux passages B : événement → recul → ouverte → défilement → événement → recul → ouverte…

**Le hero** (2026-12-05, d'après `page-rhythm.html`) : la première surface d'une page d'accueil est une surface-événement sur le sol, qui porte les cellules en tête et une intro (énoncé, chapeau) au lieu d'un mot supergraphic. Elle se fixe et recule comme les autres. C'est la seule exception à « une couleur, un mot ».
**La légende** (2026-12-11, v0.17, planche `studio/hero-text-board.html`, choix A, « garder From somewhere ») : les cellules sont le seul display du hero. L'énoncé passe à la taille du texte, en mono, comme la légende d'une planche (III, l'échelle inversée) : il dit d'où vient la chose. Plus de signe Rig dans l'intro. Le vide à droite fait face au logo (IV).

**Les tuiles vivent seulement sur les surfaces ouvertes.** Jamais sur une surface-événement. La coupe en bas de tuile (un mot dont le jambage est absorbé par le bord de la tuile) reste rare : une fois par page. Géométrie exacte (2026-12-06, « typography ne touche pas vraiment le bottom ») : la ligne de base pose sur le bord, tout le jambage disparaît ; jamais une lettre à moitié rognée qui flotte au-dessus.

**Les astérisques tournent** (2026-12-06, « il manque encore des boutons et des astérisques qui tournent ») : seule exception au mouvement entre surfaces. L'astérisque Rig d'un bouton tourne lentement sur lui-même (un tour en 12 s), autour du centre de son encre mesuré (0,228 em, 0,452 em) ; quand le bouton glisse ou bascule, il roule d'un tour. Rien d'autre ne bouge dans une surface.

**Les signes et la main** (2026-12-06, « plus d'animation », planche `roll-board.html`, choix A · B1 · C3 · D3). Le mouvement entre surfaces reste la règle ; trois exceptions s'ajoutent aux astérisques, toutes en CSS natif, sans script :
- **Le bouton** : au survol, l'astérisque garde sa rotation de 12 s et file en ligne droite vers l'arrière du mot, pastille et libellé échangent leurs côtés aux mêmes mesures. Transforms seulement (la pilule ne se recalcule pas), 300 ms, pression à 0,97. Le centre de l'encre est calé sur le centre de la pilule, mesuré au pixel (à 0,4 px près) : la boîte de ligne du signe Rig est plus haute que la pastille, la pastille la centre même quand elle déborde, pour que l'astérisque suive toute hauteur de bouton.
- **Les liens** : dans la barre et le pied, le trait se dessine depuis la gauche et repart par la droite ; dans le texte, le lien garde son trait au repos et le trait passe une fois.
- **Le curseur** : la flèche, dessinée dans les cellules carrées du favicon, encre sur halo blanc ; elle passe au bleu sur tout ce qui se clique.
- **La ponctuation** : le signe Rig d'un mot display arrive en dernier, en roulant depuis la droite, quand le mot entre à l'écran.

Le mouvement au survol ne joue qu'avec un vrai pointeur (`hover: hover` et `pointer: fine`). Chaque règle passe `studio/tools/motion-audit.js` (les règles d'Emil Kowalski lues sur la feuille de style vivante) avant d'arriver sur une page.

**La lumière du hero** (dérogation v0.11, 2026-12-06, règle XII ; planche `studio/hero-board-c.html`, comparée à `hero-boards.html` : « la C est incroyable »). Le paramètre changé est le verbe du mouvement, sur une seule surface : le hero de l'accueil. Les faces des lettres restent le vecteur du logo ; seule l'extrusion en trame bouge, comme l'ombre d'une lumière (`js/hero-light.js`, Canvas 2D, GSAP + SplitText depuis jsDelivr, versions figées).
- Intro : les cellules se déplient, le soleil se lève, les extrusions s'allongent, tournent et se posent à l'angle dessiné ; la légende et le chapeau montent ligne à ligne.
- Le pointeur est la lumière, **seulement au-dessus du bloc des quatre cellules** (« il faut que le logo se stabilise quand on sort le curseur de l'espace des 4 carreaux »). Hors du bloc, les extrusions reviennent à l'angle dessiné et le SVG reprend la place : au repos, le logo est toujours le logo.
- Au défilement, le soleil se couche (ombres longues) pendant le recul.
- Écartés pour cette version : le verre en 3D (« le glass effect sur un logo en flat design altère la qualité de la typo »), la trame en particules, la construction suisse (A) et la résolution en pixels (B).
- Écart assumé avec la stack (« JS seulement si nécessaire ») et avec « rien d'autre ne bouge dans une surface » : limité au hero de l'accueil.

**Mouvement réduit** (`prefers-reduced-motion`) : rien n'est fixé à l'écran. Chaque surface chevauche la précédente d'un rayon : l'état final du passage, en place, dessiné, pas une désactivation.

**Abandonnés** (2026-12-03) : les verbes d'apparition des éléments — la coupe, la levée, la trame (« je préférais le parallax d'une surface à l'autre plutôt que l'apparition des encarts ») ; le glissement par-dessus (A) et le rideau (C) ; l'enchaînement systématique de toutes les surfaces en passage B.

## XI. Montrer la règle, pas l'inventaire

Le brandbook ne montre ni nuanciers, ni rampes typographiques, ni galeries de composants.
Chaque règle est démontrée par une surface qui l'applique. Le brandbook est lui-même la première page du site.
Chaque surface montre son **objet**, pas son énoncé : la même lettre à deux tailles plutôt que « 1:8 » écrit en grand.

## XII. Une dérogation par version

Chaque version (v0.x) a le droit de changer **un seul paramètre** de ce système : un axe de la fonte, la couleur de surface, le verbe du mouvement.
C'est la règle « une idée par version » appliquée au design (Scher, The Public, une saison = un paramètre).
La dérogation est écrite dans le changelog de la version.

---

## Le logo

Le logo (contour + extrusion halftone) est de la même famille que les lettres Rig : c'est le grand frère de l'événement (VII). Il ne remplit jamais la page, il se décline. Toutes les versions sortent du même fichier (`Assets/logo-wogo.svg`, découpé lettre par lettre en tracés de contour et points de trame) ; rien n'est redessiné, sauf le favicon.

**Le logo, ce sont deux choses et rien d'autre : les cellules en tête, le mot en signature** (révisé le 2026-12-03 ; remplace « un couple, sans hiérarchie » du 2026-12-02). « Le logo en ligne est mieux pour le footer, le logo 4 tuiles doit prendre le lead. »

1. **Les cellules** — la forme principale. Les quatre lettres, une par case, en carré 2 × 2. ½ ligne de sol entre les cases : le premier plomb du vitrail (IX), la couleur vit dans la case, jamais à travers le plomb. Elles portent la marque partout où elle se présente : **couverture, hero, avatar, favicon**. Deux versions :
   - **vitrail** : une couleur par case, chacune une fois — W bleu, O encre, G jaune, O sol avec filet. Sur une surface de la même couleur qu'une case, cette case prend un filet de l'encre de la surface ;
   - **une surface** : les quatre cases à l'encre.
   Les cellules se lisent jusqu'à 128px ; en dessous, les lettres partent et, en vitrail, les quatre couleurs restent un signe.
2. **Le mot** — la signature. Les quatre lettres côte à côte, en une couleur, **en pied de page et en colophon**. Taille comptée en colonnes : 6 en colophon, 2 au minimum avec sa trame. Zone de protection : la moitié de sa hauteur de chaque côté. Sous 160px de large, les points de trame (3,4 unités sur 728) tombent sous le pixel : **le trait** (contour seul, même dessin) prend leur place.

**Le favicon** (option 2 de `favicon-board.html`, retenue le 2026-12-02) — les cellules en pixels : 2 × 2 cases de 7px (bleu, encre, jaune, sol), chaque lettre redessinée sur 5 × 5 pixels ; la dernière case est le sol, son O la dessine seul. C'est le seul dessin nouveau, non dérivé du logo ; le W à 5 pixels est une approximation.

**Le monogramme** — le O seul, dans une tuile, dessiné à partir de 48px. Ce **n'est pas** le favicon : à 16 pixels c'est un anneau, pas un nom.

**Abandonnés** : la coupe, le mot tranché sur la diagonale, et tout WOGO coupé ou rogné par un bord (2026-12-03, « c'est pas validé ») ; le couple à égalité (2026-12-03) ; le bloc empilé WO/GO et toutes ses déclinaisons (construction, coins, avatar, variantes d'alignement A–F), la fenêtre, la matrice (2026-12-02) ; le sceau (2026-11-30, « ça ne fait pas lab tech moderne ») ; le O comme favicon (« ça ne marche pas »).

**Règles communes**
- Le mot est monochrome, dans l'encre de sa surface (`currentColor`) : sol sur bleu et sur encre, encre sur sol et sur jaune. Les cellules suivent VIII : une valeur par case, chaque valeur une fois.
- Les cellules une fois par page, en tête (couverture ou hero) ; le mot une fois, en pied de page ou en colophon.
- Dans la barre et dans le texte mono, le nom reste en mono ; dans tout texte display, il s'écrit en Rig (classe `.wogo`, voir VII).
- Il a son propre champ : aucun signe Rig dans le même bloc que les cellules ou le mot (sa zone de protection). Ailleurs sur la surface, la Rig reste permise.

## Images

**Du mono par-dessus l'image, c'est tout** (2026-12-05 : « du hyper simple, du texte mono par-dessus les images et c'est tout ; l'identité de WOGO sur les pages sera déjà assez forte »).
- Sur une image, le texte est du mono à la taille texte : légende, coordonnée, date, matériau, ligne de commande, version. Jamais de display sur une photo, jamais de signe Rig, jamais de grande taille. L'image porte l'émotion ; le mono la documente, comme un fichier qu'on inspecte.
- Sur une photo, le texte est blanc, porté par une ombre (2026-12-06, planche `black-board.html`, W1 : « c'est blanc avec ombre portée ») : un dégradé sombre sur le bas de la photo (45 % de la hauteur, jusqu'à 60 % de noir) et une ombre douce sur la lettre. Remplace « pas de voile, pas de dégradé, pas d'ombre portée ».
- Le texte se pose sur la grille, au retrait de l'objet : une ligne en haut, une à trois lignes en bas. Plus d'air en haut qu'en bas, comme les tuiles.
- Une photo est un objet (arrondie au rayon, posée sur une surface ouverte) ou une surface entière (bord à bord, coins supérieurs arrondis comme toute surface ; carrée dans un projet). Jamais deux photos-surfaces à la suite, sauf dans un projet (voir « Le projet »).
- Sans photo d'atelier, on montre de vraies images du travail : captures de planches, de pages, d'écrans. Jamais d'image d'illustration ou de banque d'images.
- Exception de lisibilité : une capture d'écran réduite à la largeur d'un téléphone ne peut plus porter de texte ; sur écran étroit, sa légende passe sous l'image (classe `.screen`). Une vraie photo garde son mono par-dessus.
- Légende recentrée (2026-12-06 : « la typo mono sur les photos est étendue, il faut la recentrer ») : sur une photo pleine page, une seule ligne de mono, centrée en bas, en blanc sur l'ombre portée (plus de bandeau depuis le 2026-12-06) : `[01/04] Quoi — une phrase.` Plus de texte étalé d'un bord à l'autre.

## Le projet

**Un intercalaire pour entrer, puis du carré** (2026-12-06 : « beaucoup plus simple et sans les boards arrondis une fois qu'on est dans le projet » ; « un peu plus de couleur dans le passage entre les surfaces »).
- Dans le lab (et sur l'accueil), chaque projet est **un** intercalaire : sa chemise, sa couleur, son mot, une ligne. Jamais d'intercalaires à l'intérieur d'un projet, jamais d'image dans la chemise.
- Dans le projet, rien n'est arrondi : ni le titre, ni les photos, ni les surfaces de texte. Les arrondis appartiennent au site (surfaces, chemises, tuiles, boutons) ; le projet est une feuille posée à plat.
- Parallaxe standard : chaque photo pleine page se fixe, la suivante glisse par-dessus. Pas de recul, pas de jeu de coins.
- Quatre photos au plus. Tant qu'une photo manque, un emplacement hachuré nommé « to shoot », jamais une image de banque.
- Entre deux photos, le texte se pose sur **la couleur du projet** (celle de son intercalaire) ; la fin du projet sur l'encre. Le passage entre les surfaces porte ainsi la couleur, pas les photos.
- Ordre type : mot-événement (couleur du projet) → photo 01 → l'idée et les cotes (couleur) → photos 02 et 03 → ce que ça a appris (couleur) → photo 04 → fin (encre). Référence : variante 5 de `studio/project-board.html`.

## Familles

Deux familles au plus, plus Rig pour la ponctuation et les lettres du nom : une display (à l'essai — Rethink Sans 800), un mono système.
La hiérarchie vient de la taille, du filet et du vide, jamais d'une soupe de graisses.

## Questions ouvertes

1. ~~Grille de 12 colonnes, ou unité de Gerstner ?~~ Tranché le 2026-12-02 : Gerstner (voir I).
2. ~~Le verbe du mouvement ?~~ Tranché le 2026-12-03 : le recul entre surfaces, en rythme (voir X).
3. La display à l'essai tient-elle face à des tailles de voix à 20–30cqi ? À tester sur la planche.
