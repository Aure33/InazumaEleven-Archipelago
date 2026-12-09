# Carte mémoire (version française `YEEF` rév. 0)

Offset = position dans le domaine BizHawk « Main RAM » (ordres `read` / `write` de la télécommande).
Adresse DS = 0x02000000 + offset (traçage, code désassemblé). Statut : ✅ vu en jeu (2 essais concordants dont un
après rechargement), 🟡 vu en jeu une fois, ❓ lu dans le code seulement. Méthode : skill `ram-diff`.

## Inventaire et argent

| Élément | Offset | Adresse DS | Taille | Sens / valeurs | Statut | Comment trouvé | Date |
|---|---|---|---|---|---|---|---|
| Quantité de l'objet n° *n* (1–1023, n° de `logic/fr/item.dat`) | `0x0CACEC` + *n* | `0x020CACEC` + *n* | 1 octet | quantité dans le sac, plafond 99 (0x63) ; écrire ici donne / retire l'objet (porte de club ouverte en écrivant la clé, C27) | ✅ | Code (C10) ; en jeu au début du ch. 1 : les 8 objets donnés par `91010000` (101, 201, 450, 463, 468, 474, 475, 476) valent 1, les boissons 0 ; traçage : écriture de 1 en `0x020CAD51` (objet 101) par `pc 0207661C lr 02158424` = « ajouter » appelé par la commande `0x404B` | 2026-11-27 |
| Objets donnés par écriture (essai du 2026-12-01) | `0x0CACEC` + *n* | | 1 octet | sur `ch10_14_etape_255` : Eau minérale (1) 2 → 7, Clé du club d'athlétisme (70), Crampons Occulte (153), manuel Tornades (401) écrits à 1 : chacun apparaît avec la bonne quantité dans son écran (Inventaire > Objets, Équipement > Chaussures, Techniques > Options > Apprendre). Les listes sont relues à chaque ouverture | ✅ | Écriture + captures | 2026-12-01 |
| **Points de motivation** (monnaie des boutiques, « Motivation » du menu) | `0x0CB100` | `0x020CB100` | u32 | plafond 999 999 (code d'achat `0x02076620`) ; 9 999 écrit → « 9999 Pts » dans le menu | ✅ | Code, puis lecture (5 935 = valeur du menu) et écriture sur `ch10_14_etape_255` | 2026-12-01 |
| **Points d'amitié** (« Amitié » du menu) | `0x0CB104` | `0x020CB104` | u32 | 1 000 écrit → « 1000 Pts » | ✅ | Même essai | 2026-12-01 |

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
| **Étapes de l'histoire faites** (variable 65573, compteur) | `0x0DC66C` | `0x020DC66C` | u32 | numéro de la dernière étape atteinte (101 → 255, voir `rom_names.md`) ; l'écran des étapes affiche l'étape *n* (type 2) si *n* ≤ ce compteur (overlay 31, `0x02167D18`). 0 jusqu'à « Celia a rejoint le club ! » (101, ch. 2), 251 à la finale, **255** (« Tournoi national remporté ! ») à la fin du dialogue qui suit le générique ; ne redescend pas quand StoryFlag revient à 10135 | ✅ | Code de l'overlay 31, puis valeur lue dans 113 états de l'histoire (croît pas à pas avec les étapes) ; 255 vu après la fin | 2026-12-01 |
| Fin du jeu vue (variable 65587) | `0x0DC6A4` | `0x020DC6A4` | u32 | 0 → 1 en même temps que l'étape 255 (scène `92104200`) | 🟡 | Script + lecture après la fin | 2026-12-01 |
| **Joueurs arrivés dans l'équipe** | `0x0CB354` + *i* // 8, bit *i* % 8 | `0x020CB354` | 1 bit, 2400 joueurs | *i* = place du numéro du joueur (fiche `unitbase.dat` + 67) dans la table triée pointée par `0x020E99EC` (2400 cases, nombre à `0x020C4D88`) ; en pratique *i* = fiche. Les 7 recrues des étapes (type 0) : Peabody 1026, Staid 910, Quibble 751, Tyer 671, Shumaker 694, Messenger 857, Eagle 1024 ; aucune n'arrive pendant l'histoire seule (C43). Vus : 1–12 (Raimon), 1025 (Bobby, ch. 3) | 🟡 | Code (`0x02081894`, `0x0207A534`) + 113 états | 2026-12-01 |

### Expérience (C75)

Fiche du joueur : expérience à +0x60 (u32), niveau à +0xAA (u8). Gain multiplié en remplaçant l'instruction `E1A05002`
à `0x0207D340` et `0x02082160` (mêmes adresses FR et EN).

### Matchs amicaux (C57–C58, C74)

u16 par équipe à `0x020CB644` + 2 × *i* (FR ; EN − 0x560), *i* = fiche `games.dat` − 33 : victoires = valeur >> 5,
meilleure note = 5 bits du bas (4 = B, écart de 1 à 2 buts ; 8 = A, 3 à 4 ; 12 = S, 5 et plus).

### Points d'attente des chapitres (C72, ROM FR)

| Chapitre retenu | Valeur calme | Valeur d'attente | La suite se déclenche |
|---|---|---|---|
| 2 | 2010 | 2009 | A devant le tableau du rez-de-chaussée (`mr01i01`, zone 106) |
| 3 | 3010 | 3009 | arrivée au foyer sportif (`mr01b04`) ou au local |
| 4 | 4020 | 4019 | arrivée au local (`mr01i11`) |
| 5 | 5010 | 5009 | arrivée au local |
| 6 | 6025 | 6024 | zone 43 du foyer sportif |
| 7 | 7020 | 7019 | arrivée au local |
| 8 | 8010 | 8009 | arrivée au local |
| 9 | 9020 | 9019 | zones 44 / 45 de la porte principale (`mr01b52`) |
| 10 | 10020 | 10019 | zone 49 de la cour de l'hôpital (`mr01b07`) |

## Matchs

| Élément | Offset | Adresse DS | Taille | Sens / valeurs | Statut | Comment trouvé | Date |
|---|---|---|---|---|---|---|---|
| Temps de match écoulé | `0x0CAC40` (copie `0x0CAC44`) | `0x020CAC40` | u32 | en 1/30 de seconde de match (le chrono va 2 fois plus vite que le temps réel) ; écrire 26 850 (14:55) finit le match d'entraînement de 15 min quelques secondes après ; arrêté pendant les duels et les tutoriels | ✅ | Photos à 02:54 et 03:33, puis écriture (chrono affiché 14:50) | 2026-11-28 |
| **Score** nous / eux | `0x0FA68C` / `0x0FA68D` (copies `0x0FA694` / `0x0FA695`) | `0x020FA68C` | 1 octet chacun | c'est ce score que lit l'écran de fin : 5 écrit → « 5-0 » à la fin | ✅ | But contre son camp (0-1), octets passés de 0 à 1, test par moitiés puis écriture | 2026-11-28 |
| Nombre de buts (statistique) | `0x0CACC6` / `0x0CACC7` | `0x020CACC6` | 1 octet chacun | passe à 1 avec le but, mais l'écrire ne change pas le score affiché ni le résultat | 🟡 | Même photo | 2026-11-28 |

Dans les **mini-matchs** (« Défi »), le score ne compte pas : 1-0 écrit puis temps écoulé → « Défi perdu ! ». Il faut
réaliser la condition (ex. envoyer le ballon sur le casier).

Compteurs des **Défis** (mini-matchs, C61), u32 sauvegardés : `0x020CB15C` joués, `0x020CB160` gagnés, `0x020CB164` perdus, `0x020CB168` fuites ; `0x020CB11C` (u16) = dernier adversaire de Défi (fiche `games.dat`). États : `enc_baseball` (rencontre contre « Battes en mousse », avant le coup d'envoi), `enc_baseball_gagne` (après la victoire).

**Recrutement** (C62) : variable 65557 (`0x020DC62C`) = état de la recherche de Celia (0/1 libre, 4 en cours, 2 résultat prêt, 3 joueur à aller chercher) ; 65553 (`0x020DC61C`) = joueur proposé (fiche + 67) ; 65564 / 65565 (`0x020DC648` / `0x020DC64C`) = durées des recherches de Celia / Nelly ; minuteurs du jeu : 4 × (n°, reste) en `0x020D48A4`, actifs si `0x020D48A3` = 1, baissent quand Mark marche ; `0x020D9DB4` = n° du dernier minuteur fini (100 Celia, 200 Nelly). Un joueur recruté n'entre dans l'équipe (`0x020CB354`, bit = fiche) qu'après l'écran « Ajout de membre ». États (après la fin) : `rec_appel` (`mr01b04`, appel de Celia reçu), `rec_local` (local, avant de parler à Celia), `rec_accepte` (Kim Arite choisi, 20 points d'amitié payés), `rec_b02` (`mr01b02`, avant d'aller le voir aux courts de tennis), `rec_kim` (Arite dans l'équipe).

**Scène en cours** (C71) : `0x020E093C` (u32) = 1 pendant une scène (dialogue, message, cinématique, match), `0x020E0950` (u32) = étape du gestionnaire de scènes (2 pendant la scène) ; les deux à 0 quand on a la main. États : `c107_dialogue`, `c107_libre`.

**Match en cours et retour au titre** (C63) : ~~`0x020CB159` = 0 hors match, 1 en match, 2 sur l'écran de fin~~ **faux** (C81 : c'est la forme de l'équipe adverse, selon l'écart de buts) ; **en match** = `0x020CB131` (1 du coup d'envoi à la dernière fenêtre, 0 hors match), **match fini** = `0x020CACBD` (1 aux écrans de fin, reste ensuite), période = `0x020CACBE` (1 / 4 = 1re / 2e mi-temps, 5 = fini) (EN − 0x560) ; les buts qui décident du résultat sont `0x020CACC6` / `0x020CACC7` (nous / eux) ; `0x020CBE7A` = fiche du match amical (ou du Match au sommet) choisi, `0x020CBE7C` = nœud du Match au sommet. Écrire 1 en `0x020E0924` puis 5 en `0x020E0950` ramène à l'écran titre (comme une fin de partie). États : `dl_match_wild` (match contre Wild commencé), `dl_fin_match` (écran de fin, perdu 0-3), `dl_amical` (match amical contre Occulte commencé, après la fin) ; anglais : `en_dl_top` (Match au sommet contre FF Regional Pick B, écran de composition).

**Recrues spéciales** (C64) : `0x020DC638` = nombre de demandes à Paul Peabody (variable 65560). États : `sp_staid_trouve` (appel de Celia, Staid trouvé), `sp_staid_paye` (Staid choisi), `sp_staid_recrute` (Staid dans l'équipe), `sp_peabody` (ch. 2, Peabody dans l'équipe).

## Personnages et stylet

| Élément | Offset | Adresse DS | Taille | Sens / valeurs | Statut | Comment trouvé | Date |
|---|---|---|---|---|---|---|---|
| Personnages de la carte | `0x183988` + `0xD4` × i | `0x02183988` | 3 × s32 en tête de chaque fiche | i = 0 : le joueur (voir C30) ; i ≥ 1 : les autres personnages (PNJ, compagnons). Pour les scènes de recrutement, le n° de « zone » du script = i (Max = 9 sur `mr01b04`, Willy = 12 sur `mr01b51`), mais pas toujours (C39) ; les compagnons qui suivent Mark prennent des numéros et décalent les suivants | 🟡 | Recherche de triplets (x, y, z) ; on se place devant et on parle | 2026-11-28 |
| Stylet vu par le jeu | `0x0C4B20` (x, y, appuyé, validité, u16 chacun) ; 3 derniers échantillons à `0x0C4B60` | `0x020C4B20` | 4 × u16 | (200, 150, 1, 0) pendant un appui Lua en (200, 150) ; (0, 0, 0, 3) relâché | ✅ | Photos pendant / après un appui | 2026-11-28 |
| Stylet traité (fiche `0x020DCA30`) | `0x0E08AC` position, `0x0E08B4` position d'appui, `0x0E08BC` position du relâchement (x, y, appuyé, validité, u16 chacun) ; `0x0E08C4` stylet posé ; `0x0E08C8` / `0x0E08CC` appui / relâchement de cette image | `0x020E08AC` | | un appui commence si appuyé = 1 et validité = 0 alors que le stylet était levé (code `0x02054884`) | ✅ | Code, puis glissé Lua de (75, 154) à (187, 50) relu là (C37) | 2026-11-30 |

## Joueurs

| Donnée | Offset | Adresse DS | Taille | Valeurs | Statut | Source | Date |
|---|---|---|---|---|---|---|---|
| Fiches des joueurs | `0x0E09E0` + *i* × `0xFC` | `0x020E09E0` + … | 0xFC | nom à +0, n° `unitbase` à +0x42 (u16), techniques apprises à +0x98 (4 × u16, 0 = vide), octet par case à +0xA4 ; ordre variable (l'équipe, puis d'autres joueurs autour d'un match) | ✅ | Traçage de l'apprentissage de Fire Tornado (`0x020808E8`) et comparaison de 116 états (C55) | 2026-12-02 |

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

Faits le 2026-11-30 dans le BizHawk de recherche **avec l'horloge fixée** (C36) depuis une partie neuve, matchs et
mini-matchs sautés par la mémoire (C38). Ils ne se chargent que dans ce BizHawk-là (réglages du cœur différents de
ceux de l'utilisateur). Les anciens `ch01_*` (2026-11-28) ne servent plus : faits avec l'heure réelle, ils figent
l'image deux jours après (C36), et ils sont refusés par les nouveaux réglages. Les emplacements 7–9 ci-dessus ont le
même défaut.

| État | Où | StoryFlag |
|---|---|---|
| `n00_nouvelle_partie` | juste après le nom du fichier (« 1 ») | — |
| `n01_premier_controle` | devant le local du club (`mr01b04`), « Aller s'entraîner sur le terrain ! » | 1020 |
| `n02_retour_local` | terrain (`mr01b51`), « Retourner au local pour la réunion ! » ; mini-match contre le club de rugby sauté (StoryFlag 1024 écrit) | 1030 |
| `n03_trouver_axel` | `mr01b04`, « Trouver Axel en parlant aux gens ! » (réunion sautée : 1041 écrit) | 1042 |
| `n04_rentrer_maison` | haut de la tour (`mr02b92`), « Rentrer à la maison. » | 1056 |
| `n05_lendemain_college` | lendemain, collège 1er étage (`mr01i02`), « Rattraper Axel ! » | 1062 |
| `n06_recruter_4` | rez-de-chaussée (`mr01i01`), « Trouver des membres ! Encore 4 ! » | 1080 |
| `n07_trouver_willy` | `mr01b03`, 3 recrues (Jim, Max, Nathan), « Aller trouver Willy ! » | 1080 |
| `n08_equipe_complete` | `mr01b51`, « Se rendre au local du club ! » | 1090 |
| `n09_avant_match_entrainement` | terrain (`mr01b01`), « Jouer un match d'entraînement ! » | 1095 |
| `n10_trouver_jack` | `mr01i02`, jour du match, « Trouver Jack le fuyard ! » (match d'entraînement sauté : 1110 écrit) | 1120 |
| `n11_match_royal_academy_stylet` | **avant la Royal Academy** : 1re partie du match (fiche 15), écran « Sortez votre stylet ! » (1130 écrit : mini-match contre le club de sumo sauté) | 1134 |
| `n11b_match_royal_academy_debut` | même match, après le glissé du stylet | 1134 |
| `n12_match_royal_academy_axel` | 2e partie (fiche 1, avec Axel), « Sortez votre stylet ! » | 1140 |
| `n12b_match_ra_axel_en_cours` | même match en cours (2e mi-temps, 0-20) : essai de `play.py win` | 1140 |
| `ch02_01_debut` | **chapitre 2** : collège 1er étage, « Aller voir le tableau au rez-de-chaussée ! » | 2010 |
| `ch02_02_avant_tennis` | `mr01i01`, « Aller au local ! » | 2035 |
| `ch02_03_minimatch_tennis` | mini-match contre les tennismen (« Marquer 1 but en premier ! ») : 1 but écrit = « Défi remporté ! » | 2035 |
| `ch02_04_aller_riviere` | local du club, « Aller à la rivière ! » | 2040 |
| `ch02_05_match_kft` | rivière (`mr02b03`), match contre l'Inazuma KFT (fiche 11), « Sortez votre stylet ! » | 2070 |
| `ch02_06_entrainement_riviere` | `mr01b51`, « Aller s'entraîner à la rivière ! » | 2093 |
| `ch02_07_voir_silvia` | `mr01i02`, « Aller voir Silvia au local ! » | 2098 |
| `ch02_08_match_occulte` | match contre l'équipe Occulte (fiche 2), « Sortez votre stylet ! » (Axel ajouté à l'équipe et au terrain, exigé par le jeu) | 2115 |
| `ch03_01_debut` | **chapitre 3** : collège 1er étage, « Aller au local. » | 3010 |
| `ch03_02_bibliotheque` | `mr01b04`, « Aller à la bibliothèque ! » | 3020 |
| `ch03_03_club_manga` | bibliothèque (`mr01i01`), « Aller au club de manga ! » | 3030 |
| `ch03_04_riviere_umbrella` | incinérateur (`mr01b05`), avant le match contre l'Umbrella | 3055 |
| `ch03_05_match_umbrella` | rivière, match contre l'Umbrella (fiche 12), « Sortez votre stylet ! » | 3060 |
| `ch03_06_porte_derriere` | `mr01b04`, « Aller à la porte de derrière ! » (StoryFlag 3080 écrit : la scène du local attendait 3080, le jeu avait mis 3081) | 3091 |
| `ch03_07_minimatch_hommes_noir` | porte de derrière (`mr01b07`), mini-match contre les Hommes en noir (Axel ajouté à la composition) | 3100 |
| `ch03_08_riviere_jack` | `mr01b04`, « Aller à la rivière ! » (Jack ajouté) | 3125 |
| `ch03_09_aller_gare` | `mr01b04`, « Aller à la gare ! » | 3140 |
| `ch03_10_college_wild` | collège Wild (`mr06b01`), arrivée | 3160 |
| `ch03_11_match_wild` | match contre le collège Wild (fiche 3), « Sortez votre stylet ! » | 3170 |
| `ch04_01_debut` | **chapitre 4** : collège 1er étage, « Aller au local ! » | 4010 |
| `ch04_02_minimatch_squat` | squat (`mr01i16`), mini-match contre les chefs du squat | 4040 |
| `ch04_03_salle_tp` | `mr01b06`, « Aller à la salle de TP » | 4050 |
| `ch04_04_boutique_modelisme` | salle de TP (`mr01i08`), « Aller à la boutique de modélisme ! » (ensuite 4090 écrit : scène de la boutique non trouvée, C40) | 4060 |
| `ch04_05_epreuves_centre` | centre Inabikari (`mr05d00`), « Réussir une des épreuves du centre ! » (ensuite 4140 écrit : épreuve sautée) | 4130 |
| `ch04_06_parler_silvia` | `mr01i02`, « Aller parler à Silvia une fois prêts ! » | 4150 |
| `ch04_07_aller_gare` | local du club, « Aller à la gare ! » | 4170 |
| `ch04_08_match_fin` | gare (`mr02b07`), match de fin du chapitre 4, « Sortez votre stylet ! » | 4180 |
| `ch05_01_debut` | **chapitre 5** : collège 1er étage, « Aller au local ! » | 5000 |
| `ch05_02_aller_cafe` | `mr01b04`, « Aller au café ! » | 5020 |
| `ch05_03_terrain_vague` | `mr02b11`, « Aller au terrain vague ! » | 5040 |
| `ch05_04_match_street_sallys` | terrain de la rue commerçante (`mr02b12`), match contre les Street Sally's (fiche 13), « Sortez votre stylet ! » | 5050 |
| `ch05_05_avertir_manny` | `mr02b12`, « Aller avertir Manny Artic ! » | 5060 |
| `ch05_06_infirmerie` | local, « Aller à l'infirmerie ! » | 5090 |
| `ch05_07_match_gare` | gare, match contre Otaku, « Sortez votre stylet ! » | 5110 |
| `ch05_08_chez_mark` | local, « Aller chez Mark ! » | 5120 |
| `ch05_09_aller_cafe2` | local, « Aller au café ! » (2e fois) | 5135 |
| `ch05_10_cafe_otaku` | porte principale, « Aller au café ! » (salle informatique) | 5150 |
| `ch05_11_minimatch_otaku` | salle informatique du café (`mr02i09`), mini-match contre les joueurs d'Otaku | 5150 |
| `ch06_01_debut` | **chapitre 6** : collège 1er étage | 6015 |
| `ch06_02_local` | parking (`mr01b04`), avant le local | 6060 |
| `ch06_03_parking` | `mr01b04`, « Retourner au parking ! » | 6080 |
| `ch06_04_bureau_principal` | local, « Se rendre au bureau du principal ! » | 6110 |
| `ch06_05_restaurant` | `mr01i03`, « Aller au restaurant des arcades ! » (ensuite 6140 écrit, C41) | 6120 |
| `ch06_06_match_riviere` | rivière : match d'entraînement contre l'Inazuma KFT lancé par M. Sweet, « Sortez votre stylet ! » (ensuite 6150 écrit, C41) | 6140 |
| `ch06_07_minimatch_hommes_noir` | tour (`mr02b02`), mini-match contre les Hommes en noir (Bobby ajouté) | 6155 |
| `ch06_08_aller_terrain` | tour, « Se préparer et aller sur le terrain ! » | 6160 |
| `ch06_09_aller_gare` | local, « Aller à la gare ! » | 6200 |
| `ch06_10_entree_royal` | entrée de la Royal Academy (`mr03b01`), « Entrer dans la Royal Academy ! » | 6225 |
| `ch06_11_match_royal_academy` | terrain de la Royal Academy (`mr03i02`), match (fiche 6), « Sortez votre stylet ! » | 6230 |
| `ch07_01_debut` | **chapitre 7** : collège 1er étage, « Aller au local ! » | 7010 |
| `ch07_02_trouver_sweet` | porte principale, « Trouver M. Sweet ! » | 7040 |
| `ch07_03_trouver_anciens` | rivière, « Trouver les anciens ! » | 7050 |
| `ch07_04_anciens_2` | gare, après les anciens de la tour et de la gare | 7050 |
| `ch07_05_arcades` | galerie marchande (`mr02b09`) | 7050 |
| `ch07_06_retour_sweet` | galerie, « Retourner voir M. Sweet ! » | 7100 |
| `ch07_07_gants_mark` | rivière, « Aller chercher les gants chez Mark ! » | 7110 |
| `ch07_08_hangar_secret` | grand magasin de sport (`mr02i07`), « Aller au hangar secret ! » | 7130 |
| `ch07_09_minimatch_ninjas` | hangar secret (`mr02i10`), mini-match contre les Ninjas de Shuriken | 7130 |
| `ch07_10_hangar_anciens` | porte principale (`mr01b52`), « Aller au hangar secret ! » | 7210 |
| `ch07_11_match_ancien_inazuma` | hangar secret, match contre les anciens d'Inazuma (fiche 14), « Sortez votre stylet ! » | 7220 |
| `ch07_12_aller_gare` | local, « Aller à la gare ! » | 7235 |
| `ch07_13_match_fin` | gare, match de fin du chapitre 7, « Sortez votre stylet ! » | 7240 |
| `ch08_01_debut` | **chapitre 8** : collège 1er étage, « Aller au local ! » | 8010 |
| `ch08_02_bureau_nelly` | terrain (`mr01b52`), « Aller au bureau de Nelly ! » | 8030 |
| `ch08_03_tour` | `mr01i03`, « Aller à la tour ! » | 8040 |
| `ch08_04_bureau_nelly2` | tour, « Aller au bureau de Nelly ! » | 8051 |
| `ch08_05_voleur` | `mr01i03`, « Attraper le voleur ! » (poursuite `mr01i02` → `i01` → `b52` → `b06` → `i16` → `i17`) | 8052 |
| `ch08_06_local` | rue (`mr01i17`), « Aller au local ! » | 8090 |
| `ch08_07_hangar` | `mr01b04`, « Aller au hangar secret ! » | 8105 |
| `ch08_08_porte_secrete` | quartier résidentiel, « Trouver la porte secrète ! » (rentrer dans la maison de Mark a suffi) | 8111 |
| `ch08_09_entrainement` | `mr01b04`, « S'entraîner sur le terrain ! » (entrer sur le terrain de `mr01b52` par un côté) | 8130 |
| `ch08_10_hopital` | local, « Aller à l'hôpital ! » | 8135 |
| `ch08_11_hangar_hillman` | hangar secret, « S'entraîner au hangar secret ! » | 8143 |
| `ch08_12_aller_gare` | local, « Aller à la gare ! » | 8160 |
| `ch08_13_match_fin` | gare, match de fin du chapitre 8 (Axel et Jude sur le terrain), « Sortez votre stylet ! » | 8170 |
| `ch09_01_debut` | **chapitre 9** : collège 2e étage | 9010 |
| `ch09_02_centre_inabikari` | infirmerie (`mr01i08`), « Aller au centre Inabikari ! » | 9045 |
| `ch09_03_tour` | `mr01b52`, « Aller à la tour ! » | 9070 |
| `ch09_04_local` | tour (soir, `mr02b91`), « Aller au local ! » | 9090 |
| `ch09_05_journalisme` | local, « Aller au club de journalisme ! » | 9100 |
| `ch09_06_bibliotheque` | club de journalisme (`mr01i24`), « Aller à la bibliothèque ! » | 9110 |
| `ch09_07_riviere` | bibliothèque, « Aller à la rivière ! » | 9120 |
| `ch09_08_terrain_foot` | rivière, « Aller au terrain de foot ! » | 9130 |
| `ch09_09_silvia` | `mr01i02`, « Aller parler à Silvia une fois prêts ! » | 9165 |
| `ch09_10_aller_gare` | `mr01b04`, « Aller à la gare ! » | 9190 |
| `ch09_11_match_fin` | gare, match de fin du chapitre 9, « Sortez votre stylet ! » | 9200 |
| `ch10_01_debut` | **chapitre 10** : local du club | 10015 |
| `ch10_02_chevet_julia` | ch. 10 : hôpital, chevet de Julia | 10030 |
| `ch10_03_directeur_tour` | ch. 10 : le directeur, à la tour | 10090 |
| `ch10_04_local` | ch. 10 : local du club | 10110 |
| `ch10_05_aller_gare` | ch. 10 : vers la gare | 10130 |
| `ch10_06_stade_zeus` | ch. 10 : devant le stade de Zeus (`mr04b01`) | 10150 |
| `ch10_07_vestiaire` | ch. 10 : vestiaire 1 (`mr04i03`), Nelly fouille pendant la 1re mi-temps | 10190 |
| `ch10_08_vers_piece_du_fond` | ch. 10 : `mr04i02`, avant le bureau de Dark | 10250 |
| `ch10_09_avant_match_zeus` | ch. 10 : bureau de Dark (`mr04i06`), « Sortez votre stylet ! » du match 17 | 10270 |
| `ch10_10_apres_bureau_dark` | ch. 10 : match 17 gagné | 10280 |
| `ch10_11_finale_zeus` | **avant la finale** contre Zeus (`mr04i02`, 2e mi-temps, match 18) | 10410 |
| `ch10_12_generique` | finale gagnée, générique de fin | 10410 |
| `ch10_13_apres_fin` | après la fin : sauvegarde faite, retour avant la finale (C42) | 10135 |
| `ch10_14_etape_255` | après le dialogue d'après-fin : étape 255 écrite (C43) | 10135 |
| `tmp_flag1136_sorties_bloquees` | essai raté : StoryFlag 1136 écrit à la main, les sorties vers la cour ne marchent plus | 1136 |

## Hypothèses à vérifier
- Drapeaux des étapes, des matchs : issue #11.

### Version anglaise (`YEEP`)
Toutes les adresses ci-dessus moins `0x560` (C51, vérifié en jeu C52). États nommés de la ROM anglaise (ne se chargent
qu'avec `ie1_research_en.nds`) :

| Nom | Moment | StoryFlag |
|---|---|---|
| `en_00_debut` | début du chapitre 1, local du club (`mr01i11`), fichier « 1 » | 1000 |
| `en_01_premier_controle` | `mr01b04`, « Go to the pitch to practise! », coffre du parking (n° 31) encore fermé | 1020 |
| `en_02_apres_fin` | après la fin (sauvegarde FR de `top_gagne` chargée, C60), bureau du gouverneur (`mr01i03`) ; nœud 2 des Matchs au sommet écrit à la main | 10135 |
| `post_local` | après la fin, local du club (`mr01i11`), devant Silvia et Nelly | 10135 |
| `tr_occulte` | idem, transfert demandé à Nelly (Occulte) | 10135 |
| `post_bureau` | après la fin, bureau du gouverneur (`mr01i03`), devant Sonny Raimon | 10135 |
| `top_gagne` | idem, « Matchs au sommet » : Sélection Qualif. A battue | 10135 |


## Boutiques (C80)

- `0x020E99BC` (EN − 0x560) : pointeur vers la table des objets (48 octets par objet : nom 32, prix u16 à +36).
- `0x02198B98` (FR) : pointeur vers la liste affichée (12 octets : n° d'objet, …, prix à +6, quantité à +8), seulement
  sur l'écran « Acheter ».
- États de Claude : `shop_comptoir` (devant le grand magasin), `shop_menu`, `shop_liste`.
