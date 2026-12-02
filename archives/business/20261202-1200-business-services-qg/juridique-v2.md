# Juridique — Obligations légales des 3 idées (audit de site, diagnostic cyber TPE, automatisation n8n/Notion) (v2)

Lectures en ligne du 02/12/2026. VÉRIFIÉ = page officielle lue ce jour. PARTIEL = seulement un extrait ou une synthèse lue, ou le texte exact de l'article n'a pas pu être affiché : à relire sur Légifrance avant de publier un document. Taux, plafonds et ACRE : voir `veille` (vérifiés par le contrôle v1 sur F36232, F32353, A18795), non répétés ici.

## Réponse courte
1. Les 3 idées sont légales en micro-entreprise, sans diplôme ni agrément, si les points ci-dessous sont respectés.
2. Point critique pour l'audit et le diagnostic cyber : autorisation écrite et signée du client avant tout test actif. Sinon, risque de l'art. 323-1 du code pénal (3 ans et 100 000 € ; 5 ans et 150 000 € si suppression, modification ou dysfonctionnement).
3. Point que seul Marwan peut lever : son contrat d'alternance (exclusivité, concurrence). Je ne sais pas s'il en a un.
4. Changement important : Bloctel n'existe plus depuis le 11/08/2026 (démarchage téléphonique de consommateurs interdit sans consentement). L'ancienne règle « opposition Bloctel » de la v1 est caduque.

## Ce que dit la loi
| Règle | Obligatoire ? | Source |
|---|---|---|
| Déclarer l'activité au guichet unique avant de facturer. Je ne sais pas si « audits de sites » est déjà déclarée. | Obligatoire | Page de création non lue : https://entreprendre.service-public.gouv.fr (PARTIEL) |
| Franchise de TVA : 37 500 € (tolérance 41 250 €) pour les services ; seuil unique de 25 000 € abandonné pour 2026. Facture : « TVA non applicable - article 293 B du CGI ». | Obligatoire sous franchise | https://entreprendre.service-public.gouv.fr/vosdroits/F21746 (VÉRIFIÉ 02/12/2026) |
| CFE : exonérée la 1re année (formulaire 1447-C-SD avant le 31/12 de l'année de création), base réduite de 50 % l'année suivante, exonération si CA de référence (N-2) <= 5 000 €. | Obligatoire (déclaration) | https://entreprendre.service-public.gouv.fr/vosdroits/F23999 (VÉRIFIÉ 02/12/2026) |
| Mentions sur devis, factures, tout document commercial : nom et prénom précédés ou suivis de « Entrepreneur individuel » ou « EI », adresse, numéro SIREN. | Obligatoire (forme) | https://entreprendre.service-public.gouv.fr/vosdroits/F37370 (VÉRIFIÉ 02/12/2026, synthèse de page ; la date « 15/05/2022 » vient d'un résultat de recherche non officiel) |
| Cumul salarié / alternant et micro-entreprise : pas d'exclusivité au contrat, pas de concurrence, hors temps de travail, loyauté. Employeur IT ou cyber : service concurrent risqué. | Obligatoire / Risqué | https://entreprendre.service-public.gouv.fr/vosdroits/F23264 (VÉRIFIÉ, mise à jour 10/04/2026) |
| Étudiant sans alternance : aucune restriction trouvée ; bourse, couverture sociale, rattachement fiscal non vérifiés. | À vérifier | Non lu |
| Accès ou maintien frauduleux dans un système : 3 ans / 100 000 € ; 5 ans / 150 000 € ; 7 ans / 300 000 € pour les systèmes de données personnelles de l'État. | Interdit | Code pénal art. 323-1, https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006418316 (VÉRIFIÉ, en vigueur depuis le 26/01/2023) |
| Autorisation écrite signée avant tout audit actif (trame plus bas). Aucun article n'impose ce formalisme : c'est la preuve qu'on n'agit pas « frauduleusement ». | Recommandé fortement | Raisonnement sur l'art. 323-1 |
| Audit passif (pages publiques, usage normal) : risque moindre. Pas de scan agressif, d'injection ou de tentative d'accès sans écrit. | Limite | Raisonnement sur l'art. 323-1, pas de texte spécifique lu |
| Registre du sous-traitant (art. 30 §2 RGPD) : catégories de traitements faits pour le compte de chaque client, transferts hors UE, description générale des mesures de sécurité. La dérogation de l'art. 30 §5 (moins de 250 personnes) ne joue pas si le traitement est non occasionnel, risqué pour les personnes ou porte sur des données sensibles. La CNIL la juge « très limitée en pratique ». Un audit ou une automatisation récurrente = traitement non occasionnel : prévoir le registre. Un audit ponctuel sans donnée personnelle peut ne pas en relever, à confirmer. | Obligatoire (registre) dès que le traitement est non occasionnel | https://www.cnil.fr/fr/le-registre-des-activites-de-traitement (VÉRIFIÉ en synthèse) ; texte de l'art. 30 via CNIL (https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre4) ; EUR-Lex non lu (page vide) |
| Contrat écrit avec le client dès que des données personnelles sont vues (art. 28 RGPD) | Obligatoire | Art. 28 non relu ce jour (PARTIEL). Guide CNIL du sous-traitant, non lu |
| Qualification PASSI (ANSSI) : hors obligation légale, réglementaire ou contractuelle, le choix du niveau de qualification appartient au client. Elle est utilisée notamment pour les audits d'opérateurs d'importance vitale (art. L1332-6-1 code de la défense). Rien trouvé qui l'impose à un audit privé de TPE. Ne jamais se dire « qualifié ANSSI » ou « certifié » sans l'être. | Ne pas usurper | Résultats de recherche citant cyber.gouv.fr ; pages ANSSI renvoyées en 404 ou vides (PARTIEL) |
| Conseil juridique rémunéré à titre habituel (« votre site est conforme RGPD », CGV sur mesure) : interdit sans diplôme de droit ou compétence juridique appropriée. Rester sur constat technique, checklist, modèle type, avec « ne constitue pas un avis juridique ». | Obligatoire (limite) | Loi 71-1130 art. 54, https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000039280601/2026-12-02 (VÉRIFIÉ en synthèse, en vigueur au 02/12/2026) |
| Pas de promesse de résultat (« sécurité garantie », « 100 % conforme »). L121-2 vise les allégations fausses ou trompeuses sur les caractéristiques essentielles, les prix, l'identité et les qualités du professionnel. Il est écrit pour les consommateurs ; pour les clients professionnels, le texte équivalent n'a pas été lu. | Obligatoire | Code de la consommation art. L121-2, https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000044563114 (VÉRIFIÉ en synthèse, version du 28/05/2022). Le mot « résultats attendus » n'apparaît pas dans la synthèse : relire l'article |
| CGV : communication à tout acheteur professionnel qui les demande (L441-1 code de commerce). Pour un particulier : informations précontractuelles et rétractation 14 jours (L221-18), avec demande expresse pour commencer avant la fin du délai (L221-25). | Obligatoire | L441-1 : extrait de recherche, DGCCRF en 403 (PARTIEL). L221-18 et L221-25 : synthèses de recherche, pas le texte Légifrance (PARTIEL) |
| Petits professionnels (5 salariés ou moins) démarchés hors établissement pour un contrat hors de leur activité principale : droits du consommateur (rétractation 14 jours). Utile si tu démarches des TPE à leur local. | Obligatoire | Code de la consommation L221-3, synthèse DGCCRF en recherche (PARTIEL) |
| Mentions légales d'un site professionnel : dénomination, adresse, directeur de la publication, contact, hébergeur. Un éditeur non professionnel peut ne citer que l'hébergeur ; une activité de services ne l'est pas. | Obligatoire | LCEN (loi 2004-575) art. 6 III, résumés de recherche seulement, texte non lu (PARTIEL) |
| Prospection e-mail B2B : pas de consentement préalable si le message a un lien avec la fonction du destinataire ; informer, permettre l'opposition, identifier l'expéditeur. Fichiers achetés : vérifier l'information donnée aux personnes. | Obligatoire | https://www.cnil.fr/fr/la-prospection-commerciale-par-courrier-electronique (VÉRIFIÉ en synthèse) |
| Prospection téléphonique : interdite par défaut depuis le 11/08/2026, sauf contrat en cours ou consentement explicite (1 an maximum), créneaux lundi-vendredi 10h-13h et 14h-20h. Bloctel supprimé. La page lue vise les consommateurs ; la règle pour les professionnels démarchés n'a pas pu être lue (page économie.gouv en 403). | Obligatoire (consommateurs) / À vérifier (B2B) | https://entreprendre.service-public.gouv.fr/actualites/A19003 (VÉRIFIÉ en synthèse) |
| RC professionnelle : non obligatoire à ma connaissance pour ces activités (non vérifié) ; recommandée avant tout audit cyber. Prix non obtenu. | Recommandé | Non vérifié |

## Risques si on ne fait rien
| Risque | Gravité |
|---|---|
| Test actif sans autorisation écrite : poursuite (art. 323-1), aucune assurance mobilisable | Très élevée |
| Alternance avec exclusivité ou employeur concurrent : rupture pour faute | Élevée |
| Activité facturée sans déclaration ; documents sans EI/SIREN | Élevée / Moyenne |
| Données client sans contrat ni registre | Moyenne à élevée |
| Promesse « sécurité garantie » ou « RGPD OK » : pratique trompeuse, exercice illégal du droit | Moyenne |
| Appels à froid de particuliers sans consentement | Élevée |

## Ce qu'il faut faire
1. Cette semaine : vérifier le contrat d'alternance. Si l'employeur est IT ou cyber, obtenir son accord écrit.
2. Vérifier si l'activité est déclarée ; sinon la déclarer (BNC) et demander l'ACRE (voir `veille`). Un expert-comptable ou la CCI confirme le classement.
3. Mettre EI + nom + SIREN sur tous les devis et factures.
4. Faire signer la trame ci-dessous avant tout test actif. Audit de site : rester passif jusqu'à la signature.
5. Texte de vente : « audit de bonnes pratiques et plan de correction priorisé, sans garantie de résultat ». Ne pas écrire « conforme RGPD ».
6. Pas d'appel à froid de particuliers ; pour la B2B, e-mail ciblé fonction + désinscription.
7. Tenir un registre de sous-traitant simple dès la première mission avec données personnelles.
8. Demander 2 ou 3 devis RC pro avant le premier audit cyber payant.

## Modèle : autorisation d'audit (à compléter, non définitif)
```
AUTORISATION D'AUDIT DE SÉCURITÉ
1. Prestataire : [À COMPLÉTER : nom, EI, SIREN, adresse, contact]
2. Client : [À COMPLÉTER : société, SIREN, signataire et fonction, ayant pouvoir d'engager]
3. Périmètre : [À COMPLÉTER : domaines, IP, comptes, postes ; exclusions]
4. Dates et horaires : du [À COMPLÉTER] au [À COMPLÉTER], créneaux [À COMPLÉTER]
5. Méthodes autorisées : [À COMPLÉTER : ex. scan de ports, revue de configuration] ; interdit : [À COMPLÉTER : ex. déni de service, ingénierie sociale]
6. Tiers concernés (hébergeur, prestataire) : accord obtenu le [À COMPLÉTER] / non concernés
7. Contact d'urgence côté client : [À COMPLÉTER : nom, téléphone] ; arrêt immédiat sur demande
8. Confidentialité et données : aucune donnée copiée au-delà du nécessaire ; suppression au [À COMPLÉTER] ; clause sous-traitant RGPD jointe : [À COMPLÉTER]
9. Aucune garantie de résultat ; responsabilité : [À COMPLÉTER avec un juriste]
10. Fait à [À COMPLÉTER], le [À COMPLÉTER] ; signatures client et prestataire
```

## Corrections traitées
1. URL 323-1 : coquille supprimée, seule l'URL Légifrance correcte est citée.
2. F21746 et F23999 lus ; mention 293 B incluse dans F21746, plus de « 404 ».
3. L121-2, art. 54, L221-18/25, L441-1, LCEN, L223-1/Bloctel : lus ou recherchés ; ce qui reste partiel est étiqueté. Bloctel a changé (supprimé au 11/08/2026).
4. Art. 30 RGPD : lu via CNIL, dérogation §5 analysée.
5. PASSI : recherche ANSSI, choix du client hors obligation ; pages directes inaccessibles.
6. EI et SIREN : ajoutés (F37370).
7. Trame d'autorisation : fournie en 10 lignes.
8. Longueur réduite ; taux, plafonds, ACRE renvoyés à `veille`.

## Incertitudes
- Outil de lecture : synthèses de pages, pas le texte brut. Les articles L441-1, L221-18/25, L221-3 et LCEN art. 6 doivent être relus sur Légifrance avant publication des CGV et mentions.
- Registre art. 30 pour un audit ponctuel : à confirmer.
- Règle téléphonique B2B après le 11/08/2026 : non lue.
- Alternance, bourse, prix RC pro : inconnus.

*Informations juridiques générales, pas un avis d'avocat : pour un litige ou un contrat engageant, consulter un avocat ou un juriste.*
