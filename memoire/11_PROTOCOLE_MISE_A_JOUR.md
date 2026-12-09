# 11 — Protocole de mise à jour de la mémoire

## Quand mettre à jour
- Une décision est prise → 05_DECISIONS.md (+ QUESTIONS_TRANCHEES.md si définitive)
- Un chantier avance ou change de statut → 03_ETAT_ACTUEL.md
- Un événement marquant → 04_HISTORIQUE.md
- Un test terrain, un retour client → 06_OFFRES_VALIDATION_TERRAIN.md
- Un nouveau contact ou client → 07_ACQUISITION_CRM.md + fichier dans crm/
- Une notion cyber apprise → 12_ETUDES_BTS_CYBER.md
- Une hypothèse ou une question apparaît → 10_REGISTRE_OUVERT.md
- Marwan exprime une préférence de travail → 14_PREFERENCES_OPERATIONNELLES.md

## Règles
1. Toujours dater (AAAA-MM-JJ).
2. Écrire des faits, pas des suppositions. Ce que Marwan n'a pas dit ou validé va dans 10_REGISTRE_OUVERT.md.
3. Ne jamais supprimer : déplacer l'ancien contenu dans `archives/` avec la date.
4. Un fait par ligne, court.
5. Si deux fichiers se contredisent, le signaler dans 10_REGISTRE_OUVERT.md au lieu de trancher seul.
6. Après une grosse mise à jour du socle, régénérer 01_MEMOIRE_COMPTE_CLAUDE.md.
7. Terminer par un commit git : `memoire: <résumé>`.

## Qui met à jour
- L'agent qui a fait le travail propose la mise à jour.
- knowledge-keeper vérifie la cohérence une fois par semaine.


---
Partie de [[CERVEAU]] · voir [[index]] · [[livrables]]
