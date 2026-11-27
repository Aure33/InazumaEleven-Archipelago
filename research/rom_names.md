# Noms tirés de la ROM

Fichier produit par `research/scripts/extract_rom_data.py` : **ne pas le modifier à la main**, relancer le
script. ROM : FR `YEEF` rév. 0, SHA-1 `7fd6dfbd3821b17e0f8dbbf0bcea151c659d2b52`. Seuls les noms sont ici ; les tables brutes restent dans
`research/extracted/` (ignoré par Git).

Les noms anglais officiels des objets et des équipes ne sont pas dans cette ROM (issue #31). Les joueurs
ont déjà leurs noms anglais (version européenne).

## Encodage du texte

ASCII, plus les lettres accentuées sur un octet de `0xB1` à `0xCF` (Latin-1 minuscule décalé, `÷` sauté),
plus des symboles et des restes japonais en Shift-JIS sur deux octets. Détail dans
`research/scripts/rom_text.py`.

| Octet | Lettre | Vue dans le jeu |
|---|---|---|
| `0xB1` | à | oui |
| `0xB2` | á | déduite |
| `0xB3` | â | oui |
| `0xB4` | ã | déduite |
| `0xB5` | ä | déduite |
| `0xB6` | å | déduite |
| `0xB7` | æ | déduite |
| `0xB8` | ç | oui |
| `0xB9` | è | oui |
| `0xBA` | é | oui |
| `0xBB` | ê | oui |
| `0xBC` | ë | oui |
| `0xBD` | ì | déduite |
| `0xBE` | í | déduite |
| `0xBF` | î | oui |
| `0xC0` | ï | oui |
| `0xC1` | ð | déduite |
| `0xC2` | ñ | déduite |
| `0xC3` | ò | déduite |
| `0xC4` | ó | déduite |
| `0xC5` | ô | oui |
| `0xC6` | õ | déduite |
| `0xC7` | ö | déduite |
| `0xC8` | ø | déduite |
| `0xC9` | ù | oui |
| `0xCA` | ú | déduite |
| `0xCB` | û | oui |
| `0xCC` | ü | déduite |
| `0xCD` | ý | déduite |
| `0xCE` | þ | déduite |
| `0xCF` | ÿ | déduite |

## Formats

| Fichier | Format |
|---|---|
| `data_iz/logic/fr/item.dat` | fiches de 48 octets, n° = identifiant de l'objet ; nom sur 32 octets, catégorie à l'octet 33 |
| `data_iz/script/treasurebox.dat` | u32 nombre de cases (1024) + 12 octets, puis cases de 16 octets : 4 × (u16 objet, u16 quantité). Le coffre n° n lit la case n − 1 |
| `data_iz/script/mrXXyYYobj.dat` | u32 nombre + 12 octets, puis fiches de 56 octets : octet 0 = n° dans la carte, octet 1 = type (3 = coffre), position en 3 floats à +0x10 (parfois nulle), u32 n° de coffre à +0x28 |
| `data_iz/logic/fr/games.dat` | fiches de 48 octets ; u16 n° 0 = équipe adverse ; octet haut du u16 n° 1 = niveau ? |
| `data_iz/logic/fr/team.pkh` / `team.pkb` | `.pkh` : liste de u32 (n° d'équipe) dès `0x30` ; `.pkb` : fiches de 320 octets dans le même ordre, nom sur 32 octets |
| `data_iz/logic/fr/JinmyakuData.dat` | titres : u16 type, u16 numéro, u16 longueur (paire), texte ; objectifs en fin de fichier : u8 numéro, u8 longueur, texte |
| `data_iz/logic/fr/unitbase.dat` | fiches de 96 octets, n° = identifiant du joueur ; nom complet sur 32 octets, puis nom court |

## Étapes de l'histoire (40)

Dans l'ordre du fichier. Type 2 = étape (son numéro sert aussi à l'objectif affiché avant) ; type 0 =
recrutement (numéro − 67 = fiche du joueur dans `unitbase.dat` ; vérifié sur les 7 noms).

| # | Type | Numéro | Titre (FR) | Objectif avant l'étape (FR) / joueur |
|---|---|---|---|---|
| 1 | 2 | 101 | Celia a rejoint le club! | Celia a-t-elle rejoint le club? |
| 2 | 0 | 1093 | Paul Peabody a rejoint le club! | fiche joueur 1026 : Paul Peabody |
| 3 | 2 | 105 | Match contre les enfants! | Aller à la rivière! |
| 4 | 2 | 115 | Bobby est arrivé au collège! | Rencontrer le nouvel élève! |
| 5 | 2 | 110 | Victoire sur Occulte! | Gagner un match amical! |
| 6 | 2 | 125 | Julia rencontrée à l'hôpital! | Qui est à l'hôpital? |
| 7 | 2 | 130 | Victoire sur Wild! | Gagner le premier match de qualification! |
| 8 | 2 | 140 | Découverte de la rue commerçante! | Aller dans la rue commerçante! |
| 9 | 0 | 977 | Shaun Staid a rejoint le club! | fiche joueur 910 : Shaun Staid |
| 10 | 2 | 160 | Victoire sur Street Sally's! | Faire un match près des commerces! |
| 11 | 2 | 145 | Découverte du centre Inabikari! | Il y a du nouveau au collège! |
| 12 | 2 | 170 | Tricherie d'Otaku! | Qu'est-ce que le match a donné? |
| 13 | 2 | 195 | Voyage à la Royal Academy! | Aller à la Royal Academy! |
| 14 | 2 | 205 | Notes sur les anciens récupérées! | Que contient ce cahier? |
| 15 | 0 | 818 | Jen Quibble a rejoint le club! | fiche joueur 751 : Jen Quibble |
| 16 | 2 | 155 | Victoire sur Cybertech! | Gagner le second match de qualification! |
| 17 | 2 | 120 | Découverte de l'incinérateur! | Aller voir l'incinérateur! |
| 18 | 2 | 150 | Réussite au centre Inabikari! | L'entraînement a servi? |
| 19 | 2 | 135 | Victoire sur les voyous du squat! | Aller voir le squat! |
| 20 | 2 | 165 | Découverte du café! | Aller voir le café! |
| 21 | 0 | 738 | Boe Tyer a rejoint le club! | fiche joueur 671 : Boe Tyer |
| 22 | 2 | 180 | Victoire sur Otaku! | Gagner la demi-finale des qualifications! |
| 23 | 2 | 185 | Bobby a disparu... | Où est-il passé? |
| 24 | 2 | 200 | Victoire sur la Royal Academy! | Se qualifier pour le tournoi! |
| 25 | 2 | 210 | Gants de grand-père retrouvés! | Où sont les gants de grand-père? |
| 26 | 2 | 251 | Rencontre avec le directeur à la tour! | Qui attend en haut de la tour? |
| 27 | 2 | 215 | Match contre les anciens! | Jouer contre les anciens! |
| 28 | 2 | 235 | Victoire sur Terria! | Gagner le second match du tournoi! |
| 29 | 0 | 761 | Char Shumaker a rejoint le club! | fiche joueur 694 : Char Shumaker |
| 30 | 2 | 175 | Otaku est démasqué! | Qu'est-ce qu'il y a dans ce café? |
| 31 | 0 | 924 | Scout Messenger a rejoint le club! | fiche joueur 857 : Scout Messenger |
| 32 | 2 | 190 | Visite du restaurant de nouilles! | Aller au restaurant de nouilles! |
| 33 | 2 | 220 | Victoire sur Shuriken! | Gagner le premier match du tournoi! |
| 34 | 2 | 230 | Découverte du manuscrit Eclair pulv.! | Qu'y a-t-il derrière la porte? |
| 35 | 2 | 225 | Le voleur s'est échappé! | Poursuivre le voleur! |
| 36 | 2 | 245 | Victoire sur Kirkwood! | Gagner la demi-finale du tournoi! |
| 37 | 2 | 240 | Triple défense apprise! | S'entraîner tous ensemble! |
| 38 | 2 | 250 | Promesse faite à Julia! | A quoi sert ce pendentif? |
| 39 | 0 | 1091 | Erik Eagle a rejoint le club! | fiche joueur 1024 : Erik Eagle |
| 40 | 2 | 255 | Tournoi national remporté! | Remporter le tournoi! |

Autres textes d'objectifs (conditions et recrutements) :

- 1 : Il faut %s points d'amitié.
- 2 : L'équipe doit être niveau %s.
- 3 : Il faut %s joueurs de type feu.
- 4 : Il faut %s points de motivation.
- 5 : Il faut %s joueurs de type air.
- 6 : Il faut %s joueurs de type bois.
- 7 : Il faut %s joueurs de type terre.
- 8 : C'est parti pour le recrutement!
- 9 : Jouer %s matchs en multijoueur.
- 50 : Recruter Paul Peabody!
- 51 : Recruter XXXX XXXXX!
- 52 : Recruter Shaun Staid!
- 53 : Recruter Char Shumaker!
- 54 : Recruter Boe Tyer!
- 55 : Recruter Scout Messenger!
- 56 : Recruter Jen Quibble!

## Matchs (202 fiches non vides de `games.dat`)

| Fiche | Groupe (hypothèse) | Équipe adverse | Niveau ? |
|---|---|---|---|
| 1 | histoire | 2 Royal Academy | 20 |
| 2 | histoire | 3 Occulte | 3 |
| 3 | histoire | 4 Wild | 14 |
| 4 | histoire | 5 Cybertech | 18 |
| 5 | histoire | 6 Otaku | 20 |
| 6 | histoire | 2 Royal Academy | 23 |
| 7 | histoire | 7 Shuriken | 25 |
| 8 | histoire | 8 Terria | 28 |
| 9 | histoire | 9 Kirkwood | 30 |
| 10 | histoire | 10 Zeus | 31 |
| 11 | histoire | 11 Inazuma KFT | 2 |
| 12 | histoire | 12 Umbrella | 5 |
| 13 | histoire | 13 Street Sally's | 20 |
| 14 | histoire | 14 Ancien Inazuma | 30 |
| 15 | ? (variantes de matchs d'histoire) | 2 Royal Academy | 20 |
| 16 | ? (variantes de matchs d'histoire) | 3 Occulte | 3 |
| 17 | ? (variantes de matchs d'histoire) | 10 Zeus | 31 |
| 18 | ? (variantes de matchs d'histoire) | 10 Zeus | 31 |
| 20 | mini-match scénarisé | 20 Club de sumo | 3 |
| 21 | mini-match scénarisé | 21 Médiums | 0 |
| 22 | mini-match scénarisé | 22 Supérette | 0 |
| 23 | mini-match scénarisé | 23 Club de sport | 0 |
| 24 | mini-match scénarisé | 24 Joueurs de Wild | 0 |
| 25 | mini-match scénarisé | 25 Club de rugby | 2 |
| 26 | mini-match scénarisé | 26 Voyous | 0 |
| 27 | mini-match scénarisé | 25 Club de rugby | 2 |
| 28 | mini-match scénarisé | 26 Voyous | 3 |
| 31 | mini-match scénarisé | 31 Club de football | 0 |
| 32 | mini-match scénarisé | 31 Club de football | 0 |
| 33 | mini-match scénarisé | 33 Club de football | 0 |
| 34 | revanche (après-jeu) | 3 Occulte | 9 |
| 35 | revanche (après-jeu) | 4 Wild | 15 |
| 36 | revanche (après-jeu) | 5 Cybertech | 20 |
| 37 | revanche (après-jeu) | 6 Otaku | 25 |
| 38 | revanche (après-jeu) | 53 Royal Academy | 45 |
| 39 | revanche (après-jeu) | 7 Shuriken | 30 |
| 40 | revanche (après-jeu) | 8 Terria | 35 |
| 41 | revanche (après-jeu) | 9 Kirkwood | 40 |
| 42 | revanche (après-jeu) | 42 Ultra Zeus | 80 |
| 43 | revanche (après-jeu) | 11 Inazuma KFT | 2 |
| 44 | revanche (après-jeu) | 12 Umbrella | 5 |
| 45 | revanche (après-jeu) | 13 Street Sally's | 20 |
| 46 | revanche (après-jeu) | 14 Ancien Inazuma | 40 |
| 47 | revanche (après-jeu) | 47 Hommes en noir | 6 |
| 48 | revanche (après-jeu) | 48 Chefs du squat | 18 |
| 49 | revanche (après-jeu) | 49 Joueurs d'Otaku | 23 |
| 50 | revanche (après-jeu) | 50 Hommes en noir | 27 |
| 51 | revanche (après-jeu) | 51 Ninjas de Shuriken | 31 |
| 52 | revanche (après-jeu) | 52 ? | 35 |
| 53 | revanche (après-jeu) | 10 Zeus | 50 |
| 54 | équipe spéciale (après-jeu) | 505 Best of Inazuma | 75 |
| 55 | équipe spéciale (après-jeu) | 509 Bon vieux Kirkwood | 50 |
| 56 | équipe spéciale (après-jeu) | 510 Sélection Qualif. A | 35 |
| 57 | équipe spéciale (après-jeu) | 511 Sélection FF A | 55 |
| 58 | équipe spéciale (après-jeu) | 521 Super Lunettes | 65 |
| 59 | équipe spéciale (après-jeu) | 523 Sélection Qualif. B | 40 |
| 60 | équipe spéciale (après-jeu) | 524 Sélection FF B | 60 |
| 61 | équipe spéciale (après-jeu) | 533 Chauffeurs de banc 1 | 45 |
| 62 | équipe spéciale (après-jeu) | 534 Chauffeurs de banc 2 | 50 |
| 63 | équipe spéciale (après-jeu) | 535 Chauffeurs de banc 3 | 60 |
| 64 | équipe spéciale (après-jeu) | 541 Types suspects | 75 |
| 65 | équipe spéciale (après-jeu) | 588 Battes à sable | 55 |
| 66 | équipe spéciale (après-jeu) | 589 Les Locaux | 70 |
| 67 | équipe spéciale (après-jeu) | 599 L'air de rien | 35 |
| 68 | équipe spéciale (après-jeu) | 600 Hommes des bois | 30 |
| 69 | équipe spéciale (après-jeu) | 601 Feux follets | 60 |
| 70 | équipe spéciale (après-jeu) | 602 Terre à terre | 55 |
| 71 | équipe spéciale (après-jeu) | 2 Royal Academy | 20 |
| 101 | ? | 101 Sumos maigrichons | 2 |
| 102 | ? | 102 Sumos au régime | 8 |
| 103 | ? | 103 Sumos potelés | 12 |
| 104 | ? | 104 Sumos grassouillets | 22 |
| 105 | ? | 105 Champions de sumo | 28 |
| 106 | ? | 106 Club de sumo 06 | 0 |
| 111 | ? | 111 Battes en mousse | 2 |
| 112 | ? | 112 Batteurs débutants | 8 |
| 113 | ? | 113 Batteurs suppléants | 15 |
| 114 | ? | 114 Batteurs titulaires | 22 |
| 115 | ? | 115 Rois du home-run | 26 |
| 116 | ? | 116 Batteurs 06 | 0 |
| 117 | ? | 117 Batteurs 07 | 0 |
| 118 | ? | 118 Batteurs 08 | 0 |
| 121 | ? | 121 Coureurs pantelants | 2 |
| 122 | ? | 122 Coureurs poussifs | 12 |
| 123 | ? | 123 Coureurs fringants | 18 |
| 124 | ? | 124 Tombeurs de records | 26 |
| 125 | ? | 125 Rois de la piste | 0 |
| 126 | ? | 126 Coureurs 06 | 0 |
| 127 | ? | 127 Coureurs 07 | 0 |
| 128 | ? | 128 Coureurs 08 | 0 |
| 131 | ? | 131 Tennismen frimeurs | 2 |
| 132 | ? | 132 Tennismen amateurs | 12 |
| 133 | ? | 133 Tennismen acharnés | 18 |
| 134 | ? | 134 Princes du filet | 26 |
| 135 | ? | 135 As de l'ace | 0 |
| 136 | ? | 136 Tennismen 06 | 0 |
| 137 | ? | 137 Tennismen 07 | 0 |
| 138 | ? | 138 Tennismen 08 | 0 |
| 141 | ? | 141 Cyclistes crevés | 5 |
| 142 | ? | 142 Amateurs de tricycle | 8 |
| 143 | ? | 143 Cyclotouristes | 15 |
| 144 | ? | 144 Pédaleurs en pente | 22 |
| 145 | ? | 145 Vélos en roue levée | 28 |
| 146 | ? | 146 Cyclistes 06 | 0 |
| 151 | ? | 151 Judokas pleurnichards | 5 |
| 152 | ? | 152 Ceintures jaunes | 12 |
| 153 | ? | 153 Judokas forcenés | 18 |
| 154 | ? | 154 Rois du tatami | 26 |
| 155 | ? | 155 Ceintures noires | 0 |
| 156 | ? | 156 Judokas 06 | 0 |
| 157 | ? | 157 Judokas 07 | 0 |
| 158 | ? | 158 Judokas 08 | 0 |
| 161 | ? | 161 Kendokas peureux | 2 |
| 162 | ? | 162 Kendokas maladroits | 5 |
| 163 | ? | 163 Sabreurs en bambou | 15 |
| 164 | ? | 164 Fines lames du kendo | 22 |
| 165 | ? | 165 Samouraïs du kendo | 28 |
| 166 | ? | 166 Kendokas 06 | 0 |
| 171 | ? | 171 Basketteurs nains | 2 |
| 172 | ? | 172 Basketteurs rookies | 12 |
| 173 | ? | 173 Princes du panier | 18 |
| 174 | ? | 174 Rois du dunk | 26 |
| 175 | ? | 175 Stars du basket | 0 |
| 176 | ? | 176 Basketteurs 06 | 0 |
| 177 | ? | 177 Basketteurs 07 | 0 |
| 178 | ? | 178 Basketteurs 08 | 0 |
| 181 | ? | 181 Enclumes du bassin | 5 |
| 182 | ? | 182 Pierres du bassin | 12 |
| 183 | ? | 183 Rois du petit bassin | 18 |
| 184 | ? | 184 Crawleurs invétérés | 26 |
| 185 | ? | 185 Poissons volants | 0 |
| 186 | ? | 186 Nageurs 06 | 0 |
| 191 | ? | 191 Dessinateurs ratés | 2 |
| 192 | ? | 192 Barbouilleurs | 8 |
| 193 | ? | 193 Caricaturistes | 15 |
| 194 | ? | 194 Bons dessinateurs | 22 |
| 195 | ? | 195 Mangakas à la mode | 26 |
| 196 | ? | 196 Mangakas 06 | 0 |
| 201 | ? | 201 Nuls au go | 5 |
| 202 | ? | 202 Débutants au go | 8 |
| 203 | ? | 203 Amateurs de go | 15 |
| 204 | ? | 204 Joueurs de go | 22 |
| 205 | ? | 205 Champions de go | 28 |
| 206 | ? | 206 Joueurs de go 06 | 0 |
| 211 | ? | 211 Pigistes somnolents | 5 |
| 212 | ? | 212 Apprentis reporters | 12 |
| 213 | ? | 213 Journalistes | 18 |
| 214 | ? | 214 Editorialistes | 22 |
| 215 | ? | 215 Rédacteurs en chef | 28 |
| 216 | ? | 216 Journalistes 06 | 0 |
| 221 | ? | 221 Rugbymen incapables | 2 |
| 222 | ? | 222 Rugbymen médiocres | 8 |
| 223 | ? | 223 Rois de la mêlée | 15 |
| 224 | ? | 224 Marqueurs d'essais | 22 |
| 225 | ? | 225 Seigneurs de l'ovalie | 28 |
| 226 | ? | 226 Rugbymen 06 | 0 |
| 227 | ? | 227 Rugbymen 07 | 0 |
| 228 | ? | 228 Rugbymen 08 | 0 |
| 231 | ? | 231 Mauvais supporters | 2 |
| 232 | ? | 232 Fans défaitistes | 8 |
| 233 | ? | 233 Supporters actifs | 15 |
| 234 | ? | 234 Fans dévoués | 18 |
| 235 | ? | 235 Fans indéfectibles | 28 |
| 236 | ? | 236 Supporters 06 | 0 |
| 237 | ? | 237 Supporters 07 | 0 |
| 238 | ? | 238 Supporters 08 | 0 |
| 241 | ? | 241 Cancres rêveurs | 2 |
| 242 | ? | 242 Cancres capricieux | 8 |
| 243 | ? | 243 Cancres joyeux | 15 |
| 244 | ? | 244 Cancres dragueurs | 22 |
| 245 | ? | 245 Cancres populaires | 0 |
| 246 | ? | 246 Cancres 06 | 0 |
| 251 | ? | 251 Flèches d'Inabikari | 0 |
| 252 | ? | 252 Mur d'Inabikari | 0 |
| 253 | ? | 253 Lances d'Inabikari | 0 |
| 254 | ? | 254 Canons d'Inabikari | 0 |
| 255 | ? | 255 Bombes d'Inabikari | 0 |
| 256 | ? | 256 Fusées d'Inabikari | 0 |
| 257 | ? | 257 Jets d'Inabikari | 0 |
| 258 | ? | 258 Tanks d'Inabikari | 0 |
| 271 | ? | 271 Apprentis d'Inabikari | 0 |
| 272 | ? | 272 Novices d'Inabikari | 0 |
| 273 | ? | 273 Gamins d'Inabikari | 0 |
| 274 | ? | 274 Jeunes d'Inabikari | 0 |
| 275 | ? | 275 Espoirs d'Inabikari | 0 |
| 276 | ? | 276 Brutes d'Inabikari | 0 |
| 277 | ? | 277 Ombres d'Inabikari | 0 |
| 278 | ? | 278 Braves d'Inabikari | 0 |
| 279 | ? | 279 Rois d'Inabikari | 0 |
| 280 | ? | 280 Démons d'Inabikari | 0 |
| 300 | ? | 25 Club de rugby | 2 |
| 501 | ? | 3 Occulte | 1 |
| 502 | ? | 3 Occulte | 1 |
| 503 | ? | 4 Wild | 5 |
| 504 | ? | 4 Wild | 13 |
| 505 | ? | 505 Best of Inazuma | 0 |
| 506 | ? | 505 Best of Inazuma | 0 |
| 507 | ? | 25 Club de rugby | 2 |
| 508 | ? | 36 ? | 0 |
| 509 | ? | 36 ? | 1 |
| 510 | ? | 102 Sumos au régime | 99 |
| 511 | ? | 4 Wild | 50 |

## Équipes (175)

| N° | Nom (FR) |
|---|---|
| 1 | Raimon |
| 2 | Royal Academy |
| 3 | Occulte |
| 4 | Wild |
| 5 | Cybertech |
| 6 | Otaku |
| 7 | Shuriken |
| 8 | Terria |
| 9 | Kirkwood |
| 10 | Zeus |
| 11 | Inazuma KFT |
| 12 | Umbrella |
| 13 | Street Sally's |
| 14 | Ancien Inazuma |
| 20 | Club de sumo |
| 21 | Médiums |
| 22 | Supérette |
| 23 | Club de sport |
| 24 | Joueurs de Wild |
| 25 | Club de rugby |
| 26 | Voyous |
| 31 | Club de football |
| 32 | Club de football |
| 33 | Club de football |
| 38 | R. Academy （amical） |
| 39 | Ancien Inazuma |
| 42 | Ultra Zeus |
| 47 | Hommes en noir |
| 48 | Chefs du squat |
| 49 | Joueurs d'Otaku |
| 50 | Hommes en noir |
| 51 | Ninjas de Shuriken |
| 53 | Royal Academy |
| 101 | Sumos maigrichons |
| 102 | Sumos au régime |
| 103 | Sumos potelés |
| 104 | Sumos grassouillets |
| 105 | Champions de sumo |
| 106 | Club de sumo 06 |
| 111 | Battes en mousse |
| 112 | Batteurs débutants |
| 113 | Batteurs suppléants |
| 114 | Batteurs titulaires |
| 115 | Rois du home-run |
| 116 | Batteurs 06 |
| 117 | Batteurs 07 |
| 118 | Batteurs 08 |
| 121 | Coureurs pantelants |
| 122 | Coureurs poussifs |
| 123 | Coureurs fringants |
| 124 | Tombeurs de records |
| 125 | Rois de la piste |
| 126 | Coureurs 06 |
| 127 | Coureurs 07 |
| 128 | Coureurs 08 |
| 131 | Tennismen frimeurs |
| 132 | Tennismen amateurs |
| 133 | Tennismen acharnés |
| 134 | Princes du filet |
| 135 | As de l'ace |
| 136 | Tennismen 06 |
| 137 | Tennismen 07 |
| 138 | Tennismen 08 |
| 141 | Cyclistes crevés |
| 142 | Amateurs de tricycle |
| 143 | Cyclotouristes |
| 144 | Pédaleurs en pente |
| 145 | Vélos en roue levée |
| 146 | Cyclistes 06 |
| 151 | Judokas pleurnichards |
| 152 | Ceintures jaunes |
| 153 | Judokas forcenés |
| 154 | Rois du tatami |
| 155 | Ceintures noires |
| 156 | Judokas 06 |
| 157 | Judokas 07 |
| 158 | Judokas 08 |
| 161 | Kendokas peureux |
| 162 | Kendokas maladroits |
| 163 | Sabreurs en bambou |
| 164 | Fines lames du kendo |
| 165 | Samouraïs du kendo |
| 166 | Kendokas 06 |
| 171 | Basketteurs nains |
| 172 | Basketteurs rookies |
| 173 | Princes du panier |
| 174 | Rois du dunk |
| 175 | Stars du basket |
| 176 | Basketteurs 06 |
| 177 | Basketteurs 07 |
| 178 | Basketteurs 08 |
| 181 | Enclumes du bassin |
| 182 | Pierres du bassin |
| 183 | Rois du petit bassin |
| 184 | Crawleurs invétérés |
| 185 | Poissons volants |
| 186 | Nageurs 06 |
| 191 | Dessinateurs ratés |
| 192 | Barbouilleurs |
| 193 | Caricaturistes |
| 194 | Bons dessinateurs |
| 195 | Mangakas à la mode |
| 196 | Mangakas 06 |
| 201 | Nuls au go |
| 202 | Débutants au go |
| 203 | Amateurs de go |
| 204 | Joueurs de go |
| 205 | Champions de go |
| 206 | Joueurs de go 06 |
| 211 | Pigistes somnolents |
| 212 | Apprentis reporters |
| 213 | Journalistes |
| 214 | Editorialistes |
| 215 | Rédacteurs en chef |
| 216 | Journalistes 06 |
| 221 | Rugbymen incapables |
| 222 | Rugbymen médiocres |
| 223 | Rois de la mêlée |
| 224 | Marqueurs d'essais |
| 225 | Seigneurs de l'ovalie |
| 226 | Rugbymen 06 |
| 227 | Rugbymen 07 |
| 228 | Rugbymen 08 |
| 231 | Mauvais supporters |
| 232 | Fans défaitistes |
| 233 | Supporters actifs |
| 234 | Fans dévoués |
| 235 | Fans indéfectibles |
| 236 | Supporters 06 |
| 237 | Supporters 07 |
| 238 | Supporters 08 |
| 241 | Cancres rêveurs |
| 242 | Cancres capricieux |
| 243 | Cancres joyeux |
| 244 | Cancres dragueurs |
| 245 | Cancres populaires |
| 246 | Cancres 06 |
| 251 | Flèches d'Inabikari |
| 252 | Mur d'Inabikari |
| 253 | Lances d'Inabikari |
| 254 | Canons d'Inabikari |
| 255 | Bombes d'Inabikari |
| 256 | Fusées d'Inabikari |
| 257 | Jets d'Inabikari |
| 258 | Tanks d'Inabikari |
| 259 | Equipe Layton |
| 260 | Equipe Layton |
| 271 | Apprentis d'Inabikari |
| 272 | Novices d'Inabikari |
| 273 | Gamins d'Inabikari |
| 274 | Jeunes d'Inabikari |
| 275 | Espoirs d'Inabikari |
| 276 | Brutes d'Inabikari |
| 277 | Ombres d'Inabikari |
| 278 | Braves d'Inabikari |
| 279 | Rois d'Inabikari |
| 280 | Démons d'Inabikari |
| 505 | Best of Inazuma |
| 509 | Bon vieux Kirkwood |
| 510 | Sélection Qualif. A |
| 511 | Sélection FF A |
| 521 | Super Lunettes |
| 523 | Sélection Qualif. B |
| 524 | Sélection FF B |
| 533 | Chauffeurs de banc 1 |
| 534 | Chauffeurs de banc 2 |
| 535 | Chauffeurs de banc 3 |
| 541 | Types suspects |
| 588 | Battes à sable |
| 589 | Les Locaux |
| 599 | L'air de rien |
| 600 | Hommes des bois |
| 601 | Feux follets |
| 602 | Terre à terre |
| 999 | Raimon |

## Coffres (142)

Coffres placés par les cartes (`mrXXyYYobj.dat`, fiche de type 3) et contenu lu dans `treasurebox.dat`. Les
142 numéros placés sur les cartes sont exactement les 142 coffres non vides ; les autres
cases ne servent pas. Les numéros vont par blocs de 10 par carte. Noms des cartes : noms japonais de
développement (`SCRIPTINFOMAP.TXT`), quand ils existent.

| Coffre | Carte(s) | Nom de la carte (JP, dév.) | Objet | Nom (FR) | Catégorie | Quantité |
|---|---|---|---|---|---|---|
| 1 | mr01b01, mr01b51, mr01b52 | ? | 1 | Eau minérale | soin (boisson) | 1 |
| 2 | mr01b01, mr01b51, mr01b52 | ? | 16 | Boulette de riz | soin (nourriture) | 1 |
| 3 | mr01b01, mr01b51, mr01b52 | ? | 12 | Barre énergétique | soin (nourriture) | 1 |
| 5 | mr01b01, mr01b51, mr01b52 | ? | 3 | Cocktail vitaminé | soin (boisson) | 1 |
| 6 | mr01b01, mr01b51, mr01b52 | ? | 245 | Bracelet de combattant | bracelet | 1 |
| 11 | mr01b02 | ? | 9 | Lait | soin (boisson) | 1 |
| 12 | mr01b02 | ? | 11 | Barre de céréales | soin (nourriture) | 1 |
| 13 | mr01b02 | ? | 171 | Crampons de jouvence | crampons | 1 |
| 14 | mr01b02 | ? | 21 | Brochette | soin (nourriture, gros) | 1 |
| 15 | mr01b02 | ? | 174 | Crampons de spécialiste | crampons | 1 |
| 21 | mr01b03 | ? | 9 | Lait | soin (boisson) | 1 |
| 22 | mr01b03 | ? | 127 | Maillot de ténacité | maillot | 1 |
| 23 | mr01b03 | ? | 12 | Barre énergétique | soin (nourriture) | 1 |
| 24 | mr01b03 | ? | 242 | Bracelet robuste | bracelet | 1 |
| 25 | mr01b03 | ? | 377 | Batte toute-puissante | manuel de technique | 1 |
| 31 | mr01b04 | ? | 9 | Lait | soin (boisson) | 1 |
| 32 | mr01b04 | ? | 251 | Bracelet de jouvence | bracelet | 1 |
| 33 | mr01b04 | ? | 2 | Boisson de sport | soin (boisson) | 1 |
| 34 | mr01b04 | ? | 12 | Barre énergétique | soin (nourriture) | 1 |
| 35 | mr01b04 | ? | 401 | Tornades | manuel de technique | 1 |
| 41 | mr01b05 | ? | 11 | Barre de céréales | soin (nourriture) | 1 |
| 42 | mr01b05 | ? | 1 | Eau minérale | soin (boisson) | 1 |
| 43 | mr01b05 | ? | 68 | Clé du club de base-ball | objet clé | 1 |
| 44 | mr01b05 | ? | 13 | Super tablette | soin (nourriture) | 1 |
| 45 | mr01b05 | ? | 249 | Bracelet sacré | bracelet | 1 |
| 51 | mr01b06 | ? | 69 | Clé du club de tennis | objet clé | 1 |
| 52 | mr01b06 | ? | 12 | Barre énergétique | soin (nourriture) | 1 |
| 53 | mr01b06 | ? | 464 | Pointillé | formation | 1 |
| 54 | mr01b06 | ? | 335 | Scanner défense | manuel de technique | 1 |
| 55 | mr01b06 | ? | 124 | Maillot du large | maillot | 1 |
| 61 | mr01b07 | 稲妻町 病院 | 513 | 熱血ポイント | points (512 友情ポイント « points d'amitié », 513 熱血ポイント : monnaie ?) | 140 |
| 62 | mr01b07 | 稲妻町 病院 | 11 | Barre de céréales | soin (nourriture) | 1 |
| 63 | mr01b07 | 稲妻町 病院 | 292 | Détriplement | manuel de technique | 1 |
| 64 | mr01b07 | 稲妻町 病院 | 21 | Brochette | soin (nourriture, gros) | 1 |
| 71 | mr01i01 | ? | 513 | 熱血ポイント | points (512 友情ポイント « points d'amitié », 513 熱血ポイント : monnaie ?) | 60 |
| 72 | mr01i01 | ? | 13 | Super tablette | soin (nourriture) | 1 |
| 81 | mr01i02 | ? | 1 | Eau minérale | soin (boisson) | 1 |
| 82 | mr01i02 | ? | 11 | Barre de céréales | soin (nourriture) | 1 |
| 91 | mr01i03 | ? | 513 | 熱血ポイント | points (512 友情ポイント « points d'amitié », 513 熱血ポイント : monnaie ?) | 70 |
| 92 | mr01i03 | ? | 36 | Magazine de foot | document | 1 |
| 93 | mr01i03 | ? | 3 | Cocktail vitaminé | soin (boisson) | 1 |
| 94 | mr01i03 | ? | 210 | Gants Zeus | gants | 1 |
| 101 | mr01i04 | ? | 478 | Pressing | formation (0x11, autre type) | 1 |
| 111 | mr01i05 | ? | 3 | Cocktail vitaminé | soin (boisson) | 1 |
| 112 | mr01i05 | ? | 167 | Crampons de 7 lieues | crampons | 1 |
| 121 | mr01i06 | ? | 308 | Feinte de la taupe | manuel de technique | 1 |
| 131 | mr01i07 | ? | 13 | Super tablette | soin (nourriture) | 1 |
| 141 | mr01i08 | ? | 2 | Boisson de sport | soin (boisson) | 1 |
| 142 | mr01i08 | ? | 12 | Barre énergétique | soin (nourriture) | 1 |
| 151 | mr01i09 | ? | 255 | Bracelet de vivacité | bracelet | 1 |
| 161 | mr01i10 | ? | 325 | Séisme | manuel de technique | 1 |
| 181 | mr01i12 | ? | 168 | Crampons de choc | crampons | 1 |
| 182 | mr01i12 | ? | 364 | Tir comète | manuel de technique | 1 |
| 191 | mr01i13 | ? | 302 | Tatou géant | manuel de technique | 1 |
| 192 | mr01i13 | ? | 132 | Maillot de gentleman | maillot | 1 |
| 201 | mr01i14 | ? | 11 | Barre de céréales | soin (nourriture) | 1 |
| 202 | mr01i14 | ? | 220 | Gants de victoire | gants | 1 |
| 211 | mr01i15 | ? | 21 | Brochette | soin (nourriture, gros) | 1 |
| 212 | mr01i15 | ? | 513 | 熱血ポイント | points (512 友情ポイント « points d'amitié », 513 熱血ポイント : monnaie ?) | 900 |
| 221 | mr01i16 | ? | 2 | Boisson de sport | soin (boisson) | 1 |
| 222 | mr01i16 | ? | 12 | Barre énergétique | soin (nourriture) | 1 |
| 223 | mr01i16 | ? | 307 | Holo-dribble | manuel de technique | 1 |
| 231 | mr01i17 | ? | 2 | Boisson de sport | soin (boisson) | 1 |
| 232 | mr01i17 | ? | 466 | Arc et flèche | formation | 1 |
| 251 | mr01i19 | ? | 513 | 熱血ポイント | points (512 友情ポイント « points d'amitié », 513 熱血ポイント : monnaie ?) | 375 |
| 252 | mr01i19 | ? | 170 | Crampons ciel bleu | crampons | 1 |
| 253 | mr01i19 | ? | 21 | Brochette | soin (nourriture, gros) | 1 |
| 254 | mr01i19 | ? | 129 | Maillot de champion | maillot | 1 |
| 255 | mr01i19 | ? | 140 | Maillot de feu | maillot | 1 |
| 261 | mr01i20 | ? | 477 | Percée | formation (0x11, autre type) | 1 |
| 262 | mr01i20 | ? | 3 | Cocktail vitaminé | soin (boisson) | 1 |
| 271 | mr01i21, mr03b01 | ? | 121 | Maillot coup de vent | maillot | 1 |
| 272 | mr01i21 | ? | 329 | Balle factice | manuel de technique | 1 |
| 281 | mr01i22 | ? | 513 | 熱血ポイント | points (512 友情ポイント « points d'amitié », 513 熱血ポイント : monnaie ?) | 412 |
| 282 | mr01i22 | ? | 221 | Gants de passion | gants | 1 |
| 283 | mr01i22 | ? | 403 | Griffes bestiales | manuel de technique | 1 |
| 291 | mr01i23 | ? | 337 | Sosie | manuel de technique | 1 |
| 301 | mr01i24 | ? | 480 | Aile droite | formation (0x11, autre type) | 1 |
| 311 | mr01i25 | ? | 373 | Tir psychique | manuel de technique | 1 |
| 312 | mr01i25 | ? | 3 | Cocktail vitaminé | soin (boisson) | 1 |
| 321 | mr01i26 | ? | 73 | Clé du club de natation | objet clé | 1 |
| 331 | mr01i27 | 病院 ３Ｆ夕香病室 | 172 | Crampons tendance | crampons | 1 |
| 341 | mr01i28 | ? | 13 | Super tablette | soin (nourriture) | 1 |
| 351 | mr01i29 | 病院 １Ｆロビー | 3 | Cocktail vitaminé | soin (boisson) | 1 |
| 361 | mr01i30 | ? | 253 | Bracelet de victoire | bracelet | 1 |
| 362 | mr01i30 | ? | 21 | Brochette | soin (nourriture, gros) | 1 |
| 371 | mr01i31 | ? | 169 | Crampons d'Inazuma | crampons | 1 |
| 372 | mr01i31 | ? | 260 | Bracelet clinquant | bracelet | 1 |
| 373 | mr01i31 | ? | 179 | Crampons de feu | crampons | 1 |
| 381 | mr02b02, mr02b91 | 鉄塔 | 256 | Bracelet populaire | bracelet | 1 |
| 382 | mr02b02, mr02b91 | 鉄塔 | 513 | 熱血ポイント | points (512 友情ポイント « points d'amitié », 513 熱血ポイント : monnaie ?) | 480 |
| 383 | mr02b02, mr02b91 | 鉄塔 | 21 | Brochette | soin (nourriture, gros) | 1 |
| 384 | mr02b02, mr02b91 | 鉄塔 | 370 | Tir glacial | manuel de technique | 1 |
| 391 | mr02b03 | 河川敷 鉄橋側 | 1 | Eau minérale | soin (boisson) | 1 |
| 392 | mr02b03 | 河川敷 鉄橋側 | 513 | 熱血ポイント | points (512 友情ポイント « points d'amitié », 513 熱血ポイント : monnaie ?) | 65 |
| 393 | mr02b03 | 河川敷 鉄橋側 | 143 | Maillot champêtre | maillot | 1 |
| 394 | mr02b03 | 河川敷 鉄橋側 | 13 | Super tablette | soin (nourriture) | 1 |
| 395 | mr02b03 | 河川敷 鉄橋側 | 160 | Crampons Zeus | crampons | 1 |
| 401 | mr02b04 | 河川敷 イナズマオブジェ側 | 11 | Barre de céréales | soin (nourriture) | 1 |
| 402 | mr02b04 | 河川敷 イナズマオブジェ側 | 479 | Diagonale | formation (0x11, autre type) | 1 |
| 403 | mr02b04 | 河川敷 イナズマオブジェ側 | 74 | Clé du gymnase | objet clé | 1 |
| 404 | mr02b04 | 河川敷 イナズマオブジェ側 | 513 | 熱血ポイント | points (512 友情ポイント « points d'amitié », 513 熱血ポイント : monnaie ?) | 1050 |
| 405 | mr02b04 | 河川敷 イナズマオブジェ側 | 250 | Bracelet du bonheur | bracelet | 1 |
| 411 | mr02b05 | 住宅街 | 513 | 熱血ポイント | points (512 友情ポイント « points d'amitié », 513 熱血ポイント : monnaie ?) | 125 |
| 412 | mr02b05 | 住宅街 | 21 | Brochette | soin (nourriture, gros) | 1 |
| 413 | mr02b05 | 住宅街 | 12 | Barre énergétique | soin (nourriture) | 1 |
| 414 | mr02b05 | 住宅街 | 386 | Balle de terre | manuel de technique | 1 |
| 421 | mr02b07 | 駅前 | 2 | Boisson de sport | soin (boisson) | 1 |
| 422 | mr02b07 | 駅前 | 12 | Barre énergétique | soin (nourriture) | 1 |
| 423 | mr02b07 | 駅前 | 460 | Phalange | formation | 1 |
| 424 | mr02b07 | 駅前 | 366 | Tir puissance 3 | manuel de technique | 1 |
| 425 | mr02b07 | 駅前 | 469 | Phénix | formation | 1 |
| 431 | mr02b08 | 商店街 | 2 | Boisson de sport | soin (boisson) | 1 |
| 432 | mr02b08 | 商店街 | 178 | Cram. de véhémence | crampons | 1 |
| 433 | mr02b08 | 商店街 | 392 | Protecto-bulle | manuel de technique | 1 |
| 434 | mr02b08 | 商店街 | 683 | Pendentif Puiss. bronze | pendentif | 1 |
| 441 | mr02b09 | 商店街 アーケード内 | 72 | Clé du dojo | objet clé | 1 |
| 442 | mr02b09 | 商店街 アーケード内 | 12 | Barre énergétique | soin (nourriture) | 1 |
| 443 | mr02b09 | 商店街 アーケード内 | 2 | Boisson de sport | soin (boisson) | 1 |
| 444 | mr02b09 | 商店街 アーケード内 | 394 | Contre-attaque | manuel de technique | 1 |
| 451 | mr02b10 | 商店街 倉庫前 | 13 | Super tablette | soin (nourriture) | 1 |
| 461 | mr02b11 | 商店街 キャバレー前 | 21 | Brochette | soin (nourriture, gros) | 1 |
| 462 | mr02b11 | 商店街 キャバレー前 | 483 | Pointe | formation (0x11, autre type) | 1 |
| 471 | mr02b12 | 商店街 グラウンド前 | 131 | Maillot de jouvence | maillot | 1 |
| 472 | mr02b12 | 商店街 グラウンド前 | 481 | Train | formation (0x11, autre type) | 1 |
| 481 | mr02b13, mr02b92 | 鉄塔 上部 | 459 | Portes d'Eden | formation | 1 |
| 521 | mr02i04 | 商店街 プラモ屋 | 300 | Clown acrobate | manuel de technique | 1 |
| 531 | mr02i05 | 商店街 ラーメン屋 | 244 | Bracelet de force | bracelet | 1 |
| 541 | mr02i06 | 商店街 ゲームショップ | 513 | 熱血ポイント | points (512 友情ポイント « points d'amitié », 513 熱血ポイント : monnaie ?) | 750 |
| 561 | mr02i08 | 商店街 メイド喫茶 | 218 | Gants mignons | gants | 1 |
| 581 | mr02i10 | 商店街 倉庫内部 | 482 | Triangle | formation (0x11, autre type) | 1 |
| 591 | mr02i11 | 鉄塔小屋 内部 | 130 | Maillot de victoire | maillot | 1 |
| 592 | mr02i11 | 鉄塔小屋 内部 | 176 | Crampons merveilleux | crampons | 1 |
| 593 | mr02i11 | 鉄塔小屋 内部 | 180 | Crampons de bravoure | crampons | 1 |
| 594 | mr02i11 | 鉄塔小屋 内部 | 358 | Triangle de la mort | manuel de technique | 1 |
| 611 | mr03i01 | 帝国学園 内部通路 | 299 | Electrocution | manuel de technique | 1 |
| 621 | mr04b01 | ? | 259 | Bracelet sobre | bracelet | 1 |
| 622 | mr04b01 | ? | 13 | Super tablette | soin (nourriture) | 1 |
| 623 | mr04b01 | ? | 219 | Gants d'Inazuma | gants | 1 |
| 624 | mr04b01 | ? | 21 | Brochette | soin (nourriture, gros) | 1 |
| 691 | mr06b01 | ? | 334 | Scie circulaire | manuel de technique | 0 |
| 692 | mr06b01 | ? | 12 | Barre énergétique | soin (nourriture) | 0 |

## Objets clés et documents (39)

Qui donne, vérifie ou retire chaque objet, d'après les scripts (constantes seulement ; scripts de débogage
exclus) et les coffres. « Menu » = présent dans `itemsortlist.dat` (liste d'affichage du menu) : un objet
absent du menu et que rien ne donne est sans doute du contenu abandonné (à vérifier en jeu).

| N° | Nom (FR) | Menu | Donné par | Vérifié par | Retiré par |
|---|---|---|---|---|---|
| 36 | Magazine de foot | oui | coffre 92 (mr01i03) | — | — |
| 37 | Note sur Yosemite | oui | script 92070400 (ch. 7) | — | — |
| 38 | Note sur Gladstone | oui | script 92070400 (ch. 7) | — | — |
| 39 | Note sur Builder | oui | script 92070400 (ch. 7) | — | — |
| 41 | Scarabée | oui | — | — | — |
| 62 | Carte magnétique n. 1 | non | — | — | — |
| 63 | Carte magnétique n. 2 | non | — | — | — |
| 64 | Carte magnétique n. 3 | non | — | — | — |
| 65 | Carte magnétique n. 4 | non | — | — | — |
| 66 | Clé mystérieuse | oui | script 92081200 (ch. 8) | — | — |
| 67 | Clé de la salle info. | oui | script 92051400 (ch. 5) | porte mr02i08 → mr02i09 | — |
| 68 | Clé du club de base-ball | oui | coffre 43 (mr01b05) | porte mr01b04 → mr01i12 | — |
| 69 | Clé du club de tennis | oui | coffre 51 (mr01b06) | porte mr01b04 → mr01i13 | — |
| 70 | Clé du club d'athlétisme | oui | script 81000350 | porte mr01b04 → mr01i14 | — |
| 71 | Clé du club de cyclisme | oui | script 81000380 | porte mr01b04 → mr01i15 | — |
| 72 | Clé du dojo | oui | coffre 441 (mr02b09) | porte mr01b03 → mr01i20 | — |
| 73 | Clé du club de natation | oui | coffre 321 (mr01i26) | porte mr01b05 → mr01i25 | — |
| 74 | Clé du gymnase | oui | coffre 403 (mr02b04) | porte mr01b06 → mr01i19 | — |
| 75 | Clé cabane de la tour | oui | — | porte mr02b02 → mr02i11; porte mr02b91 → mr02i11 | — |
| 76 | Clé remise du gymnase | oui | — | porte mr01i19 → mr01i30 | — |
| 77 | Clé du hangar secret | non | — | — | — |
| 78 | Clé du phare | non | — | — | — |
| 81 | Carnet tactique | oui | script 92060600 (ch. 6) | — | — |
| 82 | Magazine coquin | oui | script 92030550 (ch. 3) | — | — |
| 83 | Etrange machine | oui | script 92040450 (ch. 4) | — | — |
| 84 | Page déchirée | oui | script 92030250 (ch. 3) | — | script 92030910 (ch. 3) |
| 85 | Archives de piratage | oui | script 92051600 (ch. 5); script 92051700 (ch. 5) | — | script 92051600 (ch. 5); script 92051800 (ch. 5) |
| 86 | Note de Sonny | oui | script 92080300 (ch. 8) | — | — |
| 87 | Preuves de Sonny | oui | script 92081020 (ch. 8) | — | — |
| 88 | Biscuits pour daims | non | — | — | — |
| 89 | Nectar | oui | — | — | — |
| 90 | Grande chaussure | oui | script 97000012 | script 91010000 (ch. 1); script 91020000 (ch. 2); script 91030000 (ch. 3) ; … (12 en tout) | — |
| 91 | Shadosaurus cimmerii | non | — | — | — |
| 92 | Maillot Cloister | non | — | — | — |
| 93 | Crampons fétiches | non | — | — | — |
| 94 | Cahier caché | non | — | — | — |
| 95 | Pendentif mystérieux | non | — | — | — |
| 96 | Vieux badge | non | — | — | — |
| 97 | Lunettes de soleil | oui | script 97000011 | script 91010000 (ch. 1); script 91020000 (ch. 2); script 91030000 (ch. 3) ; … (12 en tout) | — |

## Portes fermées à clé (11)

Objets de carte `0x4021` à 23 arguments dont le dernier est un objet ; destination = texte de
l'instruction. Que la porte s'ouvre seulement avec la clé dans l'inventaire reste à vérifier en jeu (issue #13).

| Carte | Instruction | Clé | Mène à | Coffres de la destination |
|---|---|---|---|---|
| mr01b03 | 26 | 72 Clé du dojo | mr01i20 | 261, 262 |
| mr01b04 | 39 | 71 Clé du club de cyclisme | mr01i15 | 211, 212 |
| mr01b04 | 41 | 69 Clé du club de tennis | mr01i13 | 191, 192 |
| mr01b04 | 43 | 70 Clé du club d'athlétisme | mr01i14 | 201, 202 |
| mr01b04 | 45 | 68 Clé du club de base-ball | mr01i12 | 181, 182 |
| mr01b05 | 25 | 73 Clé du club de natation | mr01i25 | 311, 312 |
| mr01b06 | 33 | 74 Clé du gymnase | mr01i19 | 251, 252, 253, 254, 255 |
| mr01i19 | 18 | 76 Clé remise du gymnase | mr01i30 | 361, 362 |
| mr02b02 | 32 | 75 Clé cabane de la tour | mr02i11 | 591, 592, 593, 594 |
| mr02b91 | 32 | 75 Clé cabane de la tour | mr02i11 | 591, 592, 593, 594 |
| mr02i08 | 11 | 67 Clé de la salle info. | mr02i09 | — |

## Objets (611)

### points (512 友情ポイント « points d'amitié », 513 熱血ポイント : monnaie ?) (`0x00`, 2)

| N° | Nom (FR) |
|---|---|
| 512 | 友情ポイント |
| 513 | 熱血ポイント |

### soin (boisson) (`0x01`, 4)

| N° | Nom (FR) |
|---|---|
| 1 | Eau minérale |
| 2 | Boisson de sport |
| 3 | Cocktail vitaminé |
| 9 | Lait |

### soin (nourriture) (`0x02`, 4)

| N° | Nom (FR) |
|---|---|
| 11 | Barre de céréales |
| 12 | Barre énergétique |
| 13 | Super tablette |
| 16 | Boulette de riz |

### soin (nourriture, gros) (`0x03`, 1)

| N° | Nom (FR) |
|---|---|
| 21 | Brochette |

### document (`0x0B`, 5)

| N° | Nom (FR) |
|---|---|
| 36 | Magazine de foot |
| 37 | Note sur Yosemite |
| 38 | Note sur Gladstone |
| 39 | Note sur Builder |
| 41 | Scarabée |

### objet clé (`0x0C`, 34)

| N° | Nom (FR) |
|---|---|
| 62 | Carte magnétique n. 1 |
| 63 | Carte magnétique n. 2 |
| 64 | Carte magnétique n. 3 |
| 65 | Carte magnétique n. 4 |
| 66 | Clé mystérieuse |
| 67 | Clé de la salle info. |
| 68 | Clé du club de base-ball |
| 69 | Clé du club de tennis |
| 70 | Clé du club d'athlétisme |
| 71 | Clé du club de cyclisme |
| 72 | Clé du dojo |
| 73 | Clé du club de natation |
| 74 | Clé du gymnase |
| 75 | Clé cabane de la tour |
| 76 | Clé remise du gymnase |
| 77 | Clé du hangar secret |
| 78 | Clé du phare |
| 81 | Carnet tactique |
| 82 | Magazine coquin |
| 83 | Etrange machine |
| 84 | Page déchirée |
| 85 | Archives de piratage |
| 86 | Note de Sonny |
| 87 | Preuves de Sonny |
| 88 | Biscuits pour daims |
| 89 | Nectar |
| 90 | Grande chaussure |
| 91 | Shadosaurus cimmerii |
| 92 | Maillot Cloister |
| 93 | Crampons fétiches |
| 94 | Cahier caché |
| 95 | Pendentif mystérieux |
| 96 | Vieux badge |
| 97 | Lunettes de soleil |

### formation (`0x0E`, 23)

| N° | Nom (FR) |
|---|---|
| 450 | Basique |
| 451 | Triangle de la mort |
| 452 | Gigue fantôme |
| 453 | Parc animalier |
| 454 | Grille 4-4-2 |
| 455 | Superstar n°5 |
| 456 | Ailes de grue |
| 457 | Muraille infinie |
| 458 | Marche Murdock |
| 459 | Portes d'Eden |
| 460 | Phalange |
| 463 | Papillon |
| 464 | Pointillé |
| 466 | Arc et flèche |
| 468 | Bloc central |
| 469 | Phénix |
| 490 | Gemini Storm |
| 491 | Epsilon |
| 492 | Genesis |
| 493 | Empereurs obscurs |
| 494 | Basique 2 |
| 495 | Egide |
| 496 | Double gardiens |

### manuel de technique (`0x0F`, 274)

| N° | Nom (FR) |
|---|---|
| 291 | Tornade noire |
| 292 | Détriplement |
| 293 | Dribble rafale |
| 294 | Tourbillon |
| 295 | Ballon illusoire |
| 296 | Accélération |
| 297 | Roue combinée |
| 298 | Charge enflammée |
| 299 | Electrocution |
| 300 | Clown acrobate |
| 301 | Malédiction |
| 302 | Tatou géant |
| 303 | Nuage de poison |
| 304 | Scanner attaque |
| 305 | Confusion |
| 306 | Tête chercheuse |
| 307 | Holo-dribble |
| 308 | Feinte de la taupe |
| 309 | Esprit du vent |
| 310 | Pirouette du singe |
| 311 | Instant céleste |
| 312 | Passage en force |
| 313 | Attaque tempête |
| 314 | Salto lunaire |
| 315 | Disparition |
| 316 | システム予約 |
| 317 | システム予約 |
| 318 | システム予約 |
| 319 | システム予約 |
| 320 | システム予約 |
| 321 | Le mur |
| 322 | Tir du dragon noir |
| 323 | Tacle de la mort |
| 324 | Spirale de défense |
| 325 | Séisme |
| 326 | Subtilisation |
| 327 | Toile d'araignée |
| 328 | Cyclone |
| 329 | Balle factice |
| 330 | Ombre furtive |
| 331 | Sumo-secousse |
| 332 | Taureau furieux |
| 333 | Flèche ouragan |
| 334 | Scie circulaire |
| 335 | Scanner défense |
| 336 | Spectre vengeur |
| 337 | Sosie |
| 338 | Danse du bambou |
| 339 | Fauchage |
| 340 | Pied céleste |
| 341 | Méga séisme |
| 342 | Lame sismique |
| 343 | Contournement |
| 344 | Poing explosif |
| 345 | Main magique |
| 346 | Oiseau de feu |
| 347 | Eclair pulvérisant |
| 348 | Tir galactique |
| 349 | Manchot Empereur n. 2 |
| 350 | Phénix |
| 351 | Trampoline du tonnerre |
| 352 | Choc du dragon |
| 353 | Tir puissance deux |
| 354 | Tornade de feu |
| 355 | Tir fatal |
| 356 | Foudre |
| 357 | Tir grenade |
| 358 | Triangle de la mort |
| 359 | Tir fantôme |
| 360 | Tir du faucon |
| 361 | Tir météore |
| 362 | Souffle du serpent |
| 363 | Tir hélicoptère |
| 364 | Tir comète |
| 365 | Frappe rotative |
| 366 | Tir puissance 3 |
| 367 | Tir dynamite |
| 368 | Tir de barrage |
| 369 | Tir en spirale |
| 370 | Tir glacial |
| 371 | Shoot en croix |
| 372 | Portique mystère |
| 373 | Tir psychique |
| 374 | Attaque du condor |
| 375 | Super rotation |
| 376 | Triangle Z |
| 377 | Batte toute-puissante |
| 378 | Tir ricochets |
| 379 | Tête kung-fu |
| 380 | Tir aveuglant |
| 381 | Flèche céleste |
| 382 | Tornade inversée |
| 383 | Saut de Tarzan |
| 384 | Savoir suprême |
| 385 | Tornade du dragon |
| 386 | Balle de terre |
| 387 | Muraille tsunami |
| 388 | Arrêt tourbillon |
| 389 | Main céleste |
| 390 | Bouclier d'énergie |
| 391 | Poing ardent |
| 392 | Protecto-bulle |
| 393 | Distorsion |
| 394 | Contre-attaque |
| 395 | Cible mouvante |
| 396 | Triple défense |
| 397 | Sentinelle |
| 398 | Blocage de force |
| 399 | Bouclier total |
| 400 | Hache du bûcheron |
| 401 | Tornades |
| 402 | Blocage fusée |
| 403 | Griffes bestiales |
| 404 | Muraille géante |
| 405 | Bourrasque |
| 406 | Lame gardienne |
| 407 | Muraille infinie |
| 408 | Trampoline du tonnerre |
| 409 | Eclair pulvérisant |
| 700 | エターナルブリザード |
| 701 | Tempête de feu |
| 702 | Tir tsunami |
| 703 | Triangle de la mort 2 |
| 704 | La terre |
| 705 | Tir arc-en-ciel |
| 706 | Tir astral |
| 707 | Artilleur acrobate |
| 708 | Attaque kung-fu |
| 709 | Double grenade |
| 710 | Tête giratoire |
| 711 | Révolution V |
| 712 | Pied en marteau |
| 713 | Canon du dragon |
| 714 | Attaque en duo |
| 715 | Loup légendaire |
| 716 | Manchot Empereur n. 1 |
| 717 | Tir de la rose |
| 718 | Club tout-puissant |
| 719 | Double tir fatal |
| 720 | Eveil du dragon |
| 721 | Tri-Pégase |
| 722 | Super trampoli. tonnerre |
| 723 | Rayon Ganymède |
| 724 | Eclair bondissant |
| 725 | Attaque de l'aigle |
| 726 | Songe du papillon |
| 727 | Frappe cosmique |
| 728 | Frappe de Gaïa |
| 729 | Brise-lunettes |
| 730 | Tornade puissance 2 |
| 731 | Tornade double |
| 732 | Tir de sécurité |
| 733 | Supernova |
| 734 | Manchot spatial |
| 735 | Choc de la vouivre |
| 736 | Blizzard de la vouivre |
| 737 | Feu croisé |
| 738 | Phénix sombre |
| 739 | Triple tir |
| 740 | Nouvelle galaxie |
| 741 | Frappe d'assaut |
| 742 | Tir solaire |
| 743 | Tête explosive |
| 744 | Tour de la comète |
| 745 | Météore géant |
| 746 | Gungnir |
| 747 | Eruption solaire |
| 748 | Impact nordique |
| 749 | Blizzard enflammé |
| 750 | Feu croisé |
| 751 | Blizzard enflammé |
| 752 | Météore géant |
| 760 | Dribble spectral |
| 761 | Camouflage |
| 762 | Course tempête |
| 763 | Trépied turbo |
| 764 | Dribble boréal |
| 765 | Une-deux solitaire |
| 766 | Passe en duo |
| 767 | Chewing-gum |
| 768 | Prima donna |
| 769 | Tatou de cirque |
| 770 | Passage en force 2 |
| 771 | Course triple |
| 772 | Sprint éclair |
| 773 | Danse charmante |
| 774 | Taupe factice |
| 775 | Tourbillon de poison |
| 776 | Tunnel alternatif |
| 777 | Pluie de météores |
| 778 | Croix du Sud |
| 779 | Danse du ruban |
| 780 | Coup d'éventail |
| 781 | Voile de feu |
| 782 | Voile d'eau |
| 793 | Etoile filante |
| 794 | Patinoire |
| 795 | Tacle puissance 3 |
| 796 | Tacle périlleux |
| 797 | Ballon de plomb |
| 798 | La tour |
| 799 | Flash photonique |
| 800 | Gravité |
| 801 | Flammes en duo |
| 802 | Toupie géante |
| 803 | Feinte de la bombe |
| 804 | Volcan circulaire |
| 805 | Sumo-écrasement |
| 806 | Lancer de planète |
| 807 | Zone sigma |
| 808 | Double cyclone |
| 809 | Sans issue |
| 810 | Danse ardente |
| 811 | Astéroïdes |
| 812 | File indienne |
| 813 | Zone analytique |
| 814 | Méga mur |
| 815 | Tacle compacteur |
| 816 | Parfum enivrant |
| 817 | Tacle incendiaire |
| 818 | Baleine furieuse |
| 819 | Tourbillon vivant |
| 820 | Train fou |
| 821 | Tacle glacial |
| 822 | Mur de roches |
| 823 | Tour parfaite |
| 832 | Mains de l'infini |
| 833 | Arrêt tout-puissant |
| 834 | Tête ardente |
| 835 | Rideau boréal |
| 836 | Excavation |
| 837 | Cracheur de feu |
| 838 | Morsure sauvage |
| 839 | Perceuse |
| 840 | Arrêt puissance 3 |
| 842 | Ongles acérés |
| 843 | Double pression |
| 844 | Double fusée |
| 845 | Trombe de pétales |
| 846 | Saut de l'ange |
| 847 | Triple main céleste |
| 848 | Trou noir |
| 849 | Arrêt de sécurité |
| 850 | Trou de ver |
| 851 | Mur temporel |
| 852 | Filet stellaire |
| 853 | Poing de la justice |
| 854 | Carbonisation |
| 855 | Bloc de glace |
| 901 | Gardien + |
| 902 | Vitesse + |
| 903 | Tir + |
| 904 | Défense + |
| 905 | Attaque + |
| 906 | Rétablissement |
| 907 | Simulation |
| 908 | Séductrice |
| 909 | Séducteur |
| 910 | Economies |
| 911 | Super techniques |
| 912 | Super éléments |
| 913 | Travailleur |
| 914 | Fainéant |
| 915 | Critique |
| 916 | Sans élément |
| 917 | Super chance |
| 918 | Super poisse |
| 919 | Vitesse pour tous |
| 920 | Tir pour tous |
| 921 | Défense pour tous |
| 922 | Attaque pour tous |
| 923 | Rage de vaincre |
| 924 | En avant! |
| 925 | Tous en avant! |

### formation (0x11, autre type) (`0x11`, 10)

| N° | Nom (FR) |
|---|---|
| 474 | Basique |
| 475 | Fond plat |
| 476 | Attaque |
| 477 | Percée |
| 478 | Pressing |
| 479 | Diagonale |
| 480 | Aile droite |
| 481 | Train |
| 482 | Triangle |
| 483 | Pointe |

### maillot (`0x15`, 79)

| N° | Nom (FR) |
|---|---|
| 101 | Maillot Raimon |
| 102 | M. Royal Academy |
| 103 | Maillot Occulte |
| 104 | Maillot Wild |
| 105 | Maillot Cybertech |
| 106 | Maillot Otaku |
| 107 | Maillot Shuriken |
| 108 | Maillot Terria |
| 109 | Maillot Kirkwood |
| 110 | Maillot Zeus |
| 111 | Maillot Inazuma KFT |
| 112 | Maillot Umbrella |
| 113 | M. Street Sally's |
| 114 | Maillot de vétéran |
| 115 | Maillot Chaos |
| 116 | Maillot de la pluie |
| 117 | Maillot de combat |
| 118 | Maillot dur à cuire |
| 119 | Maillot disco |
| 120 | Maillot de fougue |
| 121 | Maillot coup de vent |
| 122 | Maillot des abîmes |
| 123 | Maillot armure |
| 124 | Maillot du large |
| 125 | Maillot de passion |
| 126 | Maillot bestial |
| 127 | Maillot de ténacité |
| 128 | Maillot crépuscule |
| 129 | Maillot de champion |
| 130 | Maillot de victoire |
| 131 | Maillot de jouvence |
| 132 | Maillot de gentleman |
| 133 | Maillot 3 étoiles |
| 134 | Maillot top-modèle |
| 135 | Maillot en ”V” |
| 136 | Maillot de kung-fu |
| 137 | Maillot Inazuma |
| 138 | Maillot de choix |
| 139 | Maillot altier |
| 140 | Maillot de feu |
| 141 | Maillot Inabikari |
| 142 | Tenue des anciens |
| 143 | Maillot champêtre |
| 521 | Maillot Gemini |
| 522 | Maillot Epsilon |
| 523 | Maillot Genesis |
| 524 | Maillot Epsilon + |
| 525 | M. Services secrets |
| 526 | Maillot Alpine |
| 527 | Maillot Cloister |
| 528 | M. Roy. Ac. Redux |
| 529 | Maillot Fauxshore |
| 530 | Maillot Mary Times |
| 531 | Maillot Emp. obscurs |
| 532 | Maillot Triple C |
| 533 | Combinaison robot |
| 534 | Maillot rétro |
| 535 | Maillot squelette |
| 536 | Maillot grenouille |
| 537 | Maillot étoile |
| 538 | Maillot marin |
| 539 | Maillot jeune fille |
| 540 | Maillot camouflage |
| 541 | Maillot mal absolu |
| 542 | Maillot de pugilat |
| 543 | Maillot de motard |
| 544 | Maillot spatial |
| 545 | Maillot clair de lune |
| 546 | Maillot rayé |
| 547 | Maillot coloré |
| 548 | Maillot tranché |
| 549 | Maillot éclair |
| 550 | Maillot de battant |
| 551 | Maillot de guerrier |
| 552 | Maillot futuriste |
| 553 | Maillot Prominence |
| 554 | Maillot Diamond Dust |
| 555 | Maillot légendaire |
| 556 | Maillot des agents |

### crampons (`0x16`, 81)

| N° | Nom (FR) |
|---|---|
| 151 | Crampons Raimon |
| 152 | Cram. Royal Academy |
| 153 | Crampons Occulte |
| 154 | Crampons Wild |
| 155 | Crampons Cybertech |
| 156 | Crampons Otaku |
| 157 | Crampons Shuriken |
| 158 | Crampons Terria |
| 159 | Crampons Kirkwood |
| 160 | Crampons Zeus |
| 161 | Crampons Inazuma KFT |
| 162 | Crampons Umbrella |
| 163 | Crampons Street Sally's |
| 164 | Crampons de vétéran |
| 165 | Crampons de passion |
| 166 | Crampons de victoire |
| 167 | Crampons de 7 lieues |
| 168 | Crampons de choc |
| 169 | Crampons d'Inazuma |
| 170 | Crampons ciel bleu |
| 171 | Crampons de jouvence |
| 172 | Crampons tendance |
| 173 | Crampons répandus |
| 174 | Crampons de spécialiste |
| 175 | Crampons ailés |
| 176 | Crampons merveilleux |
| 177 | Crampons de ténacité |
| 178 | Cram. de véhémence |
| 179 | Crampons de feu |
| 180 | Crampons de bravoure |
| 181 | Crampons Inabikari |
| 182 | Chaussures noires |
| 183 | Chaussures Layton |
| 184 | Alius Academy |
| 511 | Chaussures prototypes |
| 570 | Chaussures stellaires |
| 571 | Chaussures stellaires |
| 572 | Chaussures planétaires |
| 573 | Chaussures planétaires |
| 574 | Chaussures spatiales |
| 575 | Chaussures spatiales |
| 576 | Chaussures de sécurité |
| 577 | Chaussures de sécurité |
| 578 | Crampons de neige |
| 579 | Crampons de neige |
| 580 | Crampons de méditation |
| 581 | Crampons de méditation |
| 582 | Crampons de jais |
| 583 | Crampons de jais |
| 584 | Chaussures du soir |
| 585 | Chaussures du soir |
| 586 | Crampons marins |
| 587 | Crampons marins |
| 588 | Chaussures obscures |
| 589 | Chaussures obscures |
| 590 | Crampons de fille |
| 591 | Crampons de fille |
| 592 | Robot-grolles |
| 593 | Robot-grolles |
| 594 | Crampons du dédale |
| 595 | Crampons du dédale |
| 596 | Crampons légendaires |
| 597 | Chaussures bling-bling |
| 598 | Chaussures de motard |
| 599 | Chaussures de motard |
| 600 | Chaussures de pugilat |
| 601 | Chaussures de pugilat |
| 602 | Crampons immaculés |
| 603 | Crampons de vide |
| 604 | Crampons déchaînés |
| 605 | Chaussures à damier |
| 606 | Crampons de fraîcheur |
| 607 | Crampons thermoformés |
| 608 | Crampons incendiaires |
| 609 | Crampons incendiaires |
| 610 | Crampons glaciaux |
| 611 | Crampons glaciaux |
| 612 | Chaussures next gen. |
| 613 | Crampons d'amalgame |
| 614 | Crampons d'amalgame |
| 615 | Chaussures next gen. |

### gants (`0x17`, 51)

| N° | Nom (FR) |
|---|---|
| 201 | Gants Raimon |
| 202 | Gants Royal Academy |
| 203 | Gants Occulte |
| 204 | Gants Wild |
| 205 | Gants Cybertech |
| 206 | Gants Otaku |
| 207 | Gants Shuriken |
| 208 | Gants Terria |
| 209 | Gants Kirkwood |
| 210 | Gants Zeus |
| 211 | Gants Inazuma KFT |
| 212 | Gants Umbrella |
| 213 | Gants Street Sally's |
| 214 | Gants de vétéran |
| 215 | Gants de jouvence |
| 216 | Gants du souvenir |
| 217 | Gants de feu |
| 218 | Gants mignons |
| 219 | Gants d'Inazuma |
| 220 | Gants de victoire |
| 221 | Gants de passion |
| 231 | Gants d'Inabikari |
| 630 | Gants micro-force |
| 631 | Gants macro-force |
| 632 | Gants du Big Bang |
| 633 | Gants macro-force + |
| 634 | Gants de protection |
| 635 | Gants du Grand Nord |
| 636 | Gants de kung-fu |
| 637 | Gants de puissance |
| 638 | Gants du crépuscule |
| 639 | Gants de plage |
| 640 | Gants de traîtrise |
| 641 | Gants de demoiselle |
| 642 | Gants de robot |
| 643 | Gants forestiers |
| 644 | Gants légendaires |
| 645 | Gants des agents |
| 646 | Gants couronne solaire |
| 647 | Gants de l'aube |
| 648 | Gants next gen. |
| 649 | Gants d'entraînement |
| 650 | Gants aériens |
| 651 | Gants au naturel |
| 652 | Gants d'acier |
| 653 | Gants de fougue |
| 654 | Gants mignons 3 |
| 655 | Gants de triomphe |
| 656 | Gants de fraîcheur |
| 657 | Gants de destruction |
| 658 | Gants spatio-temporels |

### bracelet (`0x18`, 30)

| N° | Nom (FR) |
|---|---|
| 241 | Bracelet solide |
| 242 | Bracelet robuste |
| 243 | Bracelet protecteur |
| 244 | Bracelet de force |
| 245 | Bracelet de combattant |
| 246 | Bracelet sale |
| 247 | Bracelet enflammé |
| 248 | Bracelet bienfaiteur |
| 249 | Bracelet sacré |
| 250 | Bracelet du bonheur |
| 251 | Bracelet de jouvence |
| 252 | Bracelet bouclier |
| 253 | Bracelet de victoire |
| 254 | Bracelet d'Inazuma |
| 255 | Bracelet de vivacité |
| 256 | Bracelet populaire |
| 257 | Bracelet d'espoir |
| 258 | Bracelet costaud |
| 259 | Bracelet sobre |
| 260 | Bracelet clinquant |
| 261 | Bracelet voyant |
| 660 | Bracelet en titane |
| 661 | Bracelet de l'amitié |
| 662 | Bracelet de fougue |
| 663 | Bracelet des plaines |
| 664 | Bracelet rose |
| 665 | Bracelet stylé |
| 666 | Bracelet ultime |
| 667 | Bracelet exotique |
| 668 | Bracelet cosmique |

### pendentif (`0x19`, 13)

| N° | Nom (FR) |
|---|---|
| 265 | Pendentif du serment |
| 266 | Pendentif PE bronze |
| 267 | Pendentif PE argent |
| 268 | Pendentif PE or |
| 269 | Pendentif PT bronze |
| 270 | Pendentif PT argent |
| 271 | Pendentif PT or |
| 680 | Pendentif End. bronze |
| 681 | Pendentif End. argent |
| 682 | Pendentif End. or |
| 683 | Pendentif Puiss. bronze |
| 684 | Pendentif Puiss. argent |
| 685 | Pendentif Puiss. or |

## Techniques : noms anglais internes (112)

Tirés de `data_iz/SCRIPTINFO.TXT` (liste de développement). Le lien avec les noms français
(`logic/fr/command.STR`) reste à faire (issue #6).

| Code | Nom interne (EN) |
|---|---|
| 0101 | Clone Faker |
| 0102 | Flurry Dash |
| 0103 | Whirlwind Twister |
| 0104 | Illusion Ball |
| 0105 | Dash Accelerator |
| 0106 | Rolling Hell |
| 0107 | Heat Tackle |
| 0108 | Zigzag Spark |
| 0109 | Rodeo Clown |
| 0110 | Black Magic |
| 0111 | Super Armadillo |
| 0112 | Poison Fog |
| 0113 | Attack Scan |
| 0114 | Bewildered |
| 0115 | Boost Glider |
| 0116 | Afterimage |
| 0117 | Mole Fake |
| 0118 | Whirlwind Cut |
| 0119 | Monkey Turn |
| 0120 | The Wall |
| 0122 | Killer Slide |
| 0123 | Coil Turn |
| 0124 | Earthquake |
| 0125 | Quick Draw |
| 0126 | Spider Web |
| 0127 | Cyclone |
| 0128 | Fake Ball |
| 0129 | Shadow Stitch |
| 0130 | Sumo Stomp |
| 0131 | Raging Bull |
| 0132 | Hurricane Arrows |
| 0133 | Spinning Cut |
| 0134 | Defence Scan |
| 0135 | Ghost Pull |
| 0136 | Doppelganger |
| 0137 | Bamboo Pattern |
| 0138 | Harvest |
| 0139 | Divine Stamp |
| 0140 | Inazuma Drop |
| 0141 | Dragon Crash |
| 0142 | Twin Boost |
| 0143 | Fire Tornado |
| 0144 | Wrath Shot |
| 0145 | Inazuma No.1 |
| 0146 | Grenade Shot |
| 0147 | Death Zone |
| 0148 | Phantom Shot |
| 0149 | Hawk Shot |
| 0150 | Meteor Attack |
| 0151 | Snake Shot |
| 0152 | Spinning Shot |
| 0153 | Comet Shot |
| 0154 | Rolling Kick |
| 0155 | Clone Shot |
| 0156 | Dynamite Shot |
| 0157 | Patriot Shot |
| 0158 | Spiral Shot |
| 0159 | Freeze Shot |
| 0161 | Tornado Catch |
| 0162 | Almighty Hand |
| 0163 | Power Shield |
| 0164 | Fireball Knuckle |
| 0165 | Shot Pocket |
| 0166 | Warp Space |
| 0167 | Counter Strike |
| 0168 | Sliding Goal |
| 0169 | Triple Defence |
| 0170 | Pressure Punch |
| 0171 | Toughness Block |
| 0172 | Full Power Shield |
| 0173 | Wood Chopper |
| 0174 | Whirlwind |
| 0175 | Rocket Fist |
| 0176 | Wild Claw |
| 0177 | Gigant Wall |
| 0178 | Mistral |
| 0179 | Killer Blade |
| 0180 | Tsunami Wall |
| 0181 | Blazing Knuckle |
| 0182 | Demon Hand |
| 0183 | Infinite Wall |
| 0190 | Cross Drive |
| 0191 | Teleport Shot |
| 0192 | Psycho Shot |
| 0193 | Condor Drive |
| 0194 | Run Ball Run |
| 0195 | Triangle Z |
| 0196 | Gutsy Bat |
| 0197 | Reflect Buster |
| 0198 | Kung Fu Header |
| 0199 | Shine Drive |
| 0200 | Divine Arrows |
| 0201 | Back Tornado |
| 0202 | Tarzan Kick |
| 0203 | Angel's Wings |
| 0204 | Dragon Tornado |
| 0205 | Dirt Ball |
| 0206 | Firebird |
| 0207 | Inazuma Break |
| 0208 | The Galaxy |
| 0209 | King Penguin No.2 |
| 0210 | Eternal Time |
| 0211 | Through Kick |
| 0212 | Dash Storm |
| 0213 | Moonsault |
| 0214 | Magic |
| 0215 | The Phoenix |
| 0216 | SLED Shot |
| 0217 | Dark Tornado |
| 0230 | Mega Quake |
| 0231 | Blade Attack |
| 0232 | About Face |
