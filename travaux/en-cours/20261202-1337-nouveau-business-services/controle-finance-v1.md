# Contrôle — finance v1

## Verdict : REFUSÉ

Livrable solide : taux, plafonds, ACRE, formules et exemple sont justes. Le refus tient à une seule erreur factuelle, mais elle compte : le plancher SMIC utilisé (9,51 €/h) est périmé. Il sert de seuil d'exclusion à toutes les pistes, et business va l'appliquer. Correction rapide.

## Notes
| Critère | Note /5 | Commentaire |
|---|---|---|
| Répond à la demande | 5 | Tout ce que le plan demande est là : statut, taux 2026, plafonds, TVA, ACRE, bourse, rattachement, temps, taux horaire, CA cible, formule. |
| Exactitude | 3 | Taux, plafonds, TVA, ACRE et calculs sont vérifiés et justes. Le SMIC net est faux à la date du jour : 2 revalorisations en 2026 (1er juin, 1er décembre). |
| Actionnable | 5 | 3 questions à poser à Marwan, formule 1 prête pour business, date de création recommandée, actions avant le 1er encaissement. |
| Adapté à Marwan | 4 | Cohérent avec le profil (19 ans, BTS, Tanger, stage). Le cas d'une micro déjà ouverte pour les Pixel (vente de marchandises) n'est pas cité. |
| Clarté | 4 | Bien structuré. Plutôt 2 pages que la page et demie demandée : à resserrer un peu. |
| Critères du plan | 4 | Taux, plafonds et formule sourcés : OK. Hypothèses de temps écrites : OK. Incertitudes fiscales signalées : OK. Le seuil SMIC, qui sert de filtre commun, est à corriger. |

## Vérifications faites
- Cotisations 2026 : BIC services 21,2 %, BNC SSI 25,6 % ; VL 22,9 % et 27,8 % → service-public F36232 (MAJ 01/01/2026) → OK
- BNC 24,6 % en 2025 → historique du taux SSI (depuis le 01/07/2024) → OK
- Plafond services 83 600 € pour 2026 à 2028 (avant : 77 700 €) → service-public A18813 (arrêté du 27/01/2026) → OK
- Franchise de TVA services 37 500 € / 41 250 €, inchangée en 2026, le seuil unique de 25 000 € est abandonné → service-public F21746 (MAJ 01/01/2026) → OK
- ACRE : 25 % d'exonération pour les micro-entreprises créées à partir du 01/07/2026, demande dans les 60 jours, ouverte aux 18-25 ans sans autre condition, jusqu'à la fin du 3e trimestre civil, décret 2026-69 → service-public A18795 et F11677 (vérifiée le 01/07/2026) → OK. Effet sur la CFP non précisé par la source : l'agent l'a bien signalé.
- Taux ACRE : 21,2 × 0,75 = 15,9 ; 25,6 × 0,75 = 19,2 → OK
- **SMIC net 1 443,11 €/mois, soit 9,51 €/h** → service-public A17008, la page même que cite l'agent, plus la presse (letudiant.fr, selectra.info, journaldeleconomie.fr) : 12,02 € brut/h au 01/01, 12,31 € au 01/06 (+2,41 %), 12,51 € au 01/12/2026 (+1,6 %). **Net mensuel au 02/12/2026 : 1 501,94 €, soit 1 501,94 / 151,67 = 9,90 €/h** → **FAUX (périmé)**. L'agent a écrit « revalorisation en cours d'année non vérifiée » : l'incertitude est signalée, elle n'est pas cachée. Mais la vérification était possible sur la source citée.
- Plafond de revenu pour le VL, 29 315 € par part (RFR 2024) : correspond à la limite de la tranche à 11 % du barème appliqué aux revenus 2024 → OK
- Abattements micro-fiscaux : 50 % en BIC services, 34 % en BNC → OK
- Facturation électronique : réception au 01/09/2026, émission par les micro au 01/09/2027 → OK
- Seuils de bourse sur le revenu N-2, et exonération des salaires étudiants qui ne couvre pas les revenus de micro → cohérent avec les sources citées → OK

### Recomptage des calculs
- Formule 1 `Net/h = [P(1−t) − F] / (Hf + Hn)` : juste. Formule 2 `P_min = (N(Hf+Hn) + F) / (1−t)` : c'est bien l'inverse algébrique de la formule 1 → OK
- Audit à 150 € en BNC : 150 × 0,742 = 111,30 ; − 5 = 106,30 ; / 4 = 26,575, soit **26,58 €/h** → OK. En BIC : 150 × 0,787 = 118,05 ; − 5 = 113,05 ; / 4 = **28,26 €/h** → OK
- Cible 15 €/h : 450 + 30 = 480 ; 480 / 0,787 = 609,9 (610) ; 480 / 0,742 = 646,9 (647) ; par heure facturée, 40,7 / 43,1 → OK
- Avec ACRE : 480 / 0,840 = 571,4 (571) ; 480 / 0,806 = 595,5 (596) ; par heure facturée, 38,1 / 39,7 → OK
- Ligne SMIC avec 9,51 : 285,3 + 30 = 315,3 ; / 0,787 = 400,6 ; / 0,742 = 424,9 ; par heure facturée, 26,7 / 28,3. Arithmétique juste, mais **la donnée d'entrée est périmée**.
- Impôt : 11 % × 0,5 = 5,5 % ; 11 % × 0,66 = 7,26 % → OK
- Gain de l'ACRE : 3 250 × 0,064 = 208 € → OK

## Corrections obligatoires
1. **Tableau « Chiffres clés », ligne SMIC, et toutes ses reprises** (Réponse courte, tableau Objectif mensuel, Recommandation d'orientation) : 9,51 €/h est périmé. Il faut le SMIC net en vigueur au 01/12/2026 : 1 501,94 €/mois, soit 9,90 €/h (source A17008, avec la date). Ligne plancher recalculée : net visé 297 € ; CA BIC 327 / 0,787 = **416 €** ; CA BNC 327 / 0,742 = **441 €** ; par heure facturée, **27,7 / 29,4 €**. Seuil d'exclusion : « moins de 9,90 €/h net, la piste est écartée ». Ajouter une ligne pour dire qu'une revalorisation au 01/01/2027 est possible et que business doit utiliser la valeur du jour.
2. **Option B, « environ 5 points de cotisations économisés »** : c'est faux en BNC (25,6 − 19,2 = 6,4 points ; 5,3 points en BIC). Écrire « 5,3 points en BIC, 6,4 en BNC », ce qui colle avec le calcul de 208 € qui suit.
3. **Longueur** : le plan demande 1 page et demie maximum. Resserrer, par exemple en fusionnant « Recommandation d'orientation » et « Actions concrètes », et en raccourcissant l'option C à une ligne.

Points mineurs, non bloquants, à intégrer si c'est simple :
- La CFP de la réparation, activité artisanale, est de 0,3 % et pas de 0,1 % : le préciser dans le paragraphe BIC/BNC.
- Points à vérifier : ajouter que, si une micro existe déjà pour l'achat-revente de Pixel (ventes à 12,3 %), l'activité de service s'y ajoute en activité mixte (plafond global de 203 100 €, dont 83 600 € de services) et que l'ACRE n'est alors probablement plus ouverte.

## Suivi des corrections précédentes
- Sans objet (tour 1).
