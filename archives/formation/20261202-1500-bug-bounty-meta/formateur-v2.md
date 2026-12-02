# Leçon — Bug bounty web : plan 8 semaines (v2)

Confirmation : aucun système de Meta ou de tiers n'a été testé. Labs légaux uniquement (PortSwigger, TryHackMe, instance locale). Noms PortSwigger vérifiés sur portswigger.net le 2026-12-02. Rooms THM : titres lus via résultats de recherche publics ; gratuit/payant à confirmer sur le site.

## Révision express
Aucune notion due (premier plan). Test de départ : (1) différence authentification / autorisation ? (2) à quoi sert un cookie de session ?

## Objectif
Trouver, prouver et rédiger 4 familles de failles (accès/IDOR, XSS, logique, auth) sur labs légaux. Semaine 1 : lundi 7 déc 2026.

## Explication
Burp Community : Proxy, Repeater, Decoder, navigateur intégré. Pas de scanner, Intruder bridé, pas de sauvegarde de projet. Tous les labs ci-dessous se font à la main dans Repeater. Garde tes preuves dans des notes.

| S | Date | Labs PortSwigger | TryHackMe | Charge | Objectif vérifiable |
|---|---|---|---|---|---|
| 1 | 7 déc | Unprotected admin functionality | Burp Suite: The Basics ; Burp Suite: Repeater | 5 h | Rejouer une requête en Repeater, lab résolu |
| 2 | 14 déc | User ID controlled by request parameter ; ...with unpredictable user IDs | OWASP Broken Access Control (owaspbrokenaccesscontrol) | 5 h | 2 labs, note de 5 lignes |
| 3 | 21 déc | Insecure direct object references ; Method-based access control can be circumvented | IDOR (tryhackme.com/room/idor, payant à confirmer) | 4 h | Expliquer IDOR horizontal / vertical |
| 4 | 28 déc | Reflected XSS into HTML context with nothing encoded ; Stored XSS into HTML context with nothing encoded | Intro to Cross-site Scripting (payant à confirmer) | 4 h | Distinguer reflected / stored |
| 5 | 4 janv (stage) | DOM XSS in document.write sink using source location.search ; Reflected XSS into attribute with angle brackets HTML-encoded | - | 4 h | 2 labs sans solution |
| 6 | 11 janv | Excessive trust in client-side controls ; High-level logic vulnerability ; Inconsistent security controls | OWASP Juice Shop (owaspjuiceshop) | 5 h | Décrire une règle métier contournée |
| 7 | 18 janv | Insufficient workflow validation ; Password reset broken logic ; 2FA simple bypass (3 labs vérifiés sans Intruder) | Authentication Bypass (payant à confirmer) | 5 h | 3 labs résolus |
| 8 | 25 janv | 1 lab par famille sans aide ; CSRF vulnerability with no defenses | - | 5 h | 2 rapports selon le modèle |

Total environ 37 h. Retirés car Intruder demandé : Low-level logic flaw, Username enumeration via different responses (optionnels, lents en Community).

Arbitrage avec tes priorités : (1) labo GLPI prêt avant le 4 janvier, (2) oral de stage en anglais, (3) bug bounty. Réserve 2 x 20 min par semaine à l'anglais, non négociable. Si le labo GLPI n'est pas prêt le 20 déc, la semaine 3 passe au GLPI et le XSS (semaine 4) glisse en semaine 5 ; la semaine 7 fusionne avec la 6 en gardant 4 labs. La semaine 8 ne saute jamais.

## Exemple pratique
Lab "Unprotected admin functionality" : chercher /robots.txt, repérer le chemin du panneau admin, l'ouvrir, supprimer l'utilisateur carlos.

## Exercice
(A) Fais ce lab et note en 3 lignes comment tu as trouvé la page. (B) Rédige son rapport avec le modèle ci-dessous. (C) Pourquoi un rapport sans impact est-il souvent refusé ?

```
Titre : <faille> sur <fonction> permettant <impact>
Gravité : <Faible/Moyenne/Élevée/Critique> + justification
Périmètre : <cible listée>, compte(s) de test
Résumé : 2 phrases
Reproduction : 1. 2. 3. (reproductible par un tiers)
Preuve : requête/réponse, captures (aucune donnée réelle de tiers)
Impact : qui, quelles données, quel scénario
Correctif : contrôle côté serveur, encodage...
Déclaration : dans le périmètre, sans dégradation
```

## Quiz
1. IDOR vs élévation verticale ? 2. Pourquoi un contrôle côté client seul est-il inefficace ? 3. Les 3 types de XSS ? 4. Deux limites de Burp Community ? 5. Quand peux-tu tester une application réelle ?

## Corrections (exercice + quiz)
Exercice : (A) via /robots.txt, le chemin du panneau admin ; supprimer l'utilisateur carlos. (B) toutes les sections, impact précis : n'importe qui peut supprimer un utilisateur. (C) Le programme juge le risque réel ; sans impact démontré : informatif ou refusé.
Quiz : 1. Horizontal : données d'un autre utilisateur de même niveau ; vertical : fonctions admin. 2. L'utilisateur contrôle son navigateur. 3. Reflected, stored, DOM. 4. Pas de scanner, Intruder bridé, pas de sauvegarde. 5. Lab légal, instance locale, ou cible du périmètre d'un programme lu en entier.

## Mise à jour de la progression
`memoire/apprentissage.md` : notion "bug bounty web" à revoir, révisions J+1 03/12, J+3 05/12, J+7 09/12, J+21 23/12 (inchangé).

## Corrections traitées (si v2+)
1. Longueur : réduite, une page, quiz bref. 2. Semaine 1 : lab nommé. 3. Semaine 7 : labs Intruder remplacés, deux vérifiés sur portswigger.net. 4. Rooms nommées ; payant/gratuit à confirmer. 5. Arbitrage GLPI et anglais ajouté. 6. Avertissement remplacé par la mention de vérification. 7. "Supprimer l'utilisateur carlos".
Incertitudes : gratuité des rooms THM (les résultats de recherche indiquent payant pour IDOR, XSS, Authentication Bypass) ; "Password reset broken logic" et "Insufficient workflow validation" lus, "2FA simple bypass" non relu mais déjà vérifié par le contrôle.
