# Carnet du DA

> Le carnet de bord de la partie exploratoire du lab, tenu par la skill `/da` (`.claude/skills/da/`). Public, comme les planches.

## Cap

Faire de WOGO un projet du haut du panier, sans savoir encore où ça mène. Un pas à la fois, chacun réversible.

---

## 2026-12-11 — Radar 01

**Question.** Qu'est-ce qui se fait de mieux aujourd'hui en design agentique, en motion et chez les studios qui montrent leur process, et qu'est-ce que WOGO peut en prendre ?

**Fait.** Trois éclaireurs en parallèle. Vingt-quatre trouvailles, neuf gardées dans `radar-01.md`. Short-list de `tooling.md` mise à jour (taste-skill écarté, motion-design-skill et frontend-design ajoutés).

**Ce que j'en retiens.** Le passage entre surfaces peut être 100 % CSS dans les trois moteurs. Nos béquilles (légende mono, filets, encre, numérotation) sont sur la liste anti-slop d'Anthropic : chacune doit devenir un choix écrit. Et personne ne réunit colophon, statut visible, process brut et agent crédité sans fanfare : c'est la place à prendre.

**Proposé.** A — le passage, d'une page à l'autre (motion). B — nos béquilles au tribunal, et un `DESIGN.md` (charte). C — le colophon « who did what » (notes).

**Verdict.** A choisie.

---

## 2026-12-11 — Exploration A : le passage, d'une page à l'autre

**Question.** La règle X (un seul mouvement, le passage entre surfaces) peut-elle franchir la frontière entre deux pages ?

**Fait.** `css/passage.css`, une feuille à part, liée depuis l'accueil, `lab.html` et les deux entrées. Des View Transitions entre documents, sans JS : le dossier bleu ou jaune grandit jusqu'à devenir la surface du header de l'entrée, et son titre jusqu'au mot supergraphic. La page quittée recule comme dans le passage B (0,9, plus sombre). Au retour, la page se replie dans son dossier. Pendant le geste, la surface est une couleur pleine qui ne porte que le titre ; les textes s'effacent au début et reviennent à la fin. Désactivé quand le mouvement est réduit. Pour annuler : supprimer la feuille et les attributs `data-passage`.

**Vérifié.** Chrome 156, à 1280 px : la transition démarre, s'affiche et se termine, à l'aller comme au retour (sonde temporaire, retirée). Pas vu : Safari, Firefox (la page change sans transition), mobile.

**Où ça casse encore.**
- Le titre grandit comme une image mise à l'échelle : la lettre peut paraître floue pendant le geste.
- Premier réglage (0,6 s, ease-out marqué) : invisible pour l'utilisateur, le geste finissait en 100 ms. Repassé à 1,2 s en ease-in-out. Les textes des deux pages se superposaient au milieu : réglé par la surface pleine.
- L'onglet du dossier (« Interface 01 ») et la légende mono disparaissent en fondu au lieu de trouver une place.
- C'est une dérogation (XII), à écrire dans `rules.md` si on la garde.

**Verdict.** « Vraiment intéressant », mais la navigation du site semble encore hasardeuse : à affiner.

---

## 2026-12-11 — Diagnostic : pourquoi la navigation semble hasardeuse

**Constat.**
- Une entrée est un cul-de-sac : on y arrive de trois endroits (lecteur « Now », dossiers de l'accueil, Lab), on n'en repart que par le menu. Pas de suivant, pas de retour au dossier.
- Le mouvement est incohérent : accueil, Lab et entrées ont le passage ; Notes, Manifesto et le brand book coupent sec.
- Beaucoup de portes fermées : Many hands « Soon », la page Notes n'a encore aucune note, le Lab de l'accueil recopie `lab.html`.
- Le brand book est au même rang que Lab dans le menu, et l'entrée *Rules first* renvoie vers `rules.md` brut, en français.

**Proposé.** Le fil (chaque entrée mène à la suivante et se replie dans le Lab), un seul mouvement pour toutes les pages, moins de portes fermées.

**Verdict.** Le fil et le mouvement unique, oui. Les portes fermées attendent.

---

## 2026-12-11 — Le fil, et un seul mouvement

**Fait.**
- **Un seul mouvement** : toutes les pages chargent `css/passage.css`. À chaque navigation, la page quittée recule (0,9, plus sombre) et la suivante monte par-dessus, coins arrondis en tête : le passage B de la règle X, entre deux documents. 1 s.
- **Le fil** : chaque entrée finit par le dossier de l'entrée suivante (Rules first → The bench → Rules first), dans sa couleur, et par « Back to the lab ». Le dossier s'ouvre en page ; le retour replie la page dans son dossier, et le Lab s'ouvre sur lui (`lab.html#the-bench`).
- **Un script** : `js/passage.js`, une vingtaine de lignes. Le CSS ne sait pas quel dossier on a cliqué ; sans lui, le header de la page quittée traversait l'écran vers le dossier « suivant » de la page d'arrivée. Le script ne garde que la paire utile (`pageswap`, `pagereveal`). Écart assumé avec « JS seulement si nécessaire » : c'est le motif standard de ces transitions.
- Les clés `data-passage` sont les noms de fichiers (`the-identity`, `the-bench`).

**Vérifié.** Chrome 156, à 1280 px : entrée → entrée suivante, entrée → Lab, Lab → Manifesto par le menu.

**Où ça casse encore.**
- Le retour arrière du navigateur rejoue la montée au lieu de la descente (le sens n'est pas lu).
- Safari et Firefox : pas vus. Mobile : vu seulement pour l'ouverture d'un dossier.
- Deux surfaces jaunes se suivent en bas de *Rules first* (le dossier suivant puis le pied de page), séparées seulement par le sol : à regarder avec VIII.
- Chaque nouvelle entrée demande deux lignes dans `passage.css` (son nom, sa couleur).

**Verdict.** À venir.

---

## 2026-12-11 — Planche : d'autres passages

**Question.** « C'est pas mal. On a d'autres options ? Les intercalaires restent une bonne idée de surfaces pour le site ? »

**Fait.** `studio/passage-board.html`, quatre passages rejouables côte à côte (ralenti ×3 possible) : A la montée (en ligne), B la cellule (la cellule du logo de la couleur de la page s'ouvre en page), C la coupe (le mot sort par le bord bas, le suivant remonte par le même bord), D le feuillet (la page lue part vers le haut ; avec A, le retour a son propre sens).

**Avis du DA.** B est le plus singulier : il fait du logo la porte du site. A + D est le plus juste pour la navigation. C est beau mais proche de la « levée » écartée le 2026-12-03. Les intercalaires : oui pour les collections (Lab, Notes plus tard), pas comme surface de toutes les pages.

**Verdict.** A, « marche le mieux », mais sans le sol noir derrière. Fait : derrière la page qui recule, le sol blanc (`::view-transition { background: var(--ground) }`), sur le site et sur la planche.

---

## 2026-12-11 — Le texte du hero

**Question.** « Le hero fait encore un peu slop avec le texte juste à côté du logo animé. » Garder le logo animé, monter la DA du texte de deux ou trois crans.

**Diagnostic.** Le hero est un split hero : visuel à gauche, titre et paragraphe à droite, le gabarit de toutes les landing pages. Deux voix display côte à côte, les cellules et un énoncé sur quatre lignes, presque au même poids. L'énoncé est dans la taille « entre-deux » dont se méfie la règle VI, serré dans 22 colonnes, un mot par ligne.

**Fait.** `studio/hero-text-board.html` : chaque cadre charge le vrai accueil (lumière et intro comprises) et ne réécrit que le texte du hero. Rien ne touche `index.html`.
- A, la légende : échelle inversée (III), l'énoncé passe en mono à la taille du texte, les cellules sont le seul display.
- B, la voix : les cellules reculent dans un coin, l'énoncé prend toute la largeur en deux lignes à la taille de la voix (V, la rupture unique).
- C, la construction : l'énoncé se cale sur les rangées des cellules, « high tech » en haut, « & analog. » posé sur le bas.

**Avis du DA.** B monte le plus de crans : un seul geste, du mono minuscule contre des mots géants. A est la plus radicale et la plus calme. C est juste, mais se lit comme « bien composé » plus que comme une idée.

**Verdict.** « J'hésite. C'est peut-être aussi la baseline qui est trop longue ou pas forcément adéquate. On peut challenger les deux à la fois. »

**Suite.** La planche devient un croisement mise en page × phrase, sur un seul cadre. Les phrases sont celles de l'utilisateur : la baseline, la baseline coupée à « High tech & analog. », trois lignes du manifesto (05, 06, 09), « pas de phrase », et un champ libre. Aucune n'est écrite par un agent : les boucles de texte agentiques ont déjà échoué (« trop écrit », « trop malin »).
Observation du DA : une phrase courte change tout. « High tech & analog. » en C se lit enfin comme une construction (high tech sur la rangée du haut, analog sur celle du bas) ; en B, elle laisse aux cellules leur taille.

**Verdict.** « J'ai envie de dire la légende, et choisir entre Build anything today ou From somewhere high tech & analog. C'est supposé être la baseline du projet mais je crois qu'elle est perfectible. »

**Avis du DA.** En légende, la phrase se lit, elle ne se voit plus : elle doit dire quelque chose, pas sonner. Une légende dit d'où vient la chose ; « From somewhere high tech & analog. » le fait déjà, c'est une provenance. « Build anything today. » est un impératif : sous le logo, il se lit comme un bouton d'appel, et il est déjà la ligne 06 du manifesto. Si la baseline doit changer, la nouvelle phrase vient de l'utilisateur, brute, pas d'un agent.

**Verdict.** « Garder From somewhere. »

**Fait.** Le hero passe en légende sur le site (`index.html`, `css/wogo.css`), et la règle X dans `rules.md` est amendée. Les cellules sont le seul display ; la baseline et le chapeau sont en mono, à la taille du texte, en bas à droite, face au logo. La lumière et l'intro ligne à ligne ne changent pas. Vérifié à 1440 px et en largeur étroite.
**Reste ouvert.** La baseline elle-même, « perfectible » selon l'utilisateur : la prochaine viendra de lui.


---

## 2026-12-11 — La charte V1

**Question.** « Est-ce que le DA peut m'aider à finaliser la charte graphique pour passer en V1 ? Des décisions ont été prises qui pourraient simplifier le brand book. » Ce qui reste : les surfaces, le logo, les caractères spéciaux, les widgets, l'étoile qui tourne. Aller un cran plus loin, par exemple « des boutons avec l'étoile un peu plus visible, car ils sont super cool », et tester des boutons en couleur (référence envoyée : pilule orange, flèche dans un rond).

**Fait.** `studio/button-board.html` : le vrai bouton du site, survol compris, sur les trois surfaces (sol, bleu, jaune), en cinq lignes : maintenant, A le disque (l'astérisque dans un rond), B plein, C couleur (la pilule dans l'autre couleur du système), D la couleur dans la clé (seul le disque est en couleur). La couleur du bouton est toujours l'autre que celle de la surface (VIII). Taille de l'astérisque réglable : 1,5 ligne (le site), 2 ou 2,5.

**Inventaire.** `rules.md` fait 303 lignes, dont 53 amendements datés : la règle et son histoire sont mêlées. Le brand book a neuf chapitres très inégaux (Objects 77 lignes, Rules 10, Grid 12).

**Avis du DA.** Le disque est le cran qui manquait : l'astérisque devient un objet, pas une lettre. C sur le sol et sur le jaune ; sur le bleu, le jaune plein est le plus fort. Pour la V1, séparer la règle de son histoire, et passer de neuf chapitres à cinq.

**Verdict.** Entre B et C, « j'hésite ». Le DA rappelle que C contredit la règle VIII (« jamais en pastille ») et propose la hiérarchie de la référence : un seul bouton en couleur. Verdict : « B partout et C une fois par page. »

**Fait (v0.18).** `css/wogo.css` : tous les boutons sont pleins (B), l'astérisque tourne dans un disque de la couleur de la surface. `.slide--key` : l'action principale prend l'autre couleur du système, une fois par page (accueil : le premier intercalaire ; Lab : le premier projet ; entrées : le dossier suivant, via `build_projects.py` ; brand book : « The lab »). Règles VIII et IX amendées. Vérifié à 1440 px sur l'accueil et une entrée.
**Suite.** La simplification de la charte V1 : `rules.md` sans son histoire, le brand book en cinq chapitres. Pas encore lancée.


## 2026-12-11 — La charte V1, la règle sans son histoire

**Question.** « Oui, lance » : la simplification de la charte V1.

**Fait.**
- `studio/rules.md` devient la V1 : seulement ce qui est décidé, sans dates, citations ni essais écartés (303 → 214 lignes). Les calages Rig passent en tableau ; ce qui n'était écrit nulle part est ajouté (le passage d'une page à l'autre, la clé). Les questions ouvertes sont remises à jour.
- L'ancienne constitution est archivée telle quelle dans `studio/rules-history.md` : on y vient chercher pourquoi.
- Un agent a relu les deux fichiers sans voir le raisonnement du DA. Il a trouvé deux contradictions (le rayon des cellules, où s'écrit la dérogation) et une quinzaine de mesures perdues (le bouton mesuré au contour, l'interrupteur, pas d'intercalaire dans un projet…). Tout est corrigé (214 → 220 lignes). Il a aussi relevé un écart avec le code : la voix plafonne à 62svh sur le site, 64svh sur les planches.

**Verdict.** « Oui, vas-y » pour le brand book en cinq chapitres.

**Fait.** Le brand book passe en V1 : Grid. (grille + espace) · Type. (tailles + Rig) · Colour. · Objects, (intercalaires, widgets, boutons, le mouvement) · Mark. Les douze règles quittent leur chapitre et suivent la couverture. Les surfaces-événements alternent bleu, jaune, bleu, jaune, bleu ; le pied passe au jaune. Le texte dit désormais le passage entre pages et la clé en couleur. En passant : la couverture avait hérité de la légende mono de la v0.17 avec des signes Rig, interdits dans le mono ; retirés. Le nom de fichier reste `wogo-brandbook-v4.html` pour ne casser aucun lien.
**Reste ouvert.** Aligner la voix (62svh sur le site, 64svh sur les planches) ; l'interrupteur et le sélecteur restent en contour, à côté des boutons pleins.


## 2026-12-11 — L'interrupteur et le sélecteur

**Question.** « Passe l'interrupteur et le sélecteur en plein. »
**Fait.** Comme les boutons : rail plein dans la couleur du texte ; le disque de l'interrupteur (avec l'astérisque) et la pastille du sélecteur dans la couleur de la surface. Plus aucun contrôle en contour. Règle IX complétée. Vérifié sur l'accueil à 1440 px : la grille s'affiche, le lecteur passe de 01 à 02.
