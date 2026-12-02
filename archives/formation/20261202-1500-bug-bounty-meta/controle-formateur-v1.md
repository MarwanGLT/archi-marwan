# Contrôle — formateur v1

## Verdict : REFUSÉ

## Notes
| Critère | Note /5 | Commentaire |
|---|---|---|
| Répond à la demande | 4 | 8 semaines, 4 familles couvertes, Burp, modèle de rapport complet. Semaine 1 sans lab PortSwigger nommé. |
| Exactitude | 4 | Les 19 noms de labs PortSwigger existent (vérifiés). Dates et stage GLPI cohérents avec la mémoire. Défaut : faisabilité des labs à Intruder en Community (voir 1). |
| Actionnable | 3 | Labs PortSwigger précis, mais rooms TryHackMe vagues ("Room IDOR", "Room XSS", "OWASP Top 10, injection", "room dédiée"). Rien sur la concurrence avec GLPI et l'oral en anglais. |
| Adapté à Marwan | 4 | Calendrier du stage pris en compte (4 janv.-5 févr. confirmé dans memoire/). Les priorités GLPI et oral anglais ne sont pas arbitrées. |
| Clarté | 2 | Environ 1 000 mots plus quiz, corrections et diagnostic. La limite du plan est 1 page (400 à 500 mots). |
| Critères du plan | 3 | Case "1 page max" non cochable. Case "labs PortSwigger nommés chaque semaine" non cochable (semaine 1). Autres cases OK. |

## Vérifications faites
- Les labs "Unprotected admin functionality", "User ID controlled by request parameter", "... with unpredictable user IDs", "Insecure direct object references", "Method-based access control can be circumvented", "Multi-step process with no access control on one step" existent → pages portswigger.net/web-security/access-control/lab-* lues → OK
- Les 3 labs XSS de base, "Reflected XSS into attribute with angle brackets HTML-encoded", "DOM XSS in innerHTML sink using source location.search" existent → pages portswigger.net/web-security/cross-site-scripting/* → OK
- "Excessive trust in client-side controls", "High-level logic vulnerability", "Inconsistent security controls", "Flawed enforcement of business rules", "Low-level logic flaw" existent → portswigger.net/web-security/logic-flaws/examples/* → OK
- "Username enumeration via different responses", "2FA simple bypass", "CSRF vulnerability with no defenses" existent → pages authentication/csrf → OK
- Lab "Unprotected admin functionality" : page admin via robots.txt, chemin /administrator-panel → page du lab → OK
- Lab "User ID controlled by request parameter" : id=wiener vers carlos, clé API, compte wiener:peter → page du lab → OK
- Low-level logic flaw : la solution officielle repose sur Burp Intruder (envois répétés de 99 unités). Username enumeration via different responses : Intruder aussi → pages des labs → faisabilité POSSIBLEMENT problématique en Community (Intruder bridé, que le formateur mentionne lui-même sans faire le lien) → à corriger
- TryHackMe : "Burp Suite: The Basics" et "Burp Suite: Repeater" existent (gratuites, d'après les résultats de recherche) ; room owaspbrokenaccesscontrol existe ; IDOR et XSS existent sous d'autres titres possibles (le formateur n'a donné aucun titre exact) → non vérifiable en l'état
- Stage 4 janv.-5 févr. 2027, lundi 7 déc. 2026 = lundi, semaines 1 à 8 → memoire/03_ETAT_ACTUEL.md et calcul de calendrier → OK
- Limites de Burp Community (pas de scanner, Intruder bridé, pas de sauvegarde de projet) → connaissance générale cohérente, non rechargée par recherche → OK, vraisemblable

## Corrections obligatoires (si REFUSÉ)
1. Longueur : ramener le livrable à 1 page (environ 500 mots ou tableau compact). Retirer le quiz, les corrections détaillées et le diagnostic, ou les réduire à 2 lignes. Garder : tableau 8 semaines, Burp, modèle de rapport, règle du périmètre.
2. Semaine 1 : nommer au moins un lab PortSwigger (par ex. un lab simple du chapitre Access control ou "Unprotected admin functionality" pour prendre en main Burp) plus une charge et un objectif vérifiable.
3. Semaine 7 : "Low-level logic flaw" et "Username enumeration via different responses" demandent Intruder (bridé en Community). Soit les remplacer par des labs faisables à la main dans Repeater (par ex. "Inconsistent security controls" déjà vu, ou un autre lab logique/auth faisable manuellement, à vérifier sur la page du lab), soit les marquer "lent en Community, optionnel". Ajuster "4 labs résolus" en conséquence.
4. Rooms TryHackMe : remplacer "Room IDOR", "Room XSS", "OWASP Top 10, injection", "room dédiée" par les titres exacts lus sur tryhackme.com (et indiquer gratuit/payant si visible), ou écrire "titre à confirmer" explicitement. Ne pas laisser de noms approximatifs sans mention d'incertitude.
5. Charge : ajouter une phrase d'arbitrage avec les priorités actuelles de memoire/PRIORITES.md (labo GLPI avant le 4 janvier, oral de stage en anglais). Dire quelle semaine du plan saute ou se décale si le labo GLPI n'est pas prêt.
6. Retirer l'avertissement "labs à vérifier" devenu faux pour les noms PortSwigger (vérifiés par le contrôle, date 2026-12-02), et le remplacer par la mention "noms vérifiés sur portswigger.net le 2026-12-02".
7. Exercice (A) du corrigé : écrire "supprimer l'utilisateur carlos" (la phrase actuelle est ambiguë).

## Suivi des corrections précédentes
- Sans objet (v1).
