# Plan — 20261202-1337-nouveau-business-services

## Objectif
Marwan reçoit une décision argumentée : quel service vendre en premier, à des organisations ou à des particuliers, parmi un comparatif chiffré de nouvelles pistes ET de ses offres existantes (audit de site, Lucide, réparation). Ce service ne demande pas de stock, Marwan le mène seul et il est compatible avec son BTS et son stage. Il est livré avec une offre prête à tester et un plan de test terrain sur 30 jours.

Cadre à respecter (QUESTIONS_TRANCHEES.md, 05_DECISIONS.md) : pas de stock, service/digital, mené seul, padel écarté. « Nous allons tous ensemble travailler » dans la demande veut dire que les agents préparent et outillent le travail. C'est Marwan seul qui vend et réalise la prestation. Aucun agent ne rouvre ces points.

## Étapes
| # | Agent | Tâche | Livrable | Dépend de | Parallèle |
|---|---|---|---|---|---|
| 1 | `veille` | Repérer la demande réelle pour des services sans stock accessibles à un étudiant BTS SIO SISR près de Toulouse, et à distance (Marwan est aussi à Tanger). Couvrir 8 pistes minimum, dont obligatoirement les 3 offres existantes : audit de site, Lucide (IA et automatisation pour petits commerçants), réparation (en notant qu'elle demande des pièces, donc un peu de stock). Pistes nouvelles possibles, liste non fermée : infogérance et maintenance IT de TPE, sécurisation de base des TPE (sauvegardes, MFA, Wi-Fi invités), assistance informatique à domicile pour les particuliers, sensibilisation au phishing, création ou refonte de sites vitrines, automatisation n8n. Pour chaque piste : cible, signes de demande (recherches, annonces, appels d'offres de TPE, avis), 2 à 3 concurrents locaux ou en ligne avec leurs prix publics, niveau de saturation. Vérifier aussi, sans rien affirmer sans source, si l'assistance informatique à domicile ouvre droit au crédit d'impôt des services à la personne. | `veille-v1.md`, 1 tableau de 8 pistes ou plus + 1 fiche courte par piste, 2 pages max, chaque prix et chiffre sourcé et daté (URL + date du relevé). Écrire « non trouvé » plutôt qu'inventer. | demande.md, profil.md, 06_OFFRES_VALIDATION_TERRAIN.md | Oui, avec 2 |
| 2 | `finance` | Poser le cadre de rentabilité commun à toutes les pistes de service, indépendamment des pistes choisies : statut adapté à un étudiant de 19 ans (micro-entreprise, BNC ou BIC prestations de services), taux de cotisations 2026, plafonds, franchise de TVA, ACRE, impact éventuel sur les bourses et le rattachement fiscal (à signaler comme point à vérifier si incertain). Ensuite, poser le temps disponible réaliste (hypothèse à expliciter, par exemple 6 à 8 h par semaine hors stage du 4 janvier au 5 février 2027, presque 0 pendant le stage) et en tirer un taux horaire net minimal et un objectif de CA mensuel réaliste. Fournir une formule simple (prix, temps, cotisations, frais) que business appliquera à chaque piste. | `finance-v1.md`, 1 page et demie max, avec les taux et plafonds sourcés (sources officielles : urssaf.fr, service-public.gouv.fr, economie.gouv.fr), la formule de marge nette par heure et les hypothèses de temps visibles. | demande.md, profil.md, 03_ETAT_ACTUEL.md, PRIORITES.md | Oui, avec 1 |
| 3 | `business` | Comparer toutes les pistes de veille, offres existantes comprises, avec une grille notée sur 5 critères pondérés : demande prouvée, marge nette par heure (formule finance), compatibilité avec le temps et le cap cyber, facilité d'acquisition du premier client, faible risque juridique et de responsabilité. Écarter explicitement les pistes hors cadre (stock, besoin d'une équipe). Sortir un top 3. Pour chacune : offre d'entrée (contenu, livrable client, durée de réalisation), prix d'entrée et prix standard, marge nette par heure, cible précise, canal pour les 3 premiers clients. Dire pour chaque offre existante s'il faut la garder telle quelle, la fusionner dans la nouvelle offre ou la mettre en pause, avec la raison. | `business-v1.md`, 2 pages max : grille de notation complète (une ligne par piste, notes justifiées en une phrase), top 3 détaillé, verdict sur les 3 offres existantes. | `veille-v1.md`, `finance-v1.md` | Non |
| 4 | `direction` | Arbitrer : choisir UNE piste à tester en premier, éventuellement fusionnée avec une offre existante, et dire ce qu'on fait des autres. Vérifier la compatibilité avec PRIORITES.md : la priorité 5 est déjà « un test terrain d'une offre (audit ou Lucide) », il faut dire si la nouvelle piste la remplace ou la complète. Tenir compte du stage du 4 janvier au 5 février 2027. Fixer le test : budget en euros, durée (30 jours max), objectif chiffré (par exemple X prospects contactés, Y rendez-vous, 1 client payant), critères de GO, d'ajustement et d'arrêt. Donner les 5 premières actions datées. | `direction-v1.md`, 1 page max : décision en 3 lignes, 3 raisons chiffrées tirées de business et finance, plan de test, critères de GO, d'ajustement et d'arrêt, 5 actions datées. | `business-v1.md`, `finance-v1.md` | Non |

Ordre d'exécution : lancer 1 et 2 en parallèle, puis 3, puis 4.

Agents volontairement non retenus pour cette mission : `growth`, `redacteur` et `juridique`. Les textes de prospection, les CGV et le contrat ne servent qu'une fois la piste choisie. Ils feront l'objet d'une mission de suite, sur la piste retenue. Les risques juridiques majeurs sont traités dans la grille business (critère risque) et signalés par veille et finance.

## Critères de réussite
- [ ] veille couvre 8 pistes ou plus, dont les 3 offres existantes (audit de site, Lucide, réparation), et aucune piste avec stock ou nécessitant une équipe n'est présentée comme recommandable.
- [ ] Chaque prix concurrent et chaque chiffre de demande a une source (URL) et une date de relevé. Les données manquantes sont marquées « non trouvé » ou « hypothèse ».
- [ ] finance donne les taux de cotisations 2026 et les plafonds de la micro-entreprise pour les prestations de services, avec une source officielle, ainsi qu'une formule de marge nette par heure réutilisable.
- [ ] Les hypothèses de temps disponible (hors stage et pendant le stage) sont écrites noir sur blanc et reprises de façon cohérente par business et direction.
- [ ] business note TOUTES les pistes de veille sur la même grille, avec des pondérations visibles. Les calculs de marge nette par heure sont vérifiables (le contrôleur peut les refaire à la main).
- [ ] business donne un verdict explicite (garder, fusionner ou mettre en pause) pour chacune des 3 offres existantes.
- [ ] direction choisit UNE seule piste, avec budget, durée de 30 jours max, objectif chiffré, critères de GO, d'ajustement et d'arrêt, et 5 actions datées.
- [ ] La décision est compatible avec le stage (4 janvier – 5 février 2027) et avec PRIORITES.md, et le lien avec la priorité 5 est explicite.
- [ ] Aucun livrable ne rouvre une question tranchée : pas de stock, mené seul, padel écarté, SISR, cap cyber.
- [ ] Aucune affirmation fiscale ou juridique non sourcée n'est présentée comme certaine (par exemple le crédit d'impôt des services à la personne, l'effet sur les bourses ou le rattachement fiscal).
- [ ] Ton direct, pas d'emojis, limites de longueur respectées.

## Difficulté
4

## Pôle d'archivage
business

## Points d'attention
- Rien de bloquant : la mission peut démarrer sans poser de question à Marwan.
- Contradiction apparente : la demande dit « nous allons tous ensemble travailler », alors que le cadre tranché dit « mené seul ». Hypothèse retenue : les agents IA outillent, Marwan seul vend et réalise la prestation. Aucune piste ne doit supposer d'associé ni de salarié.
- Temps disponible inconnu : finance pose une hypothèse explicite (6 à 8 h par semaine, quasi 0 pendant le stage) que business et direction reprennent. Si Marwan donne un autre chiffre, il faut recalculer.
- Réparation : elle demande des pièces, donc un peu de stock. Elle reste au comparatif (consigne : ne pas ignorer l'existant), mais ne peut pas être LA nouvelle piste.
- Audit de site : c'est la seule offre déjà vendue à de vrais clients (06_OFFRES_VALIDATION_TERRAIN.md), donc la seule avec une demande prouvée. business doit lui donner cet avantage dans la grille. Le prix d'entrée de l'audit est une question ouverte (10_REGISTRE_OUVERT.md, Q1) : business peut y répondre au passage.
- Lucide reste une hypothèse sans client payant (H1). Sa mise en place est concrète (chatbot, n8n), mais l'offre est trop large : business doit la découper en une offre d'entrée testable.
- Services cyber : Marwan n'a ni certification ni assurance de responsabilité civile professionnelle. Il faut exclure tout test d'intrusion actif sans autorisation écrite, et signaler le besoin d'une RC Pro pour toute intervention sur le système d'un client. Garder l'audit de site en mode passif.
- Mission archivée réutilisable : archives/business/20261202-1146-pixel-graphene-toulouse/. Elle fournit la méthode (prix relevés puis marge nette puis test limité avec critères d'arrêt) et des chiffres fiscaux de micro-entreprise, mais pour de la vente de marchandises (12,3 %). Ces chiffres ne s'appliquent PAS aux prestations de services : finance doit les recalculer.
- Leçon de la mission précédente : une consigne erronée (la garantie de « 12 mois ») venait du contrôle lui-même. Le contrôleur doit vérifier les chiffres fiscaux et juridiques à la source, pas de mémoire.
- Aucun fichier `memoire/epreuve/` n'existe : pas de contrôle renforcé particulier. `bureau/classement.md` est absent, donc le choix des agents s'est fait sur les compétences.
- Rappel à transmettre à chaque agent : avoir la meilleure note en étant le plus utile et le plus exact possible. Signaler une incertitude n'est jamais pénalisé, la cacher l'est lourdement.
