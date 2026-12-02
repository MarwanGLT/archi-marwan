# Contrôle — veille v2

## Verdict : VALIDÉ

## Notes
| Critère | Note /5 | Commentaire |
|---|---|---|
| Répond à la demande | 4 | Les 7 éléments Meta sont couverts. Comptes de test traités dans "À retenir" et "Rapports acceptés". Un programme nommé pour YesWeHack ; HackerOne et Intigriti sans programme nommé, mais l'agent le dit clairement et explique pourquoi. |
| Exactitude | 4 | Les points vérifiés sont exacts. Les doutes (liste partielle, YWH, H1, Intigriti) sont signalés. |
| Actionnable | 4 | Étapes concrètes : relire /scope et /terms, Dojo, PortSwigger, choisir H1 et Intigriti à la main, validation juridique. |
| Adapté à Marwan | 4 | 19 ans, pas d'obstacle d'âge, progression des programmes d'entrée. |
| Clarté | 4 | Dépassement de longueur dû aux tableaux, toléré. Plus de remplissage "Tendances". |
| Critères du plan | 3 | "Exactement 3 programmes" n'est pas atteint : 1 programme nommé sur 3. Écart déclaré honnêtement et motivé (annuaires illisibles sans JS). Je n'en fais pas un motif de blocage au tour 2. |

## Vérifications faites
- Périmètre Meta : facebook.com, fb.com, fb.me, thefacebook.com, m.facebook.com, instagram.com, threads.com, messenger.com, meta.ai, web.whatsapp.com, whatsapp.net → bugbounty.meta.com/scope → OK. www.whatsapp.com et oculus.com sont bien cités ; la veille le signale comme "liste partielle". "muse.ai" non retrouvé dans ma lecture, mais couvert par la mention "partiel".
- Inéligibles : fbsbx.com, investor.fb.com, accountkit.com, alpha/media.whatsapp.com → scope → OK. La mention "cités à une lecture seulement" est trop prudente mais honnête.
- Linkshim : la page dit "Any redirect using our Linkshim system is not an open redirect" → OK.
- DoS et ingénierie sociale exclus chez Meta → scope → OK.
- Âge 14 ans avec accord parental, révocation à 6 mois, safe harbor (pas de plainte pénale ni d'action civile) → bugbounty.meta.com/terms → OK.
- Infomaniak Bug Bounty : 58 périmètres, 100 à 7 000 EUR → yeswehack.com/programs/infomaniak-bug-bounty-program → OK.
- Les primes Meta (RCE mobile 300k, prise de compte 130k, 2FA 20k, minimum 500 USD) avaient été vérifiées au tour 1 et n'ont pas changé dans le texte. Je ne les ai pas re-lues au tour 2.
- Règle absolue : j'ai seulement lu des pages publiques. Le livrable déclare la même règle.

## Corrections obligatoires
Aucune.

Remarque non bloquante pour le CEO : dans le livrable final, indiquer que seul YesWeHack a un programme nommé. Marwan doit choisir lui-même un programme HackerOne et un Intigriti, ce que le livrable lui dit déjà de faire.

## Suivi des corrections précédentes
- 1 Linkshim : faite (formulation conforme à la page).
- 2 Périmètre et inéligibles : faite (liste marquée partielle, inéligibles ajoutés, termes douteux retirés).
- 3 Rapports acceptés : faite (ligne dédiée).
- 4 DoS et ingénierie sociale : faite (confirmé seulement pour Meta et HackerOne, non vérifié pour les deux autres).
- 5 Programmes d'entrée : faite en partie. YesWeHack nommé avec sa fiche ; HackerOne et Intigriti non nommés, avec explication.
- 6 Longueur : faite en partie. Plus court, "Tendances" supprimé, dépassement dû aux tableaux toléré.
- 7 Astérisque sur les montants : faite.
