# Juridique — Obligations légales des 3 idées présélectionnées (v1)

Consultations en ligne du 02/12/2026. Légende de fiabilité : VÉRIFIÉ = page officielle lue ce jour ; NON VÉRIFIÉ = règle connue mais page officielle non lue ou en erreur, à confirmer avant de s'y fier.

## Réponse courte
1. Les 3 idées (audit de site, diagnostic cyber TPE, automatisation n8n/Notion) sont légales en micro-entreprise, sans diplôme ni agrément particulier, à condition de respecter les points ci-dessous.
2. Point critique pour l'audit de site et le diagnostic cyber : une autorisation écrite et signée du client avant toute action. Sans elle, tester un système appartenant à un tiers peut relever de l'article 323-1 du code pénal (jusqu'à 3 ans de prison et 100 000 € d'amende).
3. Point bloquant à vérifier par toi seul : ton contrat d'alternance (si tu en as un) ou ton statut. Je ne sais pas si tu es en alternance ni si ton contrat contient une clause d'exclusivité.
4. Classement BNC (25,6 %) confirmé comme hypothèse prudente. L'ACRE a changé en 2026 et divise l'avantage par deux.

## Ce que dit la loi

### A. Statut micro-entreprise (communs aux 3 idées)
| Règle | Obligatoire ? | Source |
|---|---|---|
| Déclarer l'activité (guichet unique) avant de facturer. Ton activité "audits de sites" figure déjà dans ton profil : je ne sais pas si elle est déjà déclarée. À vérifier, une activité exercée sans déclaration est un risque | Obligatoire | Non vérifié ce jour (page de création non lue) : https://entreprendre.service-public.gouv.fr |
| Cotisations : 21,2 % du CA (services BIC), 25,6 % (professions libérales non réglementées BNC), 23,2 % (BNC réglementé Cipav). Vérifié, mise à jour 2026 | Obligatoire | https://entreprendre.service-public.gouv.fr/vosdroits/F36232 |
| Classement de tes 3 services : audit web, audit cyber et conseil en automatisation seront très probablement en BNC non réglementé (25,6 %). Le classement dépend de l'activité déclarée et du code APE, à confirmer lors de la déclaration | Obligatoire (classement) | Taux : F36232. Classement par activité : non vérifié |
| Plafonds 2026 : 83 600 € de CA pour les services et les libéraux, 203 100 € pour la vente | Obligatoire | https://entreprendre.service-public.gouv.fr/vosdroits/F23267 (vérifié) |
| Première déclaration de CA au plus tôt 3 mois après le début d'activité. CA nul : pas de cotisation | Obligatoire | F36232 (vérifié) |
| Franchise de TVA : 37 500 € (tolérance 41 250 €) pour les services, chiffres repris de `veille` | Obligatoire | https://entreprendre.service-public.gouv.fr/vosdroits/F21746 (non relu par moi, chiffre issu de veille) |
| Mention sur les factures "TVA non applicable, art. 293 B du CGI" sous franchise. Page officielle consultée : erreur 404 | Obligatoire | Non vérifié ce jour |
| ACRE : exonération de cotisations ramenée de 50 % à 25 % pour les micro-entreprises créées à partir du 01/07/2026 (décret 2026-69 du 06/02/2026). Demande au plus tard le 60e jour après l'ouverture. Les conditions d'éligibilité et la durée n'ont pas pu être relues. Calcul indicatif : 25,6 % x 0,75 = 19,2 % la première période. Ne pas l'intégrer à la marge sans confirmation | Facultatif (à demander) | https://entreprendre.service-public.gouv.fr/actualites/A18795 (vérifié, publié le 11/02/2026) |
| CFE : exonération l'année de création (déclaration 1447-C-SD à déposer avant le 31/12 de l'année de création), puis réduction de 50 % l'année suivante, et exonération totale si CA inférieur ou égal à 5 000 €. Source consultée via recherche, la page officielle F23999 n'a pas été ouverte | Obligatoire (déclaration) | https://entreprendre.service-public.gouv.fr/vosdroits/F23999 (non ouverte) |

### B. Cumul avec études ou alternance
| Règle | Obligatoire ? | Source |
|---|---|---|
| Cumul salarié et micro-entrepreneur possible si : pas de clause d'exclusivité au contrat, pas de concurrence avec l'employeur, activité hors du temps de travail. Le devoir de loyauté (discrétion, confidentialité, non-concurrence) s'applique même sans clause | Obligatoire | https://entreprendre.service-public.gouv.fr/vosdroits/F23264 (vérifié, mise à jour du 10/04/2026) |
| Si ton employeur d'alternance est dans l'informatique ou la cybersécurité, un service concurrent est risqué. Ne jamais réutiliser son matériel, ses outils ou ses données clients | Risqué | F23264 |
| Étudiant seul (BTS sans alternance) : aucune restriction trouvée. Les règles propres au statut étudiant (bourse, couverture sociale, rattachement fiscal) ne sont pas vérifiées | À vérifier | Non vérifié. Voir aussi https://www.inpi.fr/ressources/formalites-dentreprises/developper-une-activite-complementaire-en-devenant-micro-entrepreneur (non lu) |

### C. Règles spécifiques aux services
| Règle | Obligatoire ? | Source |
|---|---|---|
| Accès frauduleux ou maintien frauduleux dans un système : 3 ans et 100 000 € ; 5 ans et 150 000 € en cas de suppression, modification ou dysfonctionnement | Obligatoire (interdit) | Code pénal, art. 323-1, https://www.legalifrance.gouv.fr (lien lu : https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006418316), vérifié |
| Autorisation écrite signée avant tout audit actif (scan, test de mots de passe, accès aux postes, comptes ou serveurs) : périmètre, systèmes visés, dates, méthodes autorisées, contact d'urgence, engagement de confidentialité, signataire ayant qualité pour engager le client, accord du propriétaire si l'hébergeur ou un prestataire tiers est concerné. Il n'existe pas d'article qui impose ce formalisme, c'est la protection contractuelle contre l'art. 323-1 | Recommandé fortement (de fait indispensable) | Pratique, appuyée sur l'art. 323-1 |
| Audit "passif" de site (lecture de pages publiques, outils standards à usage normal) : moindre risque. Aucun scan agressif, aucune tentative d'accès, aucun test d'injection sans autorisation écrite | Obligatoire (limite) | Raisonnement à partir de l'art. 323-1. Pas de texte spécifique lu |
| Données personnelles vues lors d'un audit : le prestataire devient sous-traitant au sens du RGPD. Il doit un contrat écrit avec le client (art. 28 RGPD), traiter sur instructions, garder confidentialité, notifier toute violation. Guide CNIL du sous-traitant et clauses types disponibles | Obligatoire | https://www.cnil.fr/sites/default/files/atoms/files/rgpd-guide_sous-traitant-cnil.pdf (non lu, trouvé via recherche) ; https://www.service-public.gouv.fr/entreprendre/vosdroits/F24270 (non lu) |
| Registre des traitements du sous-traitant, minimisation : ne stocker aucun mot de passe ni export de données client, supprimer les captures en fin de mission | Obligatoire (registre), Recommandé (suppression) | Art. 30 RGPD, non vérifié ce jour |
| Qualification ANSSI "PASSI" : réservée aux audits pour les opérateurs d'importance vitale, l'État et certains clients réglementés. Non exigée pour un audit privé de TPE à ma connaissance, mais je ne l'ai pas vérifié. Ne jamais prétendre être "certifié" ou "qualifié ANSSI" | Obligatoire (ne pas usurper) | Non vérifié ce jour |
| Conseil juridique rémunéré ("votre site est conforme au RGPD", rédaction de CGV sur mesure) : activité réglementée en dehors des professions autorisées. Rester sur du constat technique, une checklist et des modèles types, avec la mention "ne constitue pas un avis juridique" | Obligatoire (limite) | Loi 71-1130 du 31/12/1971, art. 54 : non vérifié ce jour |
| Pas de promesse de résultat : ne jamais écrire "sécurité garantie", "100 % conforme" ou "classement Google garanti". Obligation de moyens et non de résultat. Pratique commerciale trompeuse sinon | Obligatoire | Code de la consommation, art. L121-2, non vérifié ce jour |

### D. Documents commerciaux, RGPD interne, assurance
| Règle | Obligatoire ? | Source |
|---|---|---|
| Devis ou bon de commande signé précisant périmètre, livrables, délai, prix et exclusions | Recommandé (obligatoire en B2C pour certains montants) | Non vérifié |
| CGV : à communiquer à tout client professionnel qui les demande. Pour les clients particuliers : informations précontractuelles et, à distance, délai de rétractation de 14 jours (début d'exécution possible seulement avec demande expresse du client) | Obligatoire | Code de commerce art. L441-1 et code de la consommation art. L221-18 et suivants, non vérifiés ce jour |
| Mentions légales sur ton site ou ta page d'offre : identité de l'entrepreneur, adresse (celle-ci peut être masquée pour un particulier avec l'hébergeur), numéro SIREN, contact, hébergeur | Obligatoire | Loi 2004-575 (LCEN), art. 6, non vérifié ce jour |
| RGPD pour tes propres prospects et clients : informer (finalité, durée, droits), n'utiliser que les données utiles, base légale du démarchage B2B par mail (intérêt légitime, lien avec l'activité du destinataire, lien de désinscription). Pas d'achat de fichiers sans vérifier le consentement | Obligatoire | RGPD, https://www.cnil.fr (règles B2B non relues ce jour) |
| Démarchage téléphonique de particuliers : opposition Bloctel obligatoire. Les audits ciblent surtout des professionnels : le démarchage B2B est moins encadré mais la CNIL impose l'opposition | Obligatoire | Code de la consommation, art. L223-1, non vérifié ce jour |
| RC professionnelle : non obligatoire pour ces activités (pas de profession réglementée), à ma connaissance. Recommandée avant tout audit cyber ou toute intervention sur les outils d'un client : une erreur peut causer un arrêt de service ou une fuite de données. Coût : non chiffré (pas de devis consulté) | Recommandé | Non vérifié. Demander 2 ou 3 devis (RC pro "conseil informatique") |
| Clause de limitation de responsabilité dans le devis : utile mais ne protège pas contre une faute lourde ni une faute intentionnelle | Recommandé | Code civil, non vérifié |

## Risques si on ne fait rien
| Risque | Gravité |
|---|---|
| Audit actif sans autorisation écrite : poursuite pénale (art. 323-1), perte de clients, aucune assurance mobilisable | Très élevée |
| Contrat d'alternance avec exclusivité ou employeur concurrent : rupture du contrat pour faute | Élevée |
| Activité de services facturée sans déclaration : redressement et sanctions | Élevée |
| Données client conservées sans contrat sous-traitant : manquement RGPD, sanction CNIL possible, perte de confiance | Moyenne à élevée |
| Texte de vente promettant "sécurité garantie" ou "conformité RGPD assurée" : pratique commerciale trompeuse | Moyenne |
| Mauvais classement BIC/BNC ou CFE oubliée : cotisation recalculée | Moyenne |
| Sans RC pro : sinistre à la charge de ton patrimoine personnel | Moyenne |

## Ce qu'il faut faire
1. Cette semaine : vérifier si ton contrat d'alternance existe et s'il contient une clause d'exclusivité ou de non-concurrence. Si l'employeur est dans l'IT ou la cyber, lui demander un accord écrit.
2. Vérifier si ton activité "audits de sites" est déjà déclarée. Sinon la déclarer au guichet unique (code d'activité conseil ou audit informatique, régime BNC) et demander l'ACRE dans les 60 jours après l'ouverture.
3. Prévoir les 3 documents de base (modèles à faire par moi sur demande) : devis avec périmètre, autorisation écrite d'audit, clause sous-traitant RGPD (modèle CNIL).
4. Pour l'audit de site : rester passif tant que l'autorisation n'est pas signée. Pour le diagnostic cyber : autorisation écrite et signée avant toute action ; ne jamais accéder aux postes ou comptes sans le client présent.
5. Ne pas écrire de promesses de résultat dans les textes de vente. Utiliser : "audit de bonnes pratiques et plan de correction priorisé, sans garantie de résultat".
6. Demander 2 ou 3 devis de RC pro conseil informatique avant le premier audit cyber payant.
7. Faire confirmer par un expert (CCI, expert-comptable, ou le conseiller du guichet) le classement BNC et l'ACRE. À ce stade `business` doit calculer la marge avec 25,6 %, sans gain d'ACRE.

## Par idée (synthèse)
| Idée | Risque légal principal | Garde-fous |
|---|---|---|
| 1. Audit de site + plan de correction | Dérive vers du conseil juridique RGPD, scan actif non autorisé | Audit passif, mention "pas un avis juridique", autorisation écrite pour tout test actif |
| 2. Diagnostic hygiène cyber TPE | Art. 323-1, données personnelles, responsabilité en cas d'incident | Autorisation écrite signée, clause sous-traitant, RC pro, aucun accès sans le client, pas de promesse de sécurité |
| 3. Automatisation n8n/Notion | Accès aux comptes et données client, support après livraison | Contrat sous-traitant, comptes créés par le client avec droits limités, durée de support définie dans le devis, outils payants refacturés ou payés par le client |

## Corrections traitées (si v2+)
Sans objet pour la v1.

## Incertitudes signalées
- Non lu ce jour : pages de création d'entreprise, F21746 (TVA), F23999 (CFE), page 293 B (404), textes sur L441-1, L221-18, L121-2, L223-1, LCEN art. 6, loi 71-1130 art. 54, PASSI. Ces règles viennent de ma connaissance générale et doivent être lues avant publication de tout document.
- Statut réel de Marwan (alternance, bourse, âge 19 ans) non connu : l'analyse du cumul reste conditionnelle.
- Prix de la RC pro : non obtenu.
- Éligibilité à l'ACRE et durée : non relues.

*Informations juridiques générales, pas un avis d'avocat : pour un litige ou un contrat engageant, consulter un avocat ou un juriste.*
