# Analyse vidéo — TikTok @charles.delatour (v2)
Date : 2026-12-09
Vidéo : https://www.tiktok.com/@charles.delatour/video/7714401455821688097
Statut : BLOQUÉ à l'étape transcription. Aucun contenu analysé.

## Fait
- ffmpeg 9.1 (Gyan.FFmpeg) installé via winget, portée utilisateur. Actif après redémarrage du shell (alias dans WinGet\Links).
- Audio téléchargé : sources/7714401455821688097.mp3 (3,09 Mo). Note : yt-dlp a affiché "ffprobe and ffmpeg not found" au post-traitement, car le PATH n'était pas encore rafraîchi. Le fichier est probablement l'audio brut renommé en .mp3, non vérifié.

## Bloqué : installation de Whisper (2 tentatives échouées)
Python 3.15.2 est la seule version installée, trop récente pour les paquets.
1. `pip install --user faster-whisper` : échec à la compilation de la dépendance `av` (erreur Cython, pas de wheel pour 3.15).
2. `pip install --user --only-binary=:all: openai-whisper` : "No matching distribution found" (pas de wheel pour 3.15).
Pas de transcription, donc pas de transcription.md ni de résumé : je n'invente rien.

## Pour débloquer (à valider par Marwan)
Installer Python 3.12 en parallèle, portée utilisateur (`py install 3.12` ou `winget install Python.Python.3.12 --scope user`), créer un venv avec 3.12, `pip install faster-whisper`, modèle small, langue fr. Les wheels existent pour 3.12. Ensuite je transcris le fichier déjà téléchargé.

## Rappel (métadonnées v1, observées)
202 s, 30 200 vues, 3 407 likes. Légende : "Utilisez obsidian ou graphify, utile seulement pour ceux qui veulent ...".
