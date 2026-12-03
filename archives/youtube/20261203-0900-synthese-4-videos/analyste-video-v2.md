# Synthèse — 4 vidéos Claude (analyste-video, v2)

Date : 2026-12-03
Convention : « Vidéo » = dit dans les sous-titres (horodatage = repère de bloc, précision environ 1 min). « Interprétation » = avis de Sacha.
Décomptes : N/4.
Corrections v2 (suite au contrôle v1) : points « Construire ses propres outils » et « Prompt structuré » passés de 4/4 à 3/4 ; liste retriée par décompte. Rien d'autre modifié.

## 0. 5e analyse INTROUVABLE

- Chemin demandé : `archives/youtube/20261202-1903-analyse-video-4-niveaux/livrable-final.md`.
- Observé : `archives/youtube/` ne contient que `.gitkeep`. Aucun dossier `20261202-1903-*` dans `archives/` (présents : `business/` 1146, 1200, 1800 ; `formation/` 1500). `travaux/en-cours/` ne contient que 20261202-1337-nouveau-business-services et cette mission. Glob `**/livrable-final.md` sous `archives/youtube` : vide. Recherche de `20261202-1903` et `4-niveaux` dans tout le dépôt : seulement `demande.md` et `plan.md`. `registre.md` existe et n'en parle pas.
- Non vérifié : l'historique git (la commande a été refusée par les permissions).
- Conséquence : 5e vidéo ni reconstituée ni inventée. Tous les décomptes sont sur 4.

## 1. Fiches

Sources : sous-titres uniquement. Aucune vidéo téléchargée (dossier `sources/` = `.vtt` et `.txt`). Les 4 vidéos ont des sous-titres.

**V1 — Tout Comprendre sur Claude IA en 22 Minutes** | Yassine Sdiri | 21:53 | sous-titres fr-orig (auto probable : « Liad d'Enthropique », « 15 he »)
- Vidéo : résume la formation gratuite d'Anthropic (« plus de 15 h », 0:02) : cadre de prompt en 3 étapes (8:00), 6 techniques (9:00), Chat / Cowork / Code (13:01), projets, artifacts, recherche approfondie, MCP, skills.
- Valeur : le cadre contexte → tâche → règles, et « la première réponse = point de départ » (12:00).
- Limites : affirmations non sourcées (voir §4). Renvoie vers sa formation (14:00-15:00).

**V2 — I Will Make You a Top 1% Claude User in 10 Minutes (2027 Guide)** | Chase AI | 9:48 | sous-titres en-orig (auto probable : « claw.ai », « Chad GPT »)
- Vidéo : 5 parties : installation et forfait (0:01), prompt but / contexte / questions (1:00), modèle et effort (3:00), skills puis automatisations (3:00-5:00), connecteurs / MCP / CLI (5:00), vérification par un 2e agent et logiciel perso (7:01-9:00).
- Valeur : « ask me any questions before we execute » (2:02) ; skills extraits d'une conversation vocale de 15 min (4:00-5:00).
- Limites : noms de modèles douteux à la transcription (« Opus 5.5 », « Fable », « Astra / Soul / Neon »). Pitch masterclass (9:00).

**V3 — Give Me 26 minutes, I'll Give You 10,000 hours of Claude Knowledge** | Iman Gadzhi | 26:27 | sous-titres en-orig (auto probable)
- Vidéo : 10 conseils en 3 niveaux : email permanent (1:01), mémoire (import + interview, 3:01), modèles et coûts (6:01), skills (10:01), éviter les Projects (12:01), Gmail + agenda (14:00), extension Chrome (16:00), Cowork + Dispatch (18:00-21:00), Claude Code (21:00), Claude Design (23:00).
- Valeur : seul à argumenter contre les Projects ; règle « Claude brouillonne, tu envoies » (15:01).
- Limites : concours MacBook (5:01) ; chiffre « hundreds of thousands of dollars a month on tokens » (6:01) invérifiable.

**V4 — CLAUDE CODE FULL COURSE 4 HOURS: Build & Sell (2026)** | Nick Saraev | 4:10:43 | sous-titres en (lus : version dédupliquée, 6123 segments ; en-orig aussi téléchargé)
- Vidéo : installation, IDE, CLAUDE.md (29:17), dossier `.claude/` (55:00), modes de permission (1:31:01), plan mode (1:40:03), `/context` (2:14:03), skills avec scripts (2:34:00), MCP (2:51:00), plugins, sub-agents (3:11:01), agent teams (3:26:00), worktrees (3:56:00), déploiement Modal (4:03:00).
- Valeur : seul à chiffrer les tokens et les coûts (2:20:00, 2:58:03, 3:54:01).
- Limites : promet des hooks, « every slash command », GitHub Actions et Claude Code web (1:00-2:00) : ces modules ne figurent pas dans les sous-titres lus (hooks cités seulement pour le carillon 50:00 et reportés 1:31:01). Vend Maker School (4:10:00).

## 2. Points communs (du plus récurrent au moins)

**4/4**
1. **Skills = instructions réutilisables.** V1 18:01, V2 3:00, V3 10:01, V4 2:34:00. Vidéo : V2 « skills give them guard rails » (3:00) ; V3 « memory is Claude learning about you, a skill is a fixed set of instructions » (10:01).
2. **Brancher des outils (connecteurs / MCP / Chrome).** V1 17:00, V2 5:00, V3 14:00 + 16:00, V4 2:51:00. Divergence forte sur le coût, voir §4.
3. **Ne pas croire le premier jet.** V1 12:00 (« point de départ »), V2 7:01 (2e agent à contexte neuf), V3 15:01 (relire avant d'envoyer), V4 40:07 (boucle de vérification) et 1:22:01 (agent relecteur sans contexte).
4. **Modèle adapté à la tâche.** V1 3:01, V2 3:00, V3 7:00-9:01, V4 1:21:01. Les 3 vidéos qui donnent une recommandation ne s'accordent pas, voir §4.

**3/4**
5. **Tâches planifiées.** V1 14:00, V2 5:00 (« schedule task »), V3 19:01-20:00. V4 déclenche par URL (4:08:00), pas par planning : exclu.
6. **Fichier de contexte / mémoire persistante.** V1 15:00 (Projects), V3 2:00-5:01 (import mémoire + interview), V4 29:17 (CLAUDE.md) et 1:17:02 (memory.md). V2 : absent.
7. **Dictée vocale plutôt que clavier.** V2 4:00, V3 4:04, V4 32:01 (« 200 words a minute » contre 50-70). V1 : absent.
8. **Le créateur vend son programme.** V1 14:00, V2 9:00, V4 4:10:00. V3 : concours MacBook (5:01), pas de cours trouvé dans les sous-titres. Interprétation : pondérer leurs conseils d'achat (forfait, outils).
9. **Construire ses propres outils plutôt que se contenter d'une app existante.** V2 8:01 (logiciel perso), V3 21:00-23:00, V4 2:08:01 (remplace PandaDoc). V1 : seulement le prototypage d'applications « sans écrire une ligne de code » et la landing page avec les artifacts (21:00), sans notion de remplacer un outil existant : exclu. Vidéo, V3 : un responsable produit n'utilise pas les applications de sport existantes, « he actually just went out and built his own », « did not write a single line of code » ; « it cost him nothing, minus his Claude subscription ». Nuance : V3 parle d'une app existante (pas explicitement payante) ; seul V4 nomme un outil payant remplacé.
10. **Prompt structuré.** V1 8:00 (contexte, tâche, règles), V2 1:00 (but, contexte, questions), V4 2:33:00 (« specific prompts … highest ROI »). V3 : seulement « be as specific as possible » (10:01), ce n'est pas une structure : exclu.

**2/4**
11. **Humain avant l'action irréversible.** V3 17:01 (« it stops and asks you first »), V4 1:29:01 (panier rempli, achat fait par lui) et 2:12:00.
12. **Poser les questions / planifier avant d'exécuter.** V2 2:02, V4 1:41:01 (plan mode) et 1:47:01.

## 3. Idées les plus pertinentes

**I1. Skills : seule la description est chargée ; les MCP chargent tout.**
- Quoi (Vidéo) : V4 3:01:02 : seul le front matter (nom, description) entre dans le contexte. Chiffres V4 : 1 outil du MCP ClickUp = 1 600 tokens (2:58:03) ; MCP ≈ 20 000 tokens, plus que les outils système 16 800 (2:58:03) ; un skill ≈ 58-63 tokens (3:00:00). Au-delà de 10 % du contexte, recherche d'outils à la demande (2:31:01).
- Pourquoi : le début du contexte est la zone la plus fiable (3:00:00) ; V4 convertit en skill ce qui marche en MCP (3:00:00).
- Application QG (Interprétation) : `.claude/skills/` compte 13 skills, tous avec `name` et `description` (grep). Mesurer d'abord avec `/context` (action 3). Observé : la session de Sacha charge les instructions de 4 serveurs MCP (Claude Docs, Google Drive, motion, rea) inutiles à cette mission ; non mesuré en tokens.

**I2. Skill = SKILL.md (checklist) + `scripts/` (exécution fixe).**
- Quoi (Vidéo) : V4 2:39:00-2:42:00 : le .md orchestre, les scripts font le travail déterministe, Claude répare en cas d'erreur et met à jour le skill. Démo : 1 000 leads en 87 s (2:37:00), 100 emails en 36 s (3:07:00).
- Pourquoi : même résultat à chaque fois, pas de re-raisonnement.
- Application QG : aucun des 13 skills n'a de `scripts/` (Glob : un seul `SKILL.md` par dossier). Observé pendant cette mission : yt-dlp avec `--sub-langs "fr.*,en.*"` a renvoyé HTTP 429 sur la 2e langue (V1, V2, V3) ; une langue par commande a fonctionné. `settings.json` n'autorise ni `yt-dlp` ni `python` : chaque appel demande une validation, et une boucle shell a été refusée. Voir action 1.

**I3. Relecteur à contexte vierge.**
- Quoi (Vidéo) : V4 1:22:01-1:24:00 : l'agent qui a produit est biaisé par son propre raisonnement ; un 2e agent sans contexte critique mieux. V2 7:01 : même principe.
- Application QG : `controleur` joue déjà ce rôle. Non vérifié : ce que le contrôleur reçoit. Interprétation : ne lui passer que le livrable et les critères de `plan.md`, pas le raisonnement du producteur.

**I4. Les probabilités se multiplient.**
- Quoi (Vidéo) : V4 3:17:01-3:18:01 : à 95 % de réussite par sous-agent : 3 agents = 85,7 %, 10 = 59 %, 50 = « 7 % » (calcul exact : 7,7 %).
- Application QG (Interprétation) : le pipeline coordinateur → agent → contrôleur → CEO → archiviste compte 5 étapes ; à 95 % par étape (valeur illustrative, non mesurée) : 0,95^5 = 77 %. Donc ne pas ajouter d'agents, garder des tâches courtes ; la règle « 2 à 4 agents par mission » de `CLAUDE.md` va dans ce sens.

**I5. Appli codée par IA : ne pas la monétiser sans relecture sécurité.**
- Quoi (Vidéo) : V4 2:11:02-2:13:00 : des services scannent les URL ; ne pas encaisser sans qu'un développeur relise l'authentification ; « pay some person … a few hundred dollars » pour la relire. Cite des failles dans OpenClaw (3:50:02). V4 2:12:00 : le logiciel n'est pas l'avantage concurrentiel.
- Application QG (Interprétation) : Marwan fait des audits de sites et vise la cybersécurité (`memoire/profil.md`). Hypothèse d'offre : revue de sécurité d'appli créée avec IA, à partir du skill `audit-site`. Le prix « quelques centaines de dollars » est un seul avis, à valider (action 5).

**I6. Contrôle de l'orchestration par agents : cher.**
- Quoi (Vidéo) : V4 3:11:01 et 3:26:00 : agent teams ≈ 7× les tokens ; sub-agents « not a cure-all » ; test : 100 emails en 19 s contre 36 s, 6 s de gain (3:14:02) ; 1 000 emails : dépassement du contexte du parent corrigé en faisant écrire les sous-agents dans des fichiers (3:15:00-3:16:02) ; agent teams sur OpenClaw : environ 80 $ en 15 min (3:54:01).
- Application QG : le QG écrit déjà tout dans des fichiers (`CLAUDE.md`). Interprétation : cette mission a lu 56 568 mots de sous-titres (V4) dans un seul contexte ; voir action 4.

**Déjà en place dans le QG (aucune action)** : contrôleur = relecteur (I3) ; `plan.md` = plan mode (V4 1:41:01) ; `memoire/epreuve/` = « ajouter une règle quand l'erreur se répète » (V4 1:14:00) ; hook `garde-fou.mjs` bloque `rm -rf` racine/home/projet et la lecture des `.env` (observé dans le fichier), alors que V4 raconte un disque effacé en mode bypass (1:38:00, anecdote sans source) ; modèles par agent : 14 en `sonnet`, 2 en `haiku` (archiviste, assistant).

## 4. Contradictions et affirmations douteuses

1. **Faut-il installer des MCP ?** V2 6:01 : demander à Claude « are there any MCPs that make sense? If yes, install them ». V4 2:52:03 : « not all of these are going to be 100% safe » et 20 % du contexte perdu avec un MCP lourd (2:30:01-2:31:01). Verdict : V4 a raison, il chiffre et mentionne le risque tiers. Règle QG (Interprétation) : un MCP à la fois, `/context` avant et après, source officielle uniquement.
2. **Modèle du quotidien.** V1 3:01 : Sonnet « par défaut ». V3 8:01 : Sonnet « daily driver ». V2 3:00 : « Opus … on medium ». Verdict : 2 contre 1 ; V3 donne la raison du coût (« five, sometimes even 10 times more », 7:01) ; V2 n'en donne aucune. Le QG est déjà aligné sur Sonnet. Les noms « Opus 5.5 », « Fable » (V2, V3) ne sont pas vérifiés par Sacha.
3. **Forfait.** V2 (0:01) : commencer à 100 $/mois, car 20 $ s'épuise. V4 3:01 : le forfait Pro (17 $) suffit pour commencer, lui-même est en Max (8:02). V1 4:00 : payant « tout de suite », sans montant. Verdict : V2 sans mesure. Action : mesurer son usage réel avant de monter (voir action 3). Non vérifié : tarifs actuels.
4. **Projects.** V1 15:00 : isolation = avantage (« chaque projet son propre univers »). V3 12:01-14:00 : isolation = piège (mémoire scellée). Les deux décrivent le même fait. Verdict : pas de contradiction factuelle, choix selon l'usage. Le QG a une mémoire commune (`memoire/profil.md`) : l'argument de V3 s'applique. Ne pas créer de silos Projects en parallèle.
5. **Compression de contexte.** V1 6:00 : Claude compresse « pour que vous puissiez continuer … sans jamais être bloqué ». V4 3:15:00-3:16:02 : erreur « prompt too long » obtenue ; 2:29:01 : `/clear` conseillé quand on change de sujet ; limite de 200K tokens (2:09:00). Verdict : V1 exagère.
6. **Affirmations non sourcées.** V1 3:01 « Opus 4.6 surpasse tous les autres modèles » et 5:01 « meilleur modèle de code au monde » ; V1 11:00 « plusieurs études ont prouvé » que les IA flattent l'utilisateur (aucune citée). V4 1:38:00 disque effacé en bypass (aucune source). V4 2:44:00 « 300-something thousand per month in profit » (invérifiable). Verdict : ne pas reprendre ces chiffres.
7. **Autre point fragile.** V3 1:01 : l'email du compte ne peut pas être changé « at the time of making this video » (juillet 2026). Sacha ne l'a pas vérifié. Précaution à bas coût : compte avec une adresse personnelle durable (Interprétation).
8. **Incohérence interne V4.** Taille de CLAUDE.md : « 200 to maybe 500 lines » (1:13:02) puis « four or 500 tokens, lines maximum » (2:31:01). Verdict : lire « lignes ».

## 5. Conclusion : 5 actions prioritaires

1. **Skill `recuperer-sous-titres` avec script + permission.** Où : `.claude/skills/recuperer-sous-titres/` (SKILL.md + `scripts/`) et `permissions.allow` dans `.claude/settings.json` (`Bash(yt-dlp:*)`, `Bash(python .claude/scripts/vtt2txt.py:*)`). Contenu : une langue par appel (`fr-orig,fr` puis `en-orig,en` seulement si absent), impression titre / chaîne / durée, conversion. Fait quand : une mission YouTube se lance sans validation manuelle et sans HTTP 429 (cause du 429 : interprétation).
2. **Ajouter `model:` à Sacha.** Où : `.claude/agents/analyste-video.md` (seul des 17 agents sans ligne `model:`). Fait quand : `grep ^model: .claude/agents/*.md` renvoie 17 lignes. Choix du modèle laissé à Marwan ; Sonnet cohérent avec `youtube.md`.
3. **Mesurer le contexte avant de configurer.** Où : lancer `/context` dans une session QG vierge, puis après activation des MCP. Noter les tokens CLAUDE.md, agents, skills, MCP dans `memoire/` (via l'archiviste). Fait quand : tableau chiffré de 4 lignes ; si MCP > 10 % (seuil V4 2:31:01), désactiver ceux qui servent peu. Mesurer aussi l'usage hebdomadaire avant tout changement de forfait.
4. **Règle de parallélisation dans le plan du coordinateur.** Où : `.claude/agents/coordinateur.md`. Règle : à partir de 3 vidéos ou d'une vidéo de plus de 60 min, une ligne Sacha par vidéo, lancées en parallèle, chacune écrit un fichier et rend moins de 10 lignes, puis une étape de synthèse. Fait quand : le prochain `plan.md` multi-vidéos contient des lignes parallèles. Mise en garde : le test V4 n'a gagné que 6 s à 100 éléments (3:14:02).
5. **Valider l'offre « revue de sécurité d'appli codée par IA ».** Où : mission `business` (+ `juridique` pour la responsabilité) à partir du skill `audit-site`. Fait quand : `business-v1.md` contient une fourchette de prix et au moins 3 points de marché hors V4, ou conclut que l'offre ne tient pas. Ne pas retenir « quelques centaines de dollars » avant cette étape.

## 6. Limites de l'analyse

- Sous-titres : fr-orig pour V1, en-orig pour V2 et V3, en (dédupliqué) pour V4. Non distingué manuels / auto. Les noms propres et les modèles (« Opus 5.5 », « Fable », « Astra ») peuvent être déformés.
- Horodatages : repères de bloc d'environ 60 s. Chaque citation pointe vers le bloc, pas la seconde.
- Titres, chaînes, durées : issus de yt-dlp. Descriptions, liens et commentaires non lus (V3 renvoie vers un prompt en description ; V1 vers un guide ; non consultés).
- Non vérifié : noms de modèles, tarifs, fonctions (Cowork, Dispatch, Claude Design, agent teams), anecdotes de sécurité, chiffres de revenus. Rien testé.
- Chiffres de tokens de V4 : valables pour son installation. Les chiffres du QG restent à mesurer.
- Pas de visuel : les démos de V4 (écrans, résultats) ne sont connues que par la parole.
- 5e analyse introuvable : voir §0.
- Commandes : un 429 YouTube est survenu sur la 2e langue ; les fichiers utilisés ont été obtenus par appels distincts. Aucun fichier vidéo dans `sources/`.
- v2 : l'horodatage 21:00-23:00 de V3 (point 9) est repris de la v1 ; la citation V3 a été relue dans la ligne 46 du fichier de sous-titres, sans horodatage précis. « Sans écrire une ligne de code » pour V1 vient de la v1 et n'a pas été relu en v2.
