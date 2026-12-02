# Contrôle — growth v2

## Verdict : REFUSÉ

Dernier tour du test (2 tours max) : pas de v3. Le pipeline continue avec growth-v2, et le point bloquant ci-dessous part au CEO et à Marwan. Le défaut vient de la correction n°1 du contrôle v1 (formulation du contrôleur), pas d'une initiative de l'agent growth.

## Notes
| Critère | Note /5 | Commentaire |
|---|---|---|
| Répond à la demande | 5 | 2 stories Snap, accroche + 3 snaps décrits + CTA, suivi chiffré, 9 lignes. |
| Exactitude | 3 | Erreur factuelle, story 2 snap 2 : « garantie légale 12 mois ». La garantie légale de conformité dure 2 ans, neuf comme occasion. 12 mois, c'est seulement la durée de présomption d'antériorité du défaut sur l'occasion (au-delà, c'est au client de prouver). Afficher « 12 mois » dans une pub sous-estime un droit du consommateur : c'est un risque de pratique commerciale trompeuse. business-v2 (ligne 8) le formule correctement (« présomption de 12 mois »). Le reste est juste : avis jaune, 3 configs, visage, RCS non garanti, trombone Snap. |
| Actionnable | 5 | CTA clair (« réponds PIXEL »), swipe up conditionné à l'annonce Leboncoin publiée, règle de bascule si moins de 2 réponses. |
| Adapté à Marwan | 5 | Organique, 0 €, Toulouse, cible étudiants info et cyber, vie privée et pas anonymat. |
| Clarté | 4 | Dense mais lisible. La ligne « Corrections traitées » est utile pour le suivi. |
| Critères du plan | 5 | Exactement 2 idées, accroche/visuel/CTA présents, cohérent avec business-v2 (429 €, 128 Go, 3 configs, 30 min, coque + verre, RCS non garanti, test 14 jours, stock 1). |

## Vérifications faites
- Garantie légale de conformité sur un bien d'occasion vendu par un pro = 2 ans, présomption 12 mois → quechoisir.org/decryptage-garantie-legale-de-conformite-vos-questions-nos-reponses-n2423 (« ce délai de présomption est de 12 mois pour les biens achetés d'occasion »), recoupé avec les fiches DGCCRF (economie.gouv.fr/dgccrf, garanties légales : action possible 2 ans, neuf ou occasion) → « garantie légale 12 mois » = FAUX
- Avis jaune au démarrage avec bootloader reverrouillé → déjà vérifié au v1 (grapheneos.org/install/cli, discuss.grapheneos.org/d/5977) → OK
- Lien Snap attaché avec le trombone et ouvert par swipe up → déjà vérifié au v1 (cnbc.com, bitly.com/blog/adding-links-to-snapchat) → OK
- Reconditionné 440-460 € → veille-v1 / business-v2 : 437-458 €, relevé 02/12/2026 ; arrondi honnête, enseigne retirée, revérification exigée avant publication → OK
- Cohérence avec business-v2 : 429 €, offre, « RCS non garanti », volume, test 14 jours → OK

## Corrections obligatoires (point bloquant à signaler, pas de v3)
1. Story 2, snap 2 : « garantie légale 12 mois » → remplacer par « garantie légale 2 ans » (ou ne rien chiffrer : « garantie légale de conformité »). À corriger par Marwan avant toute publication. Ne pas réutiliser la formulation « 12 mois » dans le livrable final ni dans les CGV.

## Suivi des corrections précédentes
- (1) Ajouter la garantie dans « Inclus » : faite (mais le chiffre « 12 mois » demandé par le contrôle v1 était faux, voir ci-dessus).
- (2) Comparaison Boulanger rendue honnête : faite (enseigne retirée, datée 12/2026, garantie des deux côtés, à revérifier ou supprimer).
- (3) CTA précisé : fait (« réponds PIXEL », swipe up seulement si l'annonce Leboncoin à 429 € est en ligne).
- Alignement sur business-v2 : fait (« RCS non garanti »).
