# Juridique — Bug bounty (Meta) : droits, limites, primes (v1)

Lectures en ligne du 02/12/2026, pages publiques uniquement. Aucun test, scan ni requête sur un système de Meta ou de tiers n'a été fait. VÉRIFIÉ = page officielle lue ce jour (en synthèse, pas le texte brut) ; PARTIEL = extrait ou recherche seulement ; NON VÉRIFIÉ = connaissance générale, non lue.

## Réponse courte
1. Tester un système sans autorisation est un délit (art. 323-1). Le règlement d'un programme est ton autorisation, mais seulement pour le périmètre « in scope » et dans ses règles.
2. Le safe harbor est une promesse de Meta (pas de plainte, pas d'action civile). Il ne lie ni le procureur, ni les tiers (autres utilisateurs, hébergeurs). Hors périmètre, tu n'as aucune protection.
3. Les primes sont imposables et soumises à cotisations. Statut à faire confirmer par un comptable ou l'URSSAF avant le premier gain.

## Ce que dit la loi
| Règle | Obligatoire ? | Source |
|---|---|---|
| Accès ou maintien frauduleux dans un système : 3 ans et 100 000 € ; 5 ans et 150 000 € si suppression, modification ou dysfonctionnement ; 7 ans et 300 000 € pour les systèmes de données personnelles de l'État. En vigueur depuis le 26/01/2023. | Interdit | Code pénal art. 323-1, https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006418316 (VÉRIFIÉ) |
| Extraire, reproduire, transmettre, modifier des données frauduleusement : 5 ans et 150 000 € (7 ans et 300 000 € État). Copier des données d'un autre utilisateur, même « pour prouver », entre ici. | Interdit | Art. 323-3, https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006418320 (VÉRIFIÉ, modifié par la loi 2015-912) |
| Entrave au fonctionnement (323-2) et détention d'outils de piratage sans motif légitime (323-3-1) : textes non lus ce jour. Un test qui ralentit ou fait tomber un service relève du risque 323-2. | Interdit | Non lus (NON VÉRIFIÉ) |
| Safe harbor Meta : autorisation de tester les systèmes in scope (référence au CFAA américain) ; Meta s'engage à ne pas déposer plainte ni agir au civil, couvre les violations « accidentelles ou de bonne foi », et déclarera publiquement ton action « autorisée » en cas de litige avec un tiers. | Condition de ta protection | https://bugbounty.meta.com/terms/ (VÉRIFIÉ en synthèse, 02/12/2026) |
| Tests uniquement sur ton compte, des comptes de test, ou avec consentement écrit du propriétaire (à produire sur demande). Accès accidentel à des données : arrêter, prévenir Meta, supprimer. | Obligatoire (règlement) | Idem |
| Divulgation : laisser un délai raisonnable avant toute publication ; passer par les canaux du programme. | Obligatoire (règlement) | Idem |
| Éligibilité : 14 ans minimum, pas employé ou proche d'un employé Meta, pas de pays sous sanctions américaines. Primes non réclamées sous 6 mois : annulées. Tu as 19 ans : OK. | Obligatoire | Idem |
| Signalement à l'ANSSI : la personne de bonne foi qui signale une vulnérabilité à l'ANSSI seule est dispensée de dénonciation (art. 40 CPP) et l'ANSSI protège son identité. Ce n'est pas une immunité pénale pour avoir testé. | Option | Code de la défense L2321-4, via recherche (PARTIEL) ; article Légifrance non lu (lien en 404) |
| Primes : micro-entreprise BNC non réglementé, cotisations 25,6 % du CA (27,8 % avec versement libératoire). Plafond 83 600 €. Abattement micro-BNC 34 %. Versement libératoire de l'impôt : 2,2 % du CA, sous conditions de revenu. | Obligatoire si activité déclarée | https://entreprendre.service-public.gouv.fr/vosdroits/F36232 ; /F32353 ; /F23267 (VÉRIFIÉ, F23267 mis à jour le 13/05/2026 ; taux 2026) |
| Primes en nom propre sans micro-entreprise (activité occasionnelle) : régime et cotisations possibles différents. | À confirmer | NON VÉRIFIÉ, page non lue |
| Primes versées depuis l'étranger (Meta) : déclaration du CA et conversion en euros, TVA éventuelle. | À confirmer | NON VÉRIFIÉ, pages non lues |

## Risques si on ne fait rien
| Risque | Gravité |
|---|---|
| Test hors périmètre ou sur un compte tiers sans écrit : art. 323-1 / 323-3, safe harbor inopérant | Très élevée |
| Publication avant correction, ou preuve avec données d'autrui | Élevée |
| Primes non déclarées (fisc, URSSAF) | Moyenne à élevée |
| Test depuis le réseau ou le matériel d'un employeur ou d'un lycée | Moyenne (NON VÉRIFIÉ) |

## Ce qu'il faut faire
1. Relire la page des règles de chaque programme avant chaque session, car elles changent. Noter la date.
2. Rester strictement dans le périmètre listé. Un doute = ne pas tester, écrire au programme.
3. Créer et utiliser ses propres comptes de test. Jamais de compte réel d'autrui.
4. Arrêter dès qu'une donnée tierce apparaît, la signaler, ne rien copier ni conserver.
5. Garder un journal daté de tes actions (preuve de bonne foi).
6. Avant la première prime : demander à un comptable ou à l'URSSAF si ton activité « audits de sites » déjà déclarée (statut non confirmé) peut les inclure. Taux à confirmer pour l'année du gain.
7. Alternance : vérifier le contrat (exclusivité, concurrence) ; statut actuel inconnu.

## Incertitudes
- Les programmes tiers (HackerOne, YesWeHack, Intigriti) ont chacun un safe harbor distinct, non lu ici.
- Le texte de Meta est lu en synthèse : relire la page avant de tester. Le safe harbor peut avoir changé.
- Aucune jurisprudence française sur le bug bounty n'a été lue.

*Informations juridiques générales, pas un avis d'avocat : pour un litige ou un contrat engageant, consulter un avocat ou un juriste.*
