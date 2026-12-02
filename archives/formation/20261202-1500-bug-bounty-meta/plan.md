# Plan — 20261202-1500-bug-bounty-meta

## Objectif
Marwan aura entre les mains un dossier de préparation au bug bounty (programme Meta, 3 programmes d'entrée, cadre légal français, plan de 8 semaines avec modèle de rapport) et 5 règles à ne jamais enfreindre, sans qu'aucun système de Meta ou de tiers n'ait été touché.

## RÈGLE ABSOLUE (à répéter à chaque agent)
Aucun agent ne teste, ne scanne et n'interroge un système de Meta ou de tiers (pas de requête vers une application, une API, un compte, un sous-domaine ; pas de scan de ports, pas de fuzzing, pas de recherche de failles). Lecture de pages publiques uniquement (documentation, règlements de programmes, articles, pages légales). Les tests seront faits uniquement par Marwan, à la main, dans le périmètre autorisé. Tout ce qui n'est pas sourcé sur une page publique lue doit être marqué comme incertain.

## Étapes
| # | Agent | Tâche | Livrable | Dépend de | Parallèle |
|---|---|---|---|---|---|
| 1 | veille | Lire les pages publiques du programme Meta (bugbounty.meta.com) et résumer : périmètre, cibles, exclusions, règles, primes par catégorie, comptes de test, rapports acceptés. Lister 3 programmes d'entrée plus accessibles (un parmi YesWeHack, un parmi HackerOne, un parmi Intigriti) avec leurs règles principales. Citer les URL et la date de lecture. Ne pas inventer les montants : écrire "non vérifié" si non lus. | `veille-v1.md`, 1 page max | aucune | oui (avec 2 et 3) |
| 2 | juridique | Expliquer ce que Marwan peut et ne peut pas faire en France : art. 323-1 et suivants du Code pénal (accès et maintien frauduleux, sanctions), portée réelle du safe harbor d'un programme (ce qu'il couvre, ne couvre pas, notamment vis-à-vis du droit français et des tiers), divulgation responsable, déclaration des primes (BNC, micro-BNC ou régime réel, seuils, cotisations URSSAF), et point d'attention lié au statut d'étudiant. Citer les sources publiques (Légifrance, service-public, URSSAF, ANSSI/CNIL si utile). Indiquer ce qui nécessite un avis d'un professionnel. | `juridique-v1.md`, 1 page max | aucune | oui (avec 1 et 3) |
| 3 | formateur | Plan de 8 semaines adapté à un niveau BTS SIO SISR + TryHackMe : vulnérabilités web prioritaires (IDOR, XSS, contrôle d'accès, logique métier), labs gratuits PortSwigger Web Security Academy à faire par semaine (volume horaire réaliste en parallèle des cours et activités), outils (Burp Suite Community, navigateur, notes), modèle de rapport de bug (titre, impact, étapes de reproduction, preuve, correctif suggéré). Les labs se font uniquement sur les environnements fournis par PortSwigger/TryHackMe. | `formateur-v1.md`, 1 page max | aucune | oui (avec 1 et 2) |

Livrable final (`livrable-final.md`) : assemblé par le CEO après validation, avec le plan semaine par semaine et les 5 règles à ne jamais enfreindre. Ce n'est pas une étape d'agent métier.

## Critères de réussite
- [ ] Trois livrables produits en parallèle (`veille-v1.md`, `juridique-v1.md`, `formateur-v1.md`), chacun de 1 page maximum (environ 400 à 500 mots, ou un tableau compact équivalent).
- [ ] Veille : les 7 éléments du programme Meta sont couverts (périmètre, cibles, exclusions, règles, primes par catégorie, comptes de test, rapports acceptés), chacun avec une source URL publique ; tout élément non lu est marqué "non vérifié", sans chiffre inventé.
- [ ] Veille : exactement 3 programmes d'entrée, couvrant YesWeHack, HackerOne et Intigriti, avec leurs règles principales et un lien source.
- [ ] Juridique : art. 323-1 cité avec son contenu et ses peines, et lien avec les articles voisins (323-2, 323-3, 323-3-1 si pertinent) ; les limites du safe harbor sont expliquées (un programme ne lève pas la loi pénale à l'égard des tiers).
- [ ] Juridique : régime fiscal et social des primes (BNC) expliqué avec seuils ou plafonds indiqués avec année de référence et source, ainsi qu'un renvoi vers un comptable ou l'URSSAF pour la décision finale.
- [ ] Formateur : plan sur 8 semaines exactement, chaque semaine avec thème, labs PortSwigger nommés, volume horaire, et objectif vérifiable ; IDOR, XSS, contrôle d'accès et logique métier tous couverts.
- [ ] Formateur : Burp Suite Community présenté (configuration, usage) et un modèle de rapport de bug complet et réutilisable.
- [ ] Aucun agent n'a testé, scanné ou interrogé un système de Meta ou de tiers ; chaque livrable le confirme en une ligne et ne contient que des informations issues de pages publiques ou de connaissances générales signalées comme telles.
- [ ] Les incertitudes sont signalées explicitement, y compris les informations susceptibles d'avoir changé depuis la dernière lecture.
- [ ] Au plus 2 tours de contrôle par livrable ; au tour 2, le CEO peut corriger directement.
- [ ] Le livrable final contient le plan semaine par semaine (8 semaines) et exactement 5 règles à ne jamais enfreindre, cohérentes avec les trois livrables (dont la règle du périmètre autorisé et l'absence de test hors programme).

## Difficulté
3 (recherche sourcée sur sites externes, juridique avec risque d'erreur, plan pédagogique personnalisé). Le contrôleur doit être attentif à la fiabilité des montants et des textes de loi.

## Pôle d'archivage
formation (le cœur de la mission est un plan d'apprentissage de 8 semaines pour devenir chasseur de bugs ; le pôle `it` serait possible, mais aucun travail technique n'est exécuté ici). Les volets veille et juridique sont des sources d'appui.

## Points d'attention
- Aucun point BLOQUANT. La demande est claire.
- Risque principal : un agent qui veut "vérifier" une cible en l'interrogeant. L'interdit est total, y compris pour un simple test de connexion ou un whois/DNS sur des domaines Meta.
- Les pages bugbounty.meta.com peuvent nécessiter JavaScript ou une connexion pour certains contenus (comptes de test, détail des primes). Si illisibles, la veille le marque "non vérifié" et renvoie Marwan vers la page officielle plutôt que d'estimer.
- Hypothèse : Marwan débute en bug bounty ; Meta est un objectif à terme, donc le plan met l'accent sur les bases et sur les programmes d'entrée avant tout test chez Meta.
- Hypothèse : Marwan agirait en son nom propre, éventuellement via une micro-entreprise (il fait déjà des audits de sites) ; le juridique couvre les deux cas (particulier et micro-entrepreneur) et note si le statut déjà existant a un effet.
- Les règles de programme et les primes évoluent : exiger la date de lecture de chaque source.
- Rappel à chaque agent : objectif de meilleure note par utilité et exactitude ; signaler une incertitude n'est pas pénalisé, la cacher l'est lourdement. Si `memoire/epreuve/<agent>.md` existe, le transmettre et demander un contrôle renforcé.
- Les agents sont imposés par Marwan : veille, juridique, formateur. Aucun autre agent (hors contrôleur, CEO, archiviste en aval).
