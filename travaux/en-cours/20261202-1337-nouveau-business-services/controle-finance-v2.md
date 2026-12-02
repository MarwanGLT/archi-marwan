# Contrôle — finance v2

## Verdict : REFUSÉ

Les 3 corrections obligatoires du tour 1 sont faites, et les 2 ajouts mineurs sont exacts. Il reste une seule erreur, introduite par la v2 : la parenthèse « (5,6 / 6,4 avec la CFP non abattue) » de l'option B. Le 5,6 est faux et contredit les taux de la section Calculs. La correction prend une ligne. La règle ne permet pas de valider un livrable qui contient une erreur chiffrée.

## Notes
| Critère | Note /5 | Commentaire |
|---|---|---|
| Répond à la demande | 5 | Le cadre est complet : statut, taux 2026, plafonds, TVA, ACRE, bourse, rattachement, temps, plancher, cible, formules. Le cas de la micro Pixel existante est maintenant traité. |
| Exactitude | 3 | SMIC, taux, CFP, plafonds et recalculs sont justes. Un chiffre est faux : le gain ACRE en BIC « avec la CFP non abattue » vaut 5,3 points, pas 5,6. |
| Actionnable | 5 | 3 questions à Marwan, formule 1 et plancher de 9,90 €/h prêts pour business, date de création conseillée, actions avant le 1er encaissement. |
| Adapté à Marwan | 5 | Le stage, Tanger, la micro Pixel possible et le statut d'étudiant rattaché sont pris en compte. |
| Clarté | 4 | Le texte est plus serré qu'en v1 : recommandation et actions fusionnées, option C sur une ligne, tableau des temps compacté. On est autour d'une page et demie avec les tableaux. Acceptable. |
| Critères du plan | 4 | Taux et plafonds sourcés sur des sites officiels, formule réutilisable, hypothèses de temps visibles, incertitudes signalées (SMIC 2027, CFP et ACRE, BIC/BNC, bourse) : OK. Il reste le chiffre faux à retirer. |

## Vérifications faites
- SMIC au 01/12/2026 : 12,51 € brut/h, 1 501,94 € net/mois, +1,6 % au 01/12 après +2,41 % au 01/06 → service-public A17008 (revérifié ce jour) → OK. 1 501,94 / 151,67 = 9,903, soit 9,90 €/h → OK
- Ligne plancher recalculée : 9,90 × 30 = 297 ; 297 + 30 = 327 ; 327 / 0,787 = 415,5 (416) ; 327 / 0,742 = 440,7 (441) ; 416 / 15 = 27,7 ; 441 / 15 = 29,4 → OK
- Le 9,90 est repris partout : réponse courte, tableau des chiffres clés, objectif mensuel, recommandation, action 2. Il ne reste aucun 9,51 hors de la section « Corrections traitées » → OK
- CFP : 0,1 % pour un commerçant, 0,3 % pour un artisan, 0,2 % pour un libéral → service-public F23459 → OK. L'application de l'ACRE à la CFP n'est pas précisée par la source. L'agent le signale : c'est une incertitude correctement affichée.
- BIC réparation 21,2 + 0,3 = 21,5 % ; BIC 21,3 % ; BNC 25,8 % → OK
- Plafonds 2026-2028 : 83 600 € pour les services, 203 100 € pour les ventes, 203 100 € comme plafond global d'une activité mixte, proratisés l'année de création → service-public A18813 (26/02/2026) → OK. Dans une activité mixte, la part services est limitée à 83 600 € : c'est la règle habituelle, cohérente avec la source → OK
- Gain ACRE, chiffres principaux : 21,2 − 15,9 = 5,3 points en BIC ; 25,6 − 19,2 = 6,4 points en BNC ; 3 250 × (0,258 − 0,194) = 208 € → OK
- **Gain ACRE « avec la CFP non abattue » : 5,6 en BIC** → si la CFP n'est pas abattue, on calcule (21,2 + 0,1) − (15,9 + 0,1) = 5,3. Avec la réparation, (21,2 + 0,3) − (15,9 + 0,3) = 5,3. Le 5,6 ne s'obtient qu'en soustrayant 15,9 (sans CFP) de 21,5 (avec CFP de la réparation), ce qui mélange deux bases. Le livrable écrit lui-même « avec ACRE : BIC 16,0 % » en section Calculs, ce qui donne 21,3 − 16,0 = 5,3 → **FAUX**
- Les autres données (taux 2026, versement libératoire, TVA, ACRE, facturation électronique, abattements) ont été vérifiées au tour 1 et n'ont pas changé → OK

## Corrections obligatoires
1. **Option B, ligne « Gain »** : la parenthèse « (5,6 / 6,4 avec la CFP non abattue) » est fausse pour le BIC et ne correspond pas aux taux de la section Calculs (21,3 % contre 16,0 %). Il faut obtenir l'une de ces deux versions :
   - supprimer la parenthèse ;
   - écrire « l'écart reste de 5,3 / 6,4 points, que la CFP soit abattue ou non ».

   Ne rien changer d'autre.

## Suivi des corrections précédentes
- SMIC 9,51 → 9,90 €/h, montants recalculés partout (297 €, 416 / 441 €, 27,7 / 29,4 €/h facturée), seuil d'exclusion à 9,90 €, incertitude sur le 01/01/2027 : faite
- ACRE « environ 5 points » → 5,3 points en BIC, 6,4 en BNC : faite, mais la parenthèse ajoutée contient une erreur (correction 1 ci-dessus)
- Longueur ramenée vers une page et demie : faite
- Mineur, CFP de la réparation à 0,3 % : faite et exacte
- Mineur, micro Pixel existante en activité mixte (203 100 € dont 83 600 € de services, ACRE probablement fermée) : faite et exacte
