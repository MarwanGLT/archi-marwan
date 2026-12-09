---
livrable: Synthese 4 videos
---
# 3. Idées les plus pertinentes

Partie du livrable [[L — Synthese 4 videos]] · projet [[qg-archi-marwan]] · [[CERVEAU]]

**I1. Skills : seule la description est chargée ; les MCP chargent tout.**
- Quoi (Vidéo) : V4 3:01:02 : seul le front matter (nom, description) entre dans le contexte. Chiffres V4 : 1 outil du MCP ClickUp = 1 600 tokens (2:58:03) ; MCP ≈ 20 000 tokens, plus que les outils système 16 800 (2:58:03) ; un skill ≈ 58-63 tokens (3:00:00). Au-delà de 10 % du contexte, recherche d'outils à la demande (2:31:01).
- Pourquoi : le début du contexte est la zone la plus fiable (3:00:00) ; V4 convertit en skill ce qui marche en MCP (3:00:00).
- Application QG (Interprétation) : `.claude/skills/` compte 13 skills, tous avec `name` et `description` (grep). Mesurer d'abord avec `/context` (action 3). Observé : la session de Sacha charge les instructions de 4 serveurs MCP (Claude Docs, Google Drive, motion, rea) inutiles à cette mission ; non mesuré en tokens.

**I2. Skill = SKILL.md (checklist) + `scripts/` (exécution fixe).**
- Quoi (Vidéo) : V4 2:39:00-2:42:00 : le .md orchestre, les scripts font le travail déterministe, Claude répare en cas d'erreur et met à jour le skill. Démo : 1 000 leads en 87 s (2:37:00), 100 emails en 36 s (3:07:00).
- Pourquoi : même résultat à chaque fois, pas de re-raisonnement.
- Application QG : aucun des 13 skills n'a de `scripts/` (un seul `SKILL.md` par dossier). Observé pendant cette mission : yt-dlp avec `--sub-langs "fr.*,en.*"` a renvoyé HTTP 429 sur la 2e langue (V1, V2, V3) ; une langue par commande a fonctionné. `settings.json` n'autorise ni `yt-dlp` ni `python` : chaque appel demande une validation, et une boucle shell a été refusée. Voir action 1.

**I3. Relecteur à contexte vierge.**
- Quoi (Vidéo) : V4 1:22:01-1:24:00 : l'agent qui a produit est biaisé par son propre raisonnement ; un 2e agent sans contexte critique mieux. V2 7:01 : même principe.
- Application QG : `controleur` joue déjà ce rôle. Non vérifié : ce que le contrôleur reçoit. Interprétation : ne lui passer que le livrable et les critères de `plan.md`, pas le raisonnement du producteur.

**I4. Les probabilités se multiplient.**
- Quoi (Vidéo) : V4 3:17:01-3:18:01 : à 95 % de réussite par sous-agent : 3 agents = 85,7 %, 10 = 59 %, 50 = « 7 % » (calcul exact : 7,7 %).
- Application QG (Interprétation) : le pipeline coordinateur, agent, contrôleur, CEO, archiviste compte 5 étapes ; à 95 % par étape (valeur illustrative, non mesurée) : 0,95^5 = 77 %. Donc ne pas ajouter d'agents, garder des tâches courtes ; la règle « 2 à 4 agents par mission » de `CLAUDE.md` va dans ce sens.

**I5. Appli codée par IA : ne pas la monétiser sans relecture sécurité.**
- Quoi (Vidéo) : V4 2:11:02-2:13:00 : des services scannent les URL ; ne pas encaisser sans qu'un développeur relise l'authentification ; « pay some person … a few hundred dollars » pour la relire. Cite des failles dans OpenClaw (3:50:02). V4 2:12:00 : le logiciel n'est pas l'avantage concurrentiel.
- Application QG (Interprétation) : Marwan fait des audits de sites et vise la cybersécurité (`memoire/profil.md`). Hypothèse d'offre : revue de sécurité d'appli créée avec IA, à partir du skill `audit-site`. Le prix « quelques centaines de dollars » est un seul avis, à valider (action 5).

**I6. Orchestration par agents : chère.**
- Quoi (Vidéo) : V4 3:11:01 et 3:26:00 : agent teams ≈ 7x les tokens ; sub-agents « not a cure-all » ; test : 100 emails en 19 s contre 36 s, 6 s de gain annoncé (3:14:02) ; 1 000 emails : dépassement du contexte du parent corrigé en faisant écrire les sous-agents dans des fichiers (3:15:00-3:16:02) ; agent teams sur OpenClaw : environ 80 $ en 15 min (3:54:01).
- Application QG : le QG écrit déjà tout dans des fichiers (`CLAUDE.md`). Interprétation : cette mission a lu 56 568 mots de sous-titres (V4) dans un seul contexte ; voir action 4.

**Déjà en place dans le QG (aucune action)** : contrôleur = relecteur (I3) ; `plan.md` = plan mode (V4 1:41:01) ; `memoire/epreuve/` = « ajouter une règle quand l'erreur se répète » (V4 1:14:00) ; hook `garde-fou.mjs` bloque `rm -rf` racine/home/projet et la lecture des `.env` (observé dans le fichier), alors que V4 raconte un disque effacé en mode bypass (1:38:00, anecdote sans source) ; modèles par agent : 14 en `sonnet`, 2 en `haiku` (archiviste, assistant).
