# Veille — Bug bounty Meta et programmes d'entrée (v1)
Période couverte : pages publiques lues le 02/12/2026 (consultation unique, état à cette date).

Confirmation : aucun test, scan ou requête vers un système de Meta ou de tiers. Seules des pages publiques de documentation ont été lues (avec un outil de lecture qui résume la page, donc relecture conseillée sur le site officiel avant d'agir).

## À retenir
1. Meta couvre Facebook, Messenger, Instagram, WhatsApp, Meta Quest, Ray-Ban Meta, Meta AI, Muse et des dépôts open source. Les tiers (WordPress VIP, Page.ly) sont exclus.
2. Primes maximales lues : RCE mobile 300 000 USD, prise de contrôle de compte 130 000 USD, contournement 2FA 20 000 USD. Prime minimale 500 USD.
3. Les tests se font avec les comptes de test fournis par Meta. Accéder au compte d'une personne réelle exige son accord écrit.
4. Meta accepte les mineurs dès 14 ans, avec accord parental. Pas d'obstacle à 19 ans. Gains non réclamés sous 6 mois : révoqués.
5. Pour débuter, la voie raisonnable est un programme d'entrée (YesWeHack, HackerOne, Intigriti). Les trois interdisent DoS et ingénierie sociale, et imposent un accord avant toute divulgation.

## Détail — Meta
| Élément | Contenu lu | Statut | Source |
|---|---|---|---|
| Périmètre et cibles | Domaines : facebook.com, fb.com, m.facebook.com, whatsapp.com, web.whatsapp.com, whatsapp.net, instagram.com, threads.com, messenger.com. Dépôts GitHub open source précis. | Confirmé, liste à relire | https://bugbounty.meta.com/scope/ |
| Exclusions | Spam, ingénierie sociale, DoS, injection de contenu sans risque démontré, scripts sur domaines sandbox (fbsbx.com, fbrell.com), open redirect (Linkshim accepté). Inéligibles : fbsbx.com, investor.fb.com, face.com, monoidics.com. | Confirmé | https://bugbounty.meta.com/scope/ |
| Règles, safe harbor | Meta s'engage à ne pas porter plainte ni agir au civil si les règles sont respectées. Délai raisonnable avant divulgation. Pas d'accès aux données sans consentement. Canaux officiels uniquement. | Confirmé | https://bugbounty.meta.com/terms/ |
| Primes | Account takeover jusqu'à 130 000 USD. RCE mobile jusqu'à 300 000 USD (fuite mémoire 20 000, DoS 5 000). Deep link et intent : takeover 130 000, actions non autorisées 65 000, données privées 25 000. Muse : de 5 000 à 300 000 selon la gravité. WhatsApp Private Processing : jusqu'à 300 000. 2FA bypass 20 000, désanonymisation de point de contact 10 000, admin de Page 5 000. Hacker Plus : jusqu'à +30 %. Minimum 500 USD. Ce sont des plafonds. | Confirmé pour ce qui est cité. Barème complet des autres catégories : non vérifié | https://bugbounty.meta.com/ et https://bugbounty.meta.com/payout-guidelines/ |
| Comptes de test | Utilisation obligatoire, page indiquée : facebook.com/whitehat/accounts. Page non ouverte (connexion probable). | Non vérifié (procédure détaillée) | https://bugbounty.meta.com/scope/ |
| Rapports non acceptés | Bug sans impact sécurité ou vie privée, demande de fonctionnalité, problème hors contrôle de Meta, spam ou social, sous le seuil de prime. | Confirmé | https://bugbounty.meta.com/scope/ |

## Détail — 3 programmes d'entrée
| Plateforme | Règles principales lues | Statut | Source |
|---|---|---|---|
| YesWeHack (France) | Programmes publics et privés. Invitations privées selon le classement. Triage interne. Dojo CTF gratuit pour s'entraîner. Charte VDP. Les règles de conduite (DoS, ingénierie sociale, divulgation avant correctif) viennent d'un résumé de recherche. Page des règles officielles : non lue. | Partiel, non vérifié pour le détail | https://www.yeswehack.com/researchers/start-hunting |
| HackerOne | Pas de tests dangereux sans autorisation (accès base de données, modification de prod, DoS, social). Accord du programme avant toute divulgation, même après correction. Confidentialité des programmes privés. Rapports avec PoC reproductible, y compris si IA utilisée. Sanctions : avertissement, ban 12 mois, exclusion. | Confirmé | https://www.hackerone.com/policies/code-of-conduct |
| Intigriti | Test limité au périmètre. Hors périmètre trouvé par accident : signaler sans attendre de prime. Aucune divulgation sans accord écrit de la plateforme et de l'entreprise. Signalement sous 48 h. IA permise avec vérification personnelle. Safe harbor sous condition de respecter les règles du programme. | Confirmé (code de conduite). Safe harbor : résumé de recherche | https://kb.intigriti.com/en/articles/5247238-community-code-of-conduct |

Non vérifié : les pages des règles YesWeHack (adresses testées en 404), la page Intigriti « hackers handbook » (404) et les montants de primes de ces trois plateformes (variables selon chaque programme).

## Tendances
- Les plafonds Meta se concentrent sur la RCE mobile, la prise de contrôle de compte et les nouveaux produits (Muse, WhatsApp Private Processing, Meta AI).
- Les plateformes encadrent l'usage de l'IA dans les rapports : chaque rapport doit être vérifié par la personne qui le soumet.

## Ce qu'il faudrait faire
1. Relire soi-même bugbounty.meta.com/terms et /scope avant tout test, car les pages évoluent.
2. S'inscrire sur les trois plateformes. Commencer par le Dojo YesWeHack et les labs PortSwigger, puis un programme public à périmètre large et règles claires.
3. Ne tester qu'avec des comptes de test, et uniquement sur les cibles listées « in scope ».
4. Faire valider le volet juridique (323-1, statut des primes) par l'agent juridique avant le premier test.

Fiabilité : les montants sont des plafonds lus le 02/12/2026 via un résumé automatique de la page. Je n'ai pas pu vérifier les chiffres exacts à l'écran.
