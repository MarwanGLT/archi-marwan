---
livrable: Bug bounty
---
# 3. Plan semaine par semaine (source : formateur-v2)

Partie du livrable [[L — Bug bounty]] · projet [[bug-bounty]] · [[CERVEAU]]

Outil : Burp Suite Community (Proxy, Repeater, Decoder, navigateur intégré ; pas de scanner, Intruder bridé, pas de sauvegarde de projet). Tous les labs se font à la main dans Repeater. Test de départ : différence authentification et autorisation ? À quoi sert un cookie de session ?

| S | Date | Labs PortSwigger | TryHackMe (à confirmer sur le site) | Charge | Objectif vérifiable |
|---|---|---|---|---|---|
| 1 | 7 déc | Unprotected admin functionality | Burp Suite: The Basics ; Burp Suite: Repeater | 5 h | Rejouer une requête en Repeater, lab résolu |
| 2 | 14 déc | User ID controlled by request parameter ; ...with unpredictable user IDs | OWASP Broken Access Control | 5 h | 2 labs, note de 5 lignes |
| 3 | 21 déc | Insecure direct object references ; Method-based access control can be circumvented | IDOR (payant à confirmer) | 4 h | Expliquer IDOR horizontal et vertical |
| 4 | 28 déc | Reflected XSS into HTML context with nothing encoded ; Stored XSS into HTML context with nothing encoded | Intro to Cross-site Scripting (payant à confirmer) | 4 h | Distinguer reflected et stored |
| 5 | 4 janv (début du stage) | DOM XSS in document.write sink using source location.search ; Reflected XSS into attribute with angle brackets HTML-encoded | aucune | 4 h | 2 labs sans solution |
| 6 | 11 janv | Excessive trust in client-side controls ; High-level logic vulnerability ; Inconsistent security controls | OWASP Juice Shop | 5 h | Décrire une règle métier contournée |
| 7 | 18 janv | Insufficient workflow validation ; Password reset broken logic ; 2FA simple bypass | Authentication Bypass (payant à confirmer) | 5 h | 3 labs résolus |
| 8 | 25 janv | 1 lab par famille sans aide ; CSRF vulnerability with no defenses | aucune | 5 h | 2 rapports selon le modèle |

Total : environ 37 h. Les titres de rooms TryHackMe viennent de résultats de recherche publics : leur titre et leur gratuité sont à confirmer sur tryhackme.com. Les labs "Low-level logic flaw" et "Username enumeration via different responses" sont optionnels : ils demandent Intruder, lent en Community.

Arbitrage avec tes priorités (1. labo GLPI prêt avant le 4 janvier, 2. oral de stage en anglais, 3. bug bounty) : réserve 2 x 20 min par semaine à l'anglais, non négociable. Si le labo GLPI n'est pas prêt le 20 décembre :
- La semaine 3 passe au GLPI, et le XSS de la semaine 4 glisse en semaine 5.
- Les semaines 6 et 7, qui comptent 6 labs, fusionnent en une seule semaine de 5 h avec 4 labs : Excessive trust in client-side controls, High-level logic vulnerability, Insufficient workflow validation, Password reset broken logic. "Inconsistent security controls" et "2FA simple bypass" deviennent optionnels. Cette précision a été ajoutée à l'assemblage pour lever l'ambiguïté du livrable formateur.
- La semaine 8 ne saute jamais.

Exemple et exercice de la semaine 1 : sur "Unprotected admin functionality", cherche /robots.txt, repère le chemin du panneau admin, ouvre-le et supprime l'utilisateur carlos. Note en 3 lignes comment tu as trouvé la page, puis rédige le rapport avec le modèle ci-dessous.
