# Contrôle — juridique v1

## Verdict : REFUSÉ

## Notes
| Critère | Note /5 | Commentaire |
|---|---|---|
| Répond à la demande | 4 | Couvre les 3 idées, le cumul alternance, la cyber/audit, le RGPD, l'assurance, le démarchage. Il manque l'autorisation écrite sous forme de trame exploitable, et la mention « EI » sur les documents. |
| Exactitude | 3 | Aucune fausse règle trouvée, mais une URL erronée (« legalifrance ») et surtout beaucoup de règles marquées « non vérifié » alors que les pages officielles se lisent (voir plus bas). |
| Actionnable | 4 | Liste d'actions claire, ordonnée, avec garde-fous par idée. |
| Adapté à Marwan | 4 | Bonne prise en compte de la cyber et de l'incertitude sur l'alternance. |
| Clarté | 3 | Tableaux lisibles, mais bien au-delà d'une page, avec des lignes répétées (taux, plafonds, ACRE déjà dans `veille`). |
| Critères du plan | 3 | « Sources officielles datées » : seules ~6 sources sont lues. CGV, rétractation, Bloctel, LCEN, mention TVA, CFE restent non vérifiées. |

## Vérifications faites
- Art. 323-1 : 3 ans / 100 000 € ; 5 ans / 150 000 € en cas de suppression, modification ou dysfonctionnement → Légifrance LEGIARTI000006418316, lu ce jour → OK (le texte a aussi 7 ans / 300 000 € pour les systèmes de données personnelles de l'État, non mentionné, non bloquant)
- Taux 21,2 % / 25,6 % / 23,2 %, première déclaration à 90 jours minimum, CA nul = pas de cotisation → service-public F36232 → OK
- ACRE : 25 % d'exonération à partir du 01/07/2026, décret 2026-69 du 06/02/2026, publié le 11/02/2026, demande avant le 60e jour → service-public A18795 → OK. Calcul 25,6 x 0,75 = 19,2 % exact.
- Plafonds 83 600 € / 203 100 € → F32353 (le livrable cite F23267 ; chiffres identiques, vérifiés sur F32353) → OK
- Franchise TVA 37 500 € / 41 250 € et mention « TVA non applicable - article 293 B du CGI » → F21746, lu ce jour → OK. Le livrable écrit « page 404 / non vérifié » alors que cette mention figure dans F21746.
- CFE : exonération 1re année, formulaire 1447-C-SD avant le 31/12, réduction 50 % l'année suivante, exonération si CA <= 5 000 € → F23999, lu ce jour → OK (livrable : « non ouverte »)
- Cumul salarié et micro-entrepreneur (pas d'exclusivité, pas de concurrence, hors temps de travail, loyauté) → F23264, mise à jour du 10/04/2026 → OK
- URL « https://www.legalifrance.gouv.fr » (ligne art. 323-1) → domaine inexistant, la bonne adresse est legifrance.gouv.fr → FAUX (coquille)

## Corrections obligatoires
1. Section C, ligne art. 323-1 : l'URL « https://www.legalifrance.gouv.fr » est fausse (coquille) → écrire uniquement https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006418316. Relire toutes les autres URL du document.
2. Section A, lignes TVA, mention 293 B, CFE : marquées « non lu / 404 / non ouvertes » alors que F21746 et F23999 sont lisibles → les lire et passer en « vérifié » avec date, retirer la mention « page 404 ».
3. Section D, CGV / rétractation / mentions légales / Bloctel / loi 71-1130 art. 54 / art. L121-2 : toutes « non vérifiées ce jour » → lire chaque article sur Légifrance (ou service-public) et citer le texte et la date. Le plan demande des sources officielles datées.
4. Section C, ligne RGPD sous-traitant et registre art. 30 : les ouvrir (CNIL, Légifrance/EUR-Lex). Préciser si la dérogation de l'art. 30 §5 (moins de 250 salariés) s'applique à Marwan. Aujourd'hui, la ligne affiche « Obligatoire » sur une source non lue.
5. Ligne PASSI : vérifier sur cyber.gouv.fr ou la page ANSSI PASSI, au lieu de « à ma connaissance ».
6. Mentions sur factures et documents : ajouter la mention « EI » / nom de l'entrepreneur individuel et le SIREN (obligation de forme, à sourcer service-public).
7. Autorisation écrite d'audit : fournir la trame en clair (10 lignes maximum : périmètre, dates, méthodes, contact d'urgence, signataire, confidentialité) plutôt que « modèle sur demande », car `growth` et `business` en ont besoin pour les textes de vente.
8. Longueur : ramener à 1 page / 1,5 page. Supprimer ce qui répète `veille` (taux, plafonds) et garder un renvoi.

## Suivi des corrections précédentes
- Sans objet (v1). Les incertitudes sont honnêtement signalées : aucune dissimulation relevée.
