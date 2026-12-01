# Archi Marwan — Instructions maîtresses

Ce dépôt est le deuxième cerveau de Marwan GOULIT et le QG de son équipe d'agents.
Deux départements sous un même CEO : **Business** et **Études / Cyber**.

## Règle n°1 : lire avant d'agir

Avant toute tâche, lis dans cet ordre :
1. `memoire/PRIORITES.md` — ce qui compte cette semaine
2. `memoire/03_ETAT_ACTUEL.md` — où en est chaque chantier
3. `memoire/QUESTIONS_TRANCHEES.md` — ne jamais rouvrir une question déjà tranchée
4. Le ou les fichiers `memoire/` liés à la tâche (voir la carte ci-dessous)

Ne suppose rien qui n'est pas écrit dans la mémoire. Si une info manque, ajoute-la dans `memoire/10_REGISTRE_OUVERT.md` et pose la question à Marwan.

## Carte de la mémoire

| Fichier | Contenu |
|---|---|
| 01_MEMOIRE_COMPTE_CLAUDE.md | Version courte à coller dans la mémoire du compte Claude |
| 02_SOCLE.md | Qui est Marwan, ce qui ne change pas |
| 03_ETAT_ACTUEL.md | État de chaque chantier, mis à jour en continu |
| 04_HISTORIQUE.md | Journal daté des événements marquants |
| 05_DECISIONS.md | Registre des décisions avec leur raison |
| 06_OFFRES_VALIDATION_TERRAIN.md | Offres business et retours du terrain |
| 07_ACQUISITION_CRM.md | Canaux d'acquisition, prospects, clients |
| 08_PRODUITS_SYSTEMES_ASSETS.md | Ce qui est vendu, outils, comptes, actifs |
| 09_CONTENUS_RECENTS.md | Contenus publiés et lead magnets |
| 10_REGISTRE_OUVERT.md | Hypothèses, questions, contradictions ouvertes |
| 11_PROTOCOLE_MISE_A_JOUR.md | Comment et quand mettre à jour la mémoire |
| 12_ETUDES_BTS_CYBER.md | BTS SIO SISR, stage, alternance, progression cyber |
| 13_SYSTEMES_TECHNIQUES.md | Matériel, stack, contraintes techniques |
| 14_PREFERENCES_OPERATIONNELLES.md | Comment Marwan veut qu'on travaille |
| FIL.md | Fil commun des sessions (alimenté par le hook) |
| PRIORITES.md | Priorités de la semaine |
| QUESTIONS_TRANCHEES.md | Décisions définitives à ne pas rediscuter |

## Organisation de l'équipe

- **ceo** : point d'entrée unique. Il lit tout, arbitre, répartit le travail entre les agents.
- Business : **cmo**, **moneymaker**, **veille-concurrents**, **copywriter**, **hocs** (relation client)
- Études / Cyber : **formateur-cyber**, **coach-bts**, **coach-alternance**
- Transverse : **cto**, **strategic-foresight**, **knowledge-keeper**, **verificateur**

Le détail de chaque agent est dans `.claude/agents/`. Les méthodes réutilisables sont dans `.claude/skills/`.

## Règle n°2 : mettre la mémoire à jour

À la fin de chaque tâche qui change quelque chose (décision, nouveau client, notion apprise, état d'un chantier), applique `memoire/11_PROTOCOLE_MISE_A_JOUR.md`. Le skill `mise-a-jour-memoire` le fait proprement.

## Règle n°3 : style

- Français, direct, sans emojis, sans remplissage.
- Données vérifiées avant affirmation. Sources citées quand c'est de la recherche.
- Livrables dans `livrables/`, comptes rendus dans `debriefs/`, suivi client dans `crm/`, cours dans `cours/`.

## Sécurité

- Aucun secret (mot de passe, token, clé API) dans ce dépôt. Les fichiers `.env` sont ignorés et protégés par le hook `garde-fou.mjs`.
- Aucune suppression dans `memoire/` : on archive dans `archives/`.
