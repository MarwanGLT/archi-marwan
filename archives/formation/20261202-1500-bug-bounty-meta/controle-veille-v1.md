# Contrôle — veille v1

## Verdict : REFUSÉ

## Notes
| Critère | Note /5 | Commentaire |
|---|---|---|
| Répond à la demande | 3 | "Rapports acceptés" non traité (seulement les non acceptés). Les 3 "programmes" sont des plateformes, aucun programme précis d'entrée n'est nommé. YesWeHack quasi vide. |
| Exactitude | 3 | Primes, âge, 6 mois, safe harbor, HackerOne, Intigriti : OK. Mais Linkshim contradictoire, liste de domaines inexacte, résumé "les trois interdisent DoS et ingénierie sociale" non étayé. |
| Actionnable | 4 | Étapes finales concrètes. |
| Adapté à Marwan | 4 | Cohérent (19 ans, accord parental inutile, Dojo, PortSwigger). |
| Clarté | 3 | Environ 900 mots, soit près du double de la limite d'une page ; "Tendances" est du remplissage. |
| Critères du plan | 3 | Voir corrections : 7 éléments non tous couverts, "exactement 3 programmes" discutable, longueur dépassée. |

## Vérifications faites
(lecture de pages publiques uniquement, aucun test ni requête applicative)
- Primes RCE mobile 300k, ATO 130k, deep link 130k/65k/25k, Muse 5k-300k, WhatsApp Private Processing 300k → bugbounty.meta.com/payout-guidelines → OK
- 2FA bypass 20k, minimum 500 USD, Hacker Plus jusqu'à +30 % → bugbounty.meta.com (accueil, astérisque "*" présent sur les montants) → OK
- Âge 14 ans + accord parental, consentement écrit pour les comptes, révocation à 6 mois, safe harbor (plainte pénale et action civile) → bugbounty.meta.com/terms → OK
- HackerOne : accord avant divulgation même après correctif, politique IA, sanctions dont ban 12 mois → hackerone.com/policies/code-of-conduct → OK
- Intigriti : hors périmètre signalé sans prime, accord écrit avant divulgation, 48 h, IA, safe harbor → kb.intigriti.com code of conduct → OK
- Liste des domaines in-scope → bugbounty.meta.com/scope → PARTIELLEMENT FAUX : la page cite www.whatsapp.com (pas whatsapp.com), fb.me, thefacebook.com, meta.ai, oculus.com, meta.com/quest, mapillary.com, freebasics.com, muse.ai, absents de la veille. La veille présente la liste comme "confirmée".
- Exclusions → scope : la page range les open redirects via Linkshim parmi les types non acceptés ; la veille écrit "Linkshim accepté" → contradiction, FAUX ou au moins non vérifié.
- Inéligibles : "monoidics.com" et "fbrell.com" non retrouvés dans ma lecture ; en revanche accountkit.com, alpha.whatsapp.com, media.whatsapp.com sont cités par la page et omis. À revérifier.
- "Ray-Ban Meta" : la page d'accueil écrit "Ray-Ban Stories" ; "Tiers WordPress VIP, Page.ly exclus" non retrouvé.

## Corrections obligatoires
1. Exclusions, ligne Linkshim : relire https://bugbounty.meta.com/scope/ et écrire exactement ce que dit la page sur les open redirects et Linkshim. Si le doute persiste, le marquer "non vérifié". Ne pas affirmer "Linkshim accepté".
2. Périmètre : corriger la liste des domaines d'après la page (www.whatsapp.com, fb.me, meta.ai, oculus.com, etc.) ou écrire "liste partielle, voir la page". Retirer ou vérifier "monoidics.com", "fbrell.com", "WordPress VIP, Page.ly" et "Ray-Ban Meta" (la page dit Ray-Ban Stories). Ajouter les inéligibles manquants (accountkit.com, alpha/media.whatsapp.com).
3. Rapports acceptés : ajouter une ligne "rapports acceptés" (ce que Meta attend : impact sécurité ou vie privée démontré, reproductible, etc., avec source), distincte des non acceptés. Corriger l'intitulé actuel "Rapports non acceptés".
4. Point 5 de "À retenir" : "Les trois interdisent DoS et ingénierie sociale" n'est confirmé que pour HackerOne. Reformuler ou marquer YesWeHack et Intigriti comme non vérifié sur ce point.
5. Programmes d'entrée : le plan demande 3 programmes accessibles. Nommer un programme public précis par plateforme (ex. un VDP ou programme à périmètre large, avec son URL de règles), ou expliquer clairement que seules les plateformes ont été lues et pourquoi. Pour YesWeHack, trouver une page de règles lisible (la page publique de politique de programme ou la charte) au lieu de s'appuyer sur un "résumé de recherche".
6. Longueur : ramener à une page (environ 450 à 500 mots). Supprimer "Tendances", condenser "À retenir" et "Ce qu'il faudrait faire".
7. Mentionner que les montants Meta portent un astérisque sur la page (conditions, "up to"), et garder la mention "plafonds, non garantis".

## Suivi des corrections précédentes
- Aucune (tour 1). Règle absolue : respectée d'après le livrable ; je n'ai moi-même fait que lire des pages publiques.
