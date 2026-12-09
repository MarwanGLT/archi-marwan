---
livrable: Analyse TikTok
---
# Contenu

Partie du livrable [[L — Analyse TikTok]] · projet [[qg-archi-marwan]] · [[CERVEAU]]

**Résumé (observé).** Sans références, règles ni mémoire, l'IA produit de l'"AI slop" (00:38). Il préconise un "cerveau" (base de fichiers type Obsidian, cité à 00:28) contenant sa vie, son business, ses règles et ses skills, enrichi chaque jour, avec une veille IA automatique (02:04-02:10). Conclusion : bon contexte et peu de skills utiles, ne pas tous les installer (03:08-03:18).

**Idées pertinentes pour le QG**
- Contexte persistant = qualité : équivalent déjà en place avec `memoire/profil.md`, sans Obsidian.
- Règles négatives explicites ("ce que je ne veux pas qu'il fasse", 01:49), à écrire par type de livrable (audits, annonces).
- Apprentissage par les erreurs (01:01) : chaque refus du contrôleur devrait devenir une règle écrite.
- Veille automatique qui alimente le cerveau (02:10) : faisable avec l'agent `veille`.
- Peu de skills bien choisis (03:08) : cohérent avec l'économie de tokens.

**Actions proposées**
1. Ajouter à `memoire/profil.md` une section "Règles de rendu par type de tâche" (do / don't), surtout audits web et annonces Pixel.
2. Après chaque REFUSÉ du contrôleur, faire écrire une règle courte dans `memoire/` par l'archiviste.
3. Programmer une veille IA hebdo qui écrit dans `memoire/` (n8n ou agent veille).
4. Obsidian/Graphify : non nécessaire, Markdown + `memoire/index.md` suffit. Hypothèse de Sacha : la légende yt-dlp est tronquée ("obsidian ou graphify"), l'intérêt d'une vue graphe n'est pas dit dans la vidéo.

**Limites**
- Argument d'opinion, rien de chiffré. On ne sait pas s'il vend quelque chose : la transcription dit seulement ce qu'il utilise et préconise.
- On ne sait pas s'il montre son "cerveau" à l'écran (audio seul ; "celui-là c'est Obsidian" à 00:28 suggère un écran partagé).
- Transcription auto : "rêves" (02:04) est probablement "règles" ; "TAC" et "l'arper" illisibles. Aucune conclusion n'en dépend.

**Outil réutilisable.** `outils/venv-whisper` et `archives/youtube/20261209-1837-analyse-tiktok-delatour/sources/transcrire.py` permettent de transcrire d'autres vidéos sans sous-titres.
