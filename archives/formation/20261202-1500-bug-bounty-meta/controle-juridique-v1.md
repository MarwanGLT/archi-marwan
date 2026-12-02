# Contrôle — juridique v1

## Verdict : REFUSÉ

## Notes
| Critère | Note /5 | Commentaire |
|---|---|---|
| Répond à la demande | 3 | 323-1, safe harbor et BNC couverts. Mais 323-2 et 323-3-1 non lus, et le cas de la prime en nom propre est laissé "non vérifié". |
| Exactitude | 4 | Tous les points contrôlés sont exacts (voir ci-dessous). Aucune erreur factuelle trouvée. |
| Actionnable | 4 | Liste d'actions concrète (journal, comptes de test, comptable/URSSAF). |
| Adapté à Marwan | 4 | Cohérent avec le profil (19 ans, audits, alternance). Il manque le cas "pas de micro-entreprise", probable pour un débutant. |
| Clarté | 3 | Environ 900 mots et 3 tableaux, soit près du double de la limite d'une page. Redondances : la réponse courte, "Ce qu'il faut faire" et "Risques" répètent la même chose. |
| Critères du plan | 2 | Limite d'1 page non respectée. Critère "323-1 avec articles voisins" seulement partiel. Critère "régime fiscal et social" partiel (micro seulement). |

## Vérifications faites
- Art. 323-1 : 3 ans/100 000 €, 5 ans/150 000 €, 7 ans/300 000 € (État), modifié le 26/01/2023 → Légifrance LEGIARTI000006418316 → OK
- Art. 323-3 : 5 ans/150 000 €, 7 ans/300 000 € (État), modifié par la loi 2015-912 → Légifrance LEGIARTI000006418320 → OK
- Safe harbor Meta : CFAA, pas de plainte ni d'action civile, violations "accidentelles ou de bonne foi", déclaration publique ou au tribunal que l'action était autorisée → bugbounty.meta.com/terms → OK
- Meta : 14 ans minimum, primes non réclamées annulées après 6 mois, consentement écrit pour les comptes tiers, délai raisonnable avant divulgation, pays sous sanctions exclus → bugbounty.meta.com/terms → OK
- Micro-BNC non réglementé : 25,6 % de cotisations, 27,8 % avec versement libératoire (2026) → service-public F36232 → OK
- Plafond 83 600 €, abattement 34 %, versement libératoire 2,2 % : connaissances conformes au barème en vigueur, page F36232 contrôlée seulement pour les 25,6 % et 27,8 % → OK, mais voir correction 4
- Art. L2321-4 Code de la défense et dispense de l'art. 40 CPP pour la personne qui signale à l'ANSSI : connaissance conforme, déjà marqué PARTIEL par l'agent → OK (incertitude honnêtement signalée)
- Non-lecture de 323-2 et 323-3-1 : signalée comme NON VÉRIFIÉ. Honnête, mais la lecture était faisable (Légifrance accessible).

## Corrections obligatoires (si REFUSÉ)
1. Longueur : ramener le livrable à 1 page (environ 400 à 500 mots). Supprimer la section "Risques si on ne fait rien" (redondante) et fusionner "Réponse courte" avec "Ce qu'il faut faire". Un seul tableau de loi, compact.
2. Art. 323-2 et 323-3-1 : lire les textes sur Légifrance et les citer avec leurs peines. Pour 323-3-1, mentionner l'exception du "motif légitime, notamment de recherche ou de sécurité informatique" (utile pour Burp et ses outils). Retirer la mention "NON VÉRIFIÉ" une fois lus. Signaler en une ligne que la jurisprudence sur ce motif n'a pas été lue, si c'est le cas.
3. Supprimer les extrapolations sans source : "ralentit ou fait tomber un service relève du risque 323-2" (à reformuler en conséquence de la lecture du texte) et la ligne "test depuis le réseau d'un employeur ou d'un lycée (NON VÉRIFIÉ)", ou la sourcer.
4. Primes en nom propre sans micro-entreprise : traiter le cas avec une source (service-public ou impots.gouv, activité non commerciale occasionnelle ou régime de la déclaration des revenus non commerciaux). Au minimum, indiquer avec source qu'il faut déclarer les revenus. Associer chaque taux, seuil et plafond à sa page source et à son année (plafond 83 600 € et abattement 34 % rattachés à une page lue, pas seulement F36232).
5. Statut actuel : le profil liste les "audits de sites" comme activité, mais rien n'indique une micro-entreprise déjà déclarée. Écrire cette hypothèse comme question à confirmer, pas comme un fait. Ajouter le point statut étudiant demandé au plan (ex. rattachement au régime étudiant ou fiscal du foyer des parents, avec source) ou dire explicitement qu'il n'a pas été vérifié.

## Suivi des corrections précédentes
- Aucune (tour 1).
