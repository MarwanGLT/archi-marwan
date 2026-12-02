# Plan — 20261202-1146-pixel-graphene-toulouse

## Objectif
Marwan aura une décision go / no go argumentée (prix marché, marge, offre, 2 idées de stories Snap) sur la revente de Pixel 9 sous GrapheneOS à Toulouse, en livrables de 10 lignes max chacun.

## Étapes
| # | Agent | Tâche | Livrable | Dépend de | Parallèle |
|---|---|---|---|---|---|
| 1a | veille | Relever les prix actuels du Pixel 9 (neuf et occasion, 128 Go et 256 Go si possible) sur Leboncoin, Back Market, Amazon, Google Store. Signaler l'offre GrapheneOS existante à Toulouse s'il y en a. | `veille-v1.md` : 10 lignes max, prix achat occasion / revente / neuf avec source et date | - | Oui (avec 1b, 1c) |
| 1b | finance | Estimer la marge nette par téléphone : prix d'achat occasion, coûts (temps d'installation GrapheneOS, accessoires, frais de plateforme, déplacement), prix de revente. Hypothèses explicites. Mentionner le seuil micro-entreprise / déclaration si pertinent. | `finance-v1.md` : 10 lignes max, calcul chiffré marge brute et nette par unité + hypothèses | - (prend ses propres hypothèses de prix, recoupées ensuite par business) | Oui (avec 1a, 1c) |
| 1c | youtube | Trouver 1 seule vidéo récente pertinente (revente Pixel GrapheneOS, ou intérêt du marché pour GrapheneOS), extraire la transcription, résumer les enseignements utiles. | `youtube-v1.md` : 10 lignes max, titre + chaîne + URL + date, 3-5 enseignements actionnables | - | Oui (avec 1a, 1b) |
| 2 | business | Synthétiser 1a/1b/1c en offre concrète : cible (profils vie privée, Toulouse), prix de vente recommandé, ce qui est inclus (installation, garantie, prise en main), canal de vente, volume mensuel réaliste. | `business-v1.md` : 10 lignes max | veille-v1, finance-v1, youtube-v1 (versions validées) | Non |
| 3 | growth | Proposer 2 idées de stories Snapchat pour vendre l'offre business. | `growth-v1.md` : 10 lignes max, 2 idées avec accroche, contenu visuel, appel à l'action | business-v1 (validé) | Non |
| 4 | direction | Trancher go / no go à partir de tous les livrables, avec 2-3 raisons et la première action à faire si go (ou la condition pour revoir si no go). | `direction-v1.md` : 10 lignes max, décision en première ligne | tous les livrables validés | Non |

Boucle contrôleur : après chaque livrable, 2 tours maximum pour ce test (au lieu de 5). Au 2e refus, continuer le pipeline avec la dernière version et signaler le point bloquant au CEO et à Marwan.

## Critères de réussite

Généraux
- [ ] Chaque livrable fait 10 lignes ou moins, en français, sans emojis ni remplissage.
- [ ] Les chiffres sont sourcés (veille, youtube) ou présentés comme hypothèses (finance, business).

veille
- [ ] Au moins 3 prix chiffrés (occasion achat, occasion revente, neuf) avec source nommée.
- [ ] Date du relevé ou indication de fraîcheur des prix.
- [ ] Mention de la concurrence GrapheneOS (présente ou absente) localement ou en ligne.

finance
- [ ] Calcul explicite : prix de revente - prix d'achat - coûts = marge nette par unité, en euros.
- [ ] Hypothèses listées (dont temps passé valorisé ou non).
- [ ] Un point fiscal/statut en une ligne (déclaration des revenus d'achat-revente).

youtube
- [ ] Exactement 1 vidéo, avec titre, chaîne et URL vérifiables.
- [ ] Enseignements tirés de la transcription, pas seulement du titre.
- [ ] Lien explicite entre la vidéo et la question de rentabilité.

business
- [ ] Prix de vente recommandé chiffré et cohérent avec veille et finance (écart justifié sinon).
- [ ] Cible et canal de vente précis (Toulouse, plateformes ou bouche-à-oreille).
- [ ] Volume mensuel réaliste et profit mensuel estimé qui en découle.

growth
- [ ] Exactement 2 idées de stories Snap.
- [ ] Chacune a une accroche, un contenu visuel décrit et un appel à l'action.
- [ ] Cohérentes avec l'offre et le prix de business.

direction
- [ ] Décision GO ou NO GO claire en première ligne.
- [ ] 2-3 raisons appuyées sur les chiffres des autres livrables.
- [ ] Une prochaine action concrète (si go) ou une condition de réévaluation (si no go).

## Pôle d'archivage
business

## Points d'attention
- Simulation de test : la priorité est que le pipeline tourne entièrement, pas la profondeur d'analyse.
- Finance tourne en parallèle de veille : elle prend ses propres hypothèses de prix ; business doit signaler et arbitrer un éventuel écart entre les deux.
- Hypothèse : Pixel 9 standard (pas Pro/Pro XL) sauf si veille juge un autre modèle plus pertinent ; capacité 128 Go par défaut.
- Youtube : si l'outil de transcription échoue, l'agent le signale et le contrôleur refuse ; au 2e tour, poursuivre avec la mention de la limite.
- Aucune information bloquante.
