---
name: recuperer-sous-titres
description: Récupérer les sous-titres et les métadonnées d'une vidéo YouTube (sans télécharger la vidéo) pour l'analyser. À utiliser par l'agent analyste-video avant toute analyse de vidéo.
---

# Récupérer les sous-titres d'une vidéo

But : obtenir le texte parlé d'une vidéo + ses métadonnées, sans télécharger la vidéo, de façon fiable et sans se faire limiter.

## Méthode (une langue par appel)

Demander plusieurs langues dans un seul appel provoque des erreurs HTTP 429 (trop de requêtes). Fais donc **une langue à la fois**, et ne tente l'anglais que si le français est absent.

1. Métadonnées (titre, chaîne, durée) :
   ```
   yt-dlp --skip-download --print "%(title)s | %(uploader)s | %(duration_string)s" <URL>
   ```
2. Sous-titres français d'abord :
   ```
   yt-dlp --skip-download --write-auto-subs --write-subs --sub-langs "fr-orig,fr" --sub-format vtt -o "sous-titres/%(id)s.%(ext)s" <URL>
   ```
3. Seulement si aucun fichier `.fr*.vtt` n'a été écrit, essayer l'anglais :
   ```
   yt-dlp --skip-download --write-auto-subs --write-subs --sub-langs "en-orig,en" --sub-format vtt -o "sous-titres/%(id)s.%(ext)s" <URL>
   ```
4. Convertir le `.vtt` en texte propre (sans doublons) :
   ```
   python .claude/scripts/vtt2txt.py sous-titres/<id>.<lang>.vtt --out sous-titres
   ```
   Option `--timestamps` pour garder des repères horaires.

## Sur Windows
Remplacer `python` par `py` si `python` n'est pas reconnu. yt-dlp s'installe avec `py -m pip install yt-dlp`.

## Règles
- Ne jamais télécharger la vidéo (toujours `--skip-download`).
- Si la vidéo n'a aucun sous-titre, le dire clairement : l'analyse à partir du texte est alors impossible.
- Noter dans le rapport la langue et le fait que les sous-titres sont automatiques (indice : fautes de transcription sur les noms propres).
