# Contrôle — analyste-video v1

## Verdict : REFUSÉ

Rapport globalement solide et honnête. Deux décomptes de points communs sont gonflés, ce qui viole le critère « décompte vérifiable » et compte comme erreur factuelle. Correction courte.

## Notes
| Critère | Note /5 | Commentaire |
|---|---|---|
| Répond à la demande | 4 | 5 sections présentes plus §0 et §6. 5e analyse bien traitée. |
| Exactitude | 3 | Citations et chiffres vérifiés OK, mais décomptes 5 et 6 (4/4) non soutenus par les sous-titres. |
| Actionnable | 5 | Actions avec où et critère de fait, ancrées sur fichiers réels du QG. |
| Adapté à Marwan | 4 | S'appuie sur le QG réel, offre sécurité liée au profil. |
| Clarté | 4 | Dense, sans remplissage. §3 un peu long, acceptable. |
| Critères du plan | 4 | Tout cochable sauf « décompte vérifiable » (points 5 et 6). |

## Vérifications faites
(contrôle renforcé, par échantillon dans les sous-titres)
- V1 : « plus de 15 h », « Liad d'Enthropique », « Claude Senet … recommandé par défaut », « point de départ », « plusieurs études ont prouvé », Opus 4.6 « surpasse » et « meilleur modèle de code au monde » → `-50BGEYgMr4.fr-orig.txt` → OK
- V1 : renvoi vers la formation (IA Preneur Academy, 14:00-15:00), Chat / Cowork / Code, tâches planifiées Cowork → idem → OK
- V2 : « ask me any questions … before we execute », « skills give them guard rails », « are there any MCPs … install them », 20/100/200 $ et « start with » le palier, « daily driver should be opus 5.5 on medium », « Astra or Soul or Neon », masterclass → `-g_mz75HR7o.en-orig.txt` → OK
- V3 : « hundreds of thousands of dollars a month on tokens », MacBook, « five, sometimes even 10 times more », « Sonnet … daily driver », « it stops and it asks you first », « a skill is a fixed set of instructions », email « at the time of making this video » → `wtDDjBOfTZo.en-orig.txt` → OK
- V4 : 1 600 tokens ClickUp, 16 800 tokens outils système, MCP ≈ 20 000, 1 000 leads en 87 s, 36 s puis 19 s pour 100 emails, 7× tokens agent teams, 95 % puis 0,95^3 = 85,7 %, « 300-something thousand per month », « not all of these are going to be 100% safe », « pay some person … a few hundred dollars », 200 mots/min contre 50-70, Pro à 17 $ → `QoQBzR1NIqI.en.txt` → OK
- V4 : promesse de hooks / GitHub Actions / Claude Code web (intro) sans module dédié ensuite → grep « hook » : seulement intro, « later » (114, 184), carillon (102), webhooks → OK, signalé honnêtement
- 5e analyse : `archives/**/*20261202-1903*` → aucun résultat → INTROUVABLE confirmé, aucune invention. OK
- QG : 13 `SKILL.md` dans `.claude/skills/` ; 16 agents avec `model:` (14 sonnet, 2 haiku), donc analyste-video seul sans ligne (17e) → OK
- Pas de fichier vidéo dans `sources/` (seulement .vtt et .txt) → OK
- Distinction Vidéo / Interprétation : présente et cohérente dans §2 à §5. OK
- Ton : pas de remplissage ni d'emoji. OK
- Point commun 5 « Construire ses propres outils au lieu de payer », V1 21:00 → V1 dit seulement « prototyper des applications … sans écrire une ligne de code » et « landing page avec les artifacts », rien sur remplacer un outil payant → décompte 4/4 FAUX (V2 : CapCut / Airtable, V4 : PandaDoc, V3 non revérifié par moi)
- Point commun 6 « Prompt structuré » classé 4/4 alors que le texte admet V3 « appui faible » (« be as specific as possible » n'est pas une structure) → classement incohérent avec la note interne → FAUX tel quel

## Corrections obligatoires
1. §2 point 5 (« Construire ses propres outils au lieu de payer ») : V1 ne le dit pas (citation 21:00 = prototypage d'applications, pas remplacement d'un outil payant). Soit retirer V1 et passer à 3/4 en nommant V2, V3 (si le passage 21:00-23:00 le dit vraiment, citer la phrase) et V4, soit citer en une phrase exacte de V1 qui dit « remplacer un outil payant ». Déplacer le point dans la section 3/4 si V1 est retiré.
2. §2 point 6 (« Prompt structuré ») : retirer V3 de l'appui, donc 3/4 (V1, V2, V4), et déplacer le point dans la section 3/4. Ou garder 4/4 seulement si une phrase de V3 décrit une structure de prompt, à citer.
3. §2 : après ces changements, retrier la liste pour que chaque section respecte l'ordre décroissant et renuméroter. Vérifier que la ligne d'en-tête « Décomptes N/4 » reste vraie pour les points 1 à 4 (je les ai trouvés plausibles : skills, outils, premier jet, modèle).

## Suivi des corrections précédentes
- Aucune (tour 1).
