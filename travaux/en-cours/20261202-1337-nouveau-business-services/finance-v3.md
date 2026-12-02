# Finance — Cadre de rentabilité commun aux pistes de service (v3)

## Réponse courte
- Statut : micro-entreprise. Cotisations 2026 : **21,2 %** du CA en BIC (dépannage, installation, réparation), **25,6 %** en BNC (conseil, audit, formation, création de site), plus la formation professionnelle (0,1 à 0,3 %). Pas de TVA sous 37 500 € de CA.
- Hypothèse : **30 h/mois hors stage, dont 15 h facturées**, 0 h facturée du 4 janvier au 5 février 2027. Plancher : **SMIC net, 9,90 €/h** (au 01/12/2026). Cible : **15 €/h net**, soit **610 à 650 € de CA/mois** et **41 à 43 € par heure facturée**.
- 3 questions avant d'encaisser : micro-entreprise déjà ouverte (Pixel) ?, rattaché au foyer des parents ?, boursier ? Elles changent l'ACRE, l'impôt et la bourse.

## Chiffres clés (relevés le 2026-12-02)
| Élément | Valeur | Source (date de la page) |
|---|---|---|
| Cotisations, services BIC | 21,2 % du CA | [service-public F36232](https://entreprendre.service-public.gouv.fr/vosdroits/F36232) (MAJ 01/01/2026) ; [economie.gouv.fr](https://www.economie.gouv.fr/entreprises/gerer-sa-micro-entreprise/micro-entreprises-quel-est-le-montant-de-vos-cotisations-sociales) (06/03/2026) |
| Cotisations, libéral non réglementé BNC (SSI) | 25,6 % (24,6 % en 2025) | mêmes sources |
| Versement libératoire (option) | +1,7 % BIC (22,9 %), +2,2 % BNC (27,8 %) ; RFR 2024 ≤ 29 315 €/part | F36232 ; [economie.gouv.fr](https://www.economie.gouv.fr/entreprises/gerer-sa-micro-entreprise/micro-entreprise-comment-fonctionne-le-versement-liberatoire) (01/04/2026) |
| Formation professionnelle (CFP) | 0,1 % commerçant, **0,3 % artisan** (réparation), 0,2 % libéral | [service-public F23459](https://entreprendre.service-public.gouv.fr/vosdroits/F23459) via economie.gouv.fr (06/03/2026) |
| Plafonds de CA micro (2026-2028) | Services 83 600 € ; ventes 203 100 € ; activité mixte 203 100 € dont 83 600 € de services max ; proratisés l'année de création | [service-public A18813](https://entreprendre.service-public.gouv.fr/actualites/A18813) (26/02/2026) |
| Franchise de TVA, services | 37 500 € (majoré 41 250 €). Mention : « TVA non applicable, art. 293 B du CGI » | [service-public F21746](https://entreprendre.service-public.gouv.fr/vosdroits/F21746) (MAJ 01/01/2026) |
| ACRE (création depuis le 01/07/2026) | Taux = 75 % du normal : 15,9 % BIC, 19,2 % BNC. 18-25 ans, **demande à l'Urssaf dans les 60 jours**, jusqu'à la fin du 3e trimestre civil suivant le début d'activité | [service-public A18795](https://entreprendre.service-public.gouv.fr/actualites/A18795) (11/02/2026, décret 2026-69) ; [F11677](https://entreprendre.service-public.gouv.fr/vosdroits/F11677) (MAJ 01/07/2026) |
| **SMIC net en vigueur** | 12,51 € brut/h ; **1 501,94 € net/mois**, soit 1 501,94 / 151,67 = **9,90 €/h net**. Revalorisé au 01/06/2026 (+2,41 %) et au 01/12/2026 (+1,6 %) | [service-public A17008](https://www.service-public.gouv.fr/particuliers/actualites/A17008) (MAJ 26/11/2026) |
| Facturation électronique | Réception obligatoire depuis le 01/09/2026 ; émission par les micro au 01/09/2027 | [service-public A17450](https://entreprendre.service-public.gouv.fr/actualites/A17450) |

**Incertitude SMIC** : une revalorisation au 01/01/2027 reste possible (non connue au 02/12/2026). business utilise 9,90 €/h, valeur du jour.

**BIC ou BNC ?** C'est l'activité déclarée (code APE) qui décide, **à confirmer au guichet unique** : dépannage/installation = BIC commercial (CFP 0,1 %) ; réparation = BIC artisanal (CFP 0,3 %, inscription au registre des métiers, frais non vérifiés) ; audit, conseil, formation, site web, n8n = plutôt BNC. Les deux se cumulent dans une même micro, CA déclaré par catégorie. **Par défaut, business calcule au taux BNC (25,8 % CFP comprise)**, le plus défavorable.

## Hypothèses de temps
| Période | Temps business | Dont facturé |
|---|---|---|
| 2 déc. 2026 – 3 janv. 2027 | ≈ 4 h/sem. (priorité : préparation stage GLPI, fêtes) | 1 à 2 h/sem. |
| Stage, 4 janv. – 5 févr. 2027 | 0 à 2 h/sem. (suivi seulement) | **0 h** |
| Dès le 6 févr. 2027 | **≈ 30 h/mois** (6 à 8 h/sem.) ; à distance seulement pendant les séjours à Tanger | **15 h/mois (50 %)** |

## Calculs (vérifiés en Python)
Taux t, CFP comprise : BIC 21,3 % (21,5 % pour la réparation) ; BNC 25,8 % ; avec ACRE : BIC 16,0 %, BNC 19,4 % (l'effet de l'ACRE sur la CFP n'est pas précisé par la source : non abattue ici).

**Formule 1, net par heure d'une mission** : `Net/h = [P × (1 − t) − F] / (Hf + Hn)`
P = prix HT encaissé, F = frais directs (déplacement, logiciel, pièces, part de RC Pro), Hf = heures réalisées, Hn = heures non facturées liées (prospection, devis, trajet).
**Formule 2, prix minimal** : `P_min = (N_cible × (Hf + Hn) + F) / (1 − t)`

**Impôt (sans versement libératoire)** : environ `TMI × (1 − abattement) × P`, abattement 50 % BIC services, 34 % BNC. TMI 11 % : 5,5 % du CA en BIC, 7,26 % en BNC. TMI = celle du foyer (parents si rattaché).

**Exemple** : audit à 150 €, 3 h + 1 h de prospection, 5 € de frais. BNC : (150 × 0,742 − 5) / 4 = **26,58 €/h**. BIC : (118,05 − 5) / 4 = **28,26 €/h**.

**Objectif mensuel** (30 h dont 15 facturées, 30 €/mois de frais fixes, hypothèse)
| Cible nette | Net visé | CA BIC | CA BNC | Prix/h facturée (BIC / BNC) |
|---|---|---|---|---|
| Plancher SMIC, 9,90 €/h | 297 € | 327 / 0,787 = **416 €** | 327 / 0,742 = **441 €** | **27,7 / 29,4 €** |
| Cible 15 €/h | 450 € | 480 / 0,787 = **610 €** | 480 / 0,742 = **647 €** | 40,7 / 43,1 € |
| Cible 15 €/h avec ACRE | 450 € | 480 / 0,840 = 571 € | 480 / 0,806 = 596 € | 38,1 / 39,7 € |

Février-juin 2027 : 5 × 650 € ≈ 3 250 € de CA, très loin des seuils TVA et micro.

## Options de statut
### Option A — Micro-entreprise sans ACRE ni versement libératoire
Gain : simple, cotisations seulement s'il y a du CA. Coût : 21,3 ou 25,8 % du CA, plus l'impôt du foyer. Risque : impôt sur le foyer des parents si rattaché. À faire : immatriculation gratuite (guichet unique INPI), ou ajout de l'activité de service à une micro existante.
### Option B — Micro-entreprise avec ACRE (si création)
Gain : **5,3 points en BIC, 6,4 en BNC** (l'écart reste de 5,3 / 6,4 points, que la CFP soit abattue ou non) jusqu'à la fin du 3e trimestre civil suivant. Sur 3 250 € en BNC : 3 250 × (0,258 − 0,194) = **208 €**. Coût : un dossier. Risque : **demande dans les 60 jours ou aide perdue** ; créer en décembre sans facturer pendant le stage gaspille des mois aidés.
### Option C — Activité non déclarée
**Illégal** (travail dissimulé) : redressement Urssaf, aucune protection en litige, impossible de facturer une entreprise. Écartée.

## Points à vérifier (aucune affirmation certaine)
1. **Micro déjà ouverte pour les Pixel** (achat-revente, 12,3 %) : le service s'ajoute en activité mixte (plafond global 203 100 €, dont 83 600 € de services) et **l'ACRE n'est alors probablement plus ouverte** (pas une création). À confirmer avec le SIRET.
2. **Rattachement fiscal** : l'exonération des salaires étudiants ne couvre pas les revenus de micro ([impots.gouv.fr](https://www.impots.gouv.fr/particulier/questions/mon-enfant-est-etudiant-les-revenus-quil-percus-sont-ils-imposables), consulté le 02/12/2026). Simuler rattaché / foyer propre.
3. **Bourse** : calculée sur le revenu N-2 ([F12214](https://www.service-public.gouv.fr/particuliers/vosdroits/F12214)). Si rattaché, le bénéfice 2027 pèse sur 2029-2030. Effet faible, mais changement d'échelon possible : simulateur CROUS.
4. **Alternance 2027-2028** : pas de clause d'exclusivité dans le contrat.
5. **RC Pro** : indispensable avant d'intervenir sur un système client ; coût non vérifié, à intégrer dans F.
6. **Versement libératoire** : si rattaché, condition de revenu appréciée sur le foyer des parents (à confirmer).

## Recommandation et actions
Option B si aucune micro n'existe, **création datée vers le 6 février 2027** pour ne pas perdre de mois aidés ; sinon option A sur la micro existante. **Seuil commun : une offre sous 9,90 €/h net (formule 1) est écartée** ; objectif 15 €/h.
1. Marwan répond aux 3 questions (SIRET existant, rattachement, bourse).
2. business applique la formule 1 à chaque piste, au taux BNC 25,8 % par défaut, Hn affiché, plancher 9,90 €/h.
3. Avant le premier encaissement : immatriculer ou ajouter l'activité, compte bancaire séparé, modèle de facture avec la mention art. 293 B.
4. Avant toute intervention client : devis RC Pro.

## Corrections traitées
- SMIC : 9,51 → **9,90 €/h net** (1 501,94 €/mois au 01/12/2026, A17008 MAJ 26/11/2026, revérifiée ce jour), recalculé : 297 € net, 416 / 441 € de CA, 27,7 / 29,4 €/h facturée ; remplacé dans la réponse courte, le tableau, la recommandation ; incertitude 01/01/2027 ajoutée.
- ACRE : « environ 5 points » → **5,3 points BIC, 6,4 BNC**.
- Longueur : recommandation et actions fusionnées, option C réduite, hypothèses de temps compactées.
- Mineurs : CFP réparation 0,3 % précisée ; cas de la micro Pixel existante (activité mixte, plafond 203 100 € revérifié sur A18813, ACRE probablement fermée) ajouté.

*Informations générales, pas un conseil financier ou fiscal personnalisé : pour une décision engageante, valider avec un expert-comptable ou un conseiller agréé.*
