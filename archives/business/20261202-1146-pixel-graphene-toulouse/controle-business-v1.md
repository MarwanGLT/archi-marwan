# Contrôle — business v1

## Verdict : REFUSÉ

## Notes
| Critère | Note /5 | Commentaire |
|---|---|---|
| Répond à la demande | 5 | Cible, prix, ce qui est inclus, canal, volume, profit, juridique et test rapide : tout ce que le plan demande. |
| Exactitude | 3 | Tous les calculs sont justes, le taux de 12,3 % et la présomption de 12 mois sont exacts. Mais une limite produit est affirmée comme absolue alors qu'elle est fausse : « pas de RCS » (ligne 6). Ce texte va être remis par écrit au client. |
| Actionnable | 5 | Le test d'un téléphone est chiffré : achat à 275 € maximum, mise en vente à 429 €, 14 jours, budget 300 €, critère de réussite à 400 €. |
| Adapté à Marwan | 5 | Correspond exactement à son activité d'achat-revente de Pixel GrapheneOS. Statut micro-entreprise pris en compte. |
| Clarté | 4 | 10 lignes, titre compris. Les lignes sont denses mais on trouve vite l'information. |
| Critères du plan | 4 | Prix de 429 € chiffré et cohérent : il reste sous Boulanger (remarque 1 du contrôle veille) et l'écart avec finance est arbitré. Cible et canal précis. Volume et profit mensuel chiffrés. Le volume de 4 par mois reste une hypothèse non vérifiée, ce que le livrable signale. Critères communs respectés. |

## Vérifications faites
- Calculs → recalcul manuel → OK : 429 - 275 = 154 ; 12,3 % x 429 = 52,77 ; 154 - 52,77 - 25 = 76,23 ; 76,23 - 18 = 58,23 ; 275 / 76,23 = 3,6 ; 5 % x 275 = 13,75 ; 76,23 - 13,75 = 62,48 ; 4 x 62,48 = 249,92 ; 4 x (62,48 - 18) = 177,92.
- Les 25 € de frais correspondent bien aux 15 € + 10 € de finance-v1 → OK.
- Cotisations micro BIC vente de 12,3 % → economie.gouv.fr / service-public.gouv.fr (vérifié au contrôle finance) → OK.
- Garantie légale de conformité, présomption de 12 mois sur un bien d'occasion vendu par un pro (art. L217-7) → economie.gouv.fr (objets d'occasion et reconditionnés) → OK.
- GrapheneOS associé au narcotrafic, départ de France en 11/2025 → igen.fr (vérifié au contrôle veille) → OK.
- « Pas de RCS » → forum GrapheneOS, fil « Using RCS with Google Messages on GrapheneOS » (discuss.grapheneos.org/d/1353) : le RCS fonctionne avec Google Messages et Google Play en bac à sable (sandboxed), mais de façon instable selon l'opérateur et les permissions → FAUX en tant qu'affirmation absolue.
- Cohérence avec youtube-v2 (VALIDÉ) : les 3 préconfigurations, l'avis jaune et l'absence de déverrouillage facial sont repris correctement → OK.

## Corrections obligatoires
1. Ligne 6, « pas de RCS » : l'affirmation est fausse telle qu'elle est écrite. Remplacer par « RCS non garanti (possible avec Google Messages et Play en bac à sable, mais instable) », ou une formule équivalente. Cette précision compte surtout pour la formule « applis classiques via Aurora ».

## Remarques non bloquantes (pas de nouvelle version exigée pour elles)
- Le risque de 5 % ne compte que la perte à l'achat. Un retour sous garantie après la vente n'est pas chiffré, mais la réserve d'un téléphone le couvre en partie.
- Back Market propose du reconditionné à partir de 242 € selon l'état. 429 € tient pour un état « bon », à vérifier au moment du test.

## Suivi des corrections précédentes
- Premier contrôle de business. Remarques transmises par les autres contrôles :
  - Veille, remarque 1 (prix de 430 € maximum sous Boulanger) : faite (429 €).
  - Finance, remarque 1 (recalculer la marge avec les prix de veille) : faite (achat 275 €, revente 429 €, net 76,23 €).
  - Finance, remarque 2 (calcul explicite du risque) : faite (275 / 76,23 = 3,6 ventes).
