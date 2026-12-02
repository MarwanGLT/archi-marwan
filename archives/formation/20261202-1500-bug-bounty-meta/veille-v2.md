# Veille — Bug bounty Meta et programmes d'entrée (v2)
Période couverte : pages publiques lues le 02/12/2026 (état à cette date).

Règle respectée : lecture seule de pages publiques, aucun test ni requête sur un système de Meta ou de tiers. Les pages sont lues via un outil qui résume : relire le site officiel avant d'agir.

## À retenir
1. Plafonds Meta (astérisque "*" sur la page : conditions, non garantis) : RCE mobile 300 000 USD, prise de compte 130 000, contournement 2FA 20 000. Minimum 500 USD.
2. Meta accepte dès 14 ans (accord parental) : aucun obstacle à 19 ans. Tests uniquement avec comptes de test ; compte d'une vraie personne = accord écrit.
3. Safe harbor Meta : pas de plainte pénale ni d'action civile si les règles sont suivies.
4. Linkshim n'est pas un open redirect acceptable : ne pas le signaler.
5. DoS et ingénierie sociale : exclus chez Meta et HackerOne (confirmé). YesWeHack et Intigriti : non vérifié.

## Détail
| Élément | Contenu lu | Statut | Source |
|---|---|---|---|
| Périmètre Meta | Facebook (facebook.com, fb.com, fb.me, thefacebook.com, m.facebook.com), WhatsApp (web.whatsapp.com, blog/translate.whatsapp.com), instagram.com, threads.com, messenger.com, meta.ai, meta.com, whatsapp.net, muse.ai. Deux lectures de la page divergent (www.whatsapp.com, oculus.com, mapillary.com cités une fois) : liste partielle, voir la page. | Partiel | bugbounty.meta.com/scope/ |
| Inéligibles | fbsbx.com, investor.fb.com, accountkit.com, apps obsolètes. Tiers (WordPress VIP) exclus sauf autorisation. alpha/media.whatsapp.com : cités à une lecture seulement. "monoidics.com", "fbrell.com", "Page.ly" de la v1 : retirés, non retrouvés. | Confirmé / partiel | idem |
| Rapports acceptés | Un problème par rapport, impact sécurité ou vie privée, envoi par le formulaire officiel, comptes de test, réponse aux questions de suivi. | Confirmé | idem |
| Rapports non acceptés | Spam, ingénierie sociale, DoS, injection de contenu sans risque significatif, failles d'apps tierces, crashs sur appareils obsolètes, open redirect via Linkshim. | Confirmé | idem |
| Primes | Deep link : 130 000 / 65 000 / 25 000. Muse 5 000-300 000. WhatsApp Private Processing 300 000. Hacker Plus jusqu'à +30 %. Barème complet : non vérifié. | Confirmé pour le cité | /payout-guidelines/ |
| Règles | Âge 14 ans, gains non réclamés révoqués à 6 mois, safe harbor. | Confirmé | /terms/ |

### Programmes d'entrée
| Plateforme | Programme nommé | Règles de conduite | Statut |
|---|---|---|---|
| YesWeHack | Infomaniak Bug Bounty (58 périmètres, 100-7 000 EUR) ; alternative : Mon Espace Santé (50-8 000 EUR). Fiche : yeswehack.com/programs/infomaniak-bug-bounty-program | Page de règles générale introuvable (404). Le périmètre de chaque programme prime. | Programme confirmé dans la liste ; règles non vérifiées |
| HackerOne | Aucun lu (annuaire non lisible sans JavaScript) | Code de conduite : accord avant divulgation même après correctif, pas de DoS ni social, ban 12 mois possible. hackerone.com/policies/code-of-conduct | Règles confirmées ; programme non vérifié |
| Intigriti | Aucun lu (liste non accessible) | Hors périmètre : signaler sans prime, divulgation sur accord écrit, 48 h. kb.intigriti.com (code of conduct) | Règles confirmées ; programme non vérifié |

## Ce qu'il faudrait faire
1. Relire /scope et /terms Meta avant tout test.
2. Dojo YesWeHack et labs PortSwigger d'abord, puis un programme public à périmètre large, après lecture de ses règles.
3. Choisir à la main un programme HackerOne et un Intigriti (non nommés ici).
4. Faire valider le volet juridique (art. 323-1, statut fiscal des primes) par l'agent juridique avant le premier test.
