# Contrôle — growth v1

## Verdict : REFUSÉ

## Notes
| Critère | Note /5 | Commentaire |
|---|---|---|
| Répond à la demande | 5 | 2 stories Snap, accroche + visuel + CTA, suivi chiffré, 7 lignes. |
| Exactitude | 3 | Avis jaune, configs Molly/Accrescent/Aurora, limites visage/RCS : justes et alignés sur business. Mais la comparaison "Reconditionné Boulanger 437-458 €, sans config ni prise en main" est trompeuse par omission : un reconditionné Boulanger est vendu avec garantie, et la story 2 n'affiche aucune garantie alors que business-v1 (ligne 8) dit que Marwan, en tant que vendeur pro, doit la garantie légale de conformité. Une pub comparative (art. L122-1 Code de la consommation) doit être objective et vérifiable ; le prix vient d'un snippet de recherche non daté dans la story. |
| Actionnable | 3 | "Swipe up ... pour réserver" : la destination du lien n'est pas indiquée (annonce Leboncoin ? autre ?). Marwan ne sait pas quoi attacher. |
| Adapté à Marwan | 5 | Organique, 0 €, cible étudiants info/cyber, "vie privée jamais anonymat" respecté. |
| Clarté | 4 | Dense mais lisible. |
| Critères du plan | 4 | 2 idées : OK. Accroche/visuel/CTA : OK. Cohérence prix 429 €, offre, 1 vente en 14 jours, stock 1 : OK avec business-v1. |

## Vérifications faites
- Avis jaune au démarrage avec bootloader reverrouillé sous GrapheneOS ("Your device is loading a different operating system") → discuss.grapheneos.org/d/5977, grapheneos.org/install/cli → OK
- Snapchat permet d'attacher un lien à un Snap/story (outil trombone), ouvert par swipe up → cnbc.com/2017/07/05/snapchat-adds-paperclip..., bitly.com/blog/adding-links-to-snapchat → OK (l'hypothèse de l'agent tient)
- Prix Boulanger reconditionné 437-458 € → veille-v1 ligne 7 (snippet, page non ouverte) → cohérent avec veille mais non vérifié sur la page : ne pas l'afficher sans date
- Cohérence avec business-v1 : prix 429 €, 128 Go, 3 configs, 30 min de prise en main, coque + verre, limites visage/RCS, test 14 jours → OK

## Corrections obligatoires
1. Story 2, snap 2 : la garantie manque → ajouter "Garantie légale 12 mois" dans le "Inclus" (cohérent avec business-v1 ligne 8).
2. Story 2, snap 3 : comparaison Boulanger trompeuse par omission → soit la retirer, soit la rendre honnête et datée, par ex. "Reconditionné en grande surface : environ 440-460 € (relevé 12/2026), sans GrapheneOS ni prise en main". Garder les deux côtés avec une garantie.
3. Story 2, CTA : préciser ce que pointe le lien (ex. URL de l'annonce Leboncoin à 429 €), ou ne garder que "réponds PIXEL" s'il n'y a pas d'annonce en ligne.

Note : si le contrôle de business en parallèle fait changer le prix ou l'offre, aligner growth-v2 sur la version business validée.

## Suivi des corrections précédentes
- Sans objet (v1).
