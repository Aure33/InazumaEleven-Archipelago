# Inazuma Eleven (DS) → Archipelago

## But
Ajouter *Inazuma Eleven* (Nintendo DS, Level-5, 2008 ; sorti en Europe en 2011) à Archipelago, avec le client BizHawk
générique, sans modifier la ROM : un client Python lit et écrit la mémoire du jeu. Ce sera le **3e jeu** de
l'utilisateur, après deux worlds terminés à réutiliser comme modèles (télécommande, outils de test, organisation,
client, docs, CI) :
- `~/Coding/ArchipelagoRom/DragonBallZAttackoftheSaiyans-Archipelago` (RPG avec cartes, coffres, chapitres, objets
  clés, DeathLink, pack PopTracker, partie à plusieurs réussie) : le modèle le plus proche ;
- `~/Coding/ArchipelagoRom/DragonBallZSupersonicWarriors2-Archipelago` (combats, déblocages, ouverture de niveaux).

Premier regard sur la ROM : [research/etude_rom.md](research/etude_rom.md).

## Utilisateur
- Développeur Python à l'aise (Git, tests, CI) ; **débutant** sur Archipelago, la rétro-ingénierie, la mémoire DS, le
  Lua. Explications **courtes et simples, en français** ; un mot technique est défini en une phrase la première fois.
- Joue **en français**. Veut que Claude fasse le maximum lui-même (jeu piloté par la télécommande BizHawk), et ne lui
  parler que de ce qui le concerne. Quand il doit agir : instructions numérotées, puis attendre son retour.
- Étapes découpées selon un **résultat testable**, jamais selon une durée.

## État actuel
- 2026-11-27 : dépôt créé (privé), ROM lue (FR `YEEF` rév. 0), dossier de recherche Windows prêt.
- 2026-11-27 : [étude de faisabilité](research/faisabilite.md) validée par l'utilisateur : lieux v1 = coffres + matchs
  de l'histoire + 40 étapes ; techniques bloquées à tester (Tornade de feu) ; objectif = Football Frontier ; options
  plus tard. Décisions D1–D9 dans [research/decisions.md](research/decisions.md).
- 2026-11-27 : gestion de projet en place (issue #1, D10–D18) : [ROADMAP.md](ROADMAP.md), jalons M0–M9, 26 issues,
  kanban, modèles, CI. #2 (Discord) et #31 (source des noms anglais) attendent l'utilisateur ; #28/#29 (Dependabot)
  vérifiées, à fusionner par l'utilisateur, puis #30.
- 2026-11-27 : M1 commencé : #3 script d'extraction → [research/rom_names.md](research/rom_names.md) (C2–C4, D19–D20).
- 2026-11-27 : #4 coffres compris (C5–C8) : 142 coffres, chacun relié à sa carte.
- 2026-11-27 : #7 objets clés (C9–C13, D21) : format des scripts SSD, adresses de l'inventaire et de l'argent lues dans
  le code, 11 portes à clé, 13 objets clés abandonnés.
- 2026-11-27 : #5 cartes (C14–C16, D22) : graphe complet des 94 cartes, zones et chapitres d'ouverture, lieux en
  français (non officiels).
- 2026-11-27 : #6 techniques (C17–C18) : 331 noms FR reliés aux codes et aux manuels. **Jalon M1 terminé** (reste #31,
  noms anglais, qui attend l'utilisateur). Suite : jalon M2 (essais en jeu), à commencer quand l'utilisateur ne joue pas.
- 2026-11-27 : #2 Discord vérifié (personne d'autre) ; #31 noms anglais officiels tirés de la ROM anglaise `YEEP` (C19–C20,
  D23–D24). Code différent de la FR : sa prise en charge par le client = issue #38 (M7).
- 2026-11-27 : M2 commencé : #8 outils (`ram_diff.py`, `trace.lua` / `trace.py`, skill `ram-diff`) ; **inventaire confirmé en
  jeu** (`0x020CACEC` + n° d'objet, voir `research/ram_map.md`). État 9 de Claude : début du ch. 1.
- 2026-11-28 : #41 stylet par la souris (`touch.py`) ; #13 **les portes des clubs vérifient leur clé dans le sac**, à chaque
  fois, sans la consommer (C27) → les 10 clés seront des objets de progression (D26). Suite : #9 (états le long de
  l'histoire), #10 (drapeaux des coffres).
- 2026-11-28 : **nouveau PC** (#44) : dossier de recherche recopié depuis la sauvegarde de l'ancien disque
  (`D:\Transfert_C\Users\Aurelien\Desktop\archipelago\`), chemins regroupés dans `research/scripts/paths.py` ; les `.lua`
  trouvent leur dossier tout seuls. Les anciens états ne se chargent pas (BizHawk plante) : 9, 8, 7 refaits.
- 2026-11-28 : #10 **coffres compris en jeu** : 1 bit par coffre à `0x020E0960` (C28) ; poser le bit vide le coffre
  (C29). **Position du joueur trouvée** (`0x02183988`) : on peut se téléporter dans la carte (`where.py`, C30).
- 2026-11-28/29 : #9 en cours : **StoryFlag** (`0x020DC5E8`), déroulé complet de l'histoire tiré des scripts de chapitre
  ([research/story_flow.md](research/story_flow.md), `story_steps.py`), score et chrono des matchs (C33), 15 états nommés
  jusqu'au mini-match contre le club de sumo (StoryFlag 1125). Bloqué là : le stylet Lua n'est pas pris en compte (C34),
  il faut la souris → **seulement quand l'utilisateur n'est pas sur le PC** (D27).
- 2026-11-30 : #9 : **plus besoin de la souris** : le stylet Lua marche une fois la souris détachée du stylet dans le
  BizHawk de recherche (C37) ; « Sortez votre stylet ! » = glissé (`play.py stylet`). Les vieux états figeaient l'image
  (heure réelle, C36) : horloge du BizHawk de recherche fixée, partie refaite depuis le début. **Matchs sautés** en
  gardant le score à 21-0 (`play.py win`, C38) : Royal Academy battue, chapitre 2 atteint (`ch02_01_debut`).
- 2026-12-01 : #9 : **histoire jouée jusqu'au bout** (chapitres 1 à 10, finale contre Zeus gagnée, générique) ; un état nommé par étape (`ch02_01_debut` … `ch10_11_finale_zeus`, `ch10_13_apres_fin`, liste dans `ram_map.md`). Après la fin, StoryFlag revient à 10135 (avant la finale, C42). Outils : `play.py` (`kickoff`, `win`, `town`, `exit`), `routes.sh`, `find_exit.py`.
- 2026-12-01 : #11 **étapes comprises** (C43, D30) : les 33 étapes d'histoire = un compteur (`0x020DC66C`, étape *n* faite si compteur ≥ *n*) ; 255 = fin du jeu, objectif du world ; les 7 recrues = bits « joueur arrivé » (`0x020CB354`), hors histoire → option recrutement.
- 2026-12-01 : #12 **inventaire confirmé** (C44) : écrire la quantité donne soins, clés, équipement et manuels ; `0x020CB100` / `0x020CB104` = points de motivation / d'amitié (remplissage possible).
- 2026-12-01 : M2 terminé (#14 : pas de niveaux de techniques, C45). #15 **premier world** (chapitre 1, D31) : `worlds/inazuma_eleven/` (données générées par `research/scripts/build_world_data.py`), tests verts, partie générée avec APQuest.
- 2026-12-01 : v0.1.0 publiée. #16 **client BizHawk** (C46, D32) : essai réel réussi (contrôles, objets reçus, objet du coffre repris, rechargement sans doublon, objectif) ; client Windows = copie d'Archipelago de Claude `C:\Users\aurej\archipelago\Archipelago-research`, `tools/live_test.sh`.
- 2026-12-01 : v0.2.0 publiée ; #17 `tools/mass_seeds.py` (CI). #18 **toute l'histoire** (D33) : 142 coffres, 26 matchs, 32 étapes, objectif = étape 255 ; chapitres des pièces vérifiés avec l'explorateur `research/scripts/crawl.py` (C47).
- 2026-12-02 : #22 **pack PopTracker** (D34) : mini-cartes décodées depuis la ROM (C48, `research/scripts/minimap.py`), `tools/build_poptracker.py` (une fiche par pièce, onglet Story, logique = clés + chapitre envoyé par le client). Reste : essai réel. **BizHawk de recherche bloqué** depuis la nuit du 2026-12-02 (C50) : plus aucun EmuHawk ne démarre, redémarrage de Windows à demander.
- 2026-12-02 : #38 **ROM anglaise** (C51, D35) : adresses EN = FR − 0x560 (BSS de même taille, décalée), client multi-version (`ram.RELEASES`) ; reste à vérifier en jeu.
- 2026-12-02 : Windows redémarré, BizHawk de recherche revenu. **Version anglaise vérifiée en jeu** et essai réel réussi (C52, D36) ; pack PopTracker essayé en vrai (C53). États EN `en_00_debut`, `en_01_premier_controle`.
- 2026-12-02 : v0.4.0 publiée. **Priorité de l'utilisateur : l'anglais d'abord**, le français ensuite. #64 noms officiels des pièces (C54, D37) : table de l'ARM9, lus par `read_place_names`.
- 2026-12-02 : #19 **techniques de l'histoire** (C55, D38) : liste des techniques apprises (+0x98 de la fiche), 6 apprises par l'histoire ; option expérimentale `story_techniques` (le client les retire jusqu'à réception) ; essai réel réussi.
- 2026-12-02 : pack PopTracker joint à chaque version (#67). Recherche du recrutement (C56, en pause) et des **matchs amicaux** de Silvia (C57–C58). Options `goal` (`chapter` / `royal_academy` / `zeus`) et `friendly_matches` (D39) ; fin `inazuma_08` (parcours du gouverneur après la fin, C59, D40).
- 2026-12-02 : v0.5.0 publiée (4 fins, matchs amicaux, techniques de l'histoire). #75 : tables des amicaux et des Matchs au sommet **vérifiées sur la ROM anglaise** (C60) ; la version anglaise lit les sauvegardes françaises. État EN `en_02_apres_fin`.
- 2026-12-02 : #23 **Défis contre les clubs** : le jeu ne retient pas les équipes battues, seulement des compteurs (C61) → option `challenge_wins` = paliers de 1 à 50 Défis gagnés (D41, choix de l'utilisateur), compteur `0x020CB160` vérifié aussi en anglais. États `enc_baseball`, `enc_baseball_gagne`.
- 2026-12-03 : #25 **recrutement compris** (C62) : recherche de Celia = minuteur qui ne baisse qu'en marchant (15 à 75 s), appel, choix payé en points d'amitié, Défi contre le joueur, écran « Ajout de membre » → bit de sa fiche dans l'équipe `0x020CB354`. Recrutement complet de Kim Arite (états `rec_*`). Option `recruits` (D42) : paliers à 1–30 joueurs recrutés hors équipe de l'histoire, lus dans `0x020CB354` (vérifié aussi en anglais).
- 2026-12-03 : essai réel de `challenge_wins` et `recruits` réussi (ROM anglaise) ; **v0.6.0 publiée**.
- 2026-12-03 : licence MIT (#21, D43). #26 **DeathLink** (C63, D44) : match perdu = mort (fin de partie de l'histoire, amical, Match au sommet) ; mort reçue = match perdu ou retour à l'écran titre (dernière sauvegarde) ; essais réels FR et EN réussis (`tools/friend.py`). Outil `research/scripts/rom_find.py` (textes, scripts, code ARM).
- 2026-12-03 : #84 **recrues spéciales** (C64, D45) : Peabody = 27 demandes (ch. 1) ; Staid, Tyer, Shumaker, Quibble, Messenger = recherche de Celia, niveau d'équipe 16 / 21 / 26 ; Erik = hôpital avec Bobby (ch. 10). Option `special_recruits` ; Staid et Peabody recrutés en jeu, essai réel du client réussi.
- 2026-12-03 : **v0.7.0 publiée** (DeathLink, recrues spéciales). Préparation de la 1re partie à plusieurs avec AotS (#20).
- 2026-12-03 : #87 coffres chapitre par chapitre (C65). **1re partie à plusieurs terminée** (#20, C66) : Mark (IE) + Goku (AotS) joués par Claude sur le serveur de l'utilisateur, DeathLink croisé vérifié. Trouvé : galerie marchande ouverte seulement au ch. 6 (#90) ; invités et compteur de Défis (#89, ouvert).
- 2026-12-03 : #89 corrigé (C67, D47) : tous les mini-matchs comptent comme Défis dans le jeu, le client retire les 10 de l'histoire ; invités du rugby hors recrues. #93 : les 5 coffres du « chapitre 11 » sont là après la fin (C68) → lieux de la fin `inazuma_08`. #95 : essai réel complet sur la ROM anglaise (C69) ; outils de recherche `IE1_ROM=en`, `IE1_PLAYER_SLOT` (Mark après la fin).
- 2026-12-04 : #98 **repère des mini-cartes lu dans la ROM** (instruction de script `0x4037`, C70) : chaque coffre a son point à sa place sur la mini-carte du pack PopTracker (`tools/poptracker_pins.json`, `minimap.py pins`, D49) ; clés cliquables dans les deux sens.
- 2026-12-04 : **v0.8.1 publiée** ; 1re vraie partie de l'utilisateur (avec Lethal Company ; mort reçue de l'ami OK). #101 **fichier `.apie1`** : l'ouvrir lance BizHawk + ROM + connecteur + BizHawk Client (D50). Rappel : la version **anglaise** est la principale.
- 2026-12-04 : **v0.9.1** (retours de la vraie partie) : mort reçue en match = 0-40 (#104, D51) ; **toute défaite envoie
  une mort**, Défis compris, sauf fuites et défaites imposées (#106, D52, vérifié en jeu : Zeus se joue à StoryFlag
  10270, tirs reconnus au couple étape + adversaire) ; mort reçue pendant un dialogue : le jeu figeait, le client attend
  la fin de la scène (#107, C71 : `0x020E093C` / `0x020E0950`, vérifié FR et EN).
- 2026-12-05 : **v0.10.0** : mort reçue hors match = **20 % des points de motivation et d'amitié** perdus, message
  BizHawk (option `death_link_penalty`, #111, D54 ; `title_screen` garde l'ancien comportement) ; client relancé pendant
  un match condamné : plus de mort renvoyée (#112). Essais réels FR.
- 2026-12-07 : #116 **points d'attente des chapitres** (C72, D55) : retenir l'histoire au début du chapitre suivant
  (valeur calme − 1) marche aux 9 passages ; reste à coder `progressive_chapters` (#117). #118 : notes des matchs amicaux
  B / A / S selon l'écart de buts (1–2, 3–4, 5 et plus).
- 2026-12-07 : #117 **option `progressive_chapters`** (activée par défaut) fusionnée, essai réel réussi (C73, D56) : les
  lieux que l'attente peut fermer (amicaux, Défis, recrues, gymnase du ch. 2) ne portent jamais d'objet de progression.
  Publiée dans la **v0.11.0** (2026-12-08).
- 2026-12-08 : #118 / #123 **option `friendly_match_grades`** (rangs A et S des amicaux, C74, D57), essai réel sur la ROM
  anglaise ; publiée dans la **v0.12.0**. La session d'IE2 utilise le même BizHawk de recherche : fermer le sien **par PID**.
- 2026-12-08 : #126 / #128 **option `exp_multiplier`** (x1 à x5, dont x1,25 et x1,5, C75, D58) : une instruction du jeu
  changée en mémoire par le client ; publiée dans la **v0.13.0**.
- 2026-12-08 : retours du testeur : #131 **parcours du gouverneur complet avec rangs** (fin `inazuma_08`, C78, D59), pas
  encore publié ; #133 message des coffres faisable (C76), #132 boutiques à essayer en jeu (C77) ; #134 après la 1.0.
- 2026-12-08 : #133 **les coffres annoncent leur vrai objet** (C79, D60, `chest_text.py`), essais réels FR et EN, pas
  encore publié.
- 2026-12-08 : #132 **option `shop_checks`** (articles des 6 boutiques = contrôles, C80, D61, `shops.py`, onglet
  Shops du pack), six boutiques vues en jeu, essais réels FR (grand magasin) et EN (collège), pas encore publié.
- 2026-12-09 : #139 un achat en plusieurs exemplaires n'en reprend qu'un ; #143 « (joueur) » sur tout article à acheter, le nôtre compris ;
  la mention « (bought) » (#141) retirée à la demande de l'utilisateur (#145).
- 2026-12-09 : #120 **DeathLink : l'octet pris pour la phase du match était la forme de l'équipe adverse** (C81, D62) :
  défaites par 1–2 buts sans mort, mort envoyée en plein match, mort reçue qui prenait des points ; corrigé
  (`0x020CB131` / `0x020CACBD`), essais réels FR et EN.
- 2026-12-09 : **v0.14.0 publiée** (boutiques, vrai objet dans les coffres, parcours du gouverneur, correction DeathLink). Fin Ultra Zeus / les deux (#134) à faire avant la 1.0.
- 2026-12-09 : #134 fins `fallen_zeus` et `both` codées (D63), essai réel EN de `fallen_zeus` réussi ; **v0.15.0 publiée**.
- 2026-12-13 : #151 **ROM espagnole `YEES`** (envoyée par un joueur, C82) : adresses FR − 0x120, **essai réel réussi**
  (sauvegarde FR, contrôles, objet reçu, coffres en espagnol, boutique, DeathLink reçu) ; **v0.16.0 publiée**.
- 2026-12-21 : retours de testeurs : #155 **les deux scènes du Choc du dragon du ch. 2 envoyaient une mort** (Défis
  perdus imposés, fiche 25, C83, D64), corrigé, essais réels ; #154 (mort « après un match gagné » en avance rapide) =
  sans doute la 1re scène, qui suit le match contre KFT : matchs gagnés à ×8 sans mort. **v0.16.1 publiée**. Vieux états `ch01_*` : ne pas
  les charger (fenêtre « sync settings mismatch » qui bloque la télécommande).
- 2026-12-23 : #158 **pack PopTracker publié avec les mini-cartes** (choix de l'utilisateur, D65).

## Gestion de projet
- Kanban : <https://github.com/users/Aure33/projects/3> (projet n° 3, id `PVT_kwHOBm9efc4BtfPC` ; champ Status
  `PVTSSF_lAHOBm9efc4BtfPCzhrofrQ` : Backlog `f75ad846`, Ready `6240565f`, In progress `47fc9ee4`, In review
  `96420843`, Done `98236657`). Les projets n° 1 et 2 du compte (« untitled ») ne sont pas à nous : n'y pas toucher.
- Méthode ([CONTRIBUTING.md](CONTRIBUTING.md)) : **une issue → une branche `<type>/<n>-<slug>` → une PR « Closes
  #n »**, fusion squash par Claude quand les tests sont verts et la liste « Done when » cochée. Tenir le kanban à
  jour (`gh project item-edit`) : In progress au début, In review à l'ouverture de la PR ; une nouvelle issue est
  ajoutée au projet (`gh project item-add 3 --owner Aure33`). Une issue `needs-user` attend l'utilisateur.
- Anglais pour les issues, jalons, PR, `ROADMAP.md`, `CONTRIBUTING.md`, `CHANGELOG.md` ; français pour `research/`
  et ce fichier. Chaque changement visible par les joueurs va dans `## Unreleased` du `CHANGELOG.md`.
- Releases : pré-version `dev` reconstruite à chaque push sur `main` (dès que `worlds/inazuma_eleven` existe) ;
  stable = tag `vX.Y.Z` égal à `world_version`. Construction commune dans `.github/actions/build-world/`.
  **Après chaque version stable** : `tools/release_pack.sh vX.Y.Z` (remplace le pack à cases grises par celui avec les
  mini-cartes de la ROM anglaise, D65 ; les images ne vont jamais dans Git).
- Avant un commit : `tools/check_no_game_files.sh`, `uvx ruff check research tools`, `research/.venv/bin/python -m pytest -q research/tests`.
- Noms du jeu : `research/rom_names.md`, produit par `research/.venv/bin/python research/scripts/extract_rom_data.py` (ne pas l'éditer à la main).

## Environnement
| Élément | Emplacement |
|---|---|
| Ce dépôt | `~/Coding/ArchipelagoRom/InazumaEleven-Archipelago` (WSL2 Ubuntu 24.04) |
| Archipelago (sources, venv) | `~/Coding/ArchipelagoRom/Archipelago` (tag `0.6.8`, `.venv`, Python 3.12) ; Windows : `C:\ProgramData\Archipelago` (apworlds dans `custom_worlds\`) — **pas encore réinstallé** sur le nouveau PC (ancienne copie : `D:\Transfert_C\ProgramData\Archipelago`) ; nécessaire au jalon M4 |
| BizHawk | `C:\Users\aurej\Downloads\BizHawk-2.11.1-win-x64\EmuHawk.exe` (cœur melonDS ; ses états `NDS\State\Inazuma Eleven (France).MelonDS.QuickSave7–9.State` sont à Claude) |
| BizHawk de recherche (à Claude) | `C:\Users\aurej\archipelago\BizHawk-research\EmuHawk.exe` : copie pour les essais de Claude (config modifiable sans toucher à celle de l'utilisateur ; stylet détaché de la souris, horloge du DS fixée au 2010-01-01 : ses états ne se chargent que là, D29) |
| melonDS (seul) | `C:\Users\aurej\Downloads\melonDS.exe` : émulateur de l'utilisateur, **ne pas y toucher** (ni à ses sauvegardes) |
| ROM de l'utilisateur | `D:\Rom DS\Inazuma Eleven.nds` (FR `YEEF` rév. 0, SHA-1 `7fd6dfbd…2b52`) — **jamais dans Git**, **ne jamais toucher à ses sauvegardes** |
| ROM anglaise (fournie par l'utilisateur) | seule copie : celle de Claude (EN `YEEP` rév. 0, SHA-1 `d55169c0…45e5`) , `ie1_research\ie1_research_en.nds` — **jamais dans Git** |
| Dossier de recherche (Windows) | `C:\Users\aurej\archipelago\ie1_research\` (chemin WSL dans `research/scripts/paths.py`, autre PC : variable `IE1_RESEARCH_DIR`) : copie de la ROM `ie1_research.nds` (sa sauvegarde BizHawk et ses états sont à Claude, séparés de ceux de l'utilisateur), `remote.lua`, `test_session.luases` (télécommande + connecteur), `trace_session.luases`, `remote/` (ordres, captures), `dumps/` (photos de la mémoire) |
| Outils Python de recherche | `research/.venv` de ce dépôt (`python3 -m venv research/.venv && research/.venv/bin/pip install -r research/requirements.txt`) |

BizHawk et son script Lua tournent sous **Windows** ; le BizHawk Client aussi (il ne parle au script que par
`localhost` côté Windows). Code, tests et génération : dans WSL.

Lancer BizHawk pour la recherche :
`EmuHawk.exe --lua=C:\Users\aurej\archipelago\ie1_research\remote.lua C:\Users\aurej\archipelago\ie1_research\ie1_research.nds`
(avec le connecteur pour un essai réel : `--lua=…\ie1_research\test_session.luases`), puis
`python3 research/scripts/remote.py "shot ecran" "read <offset hex> <octets>"` (ordres : `press`, `wait`, `shot`, `dump`, `read`,
`write`, `save`, `load`, `touch`, `buttons`, `frame` ; captures dans `ie1_research\remote\`). **`read` / `write` prennent un
offset « Main RAM »** (`0CAD51`, sans `02`). Traçage des accès : session `ie1_research\trace_session.luases` (télécommande +
`trace.lua`), piloté par `research/scripts/trace.py` (adresses DS). Procédure complète : skill `ram-diff` ; carte
mémoire : [research/ram_map.md](research/ram_map.md). États 7, 8, 9 = Claude. Les `.lua` de `research/scripts/` sont
recopiés dans `ie1_research\` (BizHawk lit ces copies). **Stylet** : ordres `touch x y images` et `swipe x1 y1 x2 y2 images`
de la télécommande, dans le BizHawk de recherche seulement (souris détachée du stylet, C37) ; jamais la souris de
l'utilisateur sans son accord (D27). Relancer ce BizHawk : `research/scripts/restart_research.ps1` (copie dans
`ie1_research\tools\`). Avancer dans l'histoire : `research/scripts/play.py` (`adv`, `talk`, `exit <carte>`, `flag`,
`stylet`, `win`). États nommés : ordres `save <nom>` / `load <nom>` (dossier
`ie1_research\states\`, liste dans `ram_map.md`). Déroulé de l'histoire : `research/story_flow.md`. **Se déplacer** : la croix (`press Left 60`) ou la téléportation `python3 research/scripts/where.py goto <x> <z>`
(position actuelle : `where.py`). Accélérer : ordre `speed 800`.

## Leçons des deux premiers worlds (à appliquer dès le début)
- **Sécurité des parties de l'utilisateur** : il joue sur le même PC. Ne jamais lancer d'essai pendant qu'il joue
  (le lui demander) ; un seul BizHawk Client peut parler à BizHawk ; ne fermer que ses propres processus, par PID,
  après avoir vérifié leur ligne de commande ; ne remplacer l'apworld de `custom_worlds` que BizHawk Client fermé ;
  sauvegarder sa `SaveRAM` avant un essai et vérifier son empreinte après.
- **Pas d'invention** : chaque adresse, nom ou donnée avec sa source (ROM, essai en jeu, guide) dans `research/`.
  Noms officiels tirés de la ROM. Vérifier l'API dans le clone 0.6.8, pas de mémoire.
- **Ne jamais bloquer le joueur au départ** : assez de lieux en sphère 1, objets indispensables tôt (AotS : le Masque à
  gaz requis dès le prologue a dû passer en `own_early`).
- **Logique fine par lieu dès le départ** : dans AotS, la logique par chapitre ignorait les obstacles (rochers à casser
  au tir de Ki de niveau 1/2/3) ; le pack PopTracker affichait alors des lieux faux. Le world et le tracker doivent
  partager la même logique, lieu par lieu.
- **DeathLink** : envoyer sur un vrai Game Over (pas sur des PV à 0 : une défaite scénarisée n'en est pas une) ; à la
  réception, déclencher la défaite tout de suite si possible ; ne pas renvoyer l'écho ; attention à l'écran titre qui
  suit un Game Over (AotS 0.16.2 renvoyait parfois une mort depuis l'écran titre).
- Le client reçoit **tous** les objets du serveur (`items_handling = 0b111`) et retire l'objet d'origine d'un lieu ;
  il ne touche qu'aux lieux de la seed (`ctx.server_locations`).
- **Méthodes de recherche qui ont marché** : lire la ROM (ndspy : fichiers, scripts, tables ; capstone : code ARM9) ;
  photos de la mémoire avant / après une action (skill `ram-diff` d'AotS) ; **traçage** des accès mémoire avec
  `event.on_bus_read` / `on_bus_write` de BizHawk (`dbz_research\trace.lua` d'AotS, registres `ARM9 r15` / `r14`) ;
  écriture en mémoire sur ses propres états pour vérifier une hypothèse.
- Essais réels : seed avec un 2e jeu (APQuest), serveur et client lancés depuis WSL (`tools/live_test.sh` d'AotS),
  faux 2e joueur DeathLink (`tools/friend.py` d'AotS) ; `tools/mass_seeds.py` pour générer des centaines de seeds.
- Publier : voir « Gestion de projet » ci-dessus et `CONTRIBUTING.md`. Le tag peut être refusé par le contrôle des
  permissions : demander à l'utilisateur.

## Conventions
- Langues : code, noms d'objets / lieux et docs du world en **anglais** ; recherche, journal et ce fichier en
  **français**. Chaque donnée de jeu a son nom FR (écran) et EN.
- World à créer dans `worlds/inazuma_eleven/` (nom du jeu `Inazuma Eleven`) avec un lien symbolique dans `~/Coding/ArchipelagoRom/Archipelago/worlds/`
  (masqué via `.git/info/exclude` du clone). Imports internes relatifs, imports d'Archipelago absolus. Python typé,
  style Archipelago (`docs/style.md` du clone). Toutes les adresses mémoire dans `ram.py`, commentées.
- Git : une branche et une PR par issue (voir « Gestion de projet ») ; petits commits clairs, terminés par « Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com> ». **Jamais**
  de ROM, sauvegarde, état de sauvegarde, photo de la mémoire ni extrait de la ROM dans le dépôt (voir `.gitignore`).
- Projets tiers sans licence (randomizers, traductions de fans) : lire pour apprendre, ne pas copier de code,
  revérifier les données.
- À chaque étape terminée : mettre à jour ce fichier et `research/` (décisions, carte mémoire, données du jeu).
