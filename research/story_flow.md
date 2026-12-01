# Déroulé de l'histoire (généré)

Produit par `research/scripts/story_steps.py --markdown` à partir des scripts de chapitre
(`script/eve.pkb` n° 9C010000) : chaque ligne = une scène, jouée sur la carte indiquée quand StoryFlag
(`0x020DC5E8`) a la valeur indiquée. « zone n » = boîte `0x4020` suivie de `0x4021 (n)` dans le script de
carte (il faut y entrer à pied) ; « Matchs lancés » = fiches de `games.dat` (`0x4046`, hors 274) ; « parler au perso n » = personnage n° n de la carte (tableau en
`0x02183988`, voir `ram_map.md`). Objectif = texte affiché par la scène. Lecture vérifiée en jeu jusqu'à
StoryFlag 1125 (C32) ; au-delà, à confirmer.

## Chapitre 1

| StoryFlag | Carte(s) | Déclencheur | Scène | Ensuite | Objectif affiché | Matchs lancés |
|---|---|---|---|---|---|---|
| — | mr01i12 | parler au perso 315 | 10040001 |  |  |  |
| — | mr01i19 | parler au perso 455 | 10040002 |  |  |  |
| — | mr01i26 | parler au perso 471 | 10040003 |  |  |  |
| — | mr01i13 | parler au perso 562 | 10040004 |  |  |  |
| — | mr01i21 | parler au perso 607 | 10040005 |  |  |  |
| — | mr01i24 | parler au perso 635 | 10040006 |  |  |  |
| — | mr01i14 | parler au perso 724 | 10040007 |  |  |  |
| — | mr01i04 | parler au perso 4 | 10050001 |  |  |  |
| — | mr02i13 | parler au perso 8 | 10050004 |  |  |  |
| — | mr01i15 | parler au perso 9 | 10050005 |  |  |  |
| — | mr02i07 | parler au perso 11 | 10050006 |  |  |  |
| — | mr02i06 | parler au perso 12 | 10050007 |  |  |  |
| — | ? | parler au perso 1093 | 93800001 |  |  |  |
| — | mr02i04 | parler au perso 1096 | 97000010 |  |  |  |
| — | mr01i01 (Bâtiment princip. rdc) | parler au perso 10 | 97000011 |  |  |  |
| — | mr02b02 | parler au perso 10 | 97000012 |  |  |  |
| — | ? | zone 110 | 97000014 |  |  |  |
| 1000 | mr01i11 (Local du club) | arrivée | 92010100 |  |  |  |
| 1000–1020 | mr01b04 (Foyer sportif) | zone 40 | 92010250 |  |  |  |
| 1010 | mr01b04 (Foyer sportif) | arrivée | 92010200 | 1020 | Aller s'entraîner sur le terrain! |  |
| 1020 | mr01b51 (Porte principale) | zone | 92010300 |  |  | 27 Club de rugby |
| 1024 | mr01b51 (Porte principale) | arrivée | 92010340 |  | Retourner au local pour la réunion! |  |
| 1030 | mr01b04 (Foyer sportif) | zone 8 | 92010400 | 1040 |  |  |
| 1030 | mr01b04 (Foyer sportif) | parler au perso 13 | 92010400 | 1040 |  |  |
| 1040 | mr01i11 (Local du club) | parler au perso 6 | 92010500 |  |  |  |
| 1041 | mr01b04 (Foyer sportif) | arrivée | 92010510 |  | Trouver Axel en parlant aux gens! |  |
| 1042 | mr01b04 (Foyer sportif) | parler au perso 1502 | 92010520 | 1045 |  |  |
| 1045 | mr01b51 (Porte principale) | arrivée | 92010550 | 1050 | Sortir par la porte principale! |  |
| 1050 | mr02b91 (Tour) | arrivée | 92010600 | 1052 | Aller à la tour! |  |
| 1052 | mr02b91 (Tour) | zone 9 | 92010620 | 1054 | Monter sur la tour! |  |
| 1054 | mr02b92 (Etage de la tour) | arrivée | 92010640 |  | Rentrer à la maison. |  |
| 1056 | mr02b91 (Tour) | zone 7 | 92010700 |  |  |  |
| 1058 | mr02b05 | arrivée | 92010720 |  |  |  |
| 1060 | mr02i12 (Maison de Mark) | arrivée | 92010730 |  |  |  |
| 1061 | mr01i02 (Bâtiment princip. 1er) | arrivée | 92010750 | 1062 | Rattraper Axel! |  |
| 1062 | mr01i02 (Bâtiment princip. 1er) | zone 2 | 92010800 | 1064 |  |  |
| 1064 | mr01i01 (Bâtiment princip. rdc) | arrivée | 92010820 |  | Trouver des membres! Encore 4! |  |
| 1080 | mr01b51 (Porte principale) | zone 11 | 92010900 |  |  |  |
| 1080 | mr01b03 (Terrain de base-ball) | parler au perso 2 | 93911001 |  | Aller trouver Willy! |  |
| 1080 | mr01b04 (Foyer sportif) | parler au perso 9 | 93911002 |  | Aller trouver Willy! |  |
| 1080 | mr01i02 (Bâtiment princip. 1er) | parler au perso 4 | 93911003 |  | Aller trouver Willy! |  |
| 1080 | mr01b01 (Porte principale), mr01b51 (Porte principale) | parler au perso 12 | 93911004 |  | Se rendre au local du club! |  |
| 1090 | mr01i11 (Local du club) | arrivée | 92011000 | 1095 |  |  |
| 1095 | mr01b01 (Porte principale), mr01b51 (Porte principale) | arrivée | 92011050 |  | Jouer un match d'entraînement! |  |
| 1095 | mr01b01 (Porte principale), mr01b51 (Porte principale) | parler au perso 15 | 92011100 |  |  | 31 Club de football, 32 Club de football |
| 1110 | mr01i02 (Bâtiment princip. 1er) | arrivée | 92011300 | 1120 | Trouver Jack le fuyard! |  |
| 1120 | mr01i02 (Bâtiment princip. 1er) | zone 101 | 92011400 | 1125 |  | 20 Club de sumo |
| 1125–1127 | mr01i02 (Bâtiment princip. 1er) | arrivée | 92011500 |  | Battre le club de sumo! |  |
| 1127 | mr01i02 (Bâtiment princip. 1er) | parler au perso 520 | 92011600 |  |  | 20 Club de sumo |
| 1130 | mr01i01 (Bâtiment princip. rdc) | parler au perso 15 | 92011750 |  |  |  |
| 1132 | mr01b01 (Porte principale), mr01b51 (Porte principale) | arrivée | 92011752 | 1134 |  | 15 Royal Academy |
| 1134 | mr01b01 (Porte principale), mr01b51 (Porte principale) | arrivée | 92011754 | 1135 |  |  |
| 1135 | mr01b01 (Porte principale), mr01b51 (Porte principale) | arrivée | 92011755 | 1136 |  |  |
| 1136 | mr01b01 (Porte principale), mr01b51 (Porte principale) | arrivée | 92011756 | 1140 |  | 1 Royal Academy |
| 1140 | mr01b01 (Porte principale) | arrivée | 92011800 |  |  |  |
| 1140 | mr01b51 (Porte principale) | arrivée | 92011800 | 2000 |  |  |
| 2037– | mr01i11 (Local du club) | parler au perso 14 | 97000001 |  |  |  |
| 2040– | mr01b04 (Foyer sportif) | parler au perso 1105 | 97000015 |  |  |  |
| 3000– | mr01i11 (Local du club) | parler au perso 15 | 97000003 |  |  |  |
| 4000– | mr01i11 (Local du club) | parler au perso 13 | 97000002 |  |  |  |
| 9040–9160 | mr02b03 | parler au perso 211 | 97000006 |  |  | 43 Inazuma KFT |
| 9040–9160 | mr02b03 | parler au perso 229 | 97000007 |  |  | 44 Umbrella |
| 9040–9160 | mr02b12 | parler au perso 247 | 97000008 |  |  | 45 Street Sally's |
| 9040–9160 | mr02i10 | parler au perso 262 | 97000009 |  |  | 46 Ancien Inazuma |
| 9190 | mr01i29 | arrivée | 97000013 |  |  |  |
| 10130– | mr01i03 | parler au perso 1103 | 97000016 |  |  |  |

## Chapitre 2

| StoryFlag | Carte(s) | Déclencheur | Scène | Ensuite | Objectif affiché | Matchs lancés |
|---|---|---|---|---|---|---|
| — | mr01i12 | parler au perso 315 | 10040001 |  |  |  |
| — | mr01i19 | parler au perso 455 | 10040002 |  |  |  |
| — | mr01i26 | parler au perso 471 | 10040003 |  |  |  |
| — | mr01i13 | parler au perso 562 | 10040004 |  |  |  |
| — | mr01i21 | parler au perso 607 | 10040005 |  |  |  |
| — | mr01i24 | parler au perso 635 | 10040006 |  |  |  |
| — | mr01i14 | parler au perso 724 | 10040007 |  |  |  |
| — | mr01i04 | parler au perso 4 | 10050001 |  |  |  |
| — | mr02i13 | parler au perso 8 | 10050004 |  |  |  |
| — | mr01i15 | parler au perso 9 | 10050005 |  |  |  |
| — | mr02i07 | parler au perso 11 | 10050006 |  |  |  |
| — | mr02i06 | parler au perso 12 | 10050007 |  |  |  |
| — | ? | 4133 | 92020100 |  | Aller voir le tableau au rez-de-chaussée! |  |
| — | ? | parler au perso 1093 | 93800001 |  |  |  |
| — | mr02i04 | parler au perso 1096 | 97000010 |  |  |  |
| — | mr01i01 (Bâtiment princip. rdc) | parler au perso 10 | 97000011 |  |  |  |
| — | mr02b02 | parler au perso 10 | 97000012 |  |  |  |
| — | ? | zone 110 | 97000014 |  |  |  |
| 2000 | mr01i02 (Bâtiment princip. 1er) | arrivée 1 | 92020100 |  | Aller voir le tableau au rez-de-chaussée! |  |
| 2010–2010 | mr01i01 (Bâtiment princip. rdc) | zone 106 | 92020200 |  | Trouver M. Wintersea! |  |
| 2020–2020 | mr01i03 | zone 22 | 92020300 |  | Aller au local! |  |
| 2030 | mr01i01 (Bâtiment princip. rdc) | arrivée | 92020350 | 2035 |  |  |
| 2035 | mr01b51 (Porte principale) | zone 39 | 92020370 |  |  | 131 Tennismen frimeurs |
| 2037 | mr01i11 (Local du club) | arrivée | 92020400 |  | Aller à la rivière! |  |
| 2037– | mr01i11 (Local du club) | parler au perso 14 | 97000001 |  |  |  |
| 2040 | mr01b51 (Porte principale) | zone 38 | 92020600 |  |  |  |
| 2040– | mr01b04 (Foyer sportif) | parler au perso 1105 | 97000015 |  |  |  |
| 2060 | mr02b03 | parler au perso 211 | 92020700 |  |  | 11 Inazuma KFT |
| 2070 | mr02b03 | arrivée | 92020800 |  |  |  |
| 2080 | mr02b03 | arrivée | 92020900 |  |  |  |
| 2085 | mr02b03 | arrivée | 92020910 |  |  |  |
| 2090 | mr01i11 (Local du club) | arrivée | 92020920 |  |  |  |
| 2092 | mr01b04 (Foyer sportif) | arrivée | 92020930 |  | Aller s'entraîner à la rivière! |  |
| 2093 | mr02b03 | parler au perso 211 | 92020940 |  |  | 43 Inazuma KFT |
| 2094 | mr02b03 | arrivée | 92020950 |  |  |  |
| 2095 | mr02b03 | arrivée | 92020960 |  |  |  |
| 2096 | mr01i02 (Bâtiment princip. 1er) | arrivée | 92021000 |  | Aller voir Silvia au local! |  |
| 2098 | mr01b01 (Porte principale), mr01b51 (Porte principale) | arrivée | 92021050 |  |  |  |
| 2098–2100 | mr01i11 (Local du club) | parler au perso 15 | 92021100 |  |  |  |
| 2110 | mr01b04 (Foyer sportif) | arrivée | 92021150 |  |  | 2 Occulte |
| 2110 | mr01b51 (Porte principale) | arrivée | 92021200 |  |  |  |
| 2115 | mr01b01 (Porte principale) | arrivée | 92021200 |  |  |  |
| 3000– | mr01i11 (Local du club) | parler au perso 15 | 97000003 |  |  |  |
| 4000– | mr01i11 (Local du club) | parler au perso 13 | 97000002 |  |  |  |
| 9040–9160 | mr02b03 | parler au perso 211 | 97000006 |  |  | 43 Inazuma KFT |
| 9040–9160 | mr02b03 | parler au perso 229 | 97000007 |  |  | 44 Umbrella |
| 9040–9160 | mr02b12 | parler au perso 247 | 97000008 |  |  | 45 Street Sally's |
| 9040–9160 | mr02i10 | parler au perso 262 | 97000009 |  |  | 46 Ancien Inazuma |
| 9190 | mr01i29 | arrivée | 97000013 |  |  |  |
| 10130– | mr01i03 | parler au perso 1103 | 97000016 |  |  |  |

## Chapitre 3

| StoryFlag | Carte(s) | Déclencheur | Scène | Ensuite | Objectif affiché | Matchs lancés |
|---|---|---|---|---|---|---|
| — | mr01i12 | parler au perso 315 | 10040001 |  |  |  |
| — | mr01i19 | parler au perso 455 | 10040002 |  |  |  |
| — | mr01i26 | parler au perso 471 | 10040003 |  |  |  |
| — | mr01i13 | parler au perso 562 | 10040004 |  |  |  |
| — | mr01i21 | parler au perso 607 | 10040005 |  |  |  |
| — | mr01i24 | parler au perso 635 | 10040006 |  |  |  |
| — | mr01i14 | parler au perso 724 | 10040007 |  |  |  |
| — | mr01i04 | parler au perso 4 | 10050001 |  |  |  |
| — | mr02i13 | parler au perso 8 | 10050004 |  |  |  |
| — | mr01i15 | parler au perso 9 | 10050005 |  |  |  |
| — | mr02i07 | parler au perso 11 | 10050006 |  |  |  |
| — | mr02i06 | parler au perso 12 | 10050007 |  |  |  |
| — | ? | 4133 | 92030100 |  | Aller au local. | 452 ? |
| — | ? | parler au perso 1093 | 93800001 |  |  |  |
| — | mr02i04 | parler au perso 1096 | 97000010 |  |  |  |
| — | mr01i01 (Bâtiment princip. rdc) | parler au perso 10 | 97000011 |  |  |  |
| — | mr02b02 | parler au perso 10 | 97000012 |  |  |  |
| — | ? | zone 110 | 97000014 |  |  |  |
| 2037– | mr01i11 (Local du club) | parler au perso 14 | 97000001 |  |  |  |
| 2040– | mr01b04 (Foyer sportif) | parler au perso 1105 | 97000015 |  |  |  |
| 3000 | mr01i02 (Bâtiment princip. 1er) | arrivée | 92030100 |  | Aller au local. | 452 ? |
| 3000– | mr01i11 (Local du club) | parler au perso 15 | 97000003 |  |  |  |
| 3010 | mr01b04 (Foyer sportif) | arrivée | 92030150 |  |  |  |
| 3015 | mr01i11 (Local du club) | arrivée | 92030200 |  |  |  |
| 3017 | mr01b04 (Foyer sportif) | arrivée | 92030205 |  | Aller à la bibliothèque! |  |
| 3020 | mr01i01 (Bâtiment princip. rdc) | parler au perso 14 | 92030210 |  | Fouiller la bibliothèque! |  |
| 3021–3021 | mr01i01 (Bâtiment princip. rdc) | parler au perso 2003 | 92030240 |  |  |  |
| 3024–3024 | mr01i01 (Bâtiment princip. rdc) | parler au perso 2003 | 92030250 |  | Demander à la bibliothécaire! |  |
| 3025 | mr01i01 (Bâtiment princip. rdc) | parler au perso 1570 | 92030300 |  | Aller au club de manga! |  |
| 3030 | mr01i23 | parler au perso 1517 | 92030400 |  | Aller à l'incinérateur! Vite! |  |
| 3040 | mr01b05 | zone 41 | 92030500 |  | Aller à la rivière! |  |
| 3050 | mr01b05 | zone 41 | 92030550 |  |  |  |
| 3055 | mr02b03 | parler au perso 211 | 92030600 |  |  | 12 Umbrella |
| 3056 | mr02b03 | parler au perso 229 | 92030610 |  |  | 12 Umbrella |
| 3057 | mr02b03 | arrivée | 92030700 |  | Aller à la rivière! |  |
| 3060 | mr02b03 | arrivée | 92030800 |  | Retourner au local! |  |
| 3080 | mr01i11 (Local du club) | arrivée | 92030900 |  |  |  |
| 3090 | mr01b04 (Foyer sportif) | arrivée | 92030910 |  | Aller à la porte de derrière! |  |
| 3091 | mr01b04 (Foyer sportif) | zone 72 | 92031000 |  | Suivre Axel à l'hôpital! |  |
| 3100–3100 | mr01b51 (Porte principale) | zone 14 | 92031100 | 3110 |  | 47 Hommes en noir |
| 3100 | mr01b07 | arrivée | 92031100 |  |  | 47 Hommes en noir |
| 3110 | mr01b07 | zone 49 | 92031200 |  |  | 47 Hommes en noir |
| 3120 | mr01i27 | zone 51 | 92031300 |  |  |  |
| 3121 | mr01i11 (Local du club) | arrivée | 92031310 |  |  |  |
| 3123 | mr01b04 (Foyer sportif) | arrivée | 92031330 |  | Aller à la rivière! |  |
| 3125 | mr02b04 | arrivée | 92031350 |  |  |  |
| 3127 | mr02b03 | parler au perso 229 | 92031370 |  |  | 44 Umbrella |
| 3129 | mr02b03 | arrivée | 92031390 |  |  |  |
| 3130 | mr01i11 (Local du club) | arrivée | 92031400 |  | Aller à la gare! |  |
| 3131 | mr03b01 | arrivée | 92031395 |  |  |  |
| 3150 | mr06b01 | arrivée | 92031600 |  | Aller au collège Wild. |  |
| 3160 | mr06b01 | zone 52 | 92031650 |  |  |  |
| 3165 | mr06b01 | zone 54 | 92031610 |  |  |  |
| 3165 | mr06b01 | zone 53 | 92031700 |  |  | 3 Wild |
| 3170 | mr01b01 (Porte principale) | arrivée | 92031800 |  |  |  |
| 4000– | mr01i11 (Local du club) | parler au perso 13 | 97000002 |  |  |  |
| 9040–9160 | mr02b03 | parler au perso 211 | 97000006 |  |  | 43 Inazuma KFT |
| 9040–9160 | mr02b03 | parler au perso 229 | 97000007 |  |  | 44 Umbrella |
| 9040–9160 | mr02b12 | parler au perso 247 | 97000008 |  |  | 45 Street Sally's |
| 9040–9160 | mr02i10 | parler au perso 262 | 97000009 |  |  | 46 Ancien Inazuma |
| 9190 | mr01i29 | arrivée | 97000013 |  |  |  |
| 10130– | mr01i03 | parler au perso 1103 | 97000016 |  |  |  |

## Chapitre 4

| StoryFlag | Carte(s) | Déclencheur | Scène | Ensuite | Objectif affiché | Matchs lancés |
|---|---|---|---|---|---|---|
| — | mr01i12 | parler au perso 315 | 10040001 |  |  |  |
| — | mr01i19 | parler au perso 455 | 10040002 |  |  |  |
| — | mr01i26 | parler au perso 471 | 10040003 |  |  |  |
| — | mr01i13 | parler au perso 562 | 10040004 |  |  |  |
| — | mr01i21 | parler au perso 607 | 10040005 |  |  |  |
| — | mr01i24 | parler au perso 635 | 10040006 |  |  |  |
| — | mr01i14 | parler au perso 724 | 10040007 |  |  |  |
| — | mr01i04 | parler au perso 4 | 10050001 |  |  |  |
| — | mr02i13 | parler au perso 8 | 10050004 |  |  |  |
| — | mr01i15 | parler au perso 9 | 10050005 |  |  |  |
| — | mr02i07 | parler au perso 11 | 10050006 |  |  |  |
| — | mr02i06 | parler au perso 12 | 10050007 |  |  |  |
| — | ? | 4133 | 92040050 |  |  |  |
| — | ? | parler au perso 1093 | 93800001 |  |  |  |
| — | mr02i04 | parler au perso 1096 | 97000010 |  |  |  |
| — | mr01i01 (Bâtiment princip. rdc) | parler au perso 10 | 97000011 |  |  |  |
| — | mr02b02 | parler au perso 10 | 97000012 |  |  |  |
| — | ? | zone 110 | 97000014 |  |  |  |
| 2037– | mr01i11 (Local du club) | parler au perso 14 | 97000001 |  |  |  |
| 2040– | mr01b04 (Foyer sportif) | parler au perso 1105 | 97000015 |  |  |  |
| 3000– | mr01i11 (Local du club) | parler au perso 15 | 97000003 |  |  |  |
| 4000– | mr01i11 (Local du club) | parler au perso 13 | 97000002 |  |  |  |
| 4005 | mr01i03 | arrivée | 92040050 |  |  |  |
| 4010 | mr01i02 (Bâtiment princip. 1er) | arrivée | 92040100 |  | Aller au local! |  |
| 4020 | mr01i11 (Local du club) | arrivée | 92040200 |  | Aller au squat derrière le gymnase! |  |
| 4035 | mr01b04 (Foyer sportif) | arrivée | 92040250 |  |  |  |
| 4040 | mr01i16 | parler au perso 1151 | 92040400 |  | Aider le voyou du squat! | 48 Chefs du squat |
| 4045 | mr01i16 | arrivée | 92040450 |  | Aller à la salle de TP! | 296 ? |
| 4050 | mr01i08 | parler au perso 1603 | 92040500 |  | Aller à la boutique de modélisme! |  |
| 4090 | mr01b01 (Porte principale) | parler au perso 13 | 92040900 |  |  |  |
| 4100 | mr05d00 | arrivée | 92041000 |  | Réussir une des épreuves du centre! |  |
| 4140 | mr01b01 (Porte principale) | arrivée | 92041400 |  |  | 893 ? |
| 4145 | mr01b01 (Porte principale), mr03i01 | arrivée | 92041450 |  |  |  |
| 4150 | mr01i02 (Bâtiment princip. 1er) | arrivée | 92041500 |  | Aller parler à Silvia une fois prêts! |  |
| 4155 | mr01i11 (Local du club) | parler au perso 15 | 92041550 |  |  |  |
| 4160 | mr01i11 (Local du club) | arrivée | 92041600 |  | Aller à la gare! |  |
| 4180 | mr01b01 (Porte principale) | arrivée | 92041800 |  |  |  |
| 9040–9160 | mr02b03 | parler au perso 211 | 97000006 |  |  | 43 Inazuma KFT |
| 9040–9160 | mr02b03 | parler au perso 229 | 97000007 |  |  | 44 Umbrella |
| 9040–9160 | mr02b12 | parler au perso 247 | 97000008 |  |  | 45 Street Sally's |
| 9040–9160 | mr02i10 | parler au perso 262 | 97000009 |  |  | 46 Ancien Inazuma |
| 9190 | mr01i29 | arrivée | 97000013 |  |  |  |
| 10130– | mr01i03 | parler au perso 1103 | 97000016 |  |  |  |

## Chapitre 5

| StoryFlag | Carte(s) | Déclencheur | Scène | Ensuite | Objectif affiché | Matchs lancés |
|---|---|---|---|---|---|---|
| — | mr01i12 | parler au perso 315 | 10040001 |  |  |  |
| — | mr01i19 | parler au perso 455 | 10040002 |  |  |  |
| — | mr01i26 | parler au perso 471 | 10040003 |  |  |  |
| — | mr01i13 | parler au perso 562 | 10040004 |  |  |  |
| — | mr01i21 | parler au perso 607 | 10040005 |  |  |  |
| — | mr01i24 | parler au perso 635 | 10040006 |  |  |  |
| — | mr01i14 | parler au perso 724 | 10040007 |  |  |  |
| — | mr01i04 | parler au perso 4 | 10050001 |  |  |  |
| — | mr02i13 | parler au perso 8 | 10050004 |  |  |  |
| — | mr01i15 | parler au perso 9 | 10050005 |  |  |  |
| — | mr02i07 | parler au perso 11 | 10050006 |  |  |  |
| — | mr02i06 | parler au perso 12 | 10050007 |  |  |  |
| — | ? | 4133 | 92050100 |  | Aller au local! |  |
| — | ? | parler au perso 1093 | 93800001 |  |  |  |
| — | mr02i04 | parler au perso 1096 | 97000010 |  |  |  |
| — | mr01i01 (Bâtiment princip. rdc) | parler au perso 10 | 97000011 |  |  |  |
| — | mr02b02 | parler au perso 10 | 97000012 |  |  |  |
| — | ? | zone 110 | 97000014 |  |  |  |
| 2037– | mr01i11 (Local du club) | parler au perso 14 | 97000001 |  |  |  |
| 2040– | mr01b04 (Foyer sportif) | parler au perso 1105 | 97000015 |  |  |  |
| 3000– | mr01i11 (Local du club) | parler au perso 15 | 97000003 |  |  |  |
| 4000– | mr01i11 (Local du club) | parler au perso 13 | 97000002 |  |  |  |
| 5000 | mr01i02 (Bâtiment princip. 1er) | arrivée | 92050100 |  | Aller au local! |  |
| 5010 | mr01i11 (Local du club) | arrivée | 92050200 |  | Aller au café! | 140 ? |
| 5020–5020 | mr02b08 | zone 55 | 92050300 |  | Aller au Pavillon d'or! |  |
| 5030 | mr02b11 | arrivée | 92050400 |  | Aller au terrain vague! |  |
| 5040 | mr02b12 | parler au perso 249 | 92050500 |  |  | 13 Street Sally's |
| 5045 | mr02b12 | arrivée | 92050550 |  | Battre l'équipe de Samantha! |  |
| 5047 | mr02b12 | parler au perso 249 | 92050570 |  |  | 13 Street Sally's |
| 5050 | mr02b12 | arrivée | 92050600 |  | Aller avertir Manny Artic! |  |
| 5060–5060 | mr02b08 | zone 55 | 92050700 |  |  |  |
| 5070 | mr02i08 | arrivée | 92050800 | 5080 |  |  |
| 5080 | mr01i11 (Local du club) | arrivée | 92050900 |  | Aller à l'infirmerie! |  |
| 5090 | mr01i08 | arrivée | 92051000 |  | Aller à la gare! |  |
| 5110 | mr01i11 (Local du club) | arrivée | 92051200 |  | Aller chez Mark! |  |
| 5120 | mr02i12 (Maison de Mark) | arrivée | 92051300 |  |  |  |
| 5130 | mr01i11 (Local du club) | arrivée | 92051350 |  | Aller au café! |  |
| 5135 | mr01b01 (Porte principale) | zone 38 | 92051400 |  | Trouver Willy du côté des commerces! |  |
| 5135 | mr01b01 (Porte principale) | parler au perso 1736 | 92051400 |  | Trouver Willy du côté des commerces! |  |
| 5140 | mr02b08 | parler au perso 12 | 92051500 |  | Aller au café! |  |
| 5150 | mr02i09 | arrivée | 92051600 |  | Reprendre les archives de piratage! | 49 Joueurs d'Otaku |
| 5160 | mr02i09 | parler au perso 104 | 92051700 |  | Reprendre les archives de piratage! | 49 Joueurs d'Otaku |
| 5170 | mr01b04 (Foyer sportif) | parler au perso 13 | 92051800 |  |  |  |
| 5180 | mr01i11 (Local du club) | arrivée | 92051900 |  |  |  |
| 9040–9160 | mr02b03 | parler au perso 211 | 97000006 |  |  | 43 Inazuma KFT |
| 9040–9160 | mr02b03 | parler au perso 229 | 97000007 |  |  | 44 Umbrella |
| 9040–9160 | mr02b12 | parler au perso 247 | 97000008 |  |  | 45 Street Sally's |
| 9040–9160 | mr02i10 | parler au perso 262 | 97000009 |  |  | 46 Ancien Inazuma |
| 9190 | mr01i29 | arrivée | 97000013 |  |  |  |
| 10130– | mr01i03 | parler au perso 1103 | 97000016 |  |  |  |

## Chapitre 6

| StoryFlag | Carte(s) | Déclencheur | Scène | Ensuite | Objectif affiché | Matchs lancés |
|---|---|---|---|---|---|---|
| — | mr01i12 | parler au perso 315 | 10040001 |  |  |  |
| — | mr01i19 | parler au perso 455 | 10040002 |  |  |  |
| — | mr01i26 | parler au perso 471 | 10040003 |  |  |  |
| — | mr01i13 | parler au perso 562 | 10040004 |  |  |  |
| — | mr01i21 | parler au perso 607 | 10040005 |  |  |  |
| — | mr01i24 | parler au perso 635 | 10040006 |  |  |  |
| — | mr01i14 | parler au perso 724 | 10040007 |  |  |  |
| — | mr01i04 | parler au perso 4 | 10050001 |  |  |  |
| — | mr02i13 | parler au perso 8 | 10050004 |  |  |  |
| — | mr01i15 | parler au perso 9 | 10050005 |  |  |  |
| — | mr02i07 | parler au perso 11 | 10050006 |  |  |  |
| — | mr02i06 | parler au perso 12 | 10050007 |  |  |  |
| — | ? | 4133 | 92060100 |  |  |  |
| — | ? | parler au perso 1093 | 93800001 |  |  |  |
| — | mr02i04 | parler au perso 1096 | 97000010 |  |  |  |
| — | mr01i01 (Bâtiment princip. rdc) | parler au perso 10 | 97000011 |  |  |  |
| — | mr02b02 | parler au perso 10 | 97000012 |  |  |  |
| — | ? | zone 110 | 97000014 |  |  |  |
| 2037– | mr01i11 (Local du club) | parler au perso 14 | 97000001 |  |  |  |
| 2040– | mr01b04 (Foyer sportif) | parler au perso 1105 | 97000015 |  |  |  |
| 3000– | mr01i11 (Local du club) | parler au perso 15 | 97000003 |  |  |  |
| 4000– | mr01i11 (Local du club) | parler au perso 13 | 97000002 |  |  |  |
| 6010 | mr03b01 | arrivée | 92060100 |  |  |  |
| 6012 | mr03i01 | arrivée | 92060120 |  |  |  |
| 6015 | mr01i02 (Bâtiment princip. 1er) | arrivée | 92060150 |  | Aller voir le bus au parking! |  |
| 6025 | mr01b04 (Foyer sportif) | zone 43 | 92060250 |  | Aller au local! |  |
| 6060 | mr01i11 (Local du club) | arrivée | 92060600 |  | Retourner au parking! |  |
| 6080 | mr01b04 (Foyer sportif) | parler au perso 19 | 92060800 |  | Courir à la porte principale! |  |
| 6090 | mr01b01 (Porte principale) | zone 38 | 92060900 |  | Retourner au local! |  |
| 6100 | mr01i11 (Local du club) | parler au perso 15 | 92061000 |  | Se rendre au bureau du principal! |  |
| 6110 | mr01i03 | parler au perso 13 | 92061100 |  | Aller au restaurant des arcades! |  |
| 6120 | mr02i05 | arrivée | 92061200 |  |  |  |
| 6130 | mr02b09 | arrivée | 92061300 |  | Aller voir M. Sweet à la rivière! |  |
| 6137 | mr02i05 | arrivée | 92061370 |  |  |  |
| 6140 | mr02b03 | parler au perso 264 | 92061400 |  | Courir à la tour! |  |
| 6150 | mr02b02 | arrivée | 92061500 |  | Se préparer et aller sur le terrain! | 50 Hommes en noir |
| 6155 | mr02b02 | parler au perso | 92061500 |  | Se préparer et aller sur le terrain! | 50 Hommes en noir |
| 6160 | mr01b01 (Porte principale) | parler au perso 261 | 92061600 |  |  |  |
| 6190 | mr01i11 (Local du club) | arrivée | 92061900 |  | Aller à la gare! |  |
| 6210 | mr03b01 | arrivée | 92062100 |  | Entrer dans la Royal Academy! |  |
| 6225 | mr03i01 | zone 64 | 92062250 |  |  |  |
| 6226 | mr03i02 | arrivée | 92062260 |  |  | 6 Royal Academy |
| 6230 | mr03i01 | arrivée | 92062300 |  |  |  |
| 9040–9160 | mr02b03 | parler au perso 211 | 97000006 |  |  | 43 Inazuma KFT |
| 9040–9160 | mr02b03 | parler au perso 229 | 97000007 |  |  | 44 Umbrella |
| 9040–9160 | mr02b12 | parler au perso 247 | 97000008 |  |  | 45 Street Sally's |
| 9040–9160 | mr02i10 | parler au perso 262 | 97000009 |  |  | 46 Ancien Inazuma |
| 9190 | mr01i29 | arrivée | 97000013 |  |  |  |
| 10130– | mr01i03 | parler au perso 1103 | 97000016 |  |  |  |

## Chapitre 7

| StoryFlag | Carte(s) | Déclencheur | Scène | Ensuite | Objectif affiché | Matchs lancés |
|---|---|---|---|---|---|---|
| — | mr01i12 | parler au perso 315 | 10040001 |  |  |  |
| — | mr01i19 | parler au perso 455 | 10040002 |  |  |  |
| — | mr01i26 | parler au perso 471 | 10040003 |  |  |  |
| — | mr01i13 | parler au perso 562 | 10040004 |  |  |  |
| — | mr01i21 | parler au perso 607 | 10040005 |  |  |  |
| — | mr01i24 | parler au perso 635 | 10040006 |  |  |  |
| — | mr01i14 | parler au perso 724 | 10040007 |  |  |  |
| — | mr01i04 | parler au perso 4 | 10050001 |  |  |  |
| — | mr02i13 | parler au perso 8 | 10050004 |  |  |  |
| — | mr01i15 | parler au perso 9 | 10050005 |  |  |  |
| — | mr02i07 | parler au perso 11 | 10050006 |  |  |  |
| — | mr02i06 | parler au perso 12 | 10050007 |  |  |  |
| — | ? | 4133 | 92070100 |  | Aller au local! |  |
| — | ? | parler au perso 1093 | 93800001 |  |  |  |
| — | mr02i04 | parler au perso 1096 | 97000010 |  |  |  |
| — | mr01i01 (Bâtiment princip. rdc) | parler au perso 10 | 97000011 |  |  |  |
| — | mr02b02 | parler au perso 10 | 97000012 |  |  |  |
| — | ? | zone 110 | 97000014 |  |  |  |
| 2037– | mr01i11 (Local du club) | parler au perso 14 | 97000001 |  |  |  |
| 2040– | mr01b04 (Foyer sportif) | parler au perso 1105 | 97000015 |  |  |  |
| 3000– | mr01i11 (Local du club) | parler au perso 15 | 97000003 |  |  |  |
| 4000– | mr01i11 (Local du club) | parler au perso 13 | 97000002 |  |  |  |
| 7010 | mr01i02 (Bâtiment princip. 1er) | arrivée | 92070100 |  | Aller au local! |  |
| 7020 | mr01i11 (Local du club) | arrivée | 92070200 |  | Aller s'entraîner sur le terrain! |  |
| 7030 | mr01b01 (Porte principale) | parler au perso 1756 | 92070300 |  | Trouver M. Sweet! |  |
| 7040 | mr02b03 | arrivée | 92070400 |  | Trouver les anciens! |  |
| 7050 | mr02b02 | arrivée | 92070501 |  |  |  |
| 7050 | mr02b02 | zone 7 | 92070502 |  | Retourner voir M. Sweet! | 20 Club de sumo |
| 7050 | mr02b07 | arrivée | 92070511 |  | Retourner voir M. Sweet! | 20 Club de sumo |
| 7050 | mr02b09 | arrivée | 92070521 |  |  |  |
| 7050 | mr02i07 | arrivée | 92070522 |  |  |  |
| 7050 | mr02b09 | arrivée | 92070523 |  | Retourner voir M. Sweet! |  |
| 7100 | mr02b03 | parler au perso 264 | 92071000 |  | Aller chercher les gants chez Mark! |  |
| 7110 | mr02i12 (Maison de Mark) | arrivée | 92071100 |  | Aller au magasin de sport! |  |
| 7120 | mr02i07 | parler au perso 271 | 92071200 |  | Aller au hangar secret! |  |
| 7130 | mr02i10 | arrivée | 92071300 |  | Récupérer le manuscrit! | 20 Club de sumo, 51 Ninjas de Shuriken |
| 7140 | mr02i10 | parler au perso 121 | 92071400 |  | Récupérer le manuscrit! | 51 Ninjas de Shuriken |
| 7180 | mr02i10 | arrivée | 92071800 |  |  |  |
| 7190 | mr01i02 (Bâtiment princip. 1er) | arrivée | 92071900 |  |  |  |
| 7200 | mr01b52 | arrivée | 92072000 |  | Aller au hangar secret! |  |
| 7210 | mr02i10 | arrivée | 92072100 |  |  | 14 Ancien Inazuma |
| 7220 | mr02i10 | arrivée | 92072200 |  |  |  |
| 7225 | mr02i10 | parler au perso 271 | 92072250 |  |  | 46 Ancien Inazuma |
| 7230 | mr01i11 (Local du club) | arrivée | 92072300 |  | Aller à la gare! |  |
| 7240 | mr01i11 (Local du club) | arrivée | 92072400 |  |  |  |
| 9040–9160 | mr02b03 | parler au perso 211 | 97000006 |  |  | 43 Inazuma KFT |
| 9040–9160 | mr02b03 | parler au perso 229 | 97000007 |  |  | 44 Umbrella |
| 9040–9160 | mr02b12 | parler au perso 247 | 97000008 |  |  | 45 Street Sally's |
| 9040–9160 | mr02i10 | parler au perso 262 | 97000009 |  |  | 46 Ancien Inazuma |
| 9190 | mr01i29 | arrivée | 97000013 |  |  |  |
| 10130– | mr01i03 | parler au perso 1103 | 97000016 |  |  |  |

## Chapitre 8

| StoryFlag | Carte(s) | Déclencheur | Scène | Ensuite | Objectif affiché | Matchs lancés |
|---|---|---|---|---|---|---|
| — | mr01i12 | parler au perso 315 | 10040001 |  |  |  |
| — | mr01i19 | parler au perso 455 | 10040002 |  |  |  |
| — | mr01i26 | parler au perso 471 | 10040003 |  |  |  |
| — | mr01i13 | parler au perso 562 | 10040004 |  |  |  |
| — | mr01i21 | parler au perso 607 | 10040005 |  |  |  |
| — | mr01i24 | parler au perso 635 | 10040006 |  |  |  |
| — | mr01i14 | parler au perso 724 | 10040007 |  |  |  |
| — | mr01i04 | parler au perso 4 | 10050001 |  |  |  |
| — | mr02i13 | parler au perso 8 | 10050004 |  |  |  |
| — | mr01i15 | parler au perso 9 | 10050005 |  |  |  |
| — | mr02i07 | parler au perso 11 | 10050006 |  |  |  |
| — | mr02i06 | parler au perso 12 | 10050007 |  |  |  |
| — | ? | 4133 | 92080100 |  | Aller au local! |  |
| — | ? | parler au perso 1093 | 93800001 |  |  |  |
| — | mr02i04 | parler au perso 1096 | 97000010 |  |  |  |
| — | mr01i01 (Bâtiment princip. rdc) | parler au perso 10 | 97000011 |  |  |  |
| — | mr02b02 | parler au perso 10 | 97000012 |  |  |  |
| — | ? | zone 110 | 97000014 |  |  |  |
| 2037– | mr01i11 (Local du club) | parler au perso 14 | 97000001 |  |  |  |
| 2040– | mr01b04 (Foyer sportif) | parler au perso 1105 | 97000015 |  |  |  |
| 3000– | mr01i11 (Local du club) | parler au perso 15 | 97000003 |  |  |  |
| 4000– | mr01i11 (Local du club) | parler au perso 13 | 97000002 |  |  |  |
| 8000 | mr01i02 (Bâtiment princip. 1er) | arrivée | 92080100 |  | Aller au local! |  |
| 8010 | mr01i11 (Local du club) | arrivée | 92080200 |  | Aller sur le terrain. |  |
| 8020 | mr01b52 | arrivée | 92080300 |  | Aller au bureau de Nelly! |  |
| 8030–8030 | mr01i03 | zone 35 | 92080400 |  | Aller à la tour! |  |
| 8040–8040 | mr02b02 | zone 7 | 92080500 |  | Aller au bureau de Nelly! |  |
| 8041 | mr02b13 | arrivée | 92080510 |  |  |  |
| 8042 | mr02b02 | arrivée | 92080500 |  | Aller au bureau de Nelly! |  |
| 8043 | mr02b13 | arrivée | 92080510 |  |  |  |
| 8050 | mr02b02 | arrivée | 92080500 |  | Aller au bureau de Nelly! |  |
| 8051–8051 | mr01i03 | zone 35 | 92080600 |  | Attraper le voleur! |  |
| 8052 | mr01i02 (Bâtiment princip. 1er) | arrivée | 92080610 |  |  |  |
| 8053 | mr01i01 (Bâtiment princip. rdc) | arrivée | 92080610 |  |  |  |
| 8054 | mr01b52 | arrivée | 92080610 |  |  |  |
| 8054–8055 | mr01b06 | arrivée | 92080610 | 8055 |  |  |
| 8056 | mr01i16 | arrivée | 92080610 |  |  |  |
| 8080 | mr01i17 | arrivée | 92080800 |  | Aller au local! |  |
| 8090 | mr01i11 (Local du club) | arrivée | 92081000 |  |  |  |
| 8100 | mr03i01 | arrivée | 92081010 |  |  |  |
| 8101 | mr01i11 (Local du club) | arrivée | 92081020 |  | Aller au hangar secret! |  |
| 8105 | mr02i10 | arrivée | 92081100 |  | Rentrer à la maison! |  |
| 8110 | mr02i12 (Maison de Mark) | arrivée | 92081200 |  |  |  |
| 8111 | mr02b05 | arrivée | 92081210 |  | Trouver la porte secrète! |  |
| 8120 | mr01i11 (Local du club) | arrivée | 92081300 |  | S'entraîner sur le terrain! |  |
| 8130 | mr01b52 | zone | 92081400 |  |  |  |
| 8135 | mr01i11 (Local du club) | arrivée | 92081450 |  | Aller à l'hôpital! |  |
| 8140 | mr01i27 | arrivée | 92081500 |  |  |  |
| 8141 | mr02i10 | arrivée | 92081510 |  |  | 25 Club de rugby |
| 8142 | mr02i10 | arrivée | 92081520 |  | S'entraîner au hangar secret! |  |
| 8143 | mr02i10 | parler au perso 261 | 92081530 |  |  |  |
| 8150 | mr01i11 (Local du club) | arrivée | 92081600 |  | Aller à la gare! |  |
| 8170 | mr01b52 | arrivée | 92081800 |  |  |  |
| 8180 | mr04i06 | arrivée | 92081900 |  |  |  |
| 9040–9160 | mr02b03 | parler au perso 211 | 97000006 |  |  | 43 Inazuma KFT |
| 9040–9160 | mr02b03 | parler au perso 229 | 97000007 |  |  | 44 Umbrella |
| 9040–9160 | mr02b12 | parler au perso 247 | 97000008 |  |  | 45 Street Sally's |
| 9040–9160 | mr02i10 | parler au perso 262 | 97000009 |  |  | 46 Ancien Inazuma |
| 9190 | mr01i29 | arrivée | 97000013 |  |  |  |
| 10130– | mr01i03 | parler au perso 1103 | 97000016 |  |  |  |

## Chapitre 9

| StoryFlag | Carte(s) | Déclencheur | Scène | Ensuite | Objectif affiché | Matchs lancés |
|---|---|---|---|---|---|---|
| — | mr01i12 | parler au perso 315 | 10040001 |  |  |  |
| — | mr01i19 | parler au perso 455 | 10040002 |  |  |  |
| — | mr01i26 | parler au perso 471 | 10040003 |  |  |  |
| — | mr01i13 | parler au perso 562 | 10040004 |  |  |  |
| — | mr01i21 | parler au perso 607 | 10040005 |  |  |  |
| — | mr01i24 | parler au perso 635 | 10040006 |  |  |  |
| — | mr01i14 | parler au perso 724 | 10040007 |  |  |  |
| — | mr01i04 | parler au perso 4 | 10050001 |  |  |  |
| — | mr02i13 | parler au perso 8 | 10050004 |  |  |  |
| — | mr01i15 | parler au perso 9 | 10050005 |  |  |  |
| — | mr02i07 | parler au perso 11 | 10050006 |  |  |  |
| — | mr02i06 | parler au perso 12 | 10050007 |  |  |  |
| — | ? | 4133 | 92090050 | 9005 |  |  |
| — | ? | parler au perso 1093 | 93800001 |  |  |  |
| — | mr02i04 | parler au perso 1096 | 97000010 |  |  |  |
| — | mr01i01 (Bâtiment princip. rdc) | parler au perso 10 | 97000011 |  |  |  |
| — | mr02b02 | parler au perso 10 | 97000012 |  |  |  |
| — | ? | zone 110 | 97000014 |  |  |  |
| 2037– | mr01i11 (Local du club) | parler au perso 14 | 97000001 |  |  |  |
| 2040– | mr01b04 (Foyer sportif) | parler au perso 1105 | 97000015 |  |  |  |
| 3000– | mr01i11 (Local du club) | parler au perso 15 | 97000003 |  |  |  |
| 4000– | mr01i11 (Local du club) | parler au perso 13 | 97000002 |  |  |  |
| 9005 | mr01i03 | arrivée | 92090050 |  |  |  |
| 9010 | mr01i03 | arrivée | 92090100 |  | S'entraîner au terrain! |  |
| 9020 | mr01b52 | zone | 92090200 |  |  | 20 Club de sumo |
| 9030 | mr01b52 | arrivée | 92090300 |  |  |  |
| 9040 | mr01i08 | arrivée | 92090400 |  | Aller au centre Inabikari! |  |
| 9040–9160 | mr02b03 | parler au perso 211 | 97000006 |  |  | 43 Inazuma KFT |
| 9040–9160 | mr02b03 | parler au perso 229 | 97000007 |  |  | 44 Umbrella |
| 9040–9160 | mr02b12 | parler au perso 247 | 97000008 |  |  | 45 Street Sally's |
| 9040–9160 | mr02i10 | parler au perso 262 | 97000009 |  |  | 46 Ancien Inazuma |
| 9050 | mr01i08 | arrivée | 92090500 |  |  |  |
| 9060 | mr05d04 | arrivée | 92090600 |  |  |  |
| 9065 | mr01b52 | arrivée | 65542 | 9070 |  |  |
| 9070 | mr02b13, mr02b92 (Etage de la tour) | arrivée | 92090700 |  |  |  |
| 9080 | mr02b02, mr02b91 (Tour) | arrivée | 92090800 |  | Aller au local! |  |
| 9090 | mr01i11 (Local du club) | arrivée | 92090900 |  | Aller au club de journalisme! |  |
| 9100 | mr01i24 | parler au perso 2 | 92091000 | 9101 |  |  |
| 9101 | mr01b52 | arrivée | 92091010 |  |  |  |
| 9102 | mr01i24 | arrivée | 92091015 |  | Aller à la bibliothèque! |  |
| 9110 | mr01i01 (Bâtiment princip. rdc) | parler au perso 5 | 92091100 |  | Aller à la rivière! |  |
| 9120 | mr02b03 | arrivée | 92091200 |  | Aller au terrain de foot! |  |
| 9130 | mr01b52 | arrivée | 92091300 |  |  | 20 Club de sumo |
| 9140 | mr01b52 | arrivée | 92091400 |  |  | 20 Club de sumo |
| 9150 | mr01b52 | arrivée | 92091500 |  |  |  |
| 9160 | mr01i02 (Bâtiment princip. 1er) | arrivée | 92091600 |  | Aller parler à Silvia une fois prêts! |  |
| 9165 | mr01i11 (Local du club) | parler au perso 15 | 92091650 |  |  |  |
| 9170 | mr01b04 (Foyer sportif) | arrivée | 92091700 |  |  |  |
| 9180 | mr01i11 (Local du club) | arrivée | 92091800 |  |  |  |
| 9185 | mr01b04 (Foyer sportif) | arrivée | 92091850 |  | Aller à la gare! |  |
| 9190 | mr01i29 | arrivée | 97000013 |  |  |  |
| 9200 | mr02b92 (Etage de la tour) | arrivée | 92092000 |  |  |  |
| 9205 | mr01i11 (Local du club) | arrivée | 92092050 |  |  |  |
| 9210 | mr04i06 | arrivée | 92092100 |  |  |  |
| 10130– | mr01i03 | parler au perso 1103 | 97000016 |  |  |  |

## Chapitre 10

| StoryFlag | Carte(s) | Déclencheur | Scène | Ensuite | Objectif affiché | Matchs lancés |
|---|---|---|---|---|---|---|
| — | mr01i12 | parler au perso 315 | 10040001 |  |  |  |
| — | mr01i19 | parler au perso 455 | 10040002 |  |  |  |
| — | mr01i26 | parler au perso 471 | 10040003 |  |  |  |
| — | mr01i13 | parler au perso 562 | 10040004 |  |  |  |
| — | mr01i21 | parler au perso 607 | 10040005 |  |  |  |
| — | mr01i24 | parler au perso 635 | 10040006 |  |  |  |
| — | mr01i14 | parler au perso 724 | 10040007 |  |  |  |
| — | mr01i04 | parler au perso 4 | 10050001 |  |  |  |
| — | mr02i13 | parler au perso 8 | 10050004 |  |  |  |
| — | mr01i15 | parler au perso 9 | 10050005 |  |  |  |
| — | mr02i07 | parler au perso 11 | 10050006 |  |  |  |
| — | mr02i06 | parler au perso 12 | 10050007 |  |  |  |
| — | ? | 4133 | 92100100 |  |  |  |
| — | ? | 4133 | 92104200 |  | Voici la bataille finale! |  |
| — | ? | parler au perso 1093 | 93800001 |  |  |  |
| — | mr02i04 | parler au perso 1096 | 97000010 |  |  |  |
| — | mr01i01 (Bâtiment princip. rdc) | parler au perso 10 | 97000011 |  |  |  |
| — | mr02b02 | parler au perso 10 | 97000012 |  |  |  |
| — | ? | zone 110 | 97000014 |  |  |  |
| 2037– | mr01i11 (Local du club) | parler au perso 14 | 97000001 |  |  |  |
| 2040– | mr01b04 (Foyer sportif) | parler au perso 1105 | 97000015 |  |  |  |
| 3000– | mr01i11 (Local du club) | parler au perso 15 | 97000003 |  |  |  |
| 4000– | mr01i11 (Local du club) | parler au perso 13 | 97000002 |  |  |  |
| 9040–9160 | mr02b03 | parler au perso 211 | 97000006 |  |  | 43 Inazuma KFT |
| 9040–9160 | mr02b03 | parler au perso 229 | 97000007 |  |  | 44 Umbrella |
| 9040–9160 | mr02b12 | parler au perso 247 | 97000008 |  |  | 45 Street Sally's |
| 9040–9160 | mr02i10 | parler au perso 262 | 97000009 |  |  | 46 Ancien Inazuma |
| 9190 | mr01i29 | arrivée | 97000013 |  |  |  |
| 10010 | mr04i06 | arrivée | 92100100 |  |  |  |
| 10015 | mr01i11 (Local du club) | arrivée | 92100150 |  | Aller à l'hôpital! |  |
| 10020 | mr01b07 | zone 49 | 92100200 |  | Aller au chevet de Julia! |  |
| 10030 | mr01i27 | zone 51 | 92100300 |  | Aller voir dehors! |  |
| 10040 | mr01b07 | arrivée | 92100400 |  | Retrouver le directeur en haut de la tour! |  |
| 10090 | mr02b13 | parler au perso 1103 | 92100900 |  |  |  |
| 10095 | mr02b02 | arrivée | 92100950 |  |  |  |
| 10100 | mr01i02 (Bâtiment princip. 1er) | arrivée | 92101000 |  | Aller au local! |  |
| 10110 | mr01b04 (Foyer sportif) | parler au perso 15 | 92101100 |  |  | 308 ? |
| 10110 | mr01b04 (Foyer sportif) | zone 8 | 92101100 |  |  | 308 ? |
| 10120 | mr01i11 (Local du club) | arrivée | 92101200 |  | Aller à la gare! |  |
| 10130 | mr01b04 (Foyer sportif) | arrivée | 92101300 |  |  |  |
| 10130– | mr01i03 | parler au perso 1103 | 97000016 |  |  |  |
| 10140– | mr04b01 | zone 70 | 92101370 |  |  |  |
| 10140– | mr04b01 | zone 71 | 92101370 |  |  |  |
| 10140 | mr04b01 | arrivée | 92101400 |  | Aller sur le terrain de la finale! |  |
| 10150 | mr04b01 | zone 65 | 92101500 |  | Entrer dans le stade de Zeus! |  |
| 10155 | mr04i01 | arrivée | 92101550 |  | Trouver le vestiaire. |  |
| 10157 | mr04i01 | parler au perso 1757 | 92101570 |  |  |  |
| 10160 | mr04i03 | arrivée | 92101600 |  |  | 10 Zeus |
| 10190 | mr04i03 | arrivée | 92101900 |  | Fouiller l'autre vestiaire! |  |
| 10210 | mr04i01 | zone 157 | 92102100 |  | Chercher la clé du vestiaire! |  |
| 10220 | mr04i01 | zone 66 | 92102200 |  | Aller à la salle de contrôle! |  |
| 10230 | mr04i05 | arrivée | 92102300 |  |  |  |
| 10240 | mr04i01 | arrivée | 92102400 |  | Aller dans la pièce du fond! |  |
| 10250 | mr04i06 | arrivée | 92102500 |  |  | 17 Zeus |
| 10270 | mr04i06 | arrivée | 92102700 |  | Aller dans le vestiaire de Zeus! |  |
| 10280 | mr04i01 | zone 157 | 92102800 |  |  |  |
| 10290 | mr04i04 | arrivée | 92102900 |  |  |  |
| 10310 | mr02i05 | arrivée | 92103100 |  |  |  |
| 10320 | mr01i27 | arrivée | 92103200 |  |  |  |
| 10330 | mr04i02 | arrivée | 92103300 |  |  | 18 Zeus |
| 10410 | mr01b04 (Foyer sportif) | arrivée | 92104100 |  |  |  |
