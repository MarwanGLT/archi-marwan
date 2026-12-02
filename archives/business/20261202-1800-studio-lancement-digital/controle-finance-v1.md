# Contrôle — finance v1

## Verdict : VALIDÉ

Difficulté 3, tour 1 sur 2. Deux réserves mineures non bloquantes sont à traiter par le CEO dans le livrable final (voir en bas).

## Notes
| Critère | Note /5 | Commentaire |
|---|---|---|
| 1. Répond à la demande | 4 | Prix, coût, marge en € et en %, taux horaire et seuil sont donnés pour les 3 packs. Les options, la maintenance et la sensibilité Pro/Max sont en plus. Le livrable dépasse la page demandée (environ 1,3 page). |
| 2. Exactitude | 4 | Tous les calculs sont recomputables et justes (voir plus bas). Le taux de 25,6 % et les prix Claude sont confirmés. Une formulation exagérée sur le seuil : « un seul projet par trimestre couvre largement les outils » est fausse pour Essentiel avec IA Max. |
| 3. Actionnable | 4 | Orientation claire : option A pour les 3 premiers projets, puis monter selon la conversion du test des 10 commerces. Exemple de revenu cible chiffré. Les heures et le prix de maintenance restent à tester. |
| 4. Adapté à Marwan | 4 | Étudiant BTS SIO, micro-BNC, abonnement Claude inconnu avec deux scénarios, RC pro à devis. Pas de revenu cible fixé. |
| 5. Clarté | 4 | Tableaux nets et hypothèses étiquetées. Dense, avec la section options un peu en trop. |
| 6. Critères du plan | 5 | Voir la liste ci-dessous : tous les points sont cochables. |

## Vérifications faites
- Cotisations micro-BNC 25,6 % du CA → service-public F36232, lu aujourd'hui, « 25,6 % du chiffre d'affaires » pour les activités libérales non réglementées, valable 2026-2027 (27,8 % avec versement libératoire, non utilisé ici) → OK
- Abonnement Claude : Pro 20 $/mois ou 17 $/mois en annuel (200 $ d'avance), Max 100 $/mois, hors taxes applicables → claude.com/pricing, lu aujourd'hui → OK. La conversion en euros (20 € et 100 €) est étiquetée hypothèse.
- Packs repris à l'identique de business-v1 : 1 page / 5 pages / 8 pages, tarif maintenance séparé. Les heures 7 / 13,5 / 20 correspondent à la somme des lignes du tableau Marwan (2+1+0,5+1+1+1+0,5 = 7 ; 3+2+1+3+2+2+0,5 = 13,5 ; 4+3+1+5+3+3+1 = 20) → OK
- Recalcul des cotisations : 490 x 0,256 = 125,44 ; 1 190 x 0,256 = 304,64 ; 1 790 x 0,256 = 458,24 → OK
- Recalcul du net : 364,56 ; 885,36 ; 1 331,76 → OK
- Recalcul de la marge : 259,56 (53,0 %), 682,86 (57,4 %), 1 031,76 (57,6 %) → OK
- Taux horaire : 52,08 ; 65,58 ; 66,59 €/h. Variante Pro avec 2 h de pilotage en plus : 885,36 / 15,5 = 57,1 → OK
- Seuil : 40 / 0,744 = 53,8 et 120 / 0,744 = 161,3. Projets nets : Pro 0,11 / 0,05 / 0,03 et Max 0,33 / 0,14 / 0,09. Avec temps valorisé : 0,15 / 0,06 / 0,04 et 0,46 / 0,18 / 0,12 → OK
- Exemple 3 Pro par mois : 3 570 € de CA, 2 656 € net, 2 616 € après 40 € de fixes, 42 840 € par an, au-dessus de 37 500 € → OK
- Écart Max moins Pro : 80 € = 0,22 projet Essentiel net, soit environ 1,2 h à 66 € → OK
- Maintenance : 39 x 0,744 = 29,02 €, 49 x 0,744 = 36,46 € → OK
- Plafonds : 83 600 / 1 190 = 70,3 ; 37 500 / 1 190 = 31,5 (soit 2,6 par mois) ; 1 190 x 1,2 = 1 428 € → OK
- Option B : 1 500 x 0,744 = 1 116 ; 1 116 / 13,5 = 82,7 €/h → OK
- Prix concurrents (Fonseque 800 / 1 500 / 2 500 € HT, maintenance 60 € HT par mois ; Occi-Web 390 à 1 200 € puis 39 à 140 € par mois ; plateformes 15 à 50 €) : repris fidèlement de veille-v2, lus le 02/12/2026, non revérifiés par moi → OK (cohérent)
- Franchise TVA 37 500 € avec tolérance 41 250 € et mention 293 B ; CFE exonérée la première année : repris de juridique-v2 (marqué VÉRIFIÉ) → OK (cohérent). Le plafond 83 600 € est repris de l'archive et signalé « non relu » : pas de contradiction trouvée.
- Limites juridiques : aucune promesse de résultat, maintenance renvoyée à la validation juridique, aucun faux client → OK
- Critères du plan : prix « hypothèse à tester » (en tête et dans le tableau), calculs recomputables, coûts inconnus (RC pro, abonnement IA) étiquetés, plafond et franchise rappelés, sensibilité Pro/Max présente, position prix par rapport à veille présente → cochables.

## Corrections obligatoires (si REFUSÉ)
Aucune. Deux réserves non bloquantes à corriger dans le livrable final (le CEO les applique, pas de nouveau tour) :
1. Phrase du seuil « un seul projet par trimestre couvre largement les outils » : pour Essentiel avec IA Max, 0,33 projet par mois net, soit exactement 1 par trimestre, ce qui couvre juste les coûts. À reformuler en « un projet par trimestre couvre les outils, avec peu de marge dans le scénario IA Max ». Le chiffre à reprendre, c'est le tableau, pas cette phrase.
2. Longueur : la page finale ne doit garder que le tableau des 3 packs (prix, marge, taux horaire), le seuil et les limites. La section Options peut être réduite à la ligne d'orientation (option A, puis monter).

## Suivi des corrections précédentes
- Première version : aucune correction précédente.

VERDICT: VALIDÉ
NOTE_JSON: {"agent":"finance","tour":1,"scores":[4,4,4,4,4,5],"verdict":"VALIDÉ","erreur_factuelle":false,"incertitude_cachee":false,"difficulte":3,"fichier":"travaux/en-cours/20261202-1800-studio-lancement-digital/finance-v1.md","erreurs":["formulation exagérée « largement » sur le seuil Essentiel avec IA Max (mineur)","dépasse une page"]}
