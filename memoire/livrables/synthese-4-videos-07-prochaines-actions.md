---
livrable: Synthese 4 videos
---
# Prochaines actions

Partie du livrable [[L — Synthese 4 videos]] · projet [[qg-archi-marwan]] · [[CERVEAU]]

1. **Skill `recuperer-sous-titres` avec script + permission.** Où : `.claude/skills/recuperer-sous-titres/` (SKILL.md + `scripts/`) et `permissions.allow` dans `.claude/settings.json` (`Bash(yt-dlp:*)`, `Bash(python .claude/scripts/vtt2txt.py:*)`). Contenu : une langue par appel (`fr-orig,fr` puis `en-orig,en` seulement si absent), impression titre / chaîne / durée, conversion. Fait quand : une mission YouTube se lance sans validation manuelle et sans HTTP 429 (cause du 429 : interprétation).
2. **Ajouter `model:` à Sacha.** Où : `.claude/agents/analyste-video.md` (seul des 17 agents sans ligne `model:`). Fait quand : `grep ^model: .claude/agents/*.md` renvoie 17 lignes. Choix du modèle laissé à Marwan ; Sonnet cohérent avec `youtube.md`.
3. **Mesurer le contexte avant de configurer.** Où : lancer `/context` dans une session QG vierge, puis après activation des MCP. Noter les tokens CLAUDE.md, agents, skills, MCP dans `memoire/` (via l'archiviste). Fait quand : tableau chiffré de 4 lignes ; si MCP > 10 % (seuil V4 2:31:01), désactiver ceux qui servent peu. Mesurer aussi l'usage hebdomadaire avant tout changement de forfait.
4. **Règle de parallélisation dans le plan du coordinateur.** Où : `.claude/agents/coordinateur.md`. Règle : à partir de 3 vidéos ou d'une vidéo de plus de 60 min, une ligne Sacha par vidéo, lancées en parallèle, chacune écrit un fichier et rend moins de 10 lignes, puis une étape de synthèse. Fait quand : le prochain `plan.md` multi-vidéos contient des lignes parallèles. Mise en garde : le test V4 n'a gagné que 6 s à 100 éléments (3:14:02).
5. **Valider l'offre « revue de sécurité d'appli codée par IA ».** Où : mission `business` (+ `juridique` pour la responsabilité) à partir du skill `audit-site`. Fait quand : `business-v1.md` contient une fourchette de prix et au moins 3 points de marché hors V4, ou conclut que l'offre ne tient pas. Ne pas retenir « quelques centaines de dollars » avant cette étape.
