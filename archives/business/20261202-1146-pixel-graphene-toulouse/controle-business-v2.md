# Contrôle — business v2

## Verdict : VALIDÉ

## Notes
| Critère | Note /5 | Commentaire |
|---|---|---|
| Répond à la demande | 5 | Cible, prix, offre incluse, canal, volume, profit mensuel, juridique et test rapide : tout le périmètre du plan est couvert. |
| Exactitude | 5 | L'erreur « pas de RCS » est corrigée en « RCS non garanti », avec la source. Les calculs sont inchangés et justes. Le taux de 12,3 % et la présomption de 12 mois sont exacts. |
| Actionnable | 5 | Test d'un téléphone chiffré : achat à 275 € maximum, mise en vente à 429 €, 14 jours, budget 300 €, réussite si vendu à 400 € minimum. |
| Adapté à Marwan | 5 | Colle à son activité d'achat-revente de Pixel GrapheneOS. Statut micro-entreprise pris en compte. |
| Clarté | 4 | 10 lignes, titre compris. C'est dense, mais lisible. La ligne 10 (« Corrections traitées ») sert au suivi du contrôle : on la retire au moment de faire le livrable final. |
| Critères du plan | 5 | Prix de 429 € cohérent avec veille (sous Boulanger), écart avec finance arbitré et expliqué. Cible et canal précis. Volume (4 par mois) et profit mensuel chiffrés. Les chiffres de marge sont bien présentés comme des hypothèses. |

## Vérifications faites
- Calculs → recalcul manuel → OK : 429 - 275 = 154 ; 12,3 % x 429 = 52,77 ; 154 - 52,77 - 25 = 76,23 ; 76,23 - 18 = 58,23 ; 275 / 76,23 = 3,6 ; 5 % x 275 = 13,75 ; 76,23 - 13,75 = 62,48 ; 4 x 62,48 = 249,92 ; 4 x (62,48 - 18) = 177,92.
- Cotisations micro BIC (vente de marchandises) de 12,3 % du CA en 2026 → economie.gouv.fr et service-public.gouv.fr (F36232) → OK.
- Source RCS « discuss.grapheneos.org/d/1353, Using RCS with Google Messages on GrapheneOS » → titre du fil confirmé sur la page. Le contenu (RCS possible avec Google Play en bac à sable, mais instable) avait été vérifié au contrôle v1 → OK.
- Présomption de 12 mois sur un bien d'occasion vendu par un pro (art. L217-7) → economie.gouv.fr (vérifié au contrôle v1) → OK.
- Back Market à partir de 242 € selon l'état → donnée du contrôle v1, reprise avec la bonne réserve (« à revérifier ») → OK.

## Corrections obligatoires (si REFUSÉ)
Aucune.

## Remarque pour le CEO (non bloquante)
- La ligne 10 (« Corrections traitées (v2) ») est une ligne de suivi interne : à retirer quand le CEO rédige `livrable-final.md`.
- Le volume de 4 par mois et le stock d'occasion à 275 € à Toulouse restent des hypothèses non vérifiées. Le livrable le dit clairement, et c'est justement ce que le test rapide doit confirmer.

## Suivi des corrections précédentes
- Correction obligatoire 1 (« pas de RCS » à remplacer par « RCS non garanti » avec la nuance) : faite (ligne 6, avec la source et la date de consultation).
- Remarque non bloquante 1 (retour sous garantie non chiffré) : intégrée (ligne 4).
- Remarque non bloquante 2 (Back Market à partir de 242 €) : intégrée (ligne 2).
