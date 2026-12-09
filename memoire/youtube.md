# YouTube : synthèse d'analyses vidéos Claude

## Points établis (4/4 vidéos)
Consensus fort, reprendre comme cadre :

1. **Skills = instructions réutilisables** (V1 18:01, V2 3:00, V3 10:01, V4 2:34:00)
   - Poids contexte : ~58-63 tokens (V4 3:00:00)
   - Chargent seulement name + description dans le contexte (V4 3:01:02)
   - Application QG : 13 skills en place, tous correctement formatés

2. **Brancher des outils (connecteurs / MCP / Chrome)** (V1 17:00, V2 5:00, V3 14:00+16:00, V4 2:51:00)
   - Risque : MCP ≈ 20 000 tokens (V4 2:58:03), peut dépassser 10 % du contexte (seuil V4 2:31:01)
   - Action préalable : `/context` avant et après MCP, désactiver si > 10 %
   - Restriction QG : une langue par appel `yt-dlp` pour éviter HTTP 429

3. **Ne pas croire le premier jet** (V1 12:00, V2 7:01, V3 15:01, V4 40:07 et 1:22:01)
   - Vérification par 2e agent sans contexte (critère validé par `controleur` du QG)
   - Application QG : ne passer au contrôleur que livrable + plan, pas le raisonnement du producteur

4. **Modèle adapté à la tâche** (V1 3:01, V2 3:00, V3 7:00-9:01, V4 1:21:01)
   - Référence quotidienne : Sonnet (2/3 vidéos + cohérent coût/qualité)
   - Régressions sur noms de modèles : « Opus 5.5 », « Fable » non vérifiés

## Points secondaires (3/4 ou 2/4)
Approches à adapter selon contexte :

5. **Tâches planifiées** (3/4 : V1, V2, V3 ; V4 déclenche par URL)
6. **Fichier contexte / mémoire persistante** (3/4 : V1, V3, V4 ; V2 absent)
7. **Dictée vocale plutôt que clavier** (3/4 : V2, V3, V4 ; 50-70 mots/min clavier vs 200 vocale)
8. **Créateur vend son programme** (3/4 : V1, V2, V4 ; V3 inclut concours MacBook). Pondérer conseils d'achat forfait/outils.
9. **Construire ses outils plutôt que d'utiliser une app existante** (3/4 : V2, V3, V4 ; V1 seulement prototypage, exclu)
10. **Prompt structuré** (3/4 : V1 contexte-tâche-règles, V2 but-contexte-questions, V4 « specific prompts »)

## Idées clés pour le QG

**I1. Skills vs MCP poids contexte** (V4 3:01:02)
- Skill : front matter seul (~60 tokens)
- MCP : charge tout (~20 000 tokens)
- Action : mesurer contexte QG (action 3 ci-dessous)

**I2. Skill = SKILL.md orchestration + scripts/ exécution** (V4 2:39-2:42)
- Checklist.md orchestre, scripts font le déterministe
- Remplace re-raisonnement : 1 000 leads en 87 s, 100 mails en 36 s
- Application QG : `.claude/skills/` a 13 dossiers, zéro `.scripts/`

**I3. Relecteur contexte vierge** (V4 1:22:01, V2 7:01)
- Agent producteur biaisé par son propre raisonnement
- Validation : `controleur` joue ce rôle, confirmer qu'il reçoit plan + livrable seulement

**I4. Probabilités multiplié par étapes** (V4 3:17:01)
- Pipeline 5 étapes à 95 % chacune = 77 % de succès total
- Règle QG « 2-4 agents par mission » va dans le bon sens

**I5. Appli codée par IA : relecture sécurité avant monétisation** (V4 2:11:02-2:13:00)
- Coût relecture : « quelques centaines de dollars »
- Application : offre audit-sécurité sur applis créées par IA (à valider)

**I6. Orchestration par agents : 7x les tokens** (V4 3:11:01, 3:26:00)
- Agent teams très coûteux, sub-agents « not a cure-all »
- QG déjà écrit en fichiers : correct

## Contradictions et verdicts

1. **MCP : installer ou non ?** V2 oui, V4 non (risque 20 % contexte). Verdict : V4 (mesure + sécurité). Règle : MCP à la fois, `/context` avant/après, source officielle.
2. **Modèle quotidien.** V1/V3 Sonnet, V2 Opus. Verdict : Sonnet (2/3 + coût). QG aligné.
3. **Forfait.** V2 100 $/mois, V4 Pro 17 $ suffit. Verdict : mesurer usage réel avant montée (action 3).
4. **Projects.** V1 isolation avantage, V3 isolation piège. Verdict : pas de contradiction, dépend usage. QG mémoire commune : ne pas créer de silos Projects.
5. **Compression contexte.** V1 prétendue, V4 erreur « prompt too long » confirmée. Verdict : V1 exagère.
6. **Affirmations non sourcées.** V1 « Opus 4.6 meilleur », V1/V4 anecdotes sans source. Verdict : exclure ces chiffres.
7. **Email du compte non changeable** (V3 1:01, juillet 2026). Non vérifié. Précaution : compte avec adresse durable.
8. **Incohérence V4 sur taille CLAUDE.md.** « 200–500 lignes » puis « 400–500 tokens ». Lecture : lignes.

## 5 actions prioritaires (depuis 2026-12-03)

**Action 1 : Skill `recuperer-sous-titres` + script + permission**
- Où : `.claude/skills/recuperer-sous-titres/` (SKILL.md + `scripts/`)
- Contenu : une langue par appel (`fr-orig,fr` puis `en-orig,en`), titre/chaîne/durée, conversion
- Permission : `.claude/settings.json` ajouter `Bash(yt-dlp:*)` + `Bash(python .claude/scripts/vtt2txt.py:*)`
- Critère validation : mission YouTube se lance sans validation manuelle, sans HTTP 429

**Action 2 : Ajouter `model:` à analyste-video**
- Où : `.claude/agents/analyste-video.md`
- État actuel : seul des 17 agents sans ligne `model:`
- Modèle suggéré : Sonnet (cohérent avec profil)
- Critère : `grep ^model: .claude/agents/*.md` renvoie 17 lignes

**Action 3 : Mesurer contexte avant configuration**
- Où : `/context` session QG vierge puis avec MCP actifs
- Note : tokens CLAUDE.md, agents, skills, MCP dans `memoire/` (archiviste)
- Seuil décisionnel : si MCP > 10 % (V4 2:31:01), désactiver serveurs peu utilisés
- Aussi : usage hebdomadaire réel avant tout changement forfait

**Action 4 : Parallélisation dans plan coordinateur**
- Où : `.claude/agents/coordinateur.md` règle
- Déclencheur : 3+ vidéos ou 1 vidéo > 60 min
- Exécution : une ligne Sacha par vidéo parallèle, < 10 lignes de réponse, puis synthèse
- Mise en garde : test V4 a gagné seulement 6 s à 100 éléments

**Action 5 : Valider offre audit-sécurité applis IA**
- Où : mission `business` (+`juridique` responsabilité) depuis skill `audit-site`
- Critères validation : fourchette prix, 3+ points marché hors V4, ou conclusion offre invalide
- Exclusion : ne pas retenir « centaines de dollars » seul avis avant étude

## Analyse TikTok @charles.delatour (2026-12-09)
Vidéo 202 s, 30 200 vues : contexte persistant = qualité du rendu IA (sans modèle meilleur ou skills nombreux).

**Consensus renforcé**
- Cerveau = fichiers Obsidian/Markdown contenant vie, business, règles, skills → enrichi quotidiennement (02:04-02:10)
- Équivalent QG en place : `memoire/profil.md`, `memoire/index.md`, `CLAUDE.md`
- Pas de contradiction avec synthèse 4 vidéos (20261203-0900) : même conclusion contexte > outils

**4 idées clés pour le QG**
1. Règles négatives explicites par type (do / don't) : audits web, annonces, etc. → ajouter section `memoire/profil.md`
2. Apprentissage par REFUSÉ : chaque refus du contrôleur → une règle courte écrite par archiviste dans `memoire/`
3. Veille IA automatique → alimentation quotidienne du cerveau : faisable avec agent `veille`
4. Obsidian/Graphify non nécessaire : Markdown + index suffisent (hypothèse : transcription auto, légende yt-dlp tronquée sur Obsidian)

**Outil réutilisable : transcription locale**
- `outils/venv-whisper` : faster-whisper small fr
- Script : `archives/youtube/20261209-1837-analyse-tiktok-delatour/sources/transcrire.py`
- Dépôts : ffmpeg + Python 3.12 (portée utilisateur)
- Cas d'usage : vidéos sans sous-titres, indépendance serveurs (pas de Whisper.com API)
- Limitation : transcription auto non relue (mot « rêves » probablement « règles » à 02:04)

## Analyse TikTok @soufyane_derdour : « 5 compétences à 20 ans » (2026-12-09)
Vidéo 178 s (~2:58), ~570 600 vues, ~119 000 likes : transcription incomplète, apport faible pour le QG.

**Limitation critique**
- Transcription Whisper s'arrête à 02:52 : seule compétence n°1 couverte
- Compétences 2–5 inconnues
- Vidéo non regardée (transcription audio seule, pas de sous-titres à l'écran)

**Contenu (n°1 seule)**
- Adapter son langage au contexte (quartier, famille, travail) : « caméléon »
- Intelligence émotionnelle : repérer qui décide, quand se taire, quand négocier
- Affirmation : opinion sans source (« QE très élevé » probable erreur Whisper)

**Verdict**
- Contenu motivationnel généraliste, aucune nouvelle décision ou chiffre marchand
- Pas de nouvelle action système ou skill
- Application optionnelle : adapter registre des scripts prospection-audits-toulouse (artisan vs gérant) → non urgent

**Prochaines actions**
1. Aucun chantier sur « 5 compétences »
2. Si Marwan veut compétences 2–5 : retrouver suite vidéo compte et relancer analyste-video

## Limitation connue
- 5e vidéo analyse `20261202-1903-analyse-video-4-niveaux` INTROUVABLE. Non reconstituée.
- Noms modèles (Opus 5.5, Fable), tarifs, fonctions Cowork/Dispatch, anecdotes sécurité V4 : non vérifiés
- Sous-titres auto probables, non distingués des manuels
- Repères horaires approx ± 60 s
- Chiffres tokens V4 sur sa config, ceux QG à mesurer
- TikTok @charles.delatour vidéo sans vérification : opinion, aucun chiffre marchand, pas de source secondaire
