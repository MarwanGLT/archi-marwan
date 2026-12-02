# Contrôle — formateur v2

## Verdict : VALIDÉ

## Notes
| Critère | Note /5 | Commentaire |
|---|---|---|
| Répond à la demande | 5 | 8 semaines, 4 familles, Burp, modèle de rapport, règle du périmètre. |
| Exactitude | 4 | Les 6 labs nouveaux ou changés existent avec le titre exact. Les 3 labs de la semaine 7 se font sans Intruder. Gratuité des rooms THM signalée comme à confirmer. |
| Actionnable | 4 | Un lab nommé par semaine, charge, objectif vérifiable, arbitrage GLPI et anglais avec une date de décision. |
| Adapté à Marwan | 5 | Stage du 4 janv., priorités GLPI et oral anglais arbitrés. |
| Clarté | 4 | Dépasse un peu la page à cause du tableau (toléré). Quiz et corrections courts. |
| Critères du plan | 4 | Toutes les cases formateur sont cochables : 8 semaines, labs nommés, charge, objectif, Burp, modèle de rapport, confirmation de non-test, incertitudes signalées. |

## Vérifications faites
- "Insufficient workflow validation" : titre exact, solution avec Repeater uniquement → portswigger.net/web-security/logic-flaws/examples/lab-logic-flaws-insufficient-workflow-validation → OK
- "Password reset broken logic" : titre exact, Repeater, pas d'Intruder → portswigger.net/web-security/authentication/other-mechanisms/lab-password-reset-broken-logic → OK
- "Reflected XSS into HTML context with nothing encoded" → page du lab → OK
- "Stored XSS into HTML context with nothing encoded" → page du lab → OK
- "DOM XSS in document.write sink using source location.search" → page du lab → OK
- "2FA simple bypass" : existence vérifiée au tour 1 (v1) ; la page de chapitre n'a pas listé les labs ce tour-ci → OK (acquis du tour 1, pas de contre-indication)
- Dates : lundi 7 déc 2026, semaine 5 = 4 janv. (début du stage), semaine 8 = 25 janv. → calcul de calendrier, cohérent avec memoire/ → OK
- Total des heures : 5+5+4+4+4+5+5+5 = 37 h → OK
- Les noms de rooms THM : ID owaspbrokenaccesscontrol, owaspjuiceshop, tryhackme.com/room/idor non rechargés ; l'agent signale lui-même l'incertitude sur la gratuité → incertitude honnête, non bloquante

## Corrections obligatoires (si REFUSÉ)
Aucune. Remarques non bloquantes pour le CEO, à corriger directement si souhaité :
- Arbitrage : "la semaine 7 fusionne avec la 6 en gardant 4 labs" est un peu ambigu (3 + 3 labs ramenés à 4). À préciser à l'assemblage.
- Les titres de rooms THM et leur gratuité doivent rester marqués "à confirmer" dans le livrable final.

## Suivi des corrections précédentes
- 1 Longueur : faite (tableau compact, léger dépassement toléré)
- 2 Semaine 1 : faite (Unprotected admin functionality, 5 h, objectif vérifiable)
- 3 Semaine 7 sans Intruder : faite (3 labs vérifiés manuels, les 2 labs Intruder marqués optionnels)
- 4 Rooms TryHackMe : faite (titres nommés, "payant à confirmer" indiqué)
- 5 Arbitrage GLPI et anglais : faite
- 6 Avertissement remplacé par la mention de vérification : faite
- 7 "Supprimer l'utilisateur carlos" : faite
