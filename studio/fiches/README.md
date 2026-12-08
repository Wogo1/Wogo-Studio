# Fiches d'angle

Une fiche par entrée ou par page, rendue par l'éditeur (`.claude/skills/wogo-editor`). Les fiches sont en français, les textes du site y sont en anglais.

## La boucle

1. **Matière** : l'utilisateur apporte une idée, des photos, une session, un commit.
2. **Fiche** : l'éditeur écrit `NN-slug.md`, statut *à valider*. Elle passe la boussole (`studio/vision.md` §6).
3. **Validation** : l'utilisateur annote la fiche ou répond aux questions. Statut *validée*.
4. **Texte** : le texte final, à partir du chapeau validé.
5. **Mise en page** : front-end, avec `css/wogo.css` et les gabarits existants.
6. **Relecture** : la boussole rejouée sur la page rendue, à l'écran.
7. **Commit** local, `v0.x — description`. Le push reste la décision de l'utilisateur.

Une boucle = une version du site quand c'est possible : une idée par version.

## Index

| # | Fiche | Type | Statut |
|---|---|---|---|
| 00 | [Revue du contenu en ligne](00-revue.md) | revue | à valider |
| 01 | [Manifesto, second mouvement](01-manifesto.md) | page | validée · en ligne en local |
| 02 | [Accueil](02-accueil.md) | page | chapeau posé en local |
| 03 | [About](03-about.md) | page | à valider · photo attendue |
| 04 | [We the super humans?](04-super-humans.md) | note | à valider |
| 05 | [Building a team](05-building-a-team.md) | note | titre validé |
| 06 | [La guinguette](06-guinguette.md) | piste | interne, pas publique |
| 07 | [Meanwhile (compteur de fortune)](07-meanwhile.md) | piste | interne, pas publique |

## Ordre proposé

- **Boucle 1 — v0.14, « five more »** : 01 manifesto (fait), puis 02 accueil, dont le chapeau sort d'une boucle agentique qui part du manifesto.
- **Boucle 2 — v0.15** : 03 About, dès que le portrait est dans le repo.
- **Boucle 3 — v0.16** : 04 la première note, 05 recadré, la page Notes réécrite autour d'elles.
- **Plus tard** : 06 et 07 restent internes. Elles serviront quand l'utilisateur décidera de les rendre publiques.
