# Contrôle — growth v2

## Verdict : REFUSÉ

Dernier tour autorisé. Les 8 corrections de la v1 sont faites et les calculs sont justes. Il reste 3 défauts précis, rapides à corriger, qui touchent des textes "prêts à l'emploi" et un chiffre contredit par business-v3.

## Notes
| Critère | Note /5 | Commentaire |
|---|---|---|
| 1. Répond à la demande | 4 | Plan des 10 clients par canal (trajectoire J31-J120), textes A à F, calendrier J1-J31 complet. |
| 2. Exactitude | 3 | Calendrier, heures, entonnoir et trajectoire sont justes. Deux défauts : la mention "EI" manque dans les textes A et E (juridique-v2, F37370). Le coût de lancement "moins de 50 € hors RC pro" est contredit par business-v3 (75 €), alors que business-v3 demandait l'alignement (action 6). |
| 3. Actionnable | 4 | Jour par jour, dates réelles, conditions de paiement, dernier jour de signature (28/12 pour un Flash livré, 30/12 pour un encaissement). |
| 4. Adapté à Marwan | 4 | Respecte le plafond de 13 h/sem (sous les 15 h), visites compatibles avec BTS et snack, audit passif. |
| 5. Clarté | 4 | Le document dépasse les 2 pages du plan, ce que la v2 admet. Il est lisible et les tableaux sont utiles. Pas bloquant. |
| 6. Critères du plan | 3 | Critère "textes conformes au juridique (mentions)" non cochable tant que "EI" manque. Critère "budget détaillé" et cohérence avec business-v3 : non cochable tant que 50 € et 75 € coexistent. Les autres cases sont cochables. |

## Vérifications faites
- Calendrier : J1 = jeudi 03/12/2026 ; J23 = vendredi 25/12 ; J29 = jeudi 31/12 ; J30 = vendredi 01/01/2027 ; J31 = samedi 02/01 ; tous les jours de repos (dimanches J4, J11, J18, J25) → calcul de calendrier → OK.
- Heures : S1 9,5 ; S2 13 ; S3 12,25 ; S4 9,75 ; S5 2 → recomptées ligne à ligne → OK.
- Volumes : mails 10+8+7 = 25 ; visites 5+5+5 = 15 ; réseau 5+5 = 10 ; associations 3 ; total 53. Le nombre de mini-constats planifiés (8+8+4, 8+8, 7) couvre les mails, visites et associations → OK.
- Entonnoir : 15 % x 50 % x 30 % = 2,25 % ; 10 / 0,0225 = 444 ; chaud 4,5 % donne 222 ; 43 x 2,25 % + 10 x 4,5 % = 1,42 ; probabilité d'au moins 1 vente = 1 - 0,9775^43 x 0,955^10 = 76 % → OK.
- Trajectoire : 2,25 + 3,26 + 1,69 + 0,34 = 7,5 ; 285 contacts ; 2,65 % ; 10 / 285 = 3,5 % ; environ 378 contacts, soit J155 environ → OK.
- Google interdit toute incitation en échange d'avis (paiement, réduction, bien ou service gratuit) → https://support.google.com/business/answer/14114287 (résultats de recherche du 02/12/2026) → OK.
- L221-3 : droit de rétractation de 14 jours pour un professionnel de 5 salariés ou moins, contrat hors établissement, hors de son activité principale → DGCCRF https://www.economie.gouv.fr/dgccrf/les-fiches-pratiques/petits-professionnels-vous-avez-14-jours-pour-vous-retracter-en-cas-de-contrat-conclu-hors-etablissement → OK. La mention "non vérifié" du livrable était trop prudente, sans faute. Le flux prévu (carte laissée en visite, devis puis signature à distance) limite le risque.
- Mention "EI" ou "Entrepreneur individuel" avec nom, adresse et SIREN sur devis, factures et correspondance commerciale → juridique-v2 (F37370) et résultats de recherche (Bpifrance Création, Legalstart) → le livrable ne l'applique pas : FAUX (voir correction 1).
- Mention "TVA non applicable, art. 293 B du CGI" → déjà vérifiée en v1 et en business-v3 (F21746) → OK.
- Coût de lancement : growth annonce moins de 50 € hors RC pro. Ses propres lignes donnent déjà cartes 30 € + déplacements pour les visites, et business-v3 chiffre 75 € (domaine 15, impression 40, déplacements 20) → incohérent.

## Corrections obligatoires (si REFUSÉ)
1. Textes A et E (signature et pied de page) : "Marwan [Nom], [SIREN]" et "[Nom], [SIREN]" n'ont pas la mention "EI" exigée par juridique-v2 (F37370) sur les documents commerciaux → écrire "Marwan [Nom], EI (Entrepreneur individuel), SIREN [SIREN], [adresse]" dans A, la page d'offre E et les devis ; ajouter l'adresse dans A et E.
2. Indicateurs, ligne "Coût de lancement" (et ligne "Verrous" si elle y renvoie) : "moins de 50 € hors RC pro" contredit business-v3 → remplacer par "75 € hors RC pro (domaine 15, impression 40, déplacements 20 : hypothèses)", et mettre cartes ~30 € à 40 € dans le calendrier J12 pour être cohérent.
3. Page d'offre E, ligne Complet : le Complet est proposé sans condition, alors que business-v3 ne le vend qu'après obtention de la RC pro (sinon limité à des consignes écrites) → ajouter dans E et dans le calendrier (J5 : 3 devis RC pro) la règle "Complet proposé seulement une fois la RC pro obtenue ; avant, Flash et Standard".

## Suivi des corrections précédentes
- 1. Calendrier recalé sur les vraies dates, J23 Noël, bilan au 02/01 : faite.
- 2. Volumes alignés sur un seul total (53) : faite.
- 3. Entonnoir 2,25 % / 444, cellule "270" supprimée, hypothèse chaud à tester : faite.
- 4. Heures recalculées, plafond respecté : faite.
- 5. Conditions de paiement Flash et acompte, devis sous 24 h, dernier jour de signature : faite.
- 6. Trajectoire J31-J120 par canal : faite.
- 7. Texte C sans demande d'avis : faite.
- 8. Longueur réduite à 2 pages : pas faite (le livrable reste à environ 3 pages, justifié par les tableaux jour par jour). Non bloquant.
