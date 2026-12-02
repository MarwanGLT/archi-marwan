# Contrôle — finance v3

## Verdict : VALIDÉ

La seule correction demandée au tour 2 est faite. J'ai comparé la v3 à la v2 ligne par ligne : seuls le titre (v2 → v3) et la parenthèse de l'option B ont changé. La v3 n'introduit aucune régression. Il n'y a plus d'erreur chiffrée.

## Notes
| Critère | Note /5 | Commentaire |
|---|---|---|
| Répond à la demande | 5 | Rien n'a changé depuis la v2 : le cadre est complet (statut, taux 2026, plafonds, TVA, ACRE, bourse, rattachement, temps, plancher, cible, formules, micro Pixel existante). |
| Exactitude | 5 | La parenthèse fausse « 5,6 / 6,4 » est remplacée par « l'écart reste de 5,3 / 6,4 points, que la CFP soit abattue ou non ». Le texte est maintenant cohérent avec la section Calculs (21,3 − 16,0 = 5,3 ; 25,8 − 19,4 = 6,4). |
| Actionnable | 5 | 3 questions à Marwan, formule 1, plancher de 9,90 €/h, taux BNC par défaut, date de création conseillée, actions avant le premier encaissement. |
| Adapté à Marwan | 5 | Le stage, Tanger, la micro Pixel possible et le statut d'étudiant rattaché sont pris en compte. |
| Clarté | 4 | Environ une page et demie avec les tableaux. Inchangé depuis la v2, acceptable. |
| Critères du plan | 5 | Sources officielles datées, formule réutilisable, hypothèses de temps visibles, incertitudes signalées (SMIC 2027, CFP et ACRE, BIC/BNC, bourse, RC Pro). Toutes les cases sont cochables. |

## Vérifications faites
- Option B, nouvelle parenthèse. Sans abattement de la CFP : BIC (21,2 + 0,1) − (15,9 + 0,1) = 5,3 ; réparation (21,2 + 0,3) − (15,9 + 0,3) = 5,3 ; BNC (25,6 + 0,2) − (19,2 + 0,2) = 6,4. Avec la CFP abattue de 25 % : l'écart augmente de 0,025 à 0,075 point, il reste donc d'environ 5,3 / 6,4 points → OK
- Cohérence avec la section Calculs : avec ACRE, BIC 16,0 % et BNC 19,4 % ; 21,3 − 16,0 = 5,3 et 25,8 − 19,4 = 6,4 → OK
- 208 € inchangé : 3 250 × (0,258 − 0,194) = 208 → OK
- Diff v2 → v3 : seules les lignes 1 et 56 sont modifiées. Les tableaux, les taux, le SMIC (9,90 €/h, A17008), les plafonds (A18813), l'exemple et l'objectif mensuel sont identiques à la v2, vérifiée au tour 2 → OK, aucune régression
- Les autres données (taux 2026, versement libératoire, TVA, ACRE, CFP, facturation électronique) ont été vérifiées par recherche aux tours 1 et 2. Elles n'ont pas changé → OK

## Corrections obligatoires
Aucune.

## Suivi des corrections précédentes
- Tour 2, correction 1 (parenthèse de l'option B → « l'écart reste de 5,3 / 6,4 points, que la CFP soit abattue ou non ») : faite, mot pour mot
- Tour 1 (SMIC 9,90, ACRE 5,3 / 6,4, longueur, CFP réparation, micro Pixel) : toujours en place, aucune régression
- Pas de ligne « tour 3 » dans « Corrections traitées » : c'est voulu, sur consigne de la session principale. Non pénalisé.
