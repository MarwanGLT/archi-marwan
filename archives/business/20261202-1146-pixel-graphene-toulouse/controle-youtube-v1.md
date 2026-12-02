# Contrôle — youtube v1

## Verdict : REFUSÉ

## Notes
| Critère | Note /5 | Commentaire |
|---|---|---|
| Répond à la demande | 4 | 1 vidéo, titre/chaîne/URL/date, 5 enseignements, lien avec la rentabilité. La vidéo porte sur un Pixel 9 Pro XL et pas sur la revente, mais c'est signalé. |
| Exactitude | 3 | Les enseignements 1 à 4 sont tous dans la transcription, horodatages corrects. En revanche, le point 1 laisse ouverte une contradiction facile à trancher, et les vues des autres vidéos (834k, 2,4M) n'ont pas de source. |
| Actionnable | 3 | Le point 1, le plus utile pour la fiche client, se termine par « À vérifier » alors qu'une recherche suffit à trancher. |
| Adapté à Marwan | 4 | Orienté vente et SAV client, concret. |
| Clarté | 4 | 8 lignes, structure nette. Le point 1 est trop long. |
| Critères du plan | 3 | youtube : les 3 critères sont cochables. Commun « chiffres sourcés » : non coché, à cause des vues des vidéos tierces. |

## Vérifications faites
- Titre « GrapheneOS on a Pixel - Is It Worth It? », chaîne Real World Review → oEmbed YouTube (youtube.com/oembed?url=...GFvNu3ABYnQ) → OK. Date, durée et vues non vérifiables (page YouTube illisible) : acceptées sous réserve.
- Enseignements 1 à 4 (alerte bootloader 01:01, Pixel 4 XL bloqué 01:31, pas de déverrouillage facial 01:31/04:01, pas de RCS 05:31, réseau/capteurs 02:31, mot de passe de contrainte 04:01, port USB-C 04:30, 3 profils avec Molly/Accrescent/Aurora 05:01-07:30) → yt/GFvNu3ABYnQ.en.txt → OK, tout y figure.
- Reverrouillage du bootloader → https://grapheneos.org/install/web : « Locking the bootloader is important as it enables full verified boot ». Après reverrouillage, un avis jaune reste affiché au démarrage → le doute est donc tranché : la doc officielle exige le reverrouillage, et le conseil du youtubeur est à écarter.
- 834k vues (« It's Time To Quit Android ») et 2,4M (LTT) → aucune URL → NON SOURCÉ.

## Corrections obligatoires
1. Point 1 : remplacer « Point douteux... À vérifier » par la conclusion tranchée : la doc officielle (grapheneos.org/install/web) impose de reverrouiller le bootloader, le conseil contraire de la vidéo est écarté, et un avis jaune reste affiché au démarrage même après reverrouillage. C'est ce qu'il faut annoncer au client. Raccourcir le point à 2 phrases.
2. Point 5 : ajouter les URL des vidéos « It's Time To Quit Android » et LTT pour justifier 834k et 2,4M, ou supprimer ces chiffres et garder seulement les 262k vues de la vidéo analysée.
3. Point 2 (mineur, à faire en même temps) : préciser que l'absence de déverrouillage facial vaut aussi pour le Pixel 9 standard, qui est le modèle visé par le plan, et pas seulement pour le Pro XL de la vidéo. Ne garder que ce que la vidéo ou la doc GrapheneOS permet d'affirmer.

## Suivi des corrections précédentes
- Sans objet (v1).
