# Contrôle — business v2

## Verdict : REFUSÉ

Difficulté 4, tour 1. Aucune erreur de calcul, hypothèses bien signalées. Le refus porte sur un budget non détaillé, des coûts fixes absents de la marge, une incohérence sur la RC pro et deux formulations qui dépassent les sources.

## Notes
| Critère | Note /5 | Commentaire |
|---|---|---|
| 1. Répond à la demande | 3 | Fiches, choix, packs et répartition présents. Le budget de départ (limite 1000 €) n'est pas détaillé. Les coûts fixes du QG sont absents. |
| 2. Exactitude | 3 | Taux, plafonds, ACRE, Kolonell et calculs confirmés. Deux formulations dépassent les sources (voir corrections 3 et 4). |
| 3. Actionnable | 4 | Actions claires. Le test à 10 commerces est concret. |
| 4. Adapté à Marwan | 4 | 15 h/sem respectées, statut micro, Toulouse. La question sur l'alternance est pertinente. |
| 5. Clarté | 4 | Structure nette. Un peu dense, mais lisible. |
| 6. Critères du plan | 3 | « Budget de lancement <= 1000 € détaillé » non coché. « Marge cohérente avec les coûts affichés » : coûts fixes manquants. Les autres cases sont cochables. |

## Vérifications faites
- Cotisations 2026 : BIC 21,2 %, BNC 25,6 %, Cipav 23,2 %, mise à jour au 01/01/2026 → service-public F36232 (page lue) → OK
- Franchise TVA services 37 500 €, tolérance 41 250 €, mention « TVA non applicable - art. 293 B du CGI » → service-public F21746 (page lue) → OK. La mention 293 B n'est donc pas « non vérifiée » : business, veille et juridique peuvent lever cette réserve.
- ACRE : exonération de 50 % à 25 % pour les micro-entreprises créées à partir du 01/07/2026, demande au plus tard le 60e jour, décret 2026-69 → service-public A18795 (page lue) → OK. Business a raison de ne pas l'intégrer à la marge.
- Kolonell Toulouse : 800-1 200 € HT (simple), 1 500-2 500 € HT (complet), 400-1 200 €/mois de suivi → page lue → OK. Livrable 20-40 pages avec plan 90 jours : OK.
- Calculs de marge, tous recalculés : Flash 190 → 48,64 → 131,36 (69 %) → 88 €/h OK. Standard 390 → 99,84 → 280,16 (71,8 %) → 93 €/h OK. Complet 690 → 176,64 → 503,36 (73 %) → 84 €/h OK. Cyber 275,16 (70,6 %) → 55 €/h OK. Automatisation 176 (70 %) → 29 €/h OK.
- Art. 323-1 du code pénal, 3 ans et 100 000 € → repris de juridique, lien Légifrance lu par juridique → OK (non revérifié en ligne par moi).
- ComeUp et Codeur n8n : repris de veille (pages consultées par veille) → non revérifiés par moi.
- « Un schéma de packs identique existe chez Kolonell » → page Kolonell → FAUX. Kolonell propose simple / complet / suivi mensuel / audit + 3 mois d'implémentation, ce qui n'est pas le schéma Flash / Standard / Complet.
- « RC pro obligatoire en pratique » (fiche 2) → juridique-v1 : « non obligatoire, recommandée » → INCOHÉRENT avec le livrable source.

## Corrections obligatoires (si REFUSÉ)
1. Budget de lancement (section « Test rapide », « Coûts ») : « moins de 100 € hors RC pro » n'est pas un budget détaillé. → Un tableau poste par poste, avec total et marge sous les 1000 € : RC pro (fourchette hypothèse, devis à obtenir), page d'offre, impression, déplacements, outils, abonnement IA. Chaque ligne est marquée « hypothèse » ou accompagnée d'une source.
2. Coûts fixes absents de la marge : l'abonnement IA du QG est « supposé déjà payé, non chiffré », et la RC pro est exclue du calcul. Or le QG produit l'essentiel du travail, et ce coût est le premier poste réel. → Chiffrer l'abonnement Claude utilisé avec source (page de tarifs Anthropic, datée), ou marquer le montant « hypothèse à confirmer par Marwan ». Ajouter une ligne de seuil de rentabilité : combien d'audits Standard par mois pour couvrir abonnement + RC pro. Préciser que le « % de marge » est avant coûts fixes.
3. Pack Complet (correctifs guidés sur le site du client) : seule l'option cyber est conditionnée à la RC pro. Juridique recommande la RC pro avant toute intervention sur les outils d'un client. Le choix final affirme aussi « sans assurance obligatoire ». → Conditionner la vente du Complet (correctifs guidés) à l'obtention de la RC pro, ou limiter le Complet aux consignes sans intervention directe tant qu'il n'y a pas d'assurance. Reformuler l'argument 1 du choix final en « assurance recommandée, non obligatoire ».
4. Deux affirmations qui dépassent les sources :
   - Choix final, argument 4 et fiche : « schéma de packs identique chez Kolonell » → « structure par paliers (simple / complet / suivi) comparable ».
   - Fiche 2, coûts : « RC pro obligatoire en pratique » → « recommandée avant le premier audit payant (juridique-v1) ».
5. Réserves déjà levables : la mention « art. 293 B » est marquée « source non vérifiée, 404 » (fiche 1 et offre), alors que F21746 la confirme. → Retirer la réserve et citer F21746 (consultée le 02/12/2026). Cela réduit la liste des incertitudes.

## Suivi des corrections précédentes
- Aucun contrôle antérieur de business-v1 n'existe dans le dossier. Les consignes de veille et de juridique ont été appliquées : calcul à 25,6 % sans ACRE, prix étiquetés « hypothèse », cyber en option après RC pro, question sur l'alternance posée : faites.
