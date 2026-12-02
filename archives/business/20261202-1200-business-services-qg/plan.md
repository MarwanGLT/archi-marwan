# Plan — 20261202-1200-business-services-qg

## Objectif
Marwan aura un dossier unique : 10 idées de services notées, 3 fiches comparées, un choix final argumenté, et pour ce choix l'offre (packs, prix), la répartition QG/Marwan, le plan d'acquisition des 10 premiers clients, les textes de vente et un plan jour par jour sur 30 jours.

## Étapes
| # | Agent | Tâche | Livrable | Dépend de | Parallèle |
|---|---|---|---|---|---|
| 1 | business | Générer 10 idées de services (entreprises, associations, particuliers) réalisables surtout par les agents, adaptées aux contraintes (15 h/sem, 1000 €, Toulouse ou distance, micro-entreprise, 1er client < 30 j). Tableau des 10 avec score /5 : demande réelle, marge, rapidité de lancement, part réalisable par les agents, concurrence (1 ligne de justification par score). Présélection des 3 meilleures avec total. Les idées doivent tenir compte du profil (SISR, cyber, audits de sites déjà faits, réparation, snack). | `business-v1.md` (1 page max) | profil.md | Non (en premier) |
| 2a | veille | Pour les 3 idées retenues : prix pratiqués par la concurrence (3 à 5 références chacune, avec URL et date de consultation), signaux de demande réelle (sources datées). Ajouter les taux de cotisations micro-entreprise (activité de services BIC/BNC), plafonds de CA et franchise TVA en vigueur, avec source URSSAF/service-public datée. | `veille-v1.md` (1 page max, tableau) | 1 | Oui avec 2b |
| 2b | juridique | Pour les 3 idées : obligations légales (déclaration micro-entreprise/CFE/ACRE, assurance RC pro, mentions légales, CGV, RGPD, règles spécifiques cyber/audit : autorisation écrite préalable du client, démarchage, éventuelle réglementation de la profession), compatibilité avec le statut étudiant/alternance si pertinent. Sources officielles datées. | `juridique-v1.md` (1 page max) | 1 | Oui avec 2a |
| 3 | business | Fiches détaillées des 3 (cibles, problème réglé, agents mobilisés et rôle, prix concurrence repris de veille, prix proposé, coûts, marge estimée, obligations reprises de juridique). Choix final argumenté. Offre complète du choix : packs et prix, qui fait quoi (agents), part de Marwan en heures, hypothèses signalées. Chiffres de coûts/marge calculés avec les taux sourcés par veille. | `business-v2.md` (2 pages max) | 2a, 2b | Non |
| 4 | growth | Pour le service choisi : plan d'acquisition des 10 premiers clients (canaux, volumes, hypothèses de conversion marquées comme hypothèses), textes de vente prêts à l'emploi (annonce, message de prospection, mail, post, page d'offre courte), plan d'action jour par jour sur 30 jours compatible 15 h/sem. | `growth-v1.md` (2 pages max) | 3 | Non |

Note : `finance` n'est pas lancé (économie de tokens) ; les calculs de marge sont faits par `business` sur des taux sourcés par `veille`. Si le contrôleur juge le calcul fragile, ajouter `finance` en relecture des coûts et marges.

## Critères de réussite
- [ ] 10 idées distinctes, chacune notée /5 sur les 5 critères avec justification, puis 3 présélectionnées.
- [ ] Chaque fiche des 3 contient : cibles, problème, agents et rôles, prix concurrents, prix proposé, coûts, marge, obligations légales.
- [ ] Chaque prix concurrent a une source (URL) et une date de consultation ; tout chiffre sans source est étiqueté « hypothèse ».
- [ ] Taux micro-entreprise, plafonds et TVA cités avec source officielle datée.
- [ ] Marge recalculée correctement (cotisations incluses), cohérente avec les prix et coûts affichés.
- [ ] Choix final argumenté contre les 2 autres, avec les risques.
- [ ] Offre : packs et prix précis, répartition agents/Marwan, heures de Marwan par pack et totales compatibles avec 15 h/sem.
- [ ] Budget de lancement <= 1000 € détaillé ; premier client payant plausible en moins de 30 jours.
- [ ] Plan d'acquisition des 10 premiers clients chiffré, avec hypothèses explicites, sans promesse de revenus injustifiée.
- [ ] Textes de vente prêts à l'emploi, sans promesse mensongère, conformes au juridique (mentions, autorisation écrite pour la cyber/audit).
- [ ] Plan jour par jour couvrant J1 à J30, chaque jour avec une action concrète et un temps estimé.
- [ ] Rien d'illégal ; aucune promesse de revenus non justifiée ; pas d'emojis.

## Difficulté
4

## Pôle d'archivage
business

## Points d'attention
- Aucun point BLOQUANT : la demande est suffisamment précise.
- `bureau/classement.md` est absent : choix des agents fait sur les compétences.
- Hypothèses : Marwan est étudiant en BTS SIO (statut étudiant/alternance à vérifier par juridique), peut démarcher à Toulouse et à distance.
- Risque cyber/audit : toute prestation d'audit sur un système tiers exige une autorisation écrite ; le texte de vente ne doit pas promettre une « sécurité garantie ».
- Risque de fausse précision sur la demande : veille doit distinguer faits sourcés et estimations.
- Capacité réelle de Marwan : 15 h/sem, dont une part pour BTS, snack et ses autres activités ; la part « Marwan » doit rester réaliste (relecture, vente, livraison au client).
- Les agents ne peuvent pas démarcher ni signer à la place de Marwan : l'étape commerciale lui revient.
- Garder les livrables courts (1 à 2 pages) ; le livrable final détaillé sera assemblé par le CEO.
