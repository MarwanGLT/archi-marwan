# Brief : prospection audits de sites - Toulouse (03/12/2026)

## Contexte
- Outil : `outils/prospect_audit.py` (pré-audit passif d'un site + brouillon de message). Lancement : `lancer-test-toulouse.bat`.
- Lot testé : 25 sites d'artisans et commerces toulousains (`prospection-cibles/test-toulouse.csv`).
- Résultats bruts : `prospection-test/synthese.csv`, `prospection-test/rapports/`, `prospection-test/donnees.json`.
- 8 prospects vérifiés À LA MAIN par Marwan, brouillons à jour dans `prospection-test/brouillons/`.

## Prospects vérifiés (constats confirmés par Marwan)
| Priorité | Prospect | Constats confirmés | Contact |
|---|---|---|---|
| 1 urgent | Medip Auto (medip.fr) | Site en erreur serveur depuis plus de 2 h (page "We're sorry, but something went wrong"), pas de HTTPS | Appel 07 60 47 99 70 (source : annuaire Bottin, non vérifié) - 3 rue Jean Grandjean 31100 |
| 2 | Beautour Couverture (toiturebeautour.fr) | Pas de mentions légales, formulaire de contact (nom, ville, tél, email) sans politique de confidentialité | Formulaire du site / 109 av. de Lespinet 31400 |
| 3 | Couvreur Toulouse 31 (couvreur-toulouse-31.com) | Pas de mentions légales ni confidentialité, aucune raison sociale ni adresse précise, page /nous-contacter en erreur | Appel 06 26 87 65 48 |
| 4 | Lazorthes Coiffure (lazorthes.com) | Pas de mentions légales ni confidentialité, WordPress 4.9 (obsolète) | Appel 05 61 22 72 03 / 27 rue du Rempart Matabiau |
| 5 | Bourdeaux (bourdeauxservices.fr) | Pas de mentions légales ni confidentialité, menu fixe qui recouvre le contenu, texte gris peu lisible, © 2023 | Appel 05 61 80 43 36 |
| 6 | Drive Diag Motors (drivediagauto.fr) | Mentions légales incomplètes (pas de SIRET, forme juridique, directeur de publication, hébergeur), numéro fictif 06 00 00 00 00, lien confidentialité qui renvoie aux mentions | Labonneauto31@gmail.com |
| 7 | Sandrine Barlan Coiffure | Pas de mentions légales ni confidentialité, © 2022 (site fait par l'agence Kreaweb) | Appel 05 61 52 56 95 |
| 8 | Il était une fois Élégance | Pas de mentions légales (pas de formulaire, donc RGPD faible) - prospect faible | Appel 05 61 47 12 43 |

Le copyright 2018 de Lazorthes n'a pas encore été vérifié à l'œil.

## Ce que Marwan attend
1. Une grille de prix courte pour 3 offres : remise en ligne d'un site en panne, mise en conformité légale (mentions + confidentialité + cookies), audit complet avec plan de correction.
2. Une vérification juridique : les arguments légaux des brouillons sont-ils exacts (obligations LCEN, RGPD, sanctions évoquées) ? La prospection telle que prévue (email B2B, appel, passage en boutique) est-elle conforme ?
3. Les messages finaux prêts à envoyer pour les 8 prospects + un script d'appel court (30 secondes) pour ceux à appeler, à partir des brouillons existants, sans ajouter de constat non vérifié.
4. Un plan d'action : ordre des contacts, relance unique à J+7, suivi dans un tableau.

Ne contacter personne : livrables uniquement, c'est Marwan qui envoie et appelle.
