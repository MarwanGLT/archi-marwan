# Contrôle — direction v1

## Verdict : VALIDÉ

## Notes
| Critère | Note /5 | Commentaire |
|---|---|---|
| Répond à la demande | 5 | Décision GO limitée en première ligne, raisons, prochaine action, seuils pour passer à l'échelle ou arrêter. |
| Exactitude | 4 | Chiffres repris fidèlement de business-v2 (62,48 € net ajusté, 429 €, 275 €, 3,6 ventes, 249,92 €/mois) et veille-v1 (Boulanger 437-458 €). Comparaison 62 € contre 31 € (finance) correcte en ordre de grandeur. Deux imprécisions sans gravité : « 6 à 8 h » (4 x 1,5 h = 6 h, le haut de la fourchette n'est pas sourcé), et « 62 € après cotisations et casse » oublie de citer les 25 € de coque, verre trempé et déplacement, pourtant déjà déduits. |
| Actionnable | 4 | Action datée (cette semaine), critères d'achat (IMEI, bootloader), seuils GO/STOP chiffrés (14 jours, 400 €, 40 € de marge nette, 3 semaines). Zone grise : un Pixel 9 trouvé entre 276 et 300 € n'est ni acheté (action limitée à 275 €) ni un motif d'arrêt (seuil à 300 €). |
| Adapté à Marwan | 5 | Test à 300 €, charge horaire compatible avec le BTS, pas de stock avant preuve. |
| Clarté | 5 | 7 lignes utiles, structure nette, aucun remplissage. |
| Critères du plan | 5 | Décision en ligne 1 : coché. 2-3 raisons chiffrées : coché (2 raisons et 1 réserve, qui justifie le caractère limité du GO). Prochaine action concrète : coché. 10 lignes max, français, sans emojis : coché. |

## Vérifications faites
- Cotisations micro-entreprise vente de marchandises 12,3 % en 2026 → economie.gouv.fr (06/03/2026), service-public.gouv.fr F36232 → OK
- Pixel 9 128 Go reconditionné chez Boulanger autour de 437-458 € → boulanger.com/ref/1209805 (458,14 € relevé) → OK
- GrapheneOS a quitté la France en novembre 2025 après l'article du Parisien sur les narcotrafiquants → igen.fr, clubic.com, it-connect.fr → OK
- Cohérence avec business-v2 : prix 429 €, achat 275 €, net ajusté 62,48 €, 3,6 ventes effacées, 4/mois, 249,92 €/mois, test 14 jours / 400 € / budget 300 € → OK
- Cohérence avec growth-v2 : story n°1 et prix 429 € → OK (growth-v2 en cours de contrôle ; direction le signale en ligne 8)
- Cohérence avec finance-v1 : 31 € net sur une hypothèse d'achat à 400 € → OK
- Cohérence avec youtube-v2 : pas de chiffre repris, aucune contradiction → OK

## Corrections obligatoires (si REFUSÉ)
Aucune. Remarques non bloquantes, à intégrer au livrable final si le CEO le souhaite :
1. Ligne 6-7 : fermer la zone grise 276-300 € (par exemple « acheter jusqu'à 300 € si la marge nette estimée reste au-dessus de 40 € »).
2. Ligne 3 : « 6 h de travail » (4 x 1,5 h) au lieu de « 6 à 8 h », ou justifier les 2 h en plus (recherche d'annonces, déplacements).
3. Si growth-v2 est refusé et que le prix change, la ligne 8 prévoit déjà de revoir le seuil : rien à faire tant que 429 € reste le prix.

## Suivi des corrections précédentes
- Premier contrôle de ce livrable : sans objet.
