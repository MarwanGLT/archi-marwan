# Finance — Cadre de rentabilité commun aux pistes de service (v1)

## Réponse courte
- Statut : micro-entreprise. Cotisations 2026 : **21,2 %** du CA si la prestation est classée BIC (dépannage, installation), **25,6 %** si elle est classée BNC (conseil, audit, formation, création de site). La formation professionnelle s'ajoute (0,1 à 0,3 %). Pas de TVA à facturer sous 37 500 € de CA.
- Hypothèse de temps : **30 h par mois hors stage, dont 15 h facturées**, et **0 h facturée du 4 janvier au 5 février 2027**. Le plancher, c'est le SMIC net (9,51 €/h). Cible : **15 €/h net sur toutes les heures**, soit environ **610 à 650 € de CA par mois** et un prix de **41 à 43 € par heure facturée**.
- À vérifier avant d'encaisser : est-ce qu'une micro-entreprise existe déjà, est-ce que Marwan est rattaché au foyer fiscal de ses parents, et est-ce qu'il est boursier. Ces trois points changent l'ACRE, l'impôt et le calcul de la bourse.

## Chiffres clés (relevés le 2026-12-02)
| Élément | Valeur 2026 | Source (date de la page) |
|---|---|---|
| Cotisations, prestations de services BIC | 21,2 % du CA | [service-public F36232](https://entreprendre.service-public.gouv.fr/vosdroits/F36232) (MAJ 01/01/2026) ; [economie.gouv.fr](https://www.economie.gouv.fr/entreprises/gerer-sa-micro-entreprise/micro-entreprises-quel-est-le-montant-de-vos-cotisations-sociales) (06/03/2026) |
| Cotisations, libéral non réglementé BNC (régime SSI) | 25,6 % du CA (24,6 % en 2025) | mêmes sources |
| Versement libératoire de l'impôt (option) | +1,7 % en BIC (total 22,9 %), +2,2 % en BNC (total 27,8 %). Condition : revenu fiscal de référence 2024 ≤ 29 315 € par part | F36232 ; [economie.gouv.fr, versement libératoire](https://www.economie.gouv.fr/entreprises/gerer-sa-micro-entreprise/micro-entreprise-comment-fonctionne-le-versement-liberatoire) (01/04/2026) |
| Formation professionnelle (CFP) | 0,1 % commerçant, 0,3 % artisan, 0,2 % libéral | [service-public F23459](https://entreprendre.service-public.gouv.fr/vosdroits/F23459), via economie.gouv.fr (06/03/2026) |
| Plafond de CA de la micro, services | 83 600 € par an (2026 à 2028) | [service-public A18813](https://entreprendre.service-public.gouv.fr/actualites/A18813) ; [economie.gouv.fr](https://www.economie.gouv.fr/entreprises/gerer-sa-micro-entreprise/micro-entreprise-que-se-passe-t-il-quand-le-seuil-de-chiffre-daffaires-est-depasse) (25/02/2026) |
| Franchise de TVA, services | 37 500 € (seuil majoré 41 250 €). Mention obligatoire sur la facture : « TVA non applicable, art. 293 B du CGI » | [service-public F21746](https://entreprendre.service-public.gouv.fr/vosdroits/F21746) (MAJ 01/01/2026) |
| ACRE (création à partir du 01/07/2026) | Exonération de 25 % (taux = 75 % du taux normal), soit 15,9 % en BIC et 19,2 % en BNC. Ouverte aux 18-25 ans, **sur demande à l'Urssaf dans les 60 jours** après le début d'activité. Durée : jusqu'à la fin du 3e trimestre civil qui suit le début d'activité | [service-public A18795](https://entreprendre.service-public.gouv.fr/actualites/A18795) (11/02/2026, décret 2026-69) ; [F11677](https://entreprendre.service-public.gouv.fr/vosdroits/F11677) (MAJ 01/07/2026) |
| SMIC net (estimation) | 1 443,11 € par mois, soit 1 443,11 / 151,67 = **9,51 €/h** | [service-public A17008](https://www.service-public.gouv.fr/particuliers/actualites/A17008) (valeur au 01/01/2026, revalorisation en cours d'année non vérifiée) |
| Facturation électronique | Réception obligatoire depuis le 01/09/2026 ; émission obligatoire pour les micro-entreprises au 01/09/2027 | [service-public A17450](https://entreprendre.service-public.gouv.fr/actualites/A17450) |

**BIC ou BNC ?** C'est l'activité déclarée à l'immatriculation (code APE) qui décide, pas le choix de Marwan. Tendance générale, **à confirmer au guichet unique** : dépannage et installation chez le client = BIC commercial ; réparation de matériel = BIC artisanal (inscription au registre des métiers, avec des frais consulaires non vérifiés ici) ; audit, conseil, formation au phishing, création de site, automatisation n8n = plutôt BNC. Une même micro-entreprise peut cumuler les deux : le CA se déclare alors séparément par catégorie. **Prudence : business calcule par défaut au taux BNC (25,8 % CFP comprise)**, le plus défavorable.

## Hypothèses de temps (à corriger si Marwan donne d'autres chiffres)
| Période | Temps business | Dont facturé | Commentaire |
|---|---|---|---|
| 2 déc. 2026 – 3 janv. 2027 | environ 4 h/semaine | 1 à 2 h | La priorité 1 est la préparation du stage GLPI, et il y a les fêtes |
| Stage, 4 janv. – 5 févr. 2027 | 0 à 2 h/semaine | **0 h** | Relances et suivi seulement, aucune prestation promise |
| À partir du 6 févr. 2027 | **7 h/semaine ≈ 30 h/mois** (fourchette de 6 à 8 h) | **15 h/mois (50 %)** | L'autre moitié part en prospection, devis, déplacements et administratif. Pendant les séjours à Tanger : prestations à distance seulement |

## Calculs (faits à la main, le Bash étant indisponible : à recompter)
Taux appliqué t (CFP comprise) : BIC 21,2 + 0,1 = **21,3 %** ; BNC 25,6 + 0,2 = **25,8 %** ; avec ACRE : BIC 15,9 + 0,1 = **16,0 %** ; BNC 19,2 + 0,2 = **19,4 %**. L'abattement de la CFP par l'ACRE n'est pas vérifié, donc le calcul ne l'abat pas.

**Formule 1 : marge nette par heure, pour une mission**
`Net/h = [P × (1 − t) − F] / (Hf + Hn)`
avec P = prix HT encaissé, t = taux ci-dessus, F = frais directs de la mission (déplacement, logiciel, sous-traitance, pièces), Hf = heures de réalisation, Hn = heures non facturées liées à la mission (prospection, rendez-vous, devis, trajet).

**Formule 2 : prix minimal d'une mission**
`P_min = (N_cible × (Hf + Hn) + F) / (1 − t)`

**Impôt sur le revenu (sans versement libératoire)** : il coûte en plus environ `TMI × (1 − abattement) × P`. Les abattements forfaitaires sont de 50 % en BIC services et de 34 % en BNC (barème micro-fiscal habituel, non revérifié aujourd'hui). Exemple : avec une TMI de 11 %, l'impôt représente 5,5 % du CA en BIC et 7,26 % en BNC. La TMI est celle du foyer fiscal : celle des parents si Marwan est rattaché.

**Exemple de vérification** : un audit à 150 €, 3 h de réalisation, 1 h de prospection, 5 € de frais.
BNC : 150 × 0,742 = 111,30 ; 111,30 − 5 = 106,30 ; 106,30 / 4 = **26,58 €/h net**. En BIC : (118,05 − 5) / 4 = **28,26 €/h**.

**Objectif mensuel (30 h au total, 15 h facturées, 30 €/mois de frais fixes : outils, domaine, transports. Ce montant de frais est une hypothèse)**
| Cible nette sur toutes les heures | Net visé | CA nécessaire, BIC | CA nécessaire, BNC | Prix par heure facturée (BIC / BNC) |
|---|---|---|---|---|
| Plancher SMIC, 9,51 €/h | 285 € | 315,3 / 0,787 = **401 €** | 315,3 / 0,742 = **425 €** | 26,7 / 28,3 € |
| Cible 15 €/h | 450 € | 480 / 0,787 = **610 €** | 480 / 0,742 = **647 €** | 40,7 / 43,1 € |
| Cible 15 €/h avec ACRE | 450 € | 480 / 0,840 = 571 € | 480 / 0,806 = 596 € | 38,1 / 39,7 € |

Sur l'année : de février à juin 2027, 5 mois × 650 € = environ 3 250 € de CA. On reste très loin des 37 500 € de la franchise de TVA et des 83 600 € du plafond micro : les seuils ne sont pas un sujet.

## Options de statut
### Option A — Micro-entreprise, sans ACRE ni versement libératoire
Gain : simple, on ne paie des cotisations que s'il y a du CA, et on déclare en ligne chaque mois ou chaque trimestre. Coût : 21,3 ou 25,8 % du CA, plus l'impôt au barème du foyer. Risque : l'impôt tombe sur le foyer des parents si Marwan est rattaché. À faire : immatriculation gratuite sur le guichet unique de l'INPI, puis choix de l'activité principale.
### Option B — Micro-entreprise avec ACRE (si c'est une création)
Gain : environ 5 points de cotisations économisés jusqu'à la fin du 3e trimestre qui suit la création. Sur 3 250 € de CA en BNC : 3 250 × (0,258 − 0,194) = **208 €**. Coût : un dossier à envoyer. Risque : **la demande doit partir dans les 60 jours, sinon l'aide est perdue**. Si la micro-entreprise existe déjà (des audits ont déjà été vendus), l'ACRE n'est probablement plus accessible, point à vérifier. Créer en décembre puis ne rien facturer pendant le stage gaspille une partie de la période aidée.
### Option C — Activité non déclarée
**Illégal** (travail dissimulé). Non recommandé : redressement de l'Urssaf, aucune couverture en cas de litige avec un client, impossible de facturer une entreprise.

## Points à vérifier (aucune affirmation certaine ici)
1. **Rattachement fiscal** : l'exonération des salaires d'étudiant (jusqu'à 3 SMIC mensuels) **ne s'applique pas** aux revenus de micro-entreprise, qui sont imposables en BIC ou en BNC ([impots.gouv.fr](https://www.impots.gouv.fr/particulier/questions/mon-enfant-est-etudiant-les-revenus-quil-percus-sont-ils-imposables), consulté le 02/12/2026). Il faut simuler sur impots.gouv.fr les deux cas, rattaché ou foyer propre.
2. **Bourse sur critères sociaux** : elle est calculée sur le revenu brut global de l'avis d'imposition de l'année N-2 ([service-public F12214](https://www.service-public.gouv.fr/particuliers/vosdroits/F12214)). Si Marwan est rattaché, son bénéfice micro (après abattement) entre dans ce revenu. Les revenus de 2027 pèseraient donc sur une bourse de 2029-2030, s'il poursuit des études. L'effet est faible pour quelques milliers d'euros, mais il peut faire changer d'échelon : à tester avec le simulateur du CROUS. On ne sait pas aujourd'hui s'il est boursier.
3. **Alternance 2027-2028** : vérifier que le contrat ne contient pas de clause d'exclusivité.
4. **RC Pro** : elle est indispensable avant toute intervention sur le système d'un client. Son coût n'est pas vérifié : il faut demander un devis et l'ajouter dans F.
5. **Versement libératoire** : si Marwan est rattaché, la condition de revenu s'apprécie sur le foyer des parents (à confirmer).

## Recommandation d'orientation
Option B si aucune micro-entreprise n'existe encore, en **datant la création vers le 6 février 2027** (après le stage) pour ne pas perdre de mois aidés. Sinon, option A sur la structure existante, en ajoutant l'activité de service. Seuil de décision commun à toutes les pistes : **une offre qui donne moins de 9,51 €/h net avec la formule 1 est écartée**. L'objectif est de 15 €/h.

## Actions concrètes
1. Marwan répond à 3 questions : micro-entreprise existante ou non (avec son SIRET), rattaché ou non, boursier ou non. Sans ces réponses, ACRE, impôt et bourse restent incertains.
2. business applique la formule 1 à chaque piste, au taux BNC de 25,8 % par défaut, avec Hn affiché.
3. Avant le premier encaissement : immatriculer ou ajouter l'activité, ouvrir un compte bancaire séparé et préparer un modèle de facture avec la mention de l'article 293 B.
4. Avant toute intervention sur le système d'un client : demander un devis de RC Pro.

*Informations générales, pas un conseil financier ou fiscal personnalisé : pour une décision engageante, valider avec un expert-comptable ou un conseiller agréé.*
