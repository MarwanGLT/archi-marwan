# Leçon — Préparation bug bounty web, plan 8 semaines (v1)

Confirmation : aucun système de Meta ou de tiers n'a été testé, scanné ou interrogé. Contenu tiré de connaissances générales. Les noms de labs et de rooms viennent de ma mémoire et sont à vérifier sur les sites (PortSwigger renomme parfois ses labs).

## Révision express
Pas d'`apprentissage.md` existant, donc aucune notion due. Diagnostic de départ (3 questions, réponses en fin de fichier) : (1) Que fait une requête HTTP GET, et où voit-on ses paramètres ? (2) Différence entre authentification et autorisation ? (3) Qu'est-ce qu'un cookie de session ?

## Objectif
Savoir trouver, prouver et rédiger les 4 familles de failles web les plus rentables pour débuter (contrôle d'accès/IDOR, XSS, logique métier, auth), uniquement sur labs légaux, avant tout programme réel.

## Explication
Règle absolue : PortSwigger Web Security Academy (labs gratuits, compte gratuit), TryHackMe, ou instance locale (ex. OWASP Juice Shop en local). Aucun test sur un système réel tant que la cible n'est pas listée dans le périmètre d'un programme que tu as lu en entier.

Analogie IDOR : un hôtel où ta clé ouvre la chambre 12, et où tu essaies la 13 en changeant juste le numéro. Si ça s'ouvre, le serveur ne vérifie pas que la chambre est la tienne. Technique : référence directe d'objet (`?id=123`) sans contrôle d'autorisation côté serveur.

Calendrier : la semaine 1 commence le lundi 7 décembre 2026. Le stage GLPI (4 janvier au 5 février 2027) tombe pendant les semaines 5 à 8. Hypothèse : stage à temps plein, donc seulement 4 à 5 h par semaine. Les vacances de Noël (semaines 3 et 4) servent à rattraper. À ajuster selon ton calendrier réel.

| Sem. | Dates | Thème | Labs PortSwigger (à vérifier) | TryHackMe | Charge | Objectif vérifiable |
|---|---|---|---|---|---|---|
| 1 | 7 déc | Bases HTTP, Burp | Aucun lab noté : installer Burp, proxy 127.0.0.1:8080, navigateur intégré | Burp Suite: The Basics, Repeater | 6 h | Intercepter et rejouer une requête dans Repeater |
| 2 | 14 déc | Contrôle d'accès | Unprotected admin functionality ; User ID controlled by request parameter ; ... with unpredictable user IDs | OWASP Top 10 (partie Broken Access Control) | 6 h | 3 labs résolus, 1 note écrite en 5 lignes |
| 3 | 21 déc | IDOR et accès avancés | Insecure direct object references ; Method-based access control can be circumvented ; Multi-step process with no access control on one step | Room IDOR | 8 h | Expliquer la différence IDOR horizontal / vertical |
| 4 | 28 déc | XSS | Reflected XSS into HTML context with nothing encoded ; Stored XSS into HTML context with nothing encoded ; DOM XSS in document.write sink using source location.search | Room XSS | 8 h | Distinguer reflected, stored, DOM sur un exemple |
| 5 | 4 jan (stage) | XSS en contexte | Reflected XSS into attribute with angle brackets HTML-encoded ; DOM XSS in innerHTML sink using source location.search | OWASP Top 10, injection | 4 h | 2 labs sans solution |
| 6 | 11 jan | Logique métier | Excessive trust in client-side controls ; High-level logic vulnerability ; Inconsistent security controls | Juice Shop en local ou room dédiée | 5 h | Décrire une règle métier contournée |
| 7 | 18 jan | Logique métier + auth | Flawed enforcement of business rules ; Low-level logic flaw ; Username enumeration via different responses ; 2FA simple bypass | - | 5 h | 4 labs résolus |
| 8 | 25 jan | Synthèse | Refaire 1 lab par famille sans aide ; ajouter CSRF with no defenses | - | 5 h | 2 rapports complets rédigés selon le modèle |

Total d'environ 47 h. Les semaines 5 à 8 sont les plus à risque : si tu prends du retard, repousse sans sauter la semaine 8.

Burp Suite Community (gratuit) : fonctions utiles : Proxy, Repeater, Decoder, Comparer, navigateur intégré. Limites connues : pas de scanner automatique, Intruder bridé, pas de sauvegarde de projet (garde tes preuves dans des notes). Configuration : lancer Burp, ouvrir le navigateur intégré, activer Intercept, naviguer vers le lab, envoyer la requête vers Repeater (Ctrl+R). Précaution : n'intercepte que le trafic du lab. Désactive Intercept quand tu as fini.

Priorités pour un débutant : contrôle d'accès/IDOR (très fréquent, peu d'outils nécessaires), XSS, logique métier (demande de la réflexion plus que des outils), auth. Incertitude : je ne peux pas garantir que ces failles sont les plus rémunérées chez Meta. Ce point revient à la veille.

## Exemple pratique
Lab "User ID controlled by request parameter" : connecte-toi avec les identifiants fournis par le lab, repère `id=wiener` dans l'URL, change-le pour `carlos` dans Repeater, lis la clé API affichée, soumets-la. Notes à garder : requête, réponse, pourquoi c'est une faille.

## Exercice
Sans regarder les corrections : (A) Fais le lab "Unprotected admin functionality" et note en 3 lignes comment tu as trouvé la page. (B) Rédige un rapport complet pour ce lab avec le modèle ci-dessous. (C) Dis pourquoi un rapport sans impact est souvent refusé.

Modèle de rapport :
```
Titre : <faille> sur <fonction> permettant <impact>
Gravité estimée : <Faible/Moyenne/Élevée/Critique> + justification (CVSS en option)
Périmètre : <cible listée dans le programme>, compte(s) de test utilisé(s)
Résumé : 2 phrases
Étapes de reproduction : 1. ... 2. ... (numérotées, reproductibles par un tiers)
Preuve : requête/réponse, captures, vidéo. Aucune donnée réelle d'un tiers.
Impact : qui est touché, quelles données, quel scénario d'attaque
Correctif suggéré : contrôle côté serveur, encodage, etc.
Déclaration : testé uniquement dans le périmètre, sans dégradation, données minimales
```

## Quiz
1. Quelle différence entre IDOR et élévation de privilèges verticale ?
2. Pourquoi un contrôle d'accès fait seulement côté client est-il inefficace ?
3. Citer les 3 types de XSS.
4. Deux limites de Burp Community.
5. Dans quels cas as-tu le droit de tester une application réelle ?

## Corrections (exercice + quiz)
Diagnostic : (1) GET demande une ressource, paramètres dans l'URL après `?`. (2) Authentification : prouver qui on est ; autorisation : ce qu'on a le droit de faire. (3) Identifiant de session stocké par le navigateur, renvoyé à chaque requête.

Exercice : (A) La page admin se trouve via `/robots.txt` (ou `/administrator-panel`). Le lab se résout en la supprimant. Le chemin exact est à vérifier dans le lab. (B) Le rapport doit contenir toutes les sections du modèle, avec un impact précis (suppression d'un utilisateur par n'importe qui). (C) Le programme juge sur le risque réel ; sans impact démontré, la faille est rangée en "informatif" ou refusée.

Quiz : 1. IDOR : accès aux données d'un autre utilisateur de même niveau (horizontal). Vertical : accès à des fonctions d'un niveau supérieur (admin). 2. L'utilisateur contrôle son navigateur et peut modifier ou rejouer les requêtes. 3. Reflected, stored, DOM-based. 4. Pas de scanner, Intruder bridé, pas de sauvegarde de projet. 5. Uniquement sur un lab légal, une instance locale, ou une cible incluse dans le périmètre d'un programme dont tu as lu les règles, avec les comptes de test prévus.

## Mise à jour de la progression
`memoire/apprentissage.md` créé : notions "bug bounty web" à revoir, révisions prévues J+1, J+3, J+7, J+21 à partir de la semaine 1.

## Corrections traitées (si v2+)
Sans objet (v1).
