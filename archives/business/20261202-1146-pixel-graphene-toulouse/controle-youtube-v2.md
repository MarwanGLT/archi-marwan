# Contrôle — youtube v2

## Verdict : VALIDÉ

## Notes
| Critère | Note /5 | Commentaire |
|---|---|---|
| Répond à la demande | 5 | 1 vidéo, titre, chaîne, URL et date, 5 enseignements, lien avec la rentabilité. La limite « pas de vidéo sur la revente elle-même » est indiquée. |
| Exactitude | 4 | Les conclusions sont justes et vérifiées (reverrouillage, pas de déverrouillage facial sur Pixel 9, pas de RCS). Deux renvois à la source sont imprécis (voir réserves), sans effet sur ce qu'on dira au client. |
| Actionnable | 5 | Le point 1 est tranché : quoi faire et quoi annoncer au client. Le point 4 donne 3 formules de préconfiguration à vendre. |
| Adapté à Marwan | 4 | Orienté vente et SAV, concret. |
| Clarté | 4 | 7 lignes de contenu, structure nette. Point 2 un peu long. |
| Critères du plan | 5 | youtube : les 3 critères sont cochables. Général : 10 lignes ou moins, pas d'emojis, plus de chiffres non sourcés. |

## Vérifications faites
- Titre, chaîne et URL → oEmbed YouTube (contrôle v1) → OK.
- Enseignements 3 et 4 (02:31, 04:01, 04:30, 05:01-07:30) → yt/GFvNu3ABYnQ.en.txt → OK.
- Reverrouillage du bootloader exigé → https://grapheneos.org/install/web (contrôle v1) → OK.
- Pas de déverrouillage facial sous GrapheneOS sur Pixel 9 standard → https://discuss.grapheneos.org/d/16494-feature-request-face-unlock-on-google-pixel-9-pro et https://discuss.grapheneos.org/d/9878-face-unlock-on-pixel-8 (sur les Pixel 8 et 9, le déverrouillage facial passe seulement par la caméra, ce que GrapheneOS juge non sécurisé) → OK sur le fond.
- « Le testeur présente l'absence de visage comme une limite de GrapheneOS, pas du modèle » → transcription 01:31-02:00 : « The Pixel 4 gave me face unlock, but not on the Pixel 9 Pro XL » → IMPRÉCIS. Le testeur dit justement que ça dépend du modèle. La conclusion pour le Pixel 9 reste juste, mais pour une autre raison : c'est vrai pour tous les Pixel récents.
- « Avis jaune affiché à chaque démarrage (01:01) » → à 01:01, la vidéo parle du message « bootloader déverrouillé », pas de l'avis jaune qui reste après reverrouillage. Ce fait vient de la doc GrapheneOS, pas de la vidéo → renvoi imprécis, fait exact.
- Date 18/05/2025, durée 9:32, 262k vues → non vérifiables (page YouTube illisible), acceptés sous réserve comme en v1.

## Réserves non bloquantes (à reprendre par le CEO dans livrable-final.md)
1. Point 1 : rattacher l'avis jaune à la doc GrapheneOS et pas à 01:01 de la vidéo.
2. Point 2 : remplacer la justification par « GrapheneOS n'active pas le déverrouillage facial sur les Pixel 8 et 9 car il passe seulement par la caméra » (source : forum GrapheneOS), et supprimer « la FAQ GrapheneOS n'en parle pas » (non vérifié, inutile).

## Suivi des corrections précédentes
- (1) Point 1 bootloader tranché avec la doc officielle, en 2 phrases : faite.
- (2) Vues des vidéos tierces sans source supprimées, 262k seules conservées : faite.
- (3) Pixel 9 standard précisé pour le déverrouillage facial : faite. La conclusion est juste, mais la justification est imprécise (réserve 2).
