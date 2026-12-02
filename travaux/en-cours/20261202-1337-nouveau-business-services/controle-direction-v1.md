# Contrôle — direction v1

## Verdict : REFUSÉ

## Notes
| Critère | Note /5 | Commentaire |
|---|---|---|
| Répond à la demande | 4 | Une seule piste (audit, puis Pack Sécurité). Le sort des autres offres est réglé, le lien avec la priorité 5 est explicite (« précise et complète »), le stage est respecté, le test dure 28 jours. |
| Exactitude | 3 | Tous les calculs sont justes et les 3 chiffres clés sont vérifiés. Il reste une affirmation fausse sur la RC Pro (177 €/an ne dépasse pas 205,18 €) et un objectif de CA pris au taux BIC (610 €) alors que tout le livrable calcule en BNC (647 €). |
| Actionnable | 4 | 5 actions datées, avec le temps nécessaire et des jours de semaine exacts. La charge de décembre (2 h 30 d'actions, 6 h maximum) est compatible avec la priorité 1 GLPI. |
| Adapté à Marwan | 5 | Cap cyber, Tanger et Toulouse, stage, bouche-à-oreille : tout est pris en compte. Le cadre tranché est respecté (mené seul, pas de stock, padel écarté). |
| Clarté | 3 | Environ 1 100 mots, soit à peu près 1,5 page pour 1 page demandée. Il y a des redites avec business-v2 (options écartées, détail des frais). |
| Critères du plan | 3 | Les critères GO, ajustement et arrêt se chevauchent et ont des trous, donc on ne peut pas trancher sans ambiguïté le 8 mars. La limite de longueur n'est pas respectée. |

## Vérifications faites
- Les demandes d'aide des entreprises sur Cybermalveillance ont augmenté de 73 % en 2025 → lemondeinformatique.fr (rapport d'activité 2025) → OK
- 39 % des TPE-PME utilisent la MFA et 39 % ont subi un incident (France Num 2026) → entreprises.gouv.fr, baromètre France Num 2026 → OK
- La RC Pro coûte de 177 à 275 €/an (Sollyazar, Hiscox) → reassurez-moi.fr → OK. La source précise aussi qu'AIG (199 €) et AXA Banque (270 €, ou 180 € pour les auto-entrepreneurs) acceptent le paiement mensuel sans frais.
- « Cette somme [177 à 275 €/an] dépasse le net d'une sécurisation à 290 € (205,18 €) » → 177 < 205,18 → FAUX pour le bas de la fourchette. Seul Hiscox (275 €) dépasse.
- Net d'une sécurisation à 290 € : 290 × 0,742 = 215,18, moins F 10 = 205,18 € → OK
- Objectif atteint : 590 × 0,742 = 437,78 ; on retire 20 (F) + 23 (RC Pro) + 30 (prospection), il reste 364,78 ; 364,78 / 28 = 13,03 €/h → OK
- Seulement 2 audits : 300 × 0,742 = 222,60 ; on retire 10 + 30, il reste 182,60 ; 182,60 / 20 = 9,13 €/h → OK (les 20 h sont une hypothèse, présentée comme « environ »)
- Budget : 20 + 10 + 23 = 53 €, sous les 60 € → OK. La RC Pro est en frais fixes, hors F, et les frais directs ne sont pas recomptés : cohérent avec business-v2, pas de double comptage.
- Audit : 26,58 et 32,34 €/h ; sécurisation : 25,65 et 35,36 €/h ; capacité : 17,03 €/h ; total de 4,15 si la note de demande passe à 4 (4,45 − 0,30) → OK, cohérent avec business-v2
- Dates : mer. 9 déc., mer. 16 déc., mar. 22 déc. 2026, sam. 6 févr., lun. 8 févr., dim. 7 mars, lun. 8 mars, dim. 4 avr. 2027 → jours de semaine OK, 28 jours OK
- Objectif « 610 € de CA par mois » contre finance-v3 → 610 € correspond au BIC. En BNC, le taux par défaut, il faut 647 € → incohérent

## Corrections obligatoires
1. **Tableau du verdict du 8 mars** : les critères se chevauchent et ont des trous.
   - « 6 rendez-vous ou plus, mais moins d'1 audit » (ajustement) et « 0 audit payé après 30 contacts » (arrêt) peuvent être vrais en même temps.
   - Avec 3 audits ou plus et 0 sécurisation, aucune ligne ne s'applique (l'ajustement dit « 1 ou 2 »).
   - Une sécurisation signée avec moins de 2 audits (1 audit + 1 Pack, ou un Pack vendu directement) n'est pas classée.
   → Il faut obtenir 3 lignes qui s'excluent et couvrent tous les cas. Par exemple : arrêt = 0 audit **et** moins de 6 rendez-vous ; ajustement = « au moins 1 audit et 0 sécurisation », ou « 0 audit et au moins 6 rendez-vous » ; GO = au moins 1 sécurisation signée, quel que soit le nombre d'audits. Sinon, écrire explicitement un ordre de priorité entre les lignes.
2. **Critère d'arrêt « net mesuré inférieur à 9,90 €/h sur les missions faites »** : il contredit le scénario « 2 audits = 9,13 €/h, c'est accepté ». Tel qu'il est écrit, ce scénario déclenche à la fois un ajustement et un arrêt. → Définir la mesure : formule 1 par mission (Hf + Hn de la mission, sans la prospection du test). Dire aussi que le net/h global du test (13,03 ou 9,13) n'est pas un critère de décision.
3. **Risques, RC Pro payée à l'année** : « les primes (177 à 275 €/an) dépassent le net de 205,18 € » est faux à 177 €. → Écrire que seul le haut de la fourchette (Hiscox, 275 €) dépasse 205,18 €. On peut renforcer la parade : selon reassurez-moi.fr, AIG (199 €/an) et AXA Banque acceptent le paiement mensuel sans frais (à confirmer sur devis).
4. **Ligne GO, « 610 € de CA par mois au minimum »** : 610 € correspond au BIC dans finance-v3, alors que tout le livrable est calculé en BNC. → Mettre 650 € (647 € en BNC), ou « 610 à 650 € » avec le taux indiqué.
5. **Longueur** : environ 1,5 page pour 1 page maximum (critère 11 du plan). → Ramener le livrable à environ 1 page :
   - Options écartées : 2 lignes, en renvoyant à business-v2.
   - Budget : une seule phrase (« 20 € de déplacements + 10 € d'impressions + 23 € de RC Pro si un Pack est signé = 53 € ; frais directs déjà dans F »).
   - Risques : 3 puces maximum. Garder RC Pro, SIRET et débordement ; fusionner la demande surestimée et le SMIC dans une ligne « à revoir au bilan ».
   Ne supprimer aucun chiffre juste qui sert à la décision.

Points non bloquants (pas obligatoires) :
- SIRET : l'immatriculation est prévue le 6 février et le test commence le 8. Une phrase de parade concrète serait utile, par exemple facturer à la livraison (sous 5 jours) ou placer les premiers créneaux d'audit à partir du 15 février. Le délai reste signalé comme non vérifié, ce qui est correct.
- Budget : préciser que la sortie de trésorerie maximale est de 73 € si l'objectif est atteint (53 € + 20 € de F, couverts par le CA).

## Suivi des corrections précédentes
- Sans objet (tour 1).
