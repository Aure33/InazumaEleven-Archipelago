# Journal des décisions

Format : numéro — décision ou constat — raison. Les plus récentes en bas. « D » = décision, « C » = constat.

## 2026-11-27 — Cadrage

| # | Décision / constat | Raison |
|---|---|---|
| D1 | ROM cible : **FR `YEEF` rév. 0** (SHA-1 `7fd6dfbd…2b52`), copie de la cartouche de l'utilisateur | C'est la version qu'il possède et dans laquelle il joue. Les adresses mémoire changent d'une version à l'autre |
| D2 | Archipelago **0.6.8**, BizHawk 2.11.1 (cœur melonDS), client BizHawk générique | Comme les deux worlds Dragon Ball : même environnement, mêmes outils |
| D3 | **Pas de patch de ROM** au départ : le client lit et écrit la mémoire | Bien plus simple ; prouvé sur AotS. Un patch pourra être étudié plus tard |
| D4 | Lieux de la v1 : **coffres** (142 avec un objet), **matchs de l'histoire** (~14 + ~14 mini-matchs), **40 étapes** de `JinmyakuData.dat` | Choix de l'utilisateur après l'étude ([faisabilite.md](faisabilite.md)) : tout est détectable par le client, avec des noms officiels |
| D5 | Objets : soins = remplissage ; manuels et équipement = utiles ; objets clés vérifiés dans l'inventaire = progression | Même principe qu'AotS (C34, D46) |
| D6 | **Techniques bloquées** (ex. « Axel Blaze - Fire Tornado ») : essai sur un seul cas (Tornade de feu contre la Royal Academy) avant de généraliser ; jalon M6, `experimental` | Idée la plus « Inazuma », mais un match scénarisé pourrait forcer la technique et bloquer la partie |
| D7 | Objectif : **gagner le Football Frontier** (étape « Tournoi national remporté ! ») | Choix de l'utilisateur ; une seule cible claire, comme le dernier Vegeta d'AotS |
| D8 | Plus tard, en options : victoires contre les équipes de clubs, défis d'après la fin du jeu, recrutement, DeathLink (jalon M9) | Demandent des recherches pas encore faites |
| D9 | Écartés pour l'instant : butin aléatoire des matchs comme lieux, records de joueurs, exploits en match, joueurs reçus comme objets | Hasard ou farm, impossible à suivre dans un tracker, ou risque de casser la sauvegarde |
| C1 | Gemini Storm, les rangs S et les « Taisen routes » ne sont pas dans IE1 (ce sont des idées d'IE2/IE3) : aucune équipe Gemini Storm dans `team.pkb`, seulement une formation de ce nom dans `item.dat` | Lecture de la ROM |

## 2026-11-27 — Gestion de projet (issue #1)

| # | Décision / constat | Raison |
|---|---|---|
| D10 | **Une issue → une branche → une pull request** (« Closes #n »), fusion en **squash** quand les tests sont verts et que la liste « Done when » est cochée ; branche supprimée après | Choix de l'utilisateur : projet propre et traçable. Compte GitHub gratuit + dépôt privé : rien ne peut être imposé, c'est une convention |
| D11 | Branches nommées `<type>/<n° issue>-<slug>` (`feat`, `fix`, `research`, `tooling`, `docs`, `ci`, `chore`) | On retrouve l'issue depuis la branche |
| D12 | **Claude fusionne** une PR quand les tests sont verts et le critère de fin vérifié ; l'utilisateur peut relire avant. Une issue `needs-user` attend toujours sa réponse | L'utilisateur veut que Claude fasse le maximum lui-même |
| D13 | Issues, jalons, kanban, `ROADMAP.md`, `CONTRIBUTING.md`, `CHANGELOG.md` en **anglais** ; recherche, journal, `CLAUDE.md` en français | Choix de l'utilisateur : prêt si le dépôt devient public ou si quelqu'un veut aider |
| D14 | Kanban : projet GitHub n° 3 « Inazuma Eleven Archipelago », colonnes Backlog / Ready / In progress / In review / Done ; 10 jalons M0–M9 (voir `ROADMAP.md`) | Un jalon = une phase avec un résultat testable |
| D15 | Releases : pré-version **`dev`** reconstruite à chaque push sur `main` (rien tant que le world n'existe pas) + versions stables par **tag `vX.Y.Z`** égal à `world_version` | Choix de l'utilisateur. Le tag reste manuel, comme AotS |
| D16 | Versions `0.x` jusqu'à la première partie à plusieurs réussie, puis `1.0.0` | La 1.0 = utilisable par d'autres joueurs |
| D17 | Dossier du world : `worlds/inazuma_eleven` ; nom du jeu : **`Inazuma Eleven`** | Pas de caractère interdit sous Windows (leçon D4bis d'AotS) |
| D18 | CI : job `hygiene` (aucun fichier du jeu suivi, `ruff`) à chaque push/PR ; tests du world seulement quand `worlds/inazuma_eleven/__init__.py` existe | Les tests du world n'ont pas de sens avant M3, mais la règle « pas de ROM dans Git » vaut dès maintenant |

## 2026-11-27 — Extraction des données de la ROM (issue #3)

| # | Décision / constat | Raison |
|---|---|---|
| C2 | **Encodage du texte FR** : ASCII + lettres accentuées sur un octet `0xB1`–`0xCF` (Latin-1 minuscule décalé de −0x2F, `÷` sauté : `0xC9` = ù, `0xCB` = û) + symboles et restes japonais en Shift-JIS. Aucune majuscule accentuée | 12 lettres vues dans les textes (`research/scripts/rom_text.py`, tests dans `research/tests/`) |
| C3 | **`JinmyakuData.dat`** = les 40 étapes : u16 type, u16 numéro, u16 longueur paire, texte. Type 2 = 33 étapes d'histoire numérotées **101 à 255 dans l'ordre de l'histoire** ; chaque numéro a son objectif (« Aller voir le squat ! ») en fin de fichier (u8 numéro, u8 longueur, texte). Type 0 = 7 recrutements | Lecture de la ROM ; le numéro servira sans doute de drapeau (à vérifier, issue #11) |
| C4 | Numéro d'un recrutement − **67** = fiche du joueur dans `unitbase.dat` (Paul Peabody 1093 → 1026…) | Vérifié sur les 7 noms |
| D19 | `research/rom_names.md` est **produit** par `research/scripts/extract_rom_data.py` (ne pas le modifier à la main) ; le script refuse une ROM d'un autre SHA-1 et recopie les tables lues dans `research/extracted/` (ignoré) | Une seule source de vérité pour les noms du world |
| D20 | Environnement de recherche propre au dépôt : `research/.venv` (`research/requirements.txt` : ndspy 4.2.0, capstone 5.0.9, pytest) | Ne plus dépendre du venv d'AotS |

## 2026-11-27 — Cases de la table des coffres (issue #4)

| # | Décision / constat | Raison |
|---|---|---|
| C5 | **Correction de `etude_rom.md`** : 91 overlays ARM9, pas 2 912 (taille de la table en octets). L'ARM9 est compressé : `ndspy.code.MainCodeFile(rom.arm9, 0x02000000, rom.arm9PostData).save(compress=False)` | Lecture de la ROM |
| C6 | **Coffres** : le coffre n° n lit la case **n − 1** de `treasurebox.dat`, une case = **4 paires** (u16 objet, u16 quantité) ; le coffre n° 0 prend son contenu ailleurs (code ARM9 `0x02053B28`). Les cartes placent les coffres par les fiches de **type 3** de `script/mrXXyYYobj.dat` (n° de coffre = u32 à +0x28), par blocs de 10 numéros par carte. Les **142 numéros placés = exactement les 142 cases non vides** (une seule paire utilisée partout). Les 507 cases « objet 0, quantité 1 » et 375 cases nulles ne sont jamais placées : valeurs par défaut inutilisées | Recoupement complet ROM ; la position en jeu reste à voir (M2, #10) |
| C7 | 11 coffres donnent l'objet **513 « 熱血ポイント »** (quantités 60 à 1 050, sans doute la monnaie ; l'objet 512 est « 友情ポイント », points d'amitié). Noms FR à l'écran à relever. Les coffres **691 et 692** (`mr06b01`) ont une quantité **0** (Scie circulaire, Barre énergétique) : à vérifier en jeu | Lecture de la ROM |
| C8 | Les cartes `mr01b01`, `mr01b51`, `mr01b52` partagent les mêmes coffres (1 à 6) : sans doute la même carte à différents moments de l'histoire. Un coffre = un lieu, quelle que soit la variante de la carte | Les numéros de coffre sont communs |
