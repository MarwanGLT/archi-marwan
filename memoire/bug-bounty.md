# Bug bounty : objectif Meta, cadre légal, 5 règles absolues

**Source** : mission 20261202-1500-bug-bounty-meta (02/12/2026)  
**Objectif à terme** : Meta Bug Bounty (bugbounty.meta.com)

## Cadre légal en France

### Code pénal (articles 323-1 à 323-3-1)
- **323-1** : accès/maintien frauduleux = 3 ans + 100 k€ ; altération = 5 ans + 150 k€ ; État = 7 ans + 300 k€
- **323-2** : entrave/altération fonctionnement = 5 ans + 150 k€ (7 ans + 300 k€ État). Dégradation de service = risqué.
- **323-3** : extraction/copie/transmission données = mêmes peines. Copier "pour prouver" = interdit.
- **323-3-1** : détenir/fournir outils d'attaque sauf motif légitime (recherche, sécurité) ; exception ne couvre pas tests hors règlement.
- **Safe harbor Meta** : promesse d'inaction civile/pénale pour violations accidentelles en bonne foi dans le périmètre. Ne lie pas le procureur ni les tiers.

### Primes et fiscalité
- **Montants Meta** : plafonds non garantis (RCE mobile jusqu'à 300 k USD, prise compte jusqu'à 130 k, contournement 2FA jusqu'à 20 k, minimum 500 USD)
- **Statut à confirmer avant 1ère prime** : micro-BNC (plafond 83 600 € 2026, abattement 34%, micro-social 25,6%), ou étudiant rattaché foyer parental (s'ajoute à déclaration parents), ou autre régime
- **Non vérifié** : régime social des primes sans micro-BNC, TVA et conversion primes étrangères
- **Action** : contacte URSSAF ou comptable avant la première prime. Ce n'est pas un avis d'avocat.

## Les 5 règles à ne jamais enfreindre

1. **Périmètre = loi**. Ne teste que ce qui est explicitement dans les règles du programme, lues en entier et datées. Hors programme = labs légaux (PortSwigger, TryHackMe, local) ou abstention.
2. **Comptes de test personnels ou consentement écrit**. Donnée de tiers = arrête, signale, ne garde rien.
3. **Zéro dégradation, zéro ingénierie sociale**. Pas de DoS, fuzzing massif, scan agressif, ni social engineering. Arts. 323-2, 323-3.
4. **Zéro divulgation sans accord**. Pas de partage ni publication avant autorisation du programme, même après correction.
5. **Journal daté + régime fiscal confirmé avant d'encaisser**. Safe harbor ≠ loi pénale.

## Programmes d'entrée (à choisir et lire en entier)

| Plateforme | Programme | Statut | Action |
|---|---|---|---|
| YesWeHack | Infomaniak BB (58 périmètres, 100-7 k€) | Confirmé | Lire règles du périmètre exact |
| HackerOne | Annuaire public | À choisir | Lire code de conduite : accord avant divulgation, ban 12 mois possible |
| Intigriti | Annuaire public | À choisir | Lire règles : hors périmètre reste signable sans prime |

**Remarque** : Annuaires HackerOne/Intigriti non complètement lisibles (02/12/2026). Choix et lecture des règles = tâche Marwan.

## Meta : périmètre et exclusions (relire avant tout test)

**Périmètre (partiel, à vérifier sur bugbounty.meta.com/scope/)** : Facebook, Instagram, Threads, Messenger, WhatsApp web, meta.ai, meta.com, et autres.

**Hors périmètre** : fbsbx.com, investor.fb.com, accountkit.com, apps obsolètes, services tiers sauf autorisation.

**Non acceptés** : spam, ingénierie sociale, DoS, injection sans risque significatif, failles apps tierces, crashs appareils obsolètes, linkshim open redirects.

**Acceptés** : problème unique par rapport, impact sécu/vie privée, formulaire officiel, comptes de test, réponse suivi.

**Montants** : see section fiscalité.

**Règles** : âge min 14 ans (accord parental ; 19 ans = aucun obstacle), gains non réclamés révoqués après 6 mois, safe harbor.

## Points ouverts (à confirmer / choisir)

1. **Programmes HackerOne et Intigriti** : lesquels choisir ? Lire règlement complet avant test.
2. **Rooms TryHackMe** : titres et gratuité à confirmer sur tryhackme.com (plan semaine par semaine → see livrables formateur-v2.md).
3. **Statut étudiant et primes** : régime fiscal, micro-BNC, foyer parental.

## Prochaines étapes

1. Choisir programme HackerOne et Intigriti.
2. Lire en entier bugbounty.meta.com/scope, /terms/, /payout-guidelines/.
3. Confirmer régime avec URSSAF ou comptable avant 1ère prime.
4. Garder journal daté de chaque action.
5. Lire attentivement règles chaque programme avant test.
