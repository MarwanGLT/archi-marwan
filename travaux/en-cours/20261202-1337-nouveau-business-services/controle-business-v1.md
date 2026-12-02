# Contrôle — business v1

## Verdict : REFUSÉ

Le fond est solide : tous les calculs sont justes, la grille est cohérente et le cadre tranché est respecté. Le refus porte sur la forme. Le livrable fait à peu près le double des 2 pages autorisées, ce qui rend incochable le critère de réussite « limites de longueur respectées ». S'y ajoutent trois imprécisions de méthode, rapides à corriger. Une v2 resserrée, sans toucher aux chiffres, doit suffire.

## Notes
| Critère | Note /5 | Commentaire |
|---|---|---|
| Répond à la demande | 5 | Les 10 pistes de veille sont notées. Les pistes hors cadre sont écartées explicitement (réparation : stock ; infogérance : il faudrait une équipe). Le top 3 est détaillé : offre, livrable, durée, prix d'entrée et standard, Net/h, cible, canal. Le verdict est donné sur les 3 offres existantes, et la Q1 (prix de l'audit) est tranchée. |
| Exactitude | 4 | Les 20 calculs Net/h, les 10 totaux pondérés, la sensibilité et la capacité ont été recalculés à la main : tout est juste. Aucune erreur factuelle. Petites imprécisions : la RC Pro est attribuée à un « faible CA » alors que la page ne le dit pas, et la RC Pro n'est pas répartie dans F de façon cohérente (voir les corrections). |
| Actionnable | 5 | 6 actions concrètes, des prérequis bloquants clairs pour la sécurisation (RC Pro, mandat, sauvegarde, aucun scan) et une proposition de test chiffrée. |
| Adapté à Marwan | 5 | Cohérent avec le profil : cap cyber, SISR, stage du 4 janvier au 5 février 2027 à 0 h, séjours à Tanger, audit gardé en mode passif, aucun associé. |
| Clarté | 3 | Bonne structure, mais environ 4 pages pour 2 autorisées. Il y a des sections redondantes ou hors périmètre : la note sur ComAll, « Points repris des contrôles amont », « Opérations », un « Test rapide » qui empiète sur direction, et un tableau de concurrence qui répète veille-v1. |
| Critères du plan | 3 | Critères 5, 6, 9 et 10 cochables. Critère 4 (hypothèses de temps reprises) : oui. Critère 11 (longueur) : **non**, et l'agent le reconnaît lui-même. |

## Vérifications faites
- Net/h des 3 pistes du top 3 : audit (150 × 0,742 − 5) / 4 = 26,58, puis (290 × 0,742 − 5) / 6,5 = 32,34 ; sécurisation (290 × 0,742 − 15) / 8 = 25,02, puis (490 × 0,742 − 20) / 10 = 34,36 ; n8n 222,60 / 9 = 24,73, puis 445,20 / 13 = 34,25 → recalcul manuel → OK
- Net/h des 7 autres pistes, réparation au taux BIC artisanal de 21,5 % comprise ((99 × 0,785 − 81,95) / 1,5 = −2,82) → recalcul manuel → OK
- Sensibilité : 106,30 / 9 = 11,81 €/h → recalcul → OK
- Capacité de février à juin : 780 × 0,742 = 578,76 ; − 25 (F de 5 + 20) − 30 (frais fixes de finance) = 523,76 ; / 30 h = 17,46 €/h → recalcul ; cohérent avec la base de 30 h par mois de finance-v3 → OK
- Totaux pondérés (30/20/20/15/15) : 4,45 / 3,15 / 2,70 / 2,50 / 3,60 / 3,15 / 3,30 / 2,85 / 3,35 / 3,05 → recalcul des 10 lignes → OK. Écart entre n8n et phishing : 3,35 − 3,30 = 0,05 → OK. Un point de plus en acquisition pour le phishing donne 3,45, ce qui le place bien devant n8n → OK
- Notes de marge conformes au barème déclaré (par exemple Lucide 19,50 → 3 ; assistance 15,54 → 3 ; toutes les autres entre 22 et 30 → 4) → OK
- Taux BNC de 25,8 % (CFP comprise), plancher de 9,90 €/h, cible de 15 €/h, 15 h facturées par mois et 0 h pendant le stage → conformes à finance-v3 → OK
- RC Pro de 177 à 275 €/an → [reassurez-moi.fr](https://reassurez-moi.fr/guide/pro/assurance-metiers/informatique), page mise à jour le 02/02/2026, contrats de base pour consultants et freelances informatiques (Sollyazar 177 €, Hiscox 275 €) → OK sur les montants. La précision « à faible CA » ne figure pas sur la page → imprécision
- Obligation de transparence des chatbots (AI Act, art. 50) applicable depuis août 2026 → [Goodwin](https://www.goodwinlaw.com/en/insights/publications/2026/08/alerts-technology-dpc-eu-ai-act-transparency-obligations-now-in-force), [TechRadar](https://www.techradar.com/pro/celebrating-the-ai-act-delay-the-eu-ai-acts-chatbot-and-content-rules-apply-this-week) : applicable au 02/08/2026, non reportée par le Digital Omnibus → OK (signalé « non vérifié » par l'agent : incertitude honnête, pas une faute)
- Services hors domicile éligibles au crédit d'impôt seulement s'ils font partie d'une offre globale incluant des services à domicile (F12) → [service-public F12](https://www.service-public.gouv.fr/particuliers/vosdroits/F12) → OK. La téléassistance et la visio-assistance sont des exceptions explicites, mais elles visent les personnes âgées ou dépendantes ; le « a priori » de l'agent est prudent → OK
- Cadre de QUESTIONS_TRANCHEES : aucune piste avec stock n'est recommandée (réparation gardée sans développement), tout est en service ou digital, mené seul (infogérance écartée parce qu'elle demanderait une équipe), pas de padel, cap cyber respecté → OK
- Audit « déjà vendu » : 06_OFFRES dit « déjà réalisé pour des clients », sans préciser que ces clients ont payé. La note de demande de 5/5 repose donc sur le plan. L'agent prévoit lui-même de la vérifier (action 1) → acceptable

## Corrections obligatoires (si REFUSÉ)
1. **Tout le document : longueur.** Le livrable dépasse nettement les 2 pages → le ramener à 2 pages, sans modifier le tableau de calcul, la grille, les 3 offres ni le verdict sur les offres existantes. À couper :
   - supprimer le paragraphe sur le prix maximum de ComAll (l'agent le dit lui-même sans impact sur la grille) ;
   - supprimer la section « Points repris des contrôles amont » ou la réduire à 1 ligne ;
   - réduire « Marché et concurrence » à 3 lignes au plus, une par offre du top 3 (le reste est dans veille-v1) ;
   - réduire « Opérations » et « Points juridiques sensibles » à 4 lignes au total ;
   - réduire « Test rapide » à 2 lignes, présentées comme une proposition à direction : c'est le livrable de direction, pas celui de business.
2. **Méthode, puce 3 : origine de P.** La puce dit « P vient des prix concurrents de veille-v1 », alors que la plupart des P sont des prix proposés par business (150, 290, 250, 450, 300, 600 €, 45 €/h si SAP…). Seuls quelques P sont relevés directement (réparation, infogérance, 35 €/h) → écrire que P désigne les prix proposés, positionnés par rapport aux relevés de veille, et marquer comme hypothèse ceux qui n'ont pas de relevé (notamment 45 €/h si SAP).
3. **RC Pro dans F : incohérence.** La méthode dit qu'environ 17 €/mois sont répartis dans F « pour les pistes qui touchent au système d'un client ». Or n8n a F = 0 alors qu'il touche l'instance du client, et la sécurisation a F = 15 €, moins que la seule part de RC Pro si l'on fait 1 mission par mois (avec 17 € de RC Pro et quelques euros de déplacement, le Net/h d'entrée tombe vers 23-24 €/h, toujours noté 4) → soit appliquer la même règle à toutes les pistes concernées (en indiquant l'hypothèse du nombre de missions par mois), soit retirer la RC Pro de F et la laisser uniquement dans les frais fixes mensuels. Corriger aussi la remarque sur le « double comptage » dans le calcul de capacité.
4. **Source RC Pro.** La page ne parle pas de « faible CA » → écrire « contrats de base pour consultants et freelances informatiques (Sollyazar 177 €, Hiscox 275 €) ».
5. **Grille, ligne 7 (phishing).** « Une simulation exige l'accord écrit de l'employeur » est présenté comme certain, alors que veille-v1 le classe en « point juridique à faire valider » → reprendre la réserve (« à faire valider par juridique »).

## Suivi des corrections précédentes
- Sans objet (premier contrôle de ce livrable).
