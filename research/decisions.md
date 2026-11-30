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

## 2026-11-27 — Objets clés : qui les donne, qui les vérifie (issue #7)

| # | Décision / constat | Raison |
|---|---|---|
| C9 | **Scripts SSD** (`research/scripts/ssd.py`) : paquets `script/eve.pkh/.pkb` (1 737 scripts, chacun compressé en LZ10) ; scripts de carte `script/fr/mrXXyYY.mbld/.mdjd` non compressés. Instruction = u16 n°, u16 taille, u16 opcode, u8 nb d'arguments, types sur 4 bits (1 constante, 3 texte, 4 saut, 5 variable locale/paramètre, 6 globale), un s32 par argument. `0x3001` déclare une fonction (args[1] = n° `0x20xx`, args[2:] = variables des paramètres) ; l'opcode `0x20xx` l'appelle. Textes des cartes après le code, rangés par n° d'instruction. Aucun nom de commande dans le code (≠ AotS) | Lecture de la ROM |
| C10 | **Inventaire** (lu dans le code, à vérifier en mémoire, issue #12) : un octet par objet à **`0x020CACEC` + n° d'objet** (1–1023, plafond 99). Fonctions ARM9 : ajouter `0x020765D4`, compter dans le sac `0x020767A4`, compter sac + équipement porté `0x020766E8`, retirer `0x02076BA0`, acheter `0x02076620` (argent = u32 à **`0x020CB100`**, plafond 999 999). Commandes de script (aiguillage `0x40xx` de l'overlay 15 à `0x0214AE78`, cas = opcode − 0x4001) : **`0x404B` / `0x404C` donner** (objet, quantité = 1), **`0x409D` compter**, **`0x40A5` retirer** | Désassemblage (capstone) |
| C11 | La fonction de script **`0x2014`(objet, quantité)** affiche « Vous obtenez : %s ! » puis donne l'objet. Elle est copiée dans 145 scripts et n'est jamais appelée avec une variable : le moteur la lance sans doute à l'ouverture d'un coffre ; les scènes l'appellent avec une constante pour les dons de l'histoire | Lecture des scripts |
| C12 | **11 portes fermées à clé** (`0x4021` à 23 arguments, le dernier = la clé) pour 10 clés : clubs (base-ball, tennis, athlétisme, cyclisme → `mr01b04`, natation, dojo), gymnase puis sa remise (chaîne), cabane de la tour, salle informatique (`mr02i08` → `mr02i09`). Derrière : 2 à 5 coffres chacune, sauf la salle informatique. 5 clés sont dans des coffres, 2 données par les scripts `81000350` / `81000380`, la Clé de la salle info. par la scène `92051400` (ch. 5) ; donneur de la cabane de la tour et de la remise non trouvé (constante absente) | Tableau « Portes fermées à clé » de `rom_names.md` |
| C13 | **13 objets clés sans doute abandonnés** : absents du menu (`itemsortlist.dat`) et donnés par rien (cartes magnétiques 1–4, clé du hangar secret, clé du phare, Biscuits pour daims, Shadosaurus cimmerii, Maillot Cloister, Crampons fétiches, Cahier caché, Pendentif mystérieux, Vieux badge). Scarabée et Nectar : dans le menu mais aucun donneur trouvé | À confirmer en jeu ; ne jamais en faire des objets du world tant que ce n'est pas confirmé |
| D21 | **Candidats à la progression** : les 10 clés des portes (une clé ouvre des lieux, comme dans AotS) ; la Clé de la salle info. est donnée par l'histoire, comme la Clé du champ de neige d'AotS (à vérifier : la salle informatique est-elle obligatoire pour l'histoire ?). Les documents d'histoire donnés **et retirés** par les scènes (Page déchirée, Archives de piratage) restent hors du mélange. Rien ne sera décidé avant l'essai en jeu (#13) | Même méthode qu'AotS : seul un objet vérifié dans l'inventaire peut être mélangé sans patch |

## 2026-11-27 — Cartes, zones et chapitres (issue #5)

| # | Décision / constat | Raison |
|---|---|---|
| C14 | Seules les cartes **`mr01` à `mr06`** existent (94 scripts de carte) ; les `mr07`–`mr18` de `SCRIPTINFOMAP.TXT` n'ont aucun fichier : la liste des 142 coffres est complète. Les liens entre cartes (sorties `0x4027`, portes `0x4021`) donnent le graphe complet, dans le tableau « Cartes » de `rom_names.md` | Lecture des scripts de carte |
| C15 | **Zones de la carte générale** (noms officiels, `logic/fr/gmapbase.dat`) et chapitre d'ouverture (scène « … a été ajouté(e) à la carte ») : Raimon au départ, Tour ch. 1 (`92010550`), Rivière ch. 2 (`92020400`), Gare ch. 3 (`92031400`), Commerces ch. 4 (`92040500`), Quartier résidentiel ch. 5 (`92051200`). Royal Academy : pas de message (visite d'histoire ?). `mr04` et `mr06b01` ne sont reliées qu'à la gare ; `mr05d00`–`d12` partent de la cour du collège, avec 6 parcours de 2 étages : sans doute le centre d'entraînement Inabikari (fichiers `dgn*`), hypothèse | Lecture de la ROM ; chapitre d'un coffre = chapitre de sa zone, **hypothèse** à vérifier |
| C16 | À vérifier en jeu : la remise du gymnase (`mr01i30`, porte à clé depuis le gymnase) a aussi un lien **sans clé** vers `mr01i31` (sortie seulement ?) ; le coffre **271** est placé sur `mr01i21` **et** `mr03b01` (Royal Academy) ; les coffres 691–692 (`mr06b01`, quantité 0) | Anomalies du graphe et des tables |
| D22 | **Noms des lieux** : la ROM n'a pas de nom de pièce en texte (seulement les 7 zones et des noms japonais de développement pour 33 cartes). Les noms du world seront « zone + pièce + n° », avec les zones officielles et des pièces décrites par nous (traduction du nom de développement, déduction par la porte, ou observation en jeu pour les `?`). La version anglaise attend #31 | Pas d'invention : ce qui n'est pas officiel est marqué comme tel |

## 2026-11-27 — Noms français des techniques (issue #6)

| # | Décision / constat | Raison |
|---|---|---|
| C17 | **Techniques** : le n° de fiche de `logic/fr/command.dat` (28 octets) **est** le code de `SCRIPTINFO.TXT` ; nom = case (u16 n° 10) de `command.STR`, découpé en **cases de 32 octets** (pas 64). 331 techniques et capacités nommées. Un manuel (catégorie `0x0F`) apprend la technique dont le n° est le u16 à l'octet 34 de sa fiche (ex. 354 → 143) ; les manuels 316–320 pointent sur 0 (cases vides) | Lecture de la ROM, recoupée sur 9 manuels |
| C18 | Techniques de l'histoire (FR à l'écran / nom interne EN) : **Main céleste** (162, Almighty Hand), **Tornade de feu** (143, Fire Tornado), **Tornade du dragon** (204, Dragon Tornado), **Triple défense** (169, Triple Defence, étape 240), **Éclair pulvérisant** (207, Inazuma Break), **Main magique** (182, Demon Hand). Le nom interne anglais n'est pas forcément le nom anglais officiel (#31) | Table « Techniques et capacités » de `rom_names.md` |

## 2026-11-27 — Discord (issue #2) et noms anglais (issue #31)

| # | Décision / constat | Raison |
|---|---|---|
| C19 | Discord d'Archipelago vérifié par l'utilisateur : **personne ne travaille sur Inazuma Eleven** | Pas de doublon (issue #2) |
| C20 | L'utilisateur a fourni la **version anglaise européenne** : `YEEP` rév. 0, SHA-1 `d55169c0b93d26b4037379d3b81a61b5404945e5`, compilée le même jour que la FR (`ROM_TIME.TXT` 10/12/03 14:13). Copie de Claude : `ie1_research\ie1_research_en.nds`. **Mêmes tables et mêmes numéros** (dossiers `en` au lieu de `fr`), mais **code différent** : ARM9 décompressé de 795 864 octets (FR 797 240), les 91 overlays diffèrent. Les adresses mémoire FR ne valent donc pas pour l'EN | Lecture des deux ROM |
| D23 | Les noms du world (objets, équipes, techniques, étapes, zones) sont les **noms anglais officiels de `YEEP`**, colonnes « EN » de `rom_names.md` (`extract_rom_data.py --en`). Ex. Main céleste = God Hand, Main magique = Majin The Hand, Raimon = Raimon Jr High ; quelques noms anglais surprennent mais sont officiels (Cybertech = « Brainwashing », Terria = « Farm » dans les titres d'étapes) | Remplace l'hypothèse d'un guide anglais ; un seul jeu de noms, tiré de la ROM |
| D24 | Le client acceptera aussi la ROM anglaise (issue #38, jalon M7) ; la recherche en mémoire reste faite d'abord sur la FR (la version de l'utilisateur) | La plupart des joueurs d'Archipelago auront la version anglaise |

## 2026-11-27 — Outils de recherche en mémoire (issue #8)

| # | Décision / constat | Raison |
|---|---|---|
| D25 | Outils repris d'AotS et adaptés : `research/scripts/ram_diff.py` (comparaison des photos de la télécommande), `trace.lua` + `trace.py` (traçage des accès, session `ie1_research\trace_session.luases`), skill `.claude/skills/ram-diff` ; carte mémoire dans `research/ram_map.md` | Méthodes qui ont marché sur AotS |
| C21 | **Premier essai en jeu** (état 9 de Claude, début du ch. 1) : l'inventaire est bien à `0x020CACEC` + n° d'objet ; le traçage montre l'écriture par la fonction « ajouter » (`pc 0x0207661C`) appelée par la commande `0x404B` (`lr 0x02158424`) : le désassemblage de C10 est confirmé | Statut 🟡 dans `ram_map.md` (un essai) |
| C22 | Pièges : les ordres `read` / `write` de la télécommande prennent un offset « Main RAM » (sans `02`) ; le clavier tactile du nom ne répond pas, A et Start suffisent (nom de la partie de Claude : « 1 ») ; la vidéo d'introduction se passe en touchant l'écran | Rencontré pendant l'essai |

## 2026-11-27 — Premiers pas dans l'histoire (issue #9, en cours)

| # | Décision / constat | Raison |
|---|---|---|
| C23 | **Les pièces ont un nom officiel à l'écran** (étiquette en haut de l'écran du haut), mais ce n'est pas du texte dans la ROM (rien, même après décompression LZ10 : sans doute une image). Relevés : `mr01i11` = « Local du club », `mr01b04` = « Foyer sportif ». Corrige D22 : les noms de pièces seront relevés à l'écran (FR), puis sur la ROM anglaise pour l'EN | Captures du 2026-11-27 |
| C24 | Dans les scripts de carte, chaque porte `0x4021` est précédée d'un `0x4020` = **boîte de déclenchement** : (type, X, Y, Z, largeur, hauteur, profondeur, sens…), en virgule fixe. Ex. `mr01b04` : porte du local du club (sans clé) en X 32 358 / Z −83 968 ; portes des clubs de tennis, athlétisme, base-ball en X −49 152 (Z −63 898, −38 937, −13 996) | Recoupé avec le trajet en jeu (départ du local en haut de la carte) |
| C25 | Télécommande : la croix, A et Start marchent ; **le stylet de BizHawk piloté par Lua n'a aucun effet** dans ce jeu. Solution (issue #41) : `research/scripts/touch.py` clique avec la souris de Windows dans la fenêtre (zone client 512 × 813, barre de menu 21 px, écran du bas à partir de y = 405) ; sur le terrain, on marche en **glissant depuis le personnage** dans la direction voulue | Essais du 2026-11-27 ; l'icône du sac ouvre le menu, le glissé fait marcher et sortir des pièces |
| C26 | Le menu (icône du sac) affiche « Motivation » et « Amitié » : l'objet **513 « 熱血ポイント » = points de Motivation** (« Prestige points » dans les objectifs anglais), 512 = points d'Amitié | Capture du menu, 2026-11-27 |

## 2026-11-28 — Les portes des clubs vérifient leur clé dans l'inventaire (issue #13)

| # | Décision / constat | Raison |
|---|---|---|
| C27 | **Essai en jeu** (état 7 de Claude, ch. 1, `mr01b04` « Foyer sportif », porte du club d'athlétisme) : sans clé, « Cette porte est fermée à clé. » ; avec les clés 68, 69, 71 mais **pas la 70** : toujours fermée ; avec **seulement la 70** (Clé du club d'athlétisme, octet `0x0CAD32` mis à 1) : on entre dans `mr01i14` « Club d'athlétisme ». La clé **n'est pas consommée** ; la porte **ne garde pas le souvenir** de l'ouverture : clé retirée, elle est de nouveau fermée. Traçage : lecture de la clé par la fonction « quantité dans le sac » (`pc 0x020767B8`) appelée depuis `0x020538E8` | Une porte = sa clé précise, revérifiée à chaque fois, dans le sac seulement |
| D26 | Les **10 clés des portes** (67–76) deviennent des **objets de progression** : chaque coffre derrière une porte exige sa clé dans la logique (tableau « Portes fermées à clé » de `rom_names.md`). Le client garde la quantité de chaque clé mélangée **égale au nombre reçu du serveur** (comme D46 d'AotS) et retire la clé d'origine d'un coffre ou d'une scène. À confirmer pour les autres portes (même commande `0x4021`, même vérification attendue) et pour la clé de la salle info. donnée par l'histoire (salle obligatoire ?) | Même méthode qu'AotS, vérifiée en jeu sur une porte |

## 2026-11-28 — Drapeaux des coffres et position du joueur (issue #10)

| # | Décision / constat | Raison |
|---|---|---|
| C28 | **Coffre ouvert = 1 bit** à `0x020E0960` + n // 8, bit n % 8 (n = n° du coffre). Coffre 31 (`mr01b04`, parking du « Foyer sportif ») : l'octet `0x020E0963` passe de `0x00` à `0x80`, prédit par le code avant l'essai ; contenu reçu = 1 Lait (objet 9), comme `treasurebox.dat` case 30 | Essai en jeu (états 7 puis 6 de Claude), photos avant / après |
| C29 | Bit mis à 1 à la main avant d'ouvrir → le jeu dit « C'est vide. » et ne donne rien. Le client pourra donc **lire** les coffres ouverts (lieux trouvés) et le jeu ne donnera jamais l'objet d'origine si on pose le bit ; le client donnera l'objet reçu par l'inventaire | Essai d'écriture sur l'état 7 |
| C30 | **Position du joueur** : 3 × s32 à `0x02183988` (copie à `0x02183994`), même repère que les coffres et les portes. Écrire les deux copies **téléporte** le personnage dans la carte en cours ; `0x021DC5EC` n'est qu'une copie réécrite à chaque image. Outil : `research/scripts/where.py` | Photos avant / après des pas à la croix, puis essai d'écriture et ouverture du coffre sur place |
| C31 | La croix fait marcher (≈ 18 000 unités/s, contre ≈ 30 000 au stylet) : pour les essais, on marche à la croix (sans prendre la souris de l'utilisateur) ou on se téléporte | Essai du 2026-11-28 |

## 2026-11-28 — Avancer dans l'histoire (issue #9)

| # | Décision / constat | Raison |
|---|---|---|
| C32 | Les **scripts de chapitre** (`script/eve.pkb` n° 9C010000) disent quelle scène se joue où : carte, valeur de StoryFlag, zone de déclenchement ou personnage, nouvelle valeur. Lus par `research/scripts/story_steps.py`. Une zone se déclenche en **y entrant à pied** (apparaître dedans par téléportation ne suffit pas) | Prologue et chapitre 1 joués jusqu'au jour du match contre la Royal Academy en suivant ces scripts |
| C33 | Le score du match est à `0x020FA68C` / `0x020FA68D` et le temps à `0x020CAC40` : écrire le score puis presque tout le temps de jeu donne la victoire au coup de sifflet final. Suggestion de l'utilisateur, confirmée sur le match d'entraînement (5-0) | Essai en jeu |
| C34 | **Stylet piloté par Lua** : avec une copie de BizHawk à Claude où le stylet n'est plus relié à la souris (`ie1_research\..\BizHawk-research`), l'appui arrive bien dans le jeu (`0x020C4B20` = x, y, 1, 0) mais ni les menus ni l'écran « Sortez votre stylet ! » ne réagissent ; avec la souris, ils réagissent. Cause inconnue | Essais du 2026-11-29 |
| D27 | Claude n'utilise plus la souris ni le clavier de l'utilisateur sans son accord (demande du 2026-11-29) ; les recherches passent par la télécommande Lua et la mémoire. BizHawk de recherche = copie à Claude (`C:\Users\aurej\archipelago\BizHawk-research`), pour ne pas modifier la config de l'utilisateur | Demande de l'utilisateur |
| C35 | **Souris → stylet** (2026-11-29, utilisateur absent) : le jeu garde l'appui (x, y), la position d'appui et celle du relâchement à `0x020E08AC` / `0x020E08B4` / `0x020E08BC` (code `0x02054884`). Si le curseur est remis en place trop tôt après le relâchement, le jeu voit le stylet glisser ailleurs (BizHawk lit la souris avec quelques images de retard) : `wintouch.ps1` attend 400 ms. Avec la config de l'utilisateur, la touche Alt du script active le menu et **met l'émulation en pause** (`PauseWhenMenuActivated`). Sur le terrain, le moteur ignore un appui commencé sur un joueur (`0x021683C4`, champ +0x14). L'écran « Sortez votre stylet ! » n'a réagi qu'une fois sur une vingtaine d'essais (souris ou Lua) : condition non trouvée | Essais et traçage |
| D28 | `wintouch.ps1` ne clique plus que si la fenêtre principale de BizHawk est au premier plan (sinon il annule), et laisse BizHawk devant (option `-Restore` pour rendre la fenêtre active). Raison : en remettant VS Code devant après chaque appui, les appuis suivants pouvaient tomber dans VS Code | Incident du 2026-11-29 |
| C36 | **Image figée sur un vieil état** : avec l'heure réelle (`UseRealTime` du cœur NDS, réglage par défaut), un état pris en jeu se recharge bien le jour même (vérifié après un redémarrage de BizHawk), mais deux jours plus tard l'image et les scènes se figent alors que le jeu tourne (position, StoryFlag) ; un état refait depuis un état figé reste figé. Le BizHawk de recherche a désormais l'horloge **fixée au 2010-01-01** (`UseRealTime: false`) : ses états ne dépendent plus du jour. Changer ce réglage rend les anciens états impossibles à charger (« Savestate sync settings mismatch ») | Essais du 2026-11-30 (états du 28 figés le 30, état du jour rechargé sans souci) |
| C37 | **Le stylet Lua marche** : la souris était reliée au stylet (`Touch X` / `Touch Y` = `WMouse X/Y`) dans la config du BizHawk de recherche et écrasait la position envoyée par Lua (toujours (128, 96), le centre) ; sans cette liaison, les ordres `touch` et `swipe` arrivent à la bonne position et les menus réagissent (boutons « Suite », « Début », duels, clavier). L'écran « Sortez votre stylet ! » attend un **glissé** vers le haut à droite (`swipe 60 170 200 40 15`, `play.py stylet`), pas un appui. L'écran titre et la carte de la ville se passent aussi aux boutons (A, croix) | Code `0x02054884` relu, puis essais |
| D29 | BizHawk de recherche : horloge fixée et stylet détaché de la souris, définitivement ; `touch.py` / `wintouch.ps1` (souris de Windows) ne servent plus. Relancer ce BizHawk : `research/scripts/restart_research.ps1` (ne ferme que ses propres EmuHawk) | C36, C37, D27 |
| C38 | **Matchs de l'histoire sautés** : ils ne finissent pas au chrono (1re mi-temps passée à 32:00 sans fin) mais sur un événement du script. Un but adverse remet notre score écrit à 0 ; en réécrivant `0x020FA68C` / `0x020FA694` / `0x020CACC6` (21-0) toutes les 100 images et en choisissant l'action de gauche des duels (`play.py win`), le match contre la Royal Academy (fiche 1) est gagné et le jeu passe seul au chapitre 2 (nom et écusson de l'équipe, puis StoryFlag 2010). La 1re partie (fiche 15) se perd comme prévu par l'histoire. Mi-temps de 30 min : `win` avance le chrono à 29:50 ; Inazuma KFT et Occulte battus ainsi. Dans un **mini-match** « Marquer 1 but en premier ! », écrire 1 but suffit (« Défi remporté ! »). Avant certains matchs, le jeu exige des joueurs précis dans l'équipe (Occulte : Mark, Axel, Kevin) : ajout au clavier dans la composition, puis glissé du banc vers le terrain. Écrire StoryFlag à la main pour sauter un match marche avant le lancement (1024, 1110, 1130), mais sauter plusieurs scènes d'un coup peut bloquer les sorties (1136) | Essais du 2026-11-30 |
| C39 | Le n° de personnage des scripts (« parler au perso n ») n'est pas toujours la place dans le tableau des personnages : « perso 1502 » de `mr01b04` = place 8 ; « perso 6 » du local (`mr01i11`) n'a rien déclenché (StoryFlag 1041 écrit à la main, la réunion s'est jouée en sortant). Les recrues du ch. 1 se font dans l'ordre Jim (`mr01i02`, place 7), Max (`mr01b04`, place 9), Nathan (`mr01b03`), puis Willy (`mr01b51`, place 12 une fois les 3 compagnons là) | Essais du 2026-11-30 |
| C40 | Le déroulé (`story_flow.md`) ne voit que le script de chapitre ; d'autres scripts d'`eve.pkb` changent aussi StoryFlag : la scène `92040600` (boutique de modélisme, lancée par le script de dialogues `61010001` quand on parle au personnage 126) met 4090 ; le script `0x56F9A00` met 4140 quand une épreuve du centre Inabikari est réussie (StoryFlag 4131). Écrire directement la valeur suivante (4090, 4140) a suffi pour continuer. La carte de la ville ajoute ses lieux au fil de l'histoire (Gare, puis Commerces) ; horloge fixée vérifiée : un état du 2026-11-30 se recharge le 2026-12-01 sans figer l'image (C36) | Recherche dans tous les scripts (instructions `0x7001` / `0x7003` sur `65540`), essais du 2026-12-01 |
