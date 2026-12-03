# Plan — 20261203-0900-synthese-4-videos

## Objectif
Marwan aura un seul rapport de synthèse .md couvrant 4 vidéos YouTube analysées depuis leurs sous-titres, plus la 5e analyse déjà faite si elle est retrouvée. Il y trouvera les fiches, les points communs chiffrés, les idées applicables à son QG, les contradictions avec verdict et 5 actions prioritaires.

## Étapes
| # | Agent | Tâche | Livrable | Dépend de | Parallèle |
|---|---|---|---|---|---|
| 1 | analyste-video (Sacha, imposé) | Pour chacune des 4 URLs (-50BGEYgMr4, -g_mz75HR7o, wtDDjBOfTZo, QoQBzR1NIqI), récupérer titre, chaîne et durée. Récupérer les sous-titres avec yt-dlp (fr d'abord, sinon en), sans télécharger la vidéo (`--skip-download`, `--write-subs --write-auto-subs`). Convertir avec `.claude/scripts/vtt2txt.py` si utile. Signaler toute vidéo sans sous-titres au lieu de l'analyser de mémoire. Tenter de lire la 5e analyse `archives/youtube/20261202-1903-analyse-video-4-niveaux/livrable-final.md`. Elle est INTROUVABLE : le Glob sur `archives/youtube/**/livrable-final.md` ne renvoie rien. Sacha vérifie une dernière fois (autre chemin possible, `travaux/en-cours/`, `registre.md`). Si elle reste introuvable, le rapport le dit en tête, la 5e vidéo n'est ni inventée ni reconstituée, et tous les décomptes portent sur 4 vidéos au maximum. | `travaux/en-cours/20261203-0900-synthese-4-videos/analyste-video-v1.md` (rapport unique) | aucune | non |
| 2 | controleur (automatique, lancé par la session principale) | Contrôle du rapport selon les critères ci-dessous, avec la difficulté et le numéro de tour. | `controle-analyste-video-v1.md` | 1 | non |
| 3 | ceo (automatique) | Re-validation, `livrable-final.md`, archivage, registre. | `livrable-final.md` | 2 VALIDÉ | non |

Un seul agent métier : les 4 vidéos sont traitées dans le même rapport. Pas de parallélisme utile, car un rapport unique exige une vue d'ensemble pour les points communs.

## Structure imposée du rapport (ordre)
1. Fiche par vidéo : titre, chaîne, durée, 3 lignes maximum. Cela inclut la 5e si elle est retrouvée.
2. POINTS COMMUNS, du plus récurrent au moins récurrent, avec "N vidéos sur M" pour chacun.
3. IDÉES LES PLUS PERTINENTES : pour chacune, quoi / pourquoi / application concrète au QG (agents, pipeline, `.claude/`, `memoire/`, Notion, n8n).
4. CONTRADICTIONS ou affirmations douteuses entre vidéos, avec verdict.
5. Conclusion : 5 actions prioritaires précises.

Chaque affirmation est marquée "Vidéo" (dit dans les sous-titres) ou "Interprétation" (avis de Sacha). Ton imposé : zéro blabla, zéro généralité, chaque ligne apprend un fait ou dit quoi faire.

## Critères de réussite
- [ ] Un seul fichier .md de rapport, dans le dossier de la mission.
- [ ] Les 5 sections sont présentes dans l'ordre demandé.
- [ ] Chaque vidéo analysée a une fiche avec titre, chaîne, durée et 3 lignes maximum. Titres et durées correspondent aux métadonnées yt-dlp, sans valeur inventée.
- [ ] Pour chaque vidéo, la langue des sous-titres utilisée (fr, en, auto ou manuels) est indiquée. Toute vidéo sans sous-titres est signalée explicitement et n'est pas analysée de mémoire.
- [ ] La 5e analyse est signalée INTROUVABLE (chemin cité), sans contenu inventé. Sinon, si elle est retrouvée, elle est intégrée et marquée comme reprise.
- [ ] Chaque point commun indique le nombre de vidéos où il apparaît ("N/M"), et les points sont triés par ordre décroissant. Le décompte est vérifiable : les vidéos concernées sont nommées.
- [ ] Les idées pertinentes ont chacune quoi, pourquoi et application concrète au QG. L'application cite un fichier, un agent ou un outil réel du QG.
- [ ] Les contradictions ou affirmations douteuses sont présentes avec un verdict. Si aucune n'existe, le rapport le dit explicitement.
- [ ] Les 5 actions prioritaires sont précises : chacune a un quoi, un où et un critère de fait.
- [ ] La distinction "Vidéo" / "Interprétation" est visible partout. Aucun chiffre, citation ou fait absent des sous-titres.
- [ ] Aucune généralité creuse. Aucun emoji. Rapport en français.
- [ ] Les sous-titres ont été obtenus sans télécharger la vidéo. Cela se vérifie par la trace de la commande yt-dlp ou par l'absence de fichier vidéo dans le dossier.

## Difficulté
3. Les sous-titres sont bruts et multi-sources, avec risque d'absence. La synthèse transversale est exigeante, et il faut gérer la 5e analyse manquante.

## Pôle d'archivage
youtube

## Points d'attention
- La 5e analyse est introuvable (Glob vide sur `archives/youtube/**/livrable-final.md`). Hypothèse : le fichier n'a pas été archivé ou le dossier a un autre nom. Le rapport signale l'absence, et les décomptes passent de "/5" à "/4". Pas de BLOQUANT : la demande reste faisable sans elle.
- Risques côté yt-dlp : sous-titres auto de qualité variable, vidéo sans sous-titres fr ni en, limitation réseau. Si une vidéo n'a aucun sous-titre, la signaler et ne pas la résumer de mémoire. Elle compte comme absente dans les décomptes.
- Les sous-titres auto peuvent déformer les noms propres et les chiffres. Sacha signale toute donnée chiffrée douteuse au lieu de la corriger de tête.
- Application "au QG" : Sacha lit `CLAUDE.md` et `memoire/profil.md` pour que les actions collent au pipeline réel (agents, contrôleur, CEO, archiviste). Elles ne doivent pas rester génériques.
- Le contrôle de Hugo doit vérifier les décomptes de points communs en recoupant avec les fiches.
