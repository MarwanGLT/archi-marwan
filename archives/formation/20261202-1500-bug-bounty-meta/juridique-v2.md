# Juridique — Bug bounty (Meta) : droits, limites, primes (v2)

Pages publiques lues le 02/12/2026, aucun test ni requête sur un système tiers. VÉRIFIÉ = page lue ce jour (en synthèse) ; PARTIEL = extrait de recherche.

## Réponse courte
Tester sans autorisation est un délit. Le règlement du programme t'autorise seulement dans son périmètre. Les primes sont à déclarer, avec ou sans micro-entreprise. Actions : rester in scope, comptes de test à toi, journal daté, relire les règles avant chaque session, régler le statut avant la première prime.

## Ce que dit la loi
| Règle | Obligatoire ? | Source |
|---|---|---|
| Accès/maintien frauduleux : 3 ans, 100 000 € ; 5 ans, 150 000 € si altération ou dysfonctionnement ; 7 ans, 300 000 € (système État) | Interdit | [Code pénal 323-1](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006418316), en vigueur depuis 26/01/2023 |
| Entrave ou altération du fonctionnement : 5 ans, 150 000 € ; 7 ans, 300 000 € (État). Un test qui fait tomber ou dégrade un service est donc à risque. | Interdit | [323-2](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006418318), depuis 27/07/2015 |
| Extraire, copier, transmettre des données : 5 ans, 150 000 € ; 7 ans, 300 000 € (État). Copier des données d'autrui « pour prouver » entre ici. | Interdit | [323-3](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006418320) |
| Détenir ou fournir des outils conçus pour ces infractions : mêmes peines que l'infraction visée, sauf « motif légitime, notamment de recherche ou de sécurité informatique ». Cet article vise des outils conçus ou adaptés pour attaquer, et l'exception couvre la recherche. Elle ne couvre pas un test hors règlement. | Interdit sauf motif légitime | [323-3-1](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006418323), depuis 20/12/2013 |
| Safe harbor Meta : pas de plainte ni d'action civile pour les violations « accidentelles ou de bonne foi » in scope. Promesse de Meta, elle ne lie ni le procureur ni les tiers. | Condition de ta protection | [bugbounty.meta.com/terms](https://bugbounty.meta.com/terms/) |
| Comptes de test ou consentement écrit du propriétaire ; délai raisonnable avant divulgation ; 14 ans minimum ; primes non réclamées annulées après 6 mois | Obligatoire (règlement) | Idem |
| Primes : activité non commerciale à déclarer (formulaire 2042-C-PRO). Micro-BNC : plafond 83 600 € (page lue, seuil 2026). Abattement 34 % (BOFiP, extrait de recherche : PARTIEL). | Obligatoire | [F32353](https://entreprendre.service-public.gouv.fr/vosdroits/F32353) ; [BOFiP 4807-PGP](https://bofip.impots.gouv.fr/bofip/4807-PGP) |
| Micro-social BNC non réglementé : 25,6 % ; 27,8 % avec versement libératoire. Versement libératoire : 2,2 % du CA, si revenu fiscal de référence N-2 sous un seuil (29 579 € pour une part) | Option | [F36232](https://entreprendre.service-public.gouv.fr/vosdroits/F36232) ; [F23267](https://entreprendre.service-public.gouv.fr/vosdroits/F23267) (mis à jour le 13/05/2026) |
| Activité accessoire : les services rémunérés sont imposables et à déclarer. Les primes de bug bounty ne sont pas citées nommément. | Obligatoire | [justice.fr](https://www.justice.fr/fiche/impot-revenu-faut-declarer-revenus-activite-accessoire) (15/04/2026) |
| Étudiant micro-entrepreneur : rattaché au foyer parental, les revenus s'ajoutent à la déclaration des parents ; sinon déclaration propre. Cotisations micro-sociales dues en plus. | Obligatoire | [F36612](https://entreprendre.service-public.gouv.fr/vosdroits/F36612) (07/04/2026) |

## Ce qu'il faut faire
1. Relire les règles du programme avant chaque session, noter la date. Un doute sur le périmètre : ne pas tester, écrire au programme.
2. Utiliser tes propres comptes de test. Si une donnée tierce apparaît : arrêter, signaler, ne rien conserver.
3. Garder un journal daté de tes actions.
4. Question à confirmer : as-tu déjà une micro-entreprise déclarée ? Le profil ne le prouve pas. Sans micro-entreprise, les primes restent à déclarer. Le régime exact (cotisations en nom propre) n'est pas vérifié : à demander à l'URSSAF ou à un comptable avant la première prime.
5. Si tu es rattaché au foyer de tes parents, les primes s'ajoutent à leur déclaration. Confirmer avec eux avant d'encaisser.
6. Alternance : vérifier clause d'exclusivité et de concurrence dans le contrat.

## Incertitudes
- Non vérifié : régime social des primes sans micro-entreprise, TVA et conversion pour des primes versées de l'étranger, article L2321-4 du Code de la défense (ANSSI), programmes tiers.
- Aucune jurisprudence sur le « motif légitime » (323-3-1) lue.
- Page Meta lue en synthèse.

## Corrections traitées (v2)
1. Longueur : environ 450 mots hors tableau, section Risques fusionnée. 2. 323-2 et 323-3-1 lus. 3. Extrapolations retirées. 4. Primes sans micro-entreprise : déclaration sourcée, régime social non vérifié. 5. Statut présenté en question, statut étudiant ajouté.

*Informations juridiques générales, pas un avis d'avocat : pour un litige ou un contrat engageant, consulter un avocat ou un juriste.*
