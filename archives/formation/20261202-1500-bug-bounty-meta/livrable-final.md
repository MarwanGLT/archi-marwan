# Préparation au bug bounty : plan de 8 semaines, cadre légal et 5 règles
Date : 2026-12-02 | Mission : 20261202-1500-bug-bounty-meta | Pôle : formation (aussi : veille, juridique)

## En bref
- Objectif : se préparer à Meta Bug Bounty (bugbounty.meta.com) à terme, en passant d'abord par des labs légaux et des programmes d'entrée.
- Règle absolue : aucun agent n'a testé, scanné ou interrogé un système de Meta ou de tiers. Tout vient de pages publiques lues le 02/12/2026 (via un outil de synthèse) ou de connaissances générales. Les tests seront faits par toi, à la main, dans le périmètre autorisé.
- Plan : 8 semaines, environ 37 h, du lundi 7 décembre 2026 au 25 janvier 2027, uniquement sur labs PortSwigger et TryHackMe.
- Les montants Meta sont des plafonds, non garantis. Relis les sites officiels avant d'agir.

## Contenu

### 1. Programme Meta (source : veille-v2)
- Périmètre (liste partielle, à relire sur bugbounty.meta.com/scope/) : Facebook, Instagram, Threads, Messenger, WhatsApp web, meta.ai, meta.com et d'autres domaines. Deux lectures de la page divergent sur quelques domaines (par exemple www.whatsapp.com, oculus.com).
- Hors périmètre : fbsbx.com, investor.fb.com, accountkit.com, apps obsolètes, services tiers sauf autorisation.
- Non acceptés : spam, ingénierie sociale, DoS, injection de contenu sans risque significatif, failles d'apps tierces, crashs sur appareils obsolètes. Linkshim n'est pas un open redirect acceptable : ne pas le signaler.
- Acceptés : un problème par rapport, avec impact sécurité ou vie privée, envoyé par le formulaire officiel, avec comptes de test, et réponse aux questions de suivi.
- Comptes de test : obligatoires. Pour le compte d'une vraie personne, il faut son accord écrit.
- Primes : ce sont des plafonds (astérisque "*" sur la page : conditions, non garantis). Exemples : RCE mobile jusqu'à 300 000 USD, prise de compte jusqu'à 130 000, contournement 2FA jusqu'à 20 000, minimum 500 USD. Le barème complet n'est pas vérifié (/payout-guidelines/).
- Règles : âge minimum 14 ans avec accord parental (aucun obstacle à 19 ans), gains non réclamés révoqués après 6 mois, safe harbor.

Programmes d'entrée :
| Plateforme | Programme | Statut |
|---|---|---|
| YesWeHack | Infomaniak Bug Bounty (58 périmètres, 100 à 7 000 EUR) ; alternative Mon Espace Santé | Programme confirmé. Page de règles générale introuvable (404) : le périmètre de chaque programme prime. Règles non vérifiées. |
| HackerOne | Aucun programme nommé | Tu choisis toi-même un programme. Code de conduite lu : accord avant toute divulgation, pas de DoS ni d'ingénierie sociale, ban de 12 mois possible. |
| Intigriti | Aucun programme nommé | Tu choisis toi-même un programme. Règles lues : hors périmètre, signaler sans prime ; divulgation sur accord écrit. |

Seul YesWeHack a un programme nommé : les annuaires HackerOne et Intigriti n'étaient pas lisibles. Lis en entier le règlement du programme que tu choisis avant tout test.

### 2. Cadre légal en France (source : juridique-v2)
- Code pénal 323-1 : accès ou maintien frauduleux, 3 ans et 100 000 € ; 5 ans et 150 000 € si altération ; 7 ans et 300 000 € pour un système de l'État.
- 323-2 : entrave ou altération du fonctionnement, 5 ans et 150 000 € (7 ans et 300 000 € pour l'État). Un test qui dégrade un service est donc à risque.
- 323-3 : extraire, copier ou transmettre des données, mêmes peines. Copier des données d'autrui "pour prouver" entre ici.
- 323-3-1 : détenir ou fournir des outils d'attaque, sauf motif légitime (recherche, sécurité informatique). L'exception ne couvre pas un test hors règlement. Aucune jurisprudence lue sur le "motif légitime".
- Safe harbor de Meta : pas de plainte ni d'action civile pour les violations accidentelles ou de bonne foi dans le périmètre. C'est une promesse de Meta : elle ne lie ni le procureur ni les tiers.
- Primes : à déclarer, avec ou sans micro-entreprise (activité non commerciale, formulaire 2042-C-PRO). Micro-BNC : plafond de 83 600 € (seuil 2026), abattement de 34 % (source partielle), micro-social de 25,6 % (27,8 % avec versement libératoire de 2,2 % sous condition de revenu fiscal de référence). Étudiant rattaché au foyer parental : les revenus s'ajoutent à la déclaration des parents.
- Non vérifié : régime social des primes sans micro-entreprise, TVA et conversion pour des primes de l'étranger, article L2321-4 du Code de la défense. À confirmer avec l'URSSAF ou un comptable avant la première prime. Vérifie aussi que ton contrat d'alternance n'a pas de clause d'exclusivité ou de concurrence.
- Ce n'est pas un avis d'avocat.

### 3. Plan semaine par semaine (source : formateur-v2)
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

### 4. Modèle de rapport de bug (détail, quiz et corrections : formateur-v2.md)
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

### 5. Les 5 règles à ne jamais enfreindre
1. Ne teste que ce qui est explicitement dans le périmètre du programme, après avoir lu ses règles en entier et noté la date de lecture. Au moindre doute, ne teste pas et écris au programme. Hors programme, tu restes sur les labs légaux (PortSwigger, TryHackMe, instance locale).
2. Utilise uniquement tes propres comptes de test, ou le consentement écrit du propriétaire. Si une donnée d'un tiers apparaît, arrête, signale, ne copie ni ne conserve rien.
3. Ne provoque jamais de dégradation ni d'interruption (pas de DoS, de fuzzing massif ni de scan agressif), et ne fais pas d'ingénierie sociale. Ces actes sont exclus des programmes et tombent sous les art. 323-2 et 323-3.
4. Ne divulgue rien sans l'accord du programme, y compris après correction. Ne publie ni ne partage aucun détail avant l'autorisation.
5. Garde un journal daté de chacune de tes actions, et règle ton statut fiscal et social (déclaration des primes, micro-entreprise ou foyer parental, contrat d'alternance) avant d'encaisser la première prime. Le safe harbor ne remplace pas la loi pénale.

## Prochaines actions
1. Lundi 7 décembre : démarrer la semaine 1 (Burp Suite Community, lab "Unprotected admin functionality") et réserver tes 2 x 20 min d'anglais par semaine.
2. Avant le 20 décembre : vérifier si le labo GLPI est prêt, sinon appliquer l'arbitrage ci-dessus.
3. Confirmer sur tryhackme.com les titres et la gratuité des rooms prévues.
4. Choisir toi-même un programme HackerOne et un programme Intigriti, et lire leur règlement en entier. Confirmer les règles de YesWeHack/Infomaniak sur la fiche du programme.
5. Relire bugbounty.meta.com/scope/, /terms/ et /payout-guidelines/ avant tout test chez Meta. Les montants cités sont des plafonds.
6. Avant la première prime : confirmer ton statut avec l'URSSAF ou un comptable (micro-entreprise déjà déclarée ? rattachement aux parents ? clause d'alternance ?).

## Sources
- Veille : bugbounty.meta.com/scope/, /terms/, /payout-guidelines/ ; yeswehack.com/programs/infomaniak-bug-bounty-program ; hackerone.com/policies/code-of-conduct ; kb.intigriti.com (code of conduct). Lecture du 02/12/2026 via un outil de synthèse.
- Juridique : Légifrance (Code pénal 323-1 LEGIARTI000006418316, 323-2 LEGIARTI000006418318, 323-3 LEGIARTI000006418320, 323-3-1 LEGIARTI000006418323) ; service-public F32353, F36232, F23267, F36612 ; BOFiP 4807-PGP ; justice.fr (activité accessoire).
- Formateur : portswigger.net/web-security (titres de labs vérifiés le 02/12/2026) ; tryhackme.com (titres de rooms via résultats de recherche, à confirmer).
- Détail des livrables et contrôles : veille-v2.md, juridique-v2.md, formateur-v2.md et controle-*-v2.md dans ce dossier.
