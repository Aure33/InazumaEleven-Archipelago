# Carte mémoire (version française `YEEF` rév. 0)

Offset = position dans le domaine BizHawk « Main RAM » (ordres `read` / `write` de la télécommande).
Adresse DS = 0x02000000 + offset (traçage, code désassemblé). Statut : ✅ vu en jeu (2 essais concordants dont un
après rechargement), 🟡 vu en jeu une fois, ❓ lu dans le code seulement. Méthode : skill `ram-diff`.

## Inventaire et argent

| Élément | Offset | Adresse DS | Taille | Sens / valeurs | Statut | Comment trouvé | Date |
|---|---|---|---|---|---|---|---|
| Quantité de l'objet n° *n* (1–1023, n° de `logic/fr/item.dat`) | `0x0CACEC` + *n* | `0x020CACEC` + *n* | 1 octet | quantité dans le sac, plafond 99 (0x63) ; écrire ici donne / retire l'objet (porte de club ouverte en écrivant la clé, C27) | ✅ | Code (C10) ; en jeu au début du ch. 1 : les 8 objets donnés par `91010000` (101, 201, 450, 463, 468, 474, 475, 476) valent 1, les boissons 0 ; traçage : écriture de 1 en `0x020CAD51` (objet 101) par `pc 0207661C lr 02158424` = « ajouter » appelé par la commande `0x404B` | 2026-11-27 |
| Argent | `0x0CB100` | `0x020CB100` | u32 | plafond 999 999 | ❓ | Code (achat `0x02076620`) ; vaut 0 au début du ch. 1 | 2026-11-27 |

## Carte et position

| Élément | Offset | Adresse DS | Taille | Sens / valeurs | Statut | Comment trouvé | Date |
|---|---|---|---|---|---|---|---|
| Carte en cours (code) | `0x0D4808` | `0x020D4808` | texte 8 octets | ex. `mr01b04` | 🟡 | Photo mémoire sur le terrain (état 8) ; reste `mr01b04` en marchant dans la carte | 2026-11-27 |
| Carte précédente | `0x0D4828` | `0x020D4828` | texte 8 octets | `mr01i11` (on sortait du local du club) | 🟡 | Même photo | 2026-11-27 |
| Matrice de caméra (pas la position du joueur) | `0x0BFA9C` (X), `0x0BFAA4` (Z), copies `0x0BFBB8`… | | s32 virgule fixe | recalculée à chaque image par `0x02001190` : y écrire ne déplace rien | — | Traçage | 2026-11-27 |

| **Position du joueur** (X, Y, Z) | `0x183988` (X), `0x18398C` (Y), `0x183990` (Z) ; 2e copie identique à `0x183994` | `0x02183988` | 3 × s32 | même repère que les coffres et les boîtes de porte (`mrXXyYYobj.dat`, scripts) ; X croît vers la droite de l'écran, Z vers le bas ; Y = hauteur (−2936 sur le parking de `mr01b04`) ; Z joueur = Z caméra (`0x182B44`) − 82 536 | ✅ | Photos avant / après des pas à la croix (gauche puis haut) : seules quelques adresses suivent X et Z ; **écrire les deux copies téléporte** le personnage dans la carte (essai deux fois, puis coffre ouvert sur place, C30) | 2026-11-28 |
| Copie réécrite par le jeu (lecture seule) | `0x1DC5EC` | `0x021DC5EC` | 3 × s32 | même valeur, recopiée à chaque image : y écrire ne fait rien | — | Essai d'écriture | 2026-11-28 |

Se téléporter : `python3 research/scripts/where.py goto <x> <z> [y]` (dans la carte en cours seulement).

## Histoire

| Élément | Offset | Adresse DS | Taille | Sens / valeurs | Statut | Comment trouvé | Date |
|---|---|---|---|---|---|---|---|
| **StoryFlag** (variable globale 65540 des scripts) | `0x0DC5E8` | `0x020DC5E8` | u32 (valeurs < 65536) | avance avec l'histoire : 1024 (mini-match du prologue), 1030, 1041, 1042, 1056 (haut de la tour), 1060 (maison), 1062, 1064, 1080 (recruter 4 membres), 1090 (équipe complète), 1095 (match d'entraînement), 1110, 1120 (jour du match), 1125… ; les scripts de chapitre (`eve.pkb` n° 9C010000) déclenchent chaque scène selon sa valeur (`story_steps.py`) | ✅ | Recherche des valeurs dans 6 photos prises à des étapes connues (une seule adresse suit 1024 → 1060), puis lecture à chaque étape | 2026-11-28 |
| Variables globales des scripts (type 6) | `0x0DC5D8` + 4 × (n − 65536) | | u32 | 65540 = StoryFlag ; 65545 (`0x0DC5FC`) = résultat du dernier mini-match d'après le script 92011500 (1 = gagné → StoryFlag 1130, sinon 1127) | 🟡 / ❓ | Pas de 4 octets déduit de StoryFlag ; 65545 lu dans le script seulement | 2026-11-28 |

## Matchs

| Élément | Offset | Adresse DS | Taille | Sens / valeurs | Statut | Comment trouvé | Date |
|---|---|---|---|---|---|---|---|
| Temps de match écoulé | `0x0CAC40` (copie `0x0CAC44`) | `0x020CAC40` | u32 | en 1/30 de seconde de match (le chrono va 2 fois plus vite que le temps réel) ; écrire 26 850 (14:55) finit le match d'entraînement de 15 min quelques secondes après ; arrêté pendant les duels et les tutoriels | ✅ | Photos à 02:54 et 03:33, puis écriture (chrono affiché 14:50) | 2026-11-28 |
| **Score** nous / eux | `0x0FA68C` / `0x0FA68D` (copies `0x0FA694` / `0x0FA695`) | `0x020FA68C` | 1 octet chacun | c'est ce score que lit l'écran de fin : 5 écrit → « 5-0 » à la fin | ✅ | But contre son camp (0-1), octets passés de 0 à 1, test par moitiés puis écriture | 2026-11-28 |
| Nombre de buts (statistique) | `0x0CACC6` / `0x0CACC7` | `0x020CACC6` | 1 octet chacun | passe à 1 avec le but, mais l'écrire ne change pas le score affiché ni le résultat | 🟡 | Même photo | 2026-11-28 |

Dans les **mini-matchs** (« Défi »), le score ne compte pas : 1-0 écrit puis temps écoulé → « Défi perdu ! ». Il faut
réaliser la condition (ex. envoyer le ballon sur le casier).

## Personnages et stylet

| Élément | Offset | Adresse DS | Taille | Sens / valeurs | Statut | Comment trouvé | Date |
|---|---|---|---|---|---|---|---|
| Personnages de la carte | `0x183988` + `0xD4` × i | `0x02183988` | 3 × s32 en tête de chaque fiche | i = 0 : le joueur (voir C30) ; i ≥ 1 : les autres personnages (PNJ, compagnons). Pour les scènes de recrutement, le n° de « zone » du script = i (Max = 9 sur `mr01b04`, Willy = 12 sur `mr01b51`) | 🟡 | Recherche de triplets (x, y, z) ; on se place devant et on parle | 2026-11-28 |
| Stylet vu par le jeu | `0x0C4B20` (x, y, appuyé, validité, u16 chacun) ; 3 derniers échantillons à `0x0C4B60` | `0x020C4B20` | 4 × u16 | (200, 150, 1, 0) pendant un appui Lua en (200, 150) ; (0, 0, 0, 3) relâché | ✅ | Photos pendant / après un appui | 2026-11-28 |

## Coffres

| Élément | Offset | Adresse DS | Taille | Sens / valeurs | Statut | Comment trouvé | Date |
|---|---|---|---|---|---|---|---|
| Coffre n° *n* ouvert (*n* = n° de `mrXXyYYobj.dat`, case *n* − 1 de `treasurebox.dat`) | `0x0E0960` + *n* // 8, bit *n* % 8 | `0x020E0960` + … | 1 bit | 1 = ouvert ; 1024 bits (objet gestionnaire `0x020D9ED8` + `0x6A88`, nombre à + `0x6A80`) ; tout à 0 en début de partie | ✅ | Code (`0x02053AA0`) puis essai : coffre 31 (`mr01b04`, parking) ouvert deux fois depuis deux états → octet `0x0E0963` passe à `0x80` et 1 Lait (objet 9) arrive dans le sac ; **bit écrit à la main avant d'ouvrir → « C'est vide. »**, rien de donné (C28–C29) | 2026-11-28 |

Pas encore vérifié : le bit survit-il à un changement de carte et à la sauvegarde du jeu (attendu, l'objet gestionnaire est sauvegardé).

## Fonctions du code (pour le traçage)

| Adresse DS | Rôle | Source |
|---|---|---|
| `0x020765D4` | ajouter (objet, quantité) à l'inventaire ; écrit en `0x0207661C` | C10, trace du 2026-11-27 |
| `0x020767A4` | quantité dans le sac | C10 |
| `0x020766E8` | quantité sac + équipement porté | C10 |
| `0x02076BA0` | retirer (objet, quantité) | C10 |
| `0x02076620` | acheter (débite l'argent) | C10 |
| `0x021583B4` | commande de script `0x404B` (donner) ; revient en `0x02158424` après l'ajout | C10, trace |
| `0x020538E8` | vérification d'une porte à clé : appelle « quantité dans le sac » (`0x020767A4`, lecture en `0x020767B8`) | trace du 2026-11-28 (C27) |

## États de sauvegarde de Claude (`ie1_research`)

| Emplacement | Où | Date |
|---|---|---|
| 9 | début du chapitre 1 (écran « Ce jeu est une œuvre de fiction », nom du fichier « 1 ») | 2026-11-28 (refait sur le nouveau PC : l'ancien état faisait planter BizHawk) |
| 8 | ch. 1, première prise en main : devant le local du club (`mr01b04`, « Foyer sportif »), objectif « Aller s'entraîner sur le terrain ! » fermé | 2026-11-28 (refait) |
| 7 | ch. 1, `mr01b04`, parking, juste devant le coffre 31 (pas encore ouvert) | 2026-11-28 |

### États nommés (`ie1_research\states\`, ordre `save <nom>` / `load <nom>` de la télécommande)

| État | Où | StoryFlag |
|---|---|---|
| `ch01_01_avant_minimatch_terrain` | prologue, mini-match contre le club de rugby (« Sortez votre stylet ! ») | 1024 ? |
| `ch01_02_minimatch_duel` | même mini-match, duel de Mark (choisir « Tacle » = victoire) | |
| `ch01_03_apres_minimatch` | prologue, « Retourner au local pour la réunion ! » | 1030 |
| `ch01_04_ecran_chapitre1` | écran « Chapitre 1 : La Royal Academy arrive ! » | |
| `ch01_05_trouver_axel` | « Trouver Axel en parlant aux gens ! » | 1041 |
| `ch01_06_rentrer_maison` | haut de la tour, « Rentrer à la maison. » | 1056 |
| `ch01_07_lendemain_college` | lendemain, collège 1er étage | 1062 |
| `ch01_08_recruter_4` | « Trouver des membres ! Encore 4 ! » | 1080 |
| `ch01_09_trouver_willy` | 3 recrues sur 4 (Jim, Max, Nathan) | 1080 |
| `ch01_10_equipe_complete` | « Se rendre au local du club ! » | 1090 |
| `ch01_11_match_entrainement` / `ch01_12_avant_match_entrainement` | terrain, « Jouer un match d'entraînement ! » (parler à Silvia) | 1095 |
| `ch01_13_pendant_match_entrainement` | pendant ce match (03:33, 0-0) | 1095 |
| `ch01_14_jour_du_match` | jour du match contre la Royal Academy | 1120 |
| `ch01_15_minimatch_jack` | mini-match contre le club de sumo pour ramener Jack | 1125 |

## Hypothèses à vérifier
- Drapeaux des étapes, des matchs : issue #11.
