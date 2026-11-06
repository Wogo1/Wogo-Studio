# WOGO — Typographie (journal de décision)

## Décision en cours

**Display : Rethink Sans 800** — à l'essai depuis le 2026-11-06, pas encore validé (« pas convaincu à 100 % »).

- Hanken Design Co. · variable wght 400–800 · OFL (subset et auto-hébergement libres)
- Auto-hébergé : `Assets/fonts/rethink-sans-latin-wght.woff2`
- Traitement : graisse 800, une coupe chirurgicale sur un ascendant (CSS), ponctuation Rig Solid Bold Halftone.
- Règles d'approche (tracking optique, par police et par taille). Rethink Sans 800 est dessinée serrée : tout tracking négatif fait se toucher les lettres (testé à −0.045em puis −0.02em, rejeté deux fois).
  - Display 64–176px : 0 · interligne 0.92
  - Statement 32–64px : 0 · interligne 1.02
  - Titres gras 24–32px : +0.005em · interligne 1.05
  - ~~Label capitales Rethink 500 +0.1em~~ — rôle supprimé (rejeté le 2026-11-06). La baseline passe en statement Rethink 800 ; les petites métadonnées restent en monospace.
  - Capitales en display (ex. WOGO) : +0.04em
  - Bas de casse courant et monospace : jamais tracké · interligne 1.6
  - Les lettres se rapprochent, elles ne se touchent jamais.
- La coupe : cisaillement horizontal de 0.06em sur une diagonale douce, espace réservé après la lettre ; jamais de coupure de mot à l'endroit de la coupe.
- Le grain passe sous le texte, jamais dessus.
- Point de vigilance : Rethink Sans a de petits ink traps aux jonctions, visibles en très grand corps. Si ça dérange, c'est un argument pour le plan B.
- Toujours : kerning actif, `font-synthesis: none`, chiffres tabulaires en data/meta, titres `balance`, texte `pretty`.
- Corps : monospace système (inchangé).
- Règle Rig : uniquement dans les lignes en 800 de 36px et plus. Jamais dans une ligne plus légère (la baseline de couverture en Rethink 400 garde son propre &, rejet du 2026-11-06).
- Hiérarchie couverture : titre Rethink 800 display, baseline Rethink 400 22–34px — le contraste vient de la graisse et du corps.
- Couverture de Rig Solid (kit uga7qor, vérifiée au rendu) : toute la ponctuation, guillemets et parenthèses, tirets, barres, signes et maths (+ × ÷ = < > ~ ^ % ° *), symboles (& @ # $ € £ ¥ ¢ § ¶ © ® ™) et chiffres 0–9. Absents : flèches, † ‡, ± ≈ ≠ ≤ ≥, №.

## Références (choisies par Germain)

- **Malinton Black** — Zarma Type, Azzam Ridhamalik. Commercial. Police de l'affiche de référence « Self Hosted — tools for developers » (Instagram, kalypsodesigns). Ce qu'on en retient : masse dense, ink traps, ascendant du *t* / *f* coupé et décalé.
- **Neue Augenblick Ultra Bold** — Harmnessless Type, Akbar Rohmanto. Commercial. Grotesque large, touche avant-garde, *k* à éperon, *l* à pied.
- **L'affiche « Self Hosted »** — la leçon principale : la signature vient du traitement (tracking serré, coupe, grain argentique, petit label capitales espacé), pas d'une police à personnalité.

## Historique

| Round | Fichier | Contenu | Verdict |
|---|---|---|---|
| 1 | `type-specimen-r1.html` | Hubot Sans, Archivo, Unbounded, Anybody, Big Shoulders, Grenze Gotisch | Rejeté : « all too weird » |
| 2 | `type-specimen-r2.html` | Geist, Inter, Instrument Sans, Jost, Outfit, Instrument Serif, Newsreader | Rejeté ; plusieurs signalés « overused » par impeccable |
| 3 | `type-specimen-r3.html` | Traitement façon affiche : Bricolage, Archivo Expanded, Hanken, Schibsted, Host, Geist | Bricolage retenu puis écarté (déjà utilisé par Natura Mater) |
| 4 | `type-specimen.html` | 22 polices libres comparées → Clash Grotesk, Golos Text, Rethink Sans, Anek Latin, Switzer, Archivo Expanded | **Rethink Sans 800 à l'essai** |

## Si Rethink Sans ne tient pas

Plan B dans l'ordre : Golos Text 900 (OFL, le plus proche de Malinton parmi les libres) · Clash Grotesk 700 (Fontshare, licence ITF : pas de modification des fichiers) · Anek Latin 800 (axe de largeur pour le motion).
