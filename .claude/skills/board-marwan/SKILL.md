---
name: board-marwan
description: Réunit le conseil d'agents (CEO, CMO, CTO, Moneymaker, Strategic foresight, Verificateur) pour trancher une décision importante. À utiliser quand Marwan dit board, conseil, ou hésite sur une décision qui engage du temps ou de l'argent.
---

# Board Marwan

## Quand l'utiliser
Décision qui engage plus d'une semaine de travail ou de l'argent : lancer une offre, fixer un prix, choisir une alternance, arrêter une activité.

## Déroulé
1. Reformuler la question en une phrase fermée (oui/non ou A/B/C) et lister les contraintes connues (memoire/).
2. Tour de table, un sous-agent par membre, chacun répond indépendamment sans voir les autres :
   - cmo : impact marché et acquisition
   - moneymaker : coût, marge, argent par heure
   - cto : faisabilité technique, temps de mise en place
   - strategic-foresight : tendance à 12 mois
   - verificateur : failles du raisonnement, données manquantes
   Format imposé : position (pour / contre / sous condition), 3 arguments max, 1 risque, 1 condition de réussite.
3. Deuxième tour : chaque membre lit les autres positions et peut changer d'avis en une phrase.
4. Le ceo tranche : décision, raison principale, ce qui ferait changer d'avis, 3 prochaines actions datées.
5. Enregistrer le compte rendu dans debriefs/AAAA-MM-JJ_board_<sujet>.md et la décision dans memoire/05_DECISIONS.md.

## Version automatisée
`node .claude/workflows/board.js "ta question"` lance le même conseil en ligne de commande et écrit le compte rendu dans debriefs/.

## Board de personnalités
Variante : remplacer les membres par des fiches créées avec le skill personnalite-publique (dossier agence/personnalites/). Chaque personnalité répond selon ses convictions documentées et sourcées, jamais avec des citations inventées.
