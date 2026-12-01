# Archi Marwan

Deuxième cerveau et équipe d'agents Claude Code de Marwan GOULIT.
Construit sur le modèle Archi IA : mémoire en fichiers .md, un agent CEO branché sur toute la mémoire, des agents spécialisés, des skills faits sur mesure, des hooks et un workflow de board.

## Installation (une fois)

1. Installer Node.js 18+ et Claude Code.
2. Cloner le dépôt :
   ```
   git clone https://github.com/MarwanGLT/archi-marwan.git
   cd archi-marwan
   ```
3. Lancer Claude Code dans le dossier :
   ```
   claude
   ```
   Au premier lancement, accepter les hooks du projet quand Claude Code le demande.
4. Copier le contenu de `memoire/01_MEMOIRE_COMPTE_CLAUDE.md` dans la mémoire de ton compte Claude (claude.ai) pour que l'app connaisse aussi l'essentiel.

## Utilisation au quotidien

| Tu veux | Tu tapes dans Claude Code |
|---|---|
| Une demande large | `Utilise l'agent ceo : <ta demande>` |
| Une leçon cyber | `Utilise l'agent formateur-cyber : leçon suivante` |
| Préparer une candidature | `Utilise l'agent coach-alternance avec le skill candidature-alternance pour <entreprise>` |
| Auditer un site client | `Skill audit-site sur <url>` |
| Vendre un Pixel | `Skill annonce-revente : Pixel 9 128 Go, acheté <prix>` |
| Trancher une décision | `node .claude/workflows/board.js "ta question"` |
| Le point du lundi | `Skill revue-hebdo` |
| Créer un nouveau skill | `Skill comparaison-skills pour <domaine>` |
| Fin de session | `Skill mise-a-jour-memoire` puis `git push` |

## Structure

```
CLAUDE.md                  Instructions maîtresses, lues à chaque session
memoire/                   Le deuxième cerveau (17 fichiers)
.claude/agents/            13 agents : ceo, cmo, cto, moneymaker, hocs, strategic-foresight,
                           knowledge-keeper, verificateur, veille-concurrents, copywriter,
                           formateur-cyber, coach-bts, coach-alternance
.claude/skills/            14 skills sur mesure
.claude/hooks/             demarrage (briefing auto), garde-fou (protection mémoire + secrets),
                           fil-commun (journal des sessions)
.claude/workflows/board.js Conseil d'agents en 2 tours + décision du CEO
.claude/settings.json      Branchement des hooks et permissions
agence/personnalites/      Fiches pour le board de personnalités
bancs-essai/               Skills externes à comparer (matière première)
crm/ debriefs/ livrables/ cours/ archives/
```

## Hooks

| Hook | Événement | Rôle |
|---|---|---|
| demarrage.mjs | SessionStart | Injecte priorités, état actuel et questions tranchées au début de chaque session |
| garde-fou.mjs | PreToolUse | Bloque la suppression ou l'écrasement de memoire/, l'accès aux .env et fichiers de secrets, les commandes git destructrices |
| fil-commun.mjs | Stop | Ajoute une ligne datée dans memoire/FIL.md pour chaque demande |

Journal des hooks : `.claude/logs/hooks.log` (non versionné). Mode debug : `ARCHI_DEBUG=1 claude`.

## Workflow board

```
node .claude/workflows/board.js "Faut-il lancer l'offre d'audit à 149 euros ?"
node .claude/workflows/board.js --membres cmo,moneymaker,verificateur --un-tour "question"
node .claude/workflows/board.js --personnalites agence/personnalites "question"
node .claude/workflows/board.js --dry-run "question"      # test sans appel
node .claude/workflows/board.js --help
```

Chaque membre répond via `claude -p`. Le compte rendu est écrit dans `debriefs/`.

## Règles

- Aucun secret dans le dépôt.
- Rien n'est supprimé de memoire/ : tout passe par archives/.
- Les skills sont faits sur mesure. Les skills trouvés en ligne servent seulement de matière à comparer.
