---
name: mise-a-jour-memoire
description: Met à jour le deuxième cerveau (dossier memoire/) après une tâche, une décision, une notion apprise ou un retour client, en suivant le protocole 11. À utiliser à la fin de chaque session qui a changé quelque chose.
---

# Mise à jour de la mémoire

1. Lister ce qui a changé pendant la session : décisions, statuts, contacts, notions, préférences, hypothèses.
2. Pour chaque élément, trouver le fichier cible avec memoire/11_PROTOCOLE_MISE_A_JOUR.md.
3. Vérifier que l'info n'existe pas déjà (pas de doublon) et qu'elle ne contredit rien. En cas de contradiction : l'inscrire dans 10_REGISTRE_OUVERT.md sans trancher.
4. Écrire une ligne datée par fait, uniquement ce que Marwan a dit ou validé.
5. Mettre à jour 03_ETAT_ACTUEL.md (statut + prochaine action + date).
6. Ajouter une ligne de résumé dans FIL.md.
7. Si le socle a changé, régénérer 01_MEMOIRE_COMPTE_CLAUDE.md.
8. Montrer à Marwan la liste des modifications, puis commit : `git add memoire && git commit -m "memoire: <résumé>"`.
