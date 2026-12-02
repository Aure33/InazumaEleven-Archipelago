# Noms tirés de la ROM

Fichier produit par `research/scripts/extract_rom_data.py` : **ne pas le modifier à la main**, relancer le
script. ROM : FR `YEEF` rév. 0, SHA-1 `7fd6dfbd3821b17e0f8dbbf0bcea151c659d2b52`. Seuls les noms sont ici ; les tables brutes restent dans
`research/extracted/` (ignoré par Git).

Noms anglais officiels (colonnes « EN ») : version anglaise européenne `YEEP` rév. 0, SHA-1 `d55169c0b93d26b4037379d3b81a61b5404945e5`,
mêmes tables dans les dossiers `en` (issue #31). Son code est différent (ARM9 et overlays) : les adresses
mémoire de la version française ne valent pas pour elle.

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

| # | Type | Numéro | Titre (FR) | Titre (EN) | Objectif avant l'étape (FR) / joueur |
|---|---|---|---|---|---|
| 1 | 2 | 101 | Celia a rejoint le club! | Celia joined the club! | Celia a-t-elle rejoint le club? |
| 2 | 0 | 1093 | Paul Peabody a rejoint le club! | Paul Peabody became a friend! | fiche joueur 1026 : Paul Peabody |
| 3 | 2 | 105 | Match contre les enfants! | Met Kids FC by the river bank! | Aller à la rivière! |
| 4 | 2 | 115 | Bobby est arrivé au collège! | Bobby transferred to our school! | Rencontrer le nouvel élève! |
| 5 | 2 | 110 | Victoire sur Occulte! | We beat Occult! | Gagner un match amical! |
| 6 | 2 | 125 | Julia rencontrée à l'hôpital! | We saw Julia in hospital! | Qui est à l'hôpital? |
| 7 | 2 | 130 | Victoire sur Wild! | We beat Wild! | Gagner le premier match de qualification! |
| 8 | 2 | 140 | Découverte de la rue commerçante! | We went to the shopping area! | Aller dans la rue commerçante! |
| 9 | 0 | 977 | Shaun Staid a rejoint le club! | Shaun Staid became a friend! | fiche joueur 910 : Shaun Staid |
| 10 | 2 | 160 | Victoire sur Street Sally's! | We beat Street Sally's! | Faire un match près des commerces! |
| 11 | 2 | 145 | Découverte du centre Inabikari! | We gained entry to Flash Training! | Il y a du nouveau au collège! |
| 12 | 2 | 170 | Tricherie d'Otaku! | We learnt about Otaku's tricks! | Qu'est-ce que le match a donné? |
| 13 | 2 | 195 | Voyage à la Royal Academy! | We went to Royal Academy! | Aller à la Royal Academy! |
| 14 | 2 | 205 | Notes sur les anciens récupérées! | We got the Veterans' notes! | Que contient ce cahier? |
| 15 | 0 | 818 | Jen Quibble a rejoint le club! | Jen Quibble became a friend! | fiche joueur 751 : Jen Quibble |
| 16 | 2 | 155 | Victoire sur Cybertech! | We beat Brainwashing! | Gagner le second match de qualification! |
| 17 | 2 | 120 | Découverte de l'incinérateur! | We went to the incinerator! | Aller voir l'incinérateur! |
| 18 | 2 | 150 | Réussite au centre Inabikari! | We got through Flash Training! | L'entraînement a servi? |
| 19 | 2 | 135 | Victoire sur les voyous du squat! | We beat the bullies! | Aller voir le squat! |
| 20 | 2 | 165 | Découverte du café! | We went to the maid café! | Aller voir le café! |
| 21 | 0 | 738 | Boe Tyer a rejoint le club! | Boe Tyer became a friend! | fiche joueur 671 : Boe Tyer |
| 22 | 2 | 180 | Victoire sur Otaku! | We beat Otaku this time! | Gagner la demi-finale des qualifications! |
| 23 | 2 | 185 | Bobby a disparu... | Bobby got away... | Où est-il passé? |
| 24 | 2 | 200 | Victoire sur la Royal Academy! | We beat Royal Academy at last! | Se qualifier pour le tournoi! |
| 25 | 2 | 210 | Gants de grand-père retrouvés! | We found Grandad's gloves! | Où sont les gants de grand-père? |
| 26 | 2 | 251 | Rencontre avec le directeur à la tour! | We met the governor at the tower! | Qui attend en haut de la tour? |
| 27 | 2 | 215 | Match contre les anciens! | We played against the Veterans! | Jouer contre les anciens! |
| 28 | 2 | 235 | Victoire sur Terria! | We beat Farm! | Gagner le second match du tournoi! |
| 29 | 0 | 761 | Char Shumaker a rejoint le club! | Char Shumaker became a friend! | fiche joueur 694 : Char Shumaker |
| 30 | 2 | 175 | Otaku est démasqué! | We found Otaku's trick! | Qu'est-ce qu'il y a dans ce café? |
| 31 | 0 | 924 | Scout Messenger a rejoint le club! | Scout Messenger became a friend! | fiche joueur 857 : Scout Messenger |
| 32 | 2 | 190 | Visite du restaurant de nouilles! | We went to the noodle restaurant! | Aller au restaurant de nouilles! |
| 33 | 2 | 220 | Victoire sur Shuriken! | We beat Shuriken! | Gagner le premier match du tournoi! |
| 34 | 2 | 230 | Découverte du manuscrit Eclair pulv.! | We found the Inazuma Break manual! | Qu'y a-t-il derrière la porte? |
| 35 | 2 | 225 | Le voleur s'est échappé! | The thief got away... | Poursuivre le voleur! |
| 36 | 2 | 245 | Victoire sur Kirkwood! | We beat Kirkwood! | Gagner la demi-finale du tournoi! |
| 37 | 2 | 240 | Triple défense apprise! | We learnt the Triple Defence! | S'entraîner tous ensemble! |
| 38 | 2 | 250 | Promesse faite à Julia! | We promised Julia we'd win! | A quoi sert ce pendentif? |
| 39 | 0 | 1091 | Erik Eagle a rejoint le club! | Erik Eagle became a friend! | fiche joueur 1024 : Erik Eagle |
| 40 | 2 | 255 | Tournoi national remporté! | We won the national championship! | Remporter le tournoi! |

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

| Fiche | Groupe (hypothèse) | Équipe adverse (FR / EN) | Niveau ? |
|---|---|---|---|
| 1 | histoire | 2 Royal Academy / Royal Academy | 20 |
| 2 | histoire | 3 Occulte / Occult | 3 |
| 3 | histoire | 4 Wild / Wild | 14 |
| 4 | histoire | 5 Cybertech / Brainwashing | 18 |
| 5 | histoire | 6 Otaku / Otaku | 20 |
| 6 | histoire | 2 Royal Academy / Royal Academy | 23 |
| 7 | histoire | 7 Shuriken / Shuriken | 25 |
| 8 | histoire | 8 Terria / Farm | 28 |
| 9 | histoire | 9 Kirkwood / Kirkwood | 30 |
| 10 | histoire | 10 Zeus / Zeus | 31 |
| 11 | histoire | 11 Inazuma KFT / Inazuma Kids FC | 2 |
| 12 | histoire | 12 Umbrella / Umbrella | 5 |
| 13 | histoire | 13 Street Sally's / Street Sally's | 20 |
| 14 | histoire | 14 Ancien Inazuma / Veterans | 30 |
| 15 | ? (variantes de matchs d'histoire) | 2 Royal Academy / Royal Academy | 20 |
| 16 | ? (variantes de matchs d'histoire) | 3 Occulte / Occult | 3 |
| 17 | ? (variantes de matchs d'histoire) | 10 Zeus / Zeus | 31 |
| 18 | ? (variantes de matchs d'histoire) | 10 Zeus / Zeus | 31 |
| 20 | mini-match scénarisé | 20 Club de sumo / Sumo Club | 3 |
| 21 | mini-match scénarisé | 21 Médiums / Fortune Tellers | 0 |
| 22 | mini-match scénarisé | 22 Supérette / The Store | 0 |
| 23 | mini-match scénarisé | 23 Club de sport / Keep Fit Club | 0 |
| 24 | mini-match scénarisé | 24 Joueurs de Wild / Wild Strays | 0 |
| 25 | mini-match scénarisé | 25 Club de rugby / Rugby Club | 2 |
| 26 | mini-match scénarisé | 26 Voyous / Bad Boys | 0 |
| 27 | mini-match scénarisé | 25 Club de rugby / Rugby Club | 2 |
| 28 | mini-match scénarisé | 26 Voyous / Bad Boys | 3 |
| 31 | mini-match scénarisé | 31 Club de football / Football Club | 0 |
| 32 | mini-match scénarisé | 31 Club de football / Football Club | 0 |
| 33 | mini-match scénarisé | 33 Club de football / Football Club | 0 |
| 34 | revanche (après-jeu) | 3 Occulte / Occult | 9 |
| 35 | revanche (après-jeu) | 4 Wild / Wild | 15 |
| 36 | revanche (après-jeu) | 5 Cybertech / Brainwashing | 20 |
| 37 | revanche (après-jeu) | 6 Otaku / Otaku | 25 |
| 38 | revanche (après-jeu) | 53 Royal Academy / Royal Academy | 45 |
| 39 | revanche (après-jeu) | 7 Shuriken / Shuriken | 30 |
| 40 | revanche (après-jeu) | 8 Terria / Farm | 35 |
| 41 | revanche (après-jeu) | 9 Kirkwood / Kirkwood | 40 |
| 42 | revanche (après-jeu) | 42 Ultra Zeus / Fallen Zeus | 80 |
| 43 | revanche (après-jeu) | 11 Inazuma KFT / Inazuma Kids FC | 2 |
| 44 | revanche (après-jeu) | 12 Umbrella / Umbrella | 5 |
| 45 | revanche (après-jeu) | 13 Street Sally's / Street Sally's | 20 |
| 46 | revanche (après-jeu) | 14 Ancien Inazuma / Veterans | 40 |
| 47 | revanche (après-jeu) | 47 Hommes en noir / Black Suit Mystery | 6 |
| 48 | revanche (après-jeu) | 48 Chefs du squat / Slum Lords | 18 |
| 49 | revanche (après-jeu) | 49 Joueurs d'Otaku / Otaku Geeks | 23 |
| 50 | revanche (après-jeu) | 50 Hommes en noir / Black Suit Mystery | 27 |
| 51 | revanche (après-jeu) | 51 Ninjas de Shuriken / Shuriken Stars | 31 |
| 52 | revanche (après-jeu) | 52 ? / — | 35 |
| 53 | revanche (après-jeu) | 10 Zeus / Zeus | 50 |
| 54 | équipe spéciale (après-jeu) | 505 Best of Inazuma / Inazuma 08 | 75 |
| 55 | équipe spéciale (après-jeu) | 509 Bon vieux Kirkwood / Old Kirkwood | 50 |
| 56 | équipe spéciale (après-jeu) | 510 Sélection Qualif. A / FF Regional Pick A | 35 |
| 57 | équipe spéciale (après-jeu) | 511 Sélection FF A / FF National Pick A | 55 |
| 58 | équipe spéciale (après-jeu) | 521 Super Lunettes / Glasses | 65 |
| 59 | équipe spéciale (après-jeu) | 523 Sélection Qualif. B / FF Regional Pick B | 40 |
| 60 | équipe spéciale (après-jeu) | 524 Sélection FF B / FF National Pick B | 60 |
| 61 | équipe spéciale (après-jeu) | 533 Chauffeurs de banc 1 / Benchers 1 | 45 |
| 62 | équipe spéciale (après-jeu) | 534 Chauffeurs de banc 2 / Benchers 2 | 50 |
| 63 | équipe spéciale (après-jeu) | 535 Chauffeurs de banc 3 / Benchers 3 | 60 |
| 64 | équipe spéciale (après-jeu) | 541 Types suspects / Strange Guys | 75 |
| 65 | équipe spéciale (après-jeu) | 588 Battes à sable / Baseball All Stars | 55 |
| 66 | équipe spéciale (après-jeu) | 589 Les Locaux / Inazuma Town | 70 |
| 67 | équipe spéciale (après-jeu) | 599 L'air de rien / The Windies | 35 |
| 68 | équipe spéciale (après-jeu) | 600 Hommes des bois / The Woods | 30 |
| 69 | équipe spéciale (après-jeu) | 601 Feux follets / The Fires | 60 |
| 70 | équipe spéciale (après-jeu) | 602 Terre à terre / The Mountains | 55 |
| 71 | équipe spéciale (après-jeu) | 2 Royal Academy / Royal Academy | 20 |
| 101 | ? | 101 Sumos maigrichons / Skin and Bones | 2 |
| 102 | ? | 102 Sumos au régime / Sumo Skinnies | 8 |
| 103 | ? | 103 Sumos potelés / Sumo Slapdowns | 12 |
| 104 | ? | 104 Sumos grassouillets / Thunder Thighs | 22 |
| 105 | ? | 105 Champions de sumo / Yokozuna | 28 |
| 106 | ? | 106 Club de sumo 06 / Sumo Club Team 6 | 0 |
| 111 | ? | 111 Battes en mousse / Minors Baseball Club | 2 |
| 112 | ? | 112 Batteurs débutants / Baseball 1st Basers | 8 |
| 113 | ? | 113 Batteurs suppléants / Baseball Sluggers | 15 |
| 114 | ? | 114 Batteurs titulaires / Baseball Regulars | 22 |
| 115 | ? | 115 Rois du home-run / Baseball Idols | 26 |
| 116 | ? | 116 Batteurs 06 / Baseball Team 6 | 0 |
| 117 | ? | 117 Batteurs 07 / Baseball Team 7 | 0 |
| 118 | ? | 118 Batteurs 08 / Baseball Team 8 | 0 |
| 121 | ? | 121 Coureurs pantelants / Egg and Spooners | 2 |
| 122 | ? | 122 Coureurs poussifs / Race Walkers | 12 |
| 123 | ? | 123 Coureurs fringants / Sprint Finishers | 18 |
| 124 | ? | 124 Tombeurs de records / Block Bolters | 26 |
| 125 | ? | 125 Rois de la piste / Mach 1 Athletic | 0 |
| 126 | ? | 126 Coureurs 06 / Athletic Team 6 | 0 |
| 127 | ? | 127 Coureurs 07 / Athletic Team 7 | 0 |
| 128 | ? | 128 Coureurs 08 / Athletic Team 8 | 0 |
| 131 | ? | 131 Tennismen frimeurs / Love Allers | 2 |
| 132 | ? | 132 Tennismen amateurs / Unseeded Tennis Club | 12 |
| 133 | ? | 133 Tennismen acharnés / Tennis Bawlers | 18 |
| 134 | ? | 134 Princes du filet / Smash Servers | 26 |
| 135 | ? | 135 As de l'ace / Tennis Aces | 0 |
| 136 | ? | 136 Tennismen 06 / Tennis Team 6 | 0 |
| 137 | ? | 137 Tennismen 07 / Tennis Team 7 | 0 |
| 138 | ? | 138 Tennismen 08 / Tennis Team 8 | 0 |
| 141 | ? | 141 Cyclistes crevés / Stabilisers | 5 |
| 142 | ? | 142 Amateurs de tricycle / Penny Farthings | 8 |
| 143 | ? | 143 Cyclotouristes / Free Wheelers | 15 |
| 144 | ? | 144 Pédaleurs en pente / Top Gears | 22 |
| 145 | ? | 145 Vélos en roue levée / Wheelies | 28 |
| 146 | ? | 146 Cyclistes 06 / Cycle Club Team 6 | 0 |
| 151 | ? | 151 Judokas pleurnichards / Judo Wimps | 5 |
| 152 | ? | 152 Ceintures jaunes / Tap Outers | 12 |
| 153 | ? | 153 Judokas forcenés / Arm Lockers | 18 |
| 154 | ? | 154 Rois du tatami / Hip Throwers | 26 |
| 155 | ? | 155 Ceintures noires / Black Belters | 0 |
| 156 | ? | 156 Judokas 06 / Judo Team 6 | 0 |
| 157 | ? | 157 Judokas 07 / Judo Team 7 | 0 |
| 158 | ? | 158 Judokas 08 / Judo Team 8 | 0 |
| 161 | ? | 161 Kendokas peureux / Paper Cutters | 2 |
| 162 | ? | 162 Kendokas maladroits / Butter Knifers | 5 |
| 163 | ? | 163 Sabreurs en bambou / Swash Bucklers | 15 |
| 164 | ? | 164 Fines lames du kendo / Sword Fighters | 22 |
| 165 | ? | 165 Samouraïs du kendo / Kendo Samurai | 28 |
| 166 | ? | 166 Kendokas 06 / Kendo Team 6 | 0 |
| 171 | ? | 171 Basketteurs nains / Rebounders | 2 |
| 172 | ? | 172 Basketteurs rookies / Basketball Lobbers | 12 |
| 173 | ? | 173 Princes du panier / Alley Oopers | 18 |
| 174 | ? | 174 Rois du dunk / Basket Dunkers | 26 |
| 175 | ? | 175 Stars du basket / Basketball Allstars | 0 |
| 176 | ? | 176 Basketteurs 06 / Basketball Team 6 | 0 |
| 177 | ? | 177 Basketteurs 07 / Basketball Team 7 | 0 |
| 178 | ? | 178 Basketteurs 08 / Basketball Team 8 | 0 |
| 181 | ? | 181 Enclumes du bassin / Float Kickers | 5 |
| 182 | ? | 182 Pierres du bassin / Doggy Paddlers | 12 |
| 183 | ? | 183 Rois du petit bassin / Butterfly United | 18 |
| 184 | ? | 184 Crawleurs invétérés / Strokes of Genius | 26 |
| 185 | ? | 185 Poissons volants / Shark Hunters | 0 |
| 186 | ? | 186 Nageurs 06 / Swimming Club Team 6 | 0 |
| 191 | ? | 191 Dessinateurs ratés / Sketchy Sketchers | 2 |
| 192 | ? | 192 Barbouilleurs / Grafitti Boyz | 8 |
| 193 | ? | 193 Caricaturistes / Impressionists | 15 |
| 194 | ? | 194 Bons dessinateurs / Pencil Leaders | 22 |
| 195 | ? | 195 Mangakas à la mode / Brush Rulers | 26 |
| 196 | ? | 196 Mangakas 06 / Comic Club Team 6 | 0 |
| 201 | ? | 201 Nuls au go / Chess Prawns | 5 |
| 202 | ? | 202 Débutants au go / White Horseys | 8 |
| 203 | ? | 203 Amateurs de go / Hobby Chess Club | 15 |
| 204 | ? | 204 Joueurs de go / Chess Club Knights | 22 |
| 205 | ? | 205 Champions de go / Chess Kings | 28 |
| 206 | ? | 206 Joueurs de go 06 / Chess Club Team 6 | 0 |
| 211 | ? | 211 Pigistes somnolents / Paparazzi Pappers | 5 |
| 212 | ? | 212 Apprentis reporters / Free Circulars | 12 |
| 213 | ? | 213 Journalistes / Tabloid Scandals | 18 |
| 214 | ? | 214 Editorialistes / Short Handers | 22 |
| 215 | ? | 215 Rédacteurs en chef / Top Reporters | 28 |
| 216 | ? | 216 Journalistes 06 / Newspaper Team 6 | 0 |
| 221 | ? | 221 Rugbymen incapables / Rugby Dead Ballers | 2 |
| 222 | ? | 222 Rugbymen médiocres / Rugby Converters | 8 |
| 223 | ? | 223 Rois de la mêlée / Rugby Forwards | 15 |
| 224 | ? | 224 Marqueurs d'essais / Rugby Tryers | 22 |
| 225 | ? | 225 Seigneurs de l'ovalie / Grand Slammers | 28 |
| 226 | ? | 226 Rugbymen 06 / Rugby Team 6 | 0 |
| 227 | ? | 227 Rugbymen 07 / Rugby Team 7 | 0 |
| 228 | ? | 228 Rugbymen 08 / Rugby Team 8 | 0 |
| 231 | ? | 231 Mauvais supporters / Mood Breakers | 2 |
| 232 | ? | 232 Fans défaitistes / Pep Talkers | 8 |
| 233 | ? | 233 Supporters actifs / Go Go Gainers | 15 |
| 234 | ? | 234 Fans dévoués / Spirit Lifters | 18 |
| 235 | ? | 235 Fans indéfectibles / Cheer Champions | 28 |
| 236 | ? | 236 Supporters 06 / Cheer Team 6 | 0 |
| 237 | ? | 237 Supporters 07 / Cheer Team 7 | 0 |
| 238 | ? | 238 Supporters 08 / Cheer Team 8 | 0 |
| 241 | ? | 241 Cancres rêveurs / Lazy Go Home Club | 2 |
| 242 | ? | 242 Cancres capricieux / Fickle Go Home Club | 8 |
| 243 | ? | 243 Cancres joyeux / Easy Go Home Club | 15 |
| 244 | ? | 244 Cancres dragueurs / Smart Go Home Club | 22 |
| 245 | ? | 245 Cancres populaires / Go Home Icons | 0 |
| 246 | ? | 246 Cancres 06 / Go Home Team 6 | 0 |
| 251 | ? | 251 Flèches d'Inabikari / Flash Arrows | 0 |
| 252 | ? | 252 Mur d'Inabikari / Flash Shields | 0 |
| 253 | ? | 253 Lances d'Inabikari / Flash Spears | 0 |
| 254 | ? | 254 Canons d'Inabikari / Flash Guns | 0 |
| 255 | ? | 255 Bombes d'Inabikari / Flash Bombs | 0 |
| 256 | ? | 256 Fusées d'Inabikari / Flash Rockets | 0 |
| 257 | ? | 257 Jets d'Inabikari / Flash Jets | 0 |
| 258 | ? | 258 Tanks d'Inabikari / Flash Tanks | 0 |
| 271 | ? | 271 Apprentis d'Inabikari / Flash Babes | 0 |
| 272 | ? | 272 Novices d'Inabikari / Flash Kids | 0 |
| 273 | ? | 273 Gamins d'Inabikari / Flash Boys | 0 |
| 274 | ? | 274 Jeunes d'Inabikari / Flash Youngsters | 0 |
| 275 | ? | 275 Espoirs d'Inabikari / Flash Bloods | 0 |
| 276 | ? | 276 Brutes d'Inabikari / Flash Power | 0 |
| 277 | ? | 277 Ombres d'Inabikari / Flash Shades | 0 |
| 278 | ? | 278 Braves d'Inabikari / Flash Knights | 0 |
| 279 | ? | 279 Rois d'Inabikari / Flash Kings | 0 |
| 280 | ? | 280 Démons d'Inabikari / Flash Devils | 0 |
| 300 | ? | 25 Club de rugby / Rugby Club | 2 |
| 501 | ? | 3 Occulte / Occult | 1 |
| 502 | ? | 3 Occulte / Occult | 1 |
| 503 | ? | 4 Wild / Wild | 5 |
| 504 | ? | 4 Wild / Wild | 13 |
| 505 | ? | 505 Best of Inazuma / Inazuma 08 | 0 |
| 506 | ? | 505 Best of Inazuma / Inazuma 08 | 0 |
| 507 | ? | 25 Club de rugby / Rugby Club | 2 |
| 508 | ? | 36 ? / — | 0 |
| 509 | ? | 36 ? / — | 1 |
| 510 | ? | 102 Sumos au régime / Sumo Skinnies | 99 |
| 511 | ? | 4 Wild / Wild | 50 |

## Équipes (175)

| N° | Nom (FR) | Nom (EN) |
|---|---|---|
| 1 | Raimon | Raimon |
| 2 | Royal Academy | Royal Academy |
| 3 | Occulte | Occult |
| 4 | Wild | Wild |
| 5 | Cybertech | Brainwashing |
| 6 | Otaku | Otaku |
| 7 | Shuriken | Shuriken |
| 8 | Terria | Farm |
| 9 | Kirkwood | Kirkwood |
| 10 | Zeus | Zeus |
| 11 | Inazuma KFT | Inazuma Kids FC |
| 12 | Umbrella | Umbrella |
| 13 | Street Sally's | Street Sally's |
| 14 | Ancien Inazuma | Veterans |
| 20 | Club de sumo | Sumo Club |
| 21 | Médiums | Fortune Tellers |
| 22 | Supérette | The Store |
| 23 | Club de sport | Keep Fit Club |
| 24 | Joueurs de Wild | Wild Strays |
| 25 | Club de rugby | Rugby Club |
| 26 | Voyous | Bad Boys |
| 31 | Club de football | Football Club |
| 32 | Club de football | Football Club |
| 33 | Club de football | Football Club |
| 38 | R. Academy （amical） | Royal Academy |
| 39 | Ancien Inazuma | Veterans |
| 42 | Ultra Zeus | Fallen Zeus |
| 47 | Hommes en noir | Black Suit Mystery |
| 48 | Chefs du squat | Slum Lords |
| 49 | Joueurs d'Otaku | Otaku Geeks |
| 50 | Hommes en noir | Black Suit Mystery |
| 51 | Ninjas de Shuriken | Shuriken Stars |
| 53 | Royal Academy | Royal Academy |
| 101 | Sumos maigrichons | Skin and Bones |
| 102 | Sumos au régime | Sumo Skinnies |
| 103 | Sumos potelés | Sumo Slapdowns |
| 104 | Sumos grassouillets | Thunder Thighs |
| 105 | Champions de sumo | Yokozuna |
| 106 | Club de sumo 06 | Sumo Club Team 6 |
| 111 | Battes en mousse | Minors Baseball Club |
| 112 | Batteurs débutants | Baseball 1st Basers |
| 113 | Batteurs suppléants | Baseball Sluggers |
| 114 | Batteurs titulaires | Baseball Regulars |
| 115 | Rois du home-run | Baseball Idols |
| 116 | Batteurs 06 | Baseball Team 6 |
| 117 | Batteurs 07 | Baseball Team 7 |
| 118 | Batteurs 08 | Baseball Team 8 |
| 121 | Coureurs pantelants | Egg and Spooners |
| 122 | Coureurs poussifs | Race Walkers |
| 123 | Coureurs fringants | Sprint Finishers |
| 124 | Tombeurs de records | Block Bolters |
| 125 | Rois de la piste | Mach 1 Athletic |
| 126 | Coureurs 06 | Athletic Team 6 |
| 127 | Coureurs 07 | Athletic Team 7 |
| 128 | Coureurs 08 | Athletic Team 8 |
| 131 | Tennismen frimeurs | Love Allers |
| 132 | Tennismen amateurs | Unseeded Tennis Club |
| 133 | Tennismen acharnés | Tennis Bawlers |
| 134 | Princes du filet | Smash Servers |
| 135 | As de l'ace | Tennis Aces |
| 136 | Tennismen 06 | Tennis Team 6 |
| 137 | Tennismen 07 | Tennis Team 7 |
| 138 | Tennismen 08 | Tennis Team 8 |
| 141 | Cyclistes crevés | Stabilisers |
| 142 | Amateurs de tricycle | Penny Farthings |
| 143 | Cyclotouristes | Free Wheelers |
| 144 | Pédaleurs en pente | Top Gears |
| 145 | Vélos en roue levée | Wheelies |
| 146 | Cyclistes 06 | Cycle Club Team 6 |
| 151 | Judokas pleurnichards | Judo Wimps |
| 152 | Ceintures jaunes | Tap Outers |
| 153 | Judokas forcenés | Arm Lockers |
| 154 | Rois du tatami | Hip Throwers |
| 155 | Ceintures noires | Black Belters |
| 156 | Judokas 06 | Judo Team 6 |
| 157 | Judokas 07 | Judo Team 7 |
| 158 | Judokas 08 | Judo Team 8 |
| 161 | Kendokas peureux | Paper Cutters |
| 162 | Kendokas maladroits | Butter Knifers |
| 163 | Sabreurs en bambou | Swash Bucklers |
| 164 | Fines lames du kendo | Sword Fighters |
| 165 | Samouraïs du kendo | Kendo Samurai |
| 166 | Kendokas 06 | Kendo Team 6 |
| 171 | Basketteurs nains | Rebounders |
| 172 | Basketteurs rookies | Basketball Lobbers |
| 173 | Princes du panier | Alley Oopers |
| 174 | Rois du dunk | Basket Dunkers |
| 175 | Stars du basket | Basketball Allstars |
| 176 | Basketteurs 06 | Basketball Team 6 |
| 177 | Basketteurs 07 | Basketball Team 7 |
| 178 | Basketteurs 08 | Basketball Team 8 |
| 181 | Enclumes du bassin | Float Kickers |
| 182 | Pierres du bassin | Doggy Paddlers |
| 183 | Rois du petit bassin | Butterfly United |
| 184 | Crawleurs invétérés | Strokes of Genius |
| 185 | Poissons volants | Shark Hunters |
| 186 | Nageurs 06 | Swimming Club Team 6 |
| 191 | Dessinateurs ratés | Sketchy Sketchers |
| 192 | Barbouilleurs | Grafitti Boyz |
| 193 | Caricaturistes | Impressionists |
| 194 | Bons dessinateurs | Pencil Leaders |
| 195 | Mangakas à la mode | Brush Rulers |
| 196 | Mangakas 06 | Comic Club Team 6 |
| 201 | Nuls au go | Chess Prawns |
| 202 | Débutants au go | White Horseys |
| 203 | Amateurs de go | Hobby Chess Club |
| 204 | Joueurs de go | Chess Club Knights |
| 205 | Champions de go | Chess Kings |
| 206 | Joueurs de go 06 | Chess Club Team 6 |
| 211 | Pigistes somnolents | Paparazzi Pappers |
| 212 | Apprentis reporters | Free Circulars |
| 213 | Journalistes | Tabloid Scandals |
| 214 | Editorialistes | Short Handers |
| 215 | Rédacteurs en chef | Top Reporters |
| 216 | Journalistes 06 | Newspaper Team 6 |
| 221 | Rugbymen incapables | Rugby Dead Ballers |
| 222 | Rugbymen médiocres | Rugby Converters |
| 223 | Rois de la mêlée | Rugby Forwards |
| 224 | Marqueurs d'essais | Rugby Tryers |
| 225 | Seigneurs de l'ovalie | Grand Slammers |
| 226 | Rugbymen 06 | Rugby Team 6 |
| 227 | Rugbymen 07 | Rugby Team 7 |
| 228 | Rugbymen 08 | Rugby Team 8 |
| 231 | Mauvais supporters | Mood Breakers |
| 232 | Fans défaitistes | Pep Talkers |
| 233 | Supporters actifs | Go Go Gainers |
| 234 | Fans dévoués | Spirit Lifters |
| 235 | Fans indéfectibles | Cheer Champions |
| 236 | Supporters 06 | Cheer Team 6 |
| 237 | Supporters 07 | Cheer Team 7 |
| 238 | Supporters 08 | Cheer Team 8 |
| 241 | Cancres rêveurs | Lazy Go Home Club |
| 242 | Cancres capricieux | Fickle Go Home Club |
| 243 | Cancres joyeux | Easy Go Home Club |
| 244 | Cancres dragueurs | Smart Go Home Club |
| 245 | Cancres populaires | Go Home Icons |
| 246 | Cancres 06 | Go Home Team 6 |
| 251 | Flèches d'Inabikari | Flash Arrows |
| 252 | Mur d'Inabikari | Flash Shields |
| 253 | Lances d'Inabikari | Flash Spears |
| 254 | Canons d'Inabikari | Flash Guns |
| 255 | Bombes d'Inabikari | Flash Bombs |
| 256 | Fusées d'Inabikari | Flash Rockets |
| 257 | Jets d'Inabikari | Flash Jets |
| 258 | Tanks d'Inabikari | Flash Tanks |
| 259 | Equipe Layton | Layton's Team |
| 260 | Equipe Layton | Layton's Team |
| 271 | Apprentis d'Inabikari | Flash Babes |
| 272 | Novices d'Inabikari | Flash Kids |
| 273 | Gamins d'Inabikari | Flash Boys |
| 274 | Jeunes d'Inabikari | Flash Youngsters |
| 275 | Espoirs d'Inabikari | Flash Bloods |
| 276 | Brutes d'Inabikari | Flash Power |
| 277 | Ombres d'Inabikari | Flash Shades |
| 278 | Braves d'Inabikari | Flash Knights |
| 279 | Rois d'Inabikari | Flash Kings |
| 280 | Démons d'Inabikari | Flash Devils |
| 505 | Best of Inazuma | Inazuma 08 |
| 509 | Bon vieux Kirkwood | Old Kirkwood |
| 510 | Sélection Qualif. A | FF Regional Pick A |
| 511 | Sélection FF A | FF National Pick A |
| 521 | Super Lunettes | Glasses |
| 523 | Sélection Qualif. B | FF Regional Pick B |
| 524 | Sélection FF B | FF National Pick B |
| 533 | Chauffeurs de banc 1 | Benchers 1 |
| 534 | Chauffeurs de banc 2 | Benchers 2 |
| 535 | Chauffeurs de banc 3 | Benchers 3 |
| 541 | Types suspects | Strange Guys |
| 588 | Battes à sable | Baseball All Stars |
| 589 | Les Locaux | Inazuma Town |
| 599 | L'air de rien | The Windies |
| 600 | Hommes des bois | The Woods |
| 601 | Feux follets | The Fires |
| 602 | Terre à terre | The Mountains |
| 999 | Raimon | Raimon |

## Zones de la carte générale

Noms officiels (`data_iz/logic/fr/gmapbase.dat`, n° 1 à 7) : Raimon, Commerces, Tour, Rivière, Quartier résidentiel, Gare, Royal Academy. Chapitre d'ouverture d'après les
scènes qui affichent « … a été ajouté(e) à la carte » (chapitre de la scène dans `DEBUG_SCRIPT_LIST.txt`).

| Zone | Zone (EN) | Ouverte au chapitre | Scène |
|---|---|---|---|
| Raimon | Raimon Jr High | départ | — |
| Commerces | Shopping area | 4 | 92040500 |
| Tour | Tower | 1 | 92010550 |
| Rivière | River bank | 2 | 92020400 |
| Quartier résidentiel | Residential area | 5 | 92051200 |
| Gare | Station | 3 | 92031400 |
| Royal Academy | Royal Academy | ? (visite d'histoire ?) | — |

## Cartes (94)

Liens lus dans les scripts de carte (`script/fr/mrXXyYY.mbld` : sorties `0x4027` et portes `0x4021`, 🔒 =
clé exigée). Seules les cartes `mr01` à `mr06` existent dans la ROM (les `mr07`–`mr18` de
`SCRIPTINFOMAP.TXT` n'ont aucun fichier). Zone `mr04` / `mr06` déduite des liens (derrière la gare). **Lieu** :
nom officiel affiché au-dessus de la mini-carte (table de l'ARM9, C54) ; entre crochets, traduction de Claude pour
les cartes sans nom (terrain de la Royal Academy, centre d'entraînement, cartes de test).

| Carte | Zone | Nom de développement (JP) | Lieu (FR) | Lieu (EN) | Mène à | Coffres |
|---|---|---|---|---|---|---|
| mr01b01 | Raimon | — | Porte principale | Front Gate | mr01b04, mr01b06, mr01b91, mr01i01, mr01i02, mr01i08, mr01i11, mr02b02, mr05d00 | 1, 2, 3, 5, 6 |
| mr01b02 | Raimon | — | Courts de tennis | Tennis Courts | mr01b03, mr01b05, mr01i01, mr01i05 | 11, 12, 13, 14, 15 |
| mr01b03 | Raimon | — | Terrain de base-ball | Baseball Field | mr01b02, mr01b04, mr01i20 🔒72 | 21, 22, 23, 24, 25 |
| mr01b04 | Raimon | — | Foyer sportif | Sport Clubs | mr01b01, mr01b03, mr01b07, mr01b51, mr01b52, mr01i08, mr01i11, mr01i12 🔒68, mr01i13 🔒69, mr01i14 🔒70, mr01i15 🔒71 | 31, 32, 33, 34, 35 |
| mr01b05 | Raimon | — | Foyer culturel | Culture Clubs | mr01b02, mr01b06, mr01i23, mr01i25 🔒73, mr01i26 | 41, 42, 43, 44, 45 |
| mr01b06 | Raimon | — | Gymnase | Gym | mr01b01, mr01b05, mr01b51, mr01b52, mr01i16, mr01i19 🔒74 | 51, 52, 53, 54, 55 |
| mr01b07 | Raimon | 稲妻町 病院 | Hôpital （cour） | Inazuma Hospital | mr01b04, mr01i29 | 61, 62, 63, 64 |
| mr01b51 | Raimon | — | Porte principale | Front Gate | mr01b04, mr01b06, mr01b91, mr01i01, mr01i02, mr01i08, mr01i11, mr02b02, mr05d00 | 1, 2, 3, 5, 6 |
| mr01b52 | Raimon | — | Porte principale | Front Gate | mr01b04, mr01b06, mr01b91, mr01i01, mr01i02, mr01i08, mr01i11, mr02b02, mr05d00 | 1, 2, 3, 5, 6 |
| mr01b91 | Raimon | — | [?] | — | mr01b04, mr01b06, mr01i01, mr01i02, mr01i11, mr02b02 | — |
| mr01i01 | Raimon | — | Bâtiment princip. rdc | Main Bldg GF | mr01b01, mr01b02, mr01b51, mr01b52, mr01i02 | 71, 72 |
| mr01i02 | Raimon | — | Bâtiment princip. 1er | Main Bldg 1F Yr 2 | mr01i01, mr01i03 | 81, 82 |
| mr01i03 | Raimon | — | Bâtiment princip. 2e | Main Bldg 2F | mr01i02, mr01i04 | 91, 92, 93, 94 |
| mr01i04 | Raimon | — | Bâtiment princip. toit | Main Bldg Roof | mr01i03 | 101 |
| mr01i05 | Raimon | — | Aile nord rdc | North Bldg GF | mr01b02, mr01i06 | 111, 112 |
| mr01i06 | Raimon | — | Aile nord 1er | North Bldg 1F Yr 3 | mr01i05, mr01i07 | 121 |
| mr01i07 | Raimon | — | Aile nord 2e | North Bldg 2F Yr 3 | mr01i06 | 131 |
| mr01i08 | Raimon | — | Aile ouest rdc | West Bldg GF | mr01b01, mr01b04, mr01b51, mr01b52, mr01i09 | 141, 142 |
| mr01i09 | Raimon | — | Aile ouest 1er | West Bldg 1F Yr 1 | mr01i08, mr01i10 | 151 |
| mr01i10 | Raimon | — | Aile ouest 2e | West Bldg 2F Yr 1 | mr01i09 | 161 |
| mr01i11 | Raimon | — | Local du club | Football Club | mr01b01, mr01b04, mr02b02 | — |
| mr01i12 | Raimon | — | Club de base-ball | Baseball Club | mr01b04 | 181, 182 |
| mr01i13 | Raimon | — | Club de tennis | Tennis Club | mr01b04 | 191, 192 |
| mr01i14 | Raimon | — | Club d'athlétisme | Athletics Club | mr01b04 | 201, 202 |
| mr01i15 | Raimon | — | Club de cyclisme | Cycling Club | mr01b04 | 211, 212 |
| mr01i16 | Raimon | — | Squat | Gym Hideout | mr01b06, mr01i17 | 221, 222, 223 |
| mr01i17 | Raimon | — | Rue confiserie | Sweet Shop Area | mr01i16, mr01i18 | 231, 232 |
| mr01i18 | Raimon | — | Confiserie | Sweet Shop | mr01i17 | — |
| mr01i19 | Raimon | — | Gymnase （intérieur） | Gym | mr01b06, mr01i30 🔒76, mr01i31 | 251, 252, 253, 254, 255 |
| mr01i20 | Raimon | — | Club de sumo | Sumo Club | mr01b03, mr01i21 | 261, 262 |
| mr01i21 | Raimon | — | Club de judo | Judo Club | mr01i20, mr01i22 | 271, 272 |
| mr01i22 | Raimon | — | Club de kendo | Kendo Club | mr01i21 | 281, 282, 283 |
| mr01i23 | Raimon | — | Club de manga | Comic & Chess Clubs | mr01b05, mr01i24 | 291 |
| mr01i24 | Raimon | — | Club de journalisme | Newspaper Club | mr01i23 | 301 |
| mr01i25 | Raimon | — | Club de natation | Swimming Club | mr01b05 | 311, 312 |
| mr01i26 | Raimon | — | Vestiaire | Changing Room | mr01b05 | 321 |
| mr01i27 | Raimon | 病院 ３Ｆ夕香病室 | Hôpital 1er | Hospital 1F | mr01i28, mr01i29 | 331 |
| mr01i28 | Raimon | — | Hôpital 2e | Hospital 2F | mr01i27 | 341 |
| mr01i29 | Raimon | 病院 １Ｆロビー | Hôpital （hall） | Hospital GF | mr01b07, mr01i27 | 351 |
| mr01i30 | Raimon | — | Remise 1er | Gym Storeroom 1F | mr01i19, mr01i31 | 361, 362 |
| mr01i31 | Raimon | — | Remise rdc | Gym Storeroom GF | mr01i19, mr01i30 | 371, 372, 373 |
| mr01i98 | Raimon | — | [?] | — |  | — |
| mr01i99 | Raimon | — | [?] | — |  | — |
| mr02b02 | Tour | 鉄塔 | Tour | Tower | mr01i02, mr02b13, mr02i11 🔒75 | 381, 382, 383, 384 |
| mr02b03 | Rivière | 河川敷 鉄橋側 | Terrain rivière | River Bank Pitch | mr02b04 | 391, 392, 393, 394, 395 |
| mr02b04 | Rivière | 河川敷 イナズマオブジェ側 | Rivière | River Bank | mr02b03 | 401, 402, 403, 404, 405 |
| mr02b05 | Quartier résidentiel | 住宅街 | Résidences | Neighbourhood | mr02i12 | 411, 412, 413, 414 |
| mr02b07 | Gare | 駅前 | Place de la gare | Inazuma Station | mr02i13, mr02i14, mr04b01, mr06b01 | 421, 422, 423, 424, 425 |
| mr02b08 | Commerces | 商店街 | Commerces | Shopping Area | mr02b09, mr02b11, mr02i01, mr02i02, mr02i03, mr02i04, mr02i08 | 431, 432, 433, 434 |
| mr02b09 | Commerces | 商店街 アーケード内 | Arcades | Shopping Arcade | mr02b07, mr02b08, mr02b10, mr02i05, mr02i06, mr02i07 | 441, 442, 443, 444 |
| mr02b10 | Commerces | 商店街 倉庫前 | Hangar | Warehouse | mr02b09, mr02i10 | 451 |
| mr02b11 | Commerces | 商店街 キャバレー前 | Ruelle com. | Entertainment Alley | mr02b08, mr02b12 | 461, 462 |
| mr02b12 | Commerces | 商店街 グラウンド前 | Terrain rue com. | Spare Ground | mr02b11 | 471, 472 |
| mr02b13 | Tour | 鉄塔 上部 | Etage de la tour | Tower Top | mr02b02 | 481 |
| mr02b91 | Tour | 鉄塔（夕方） | Tour | Tower | mr01i02, mr02b92, mr02i11 🔒75 | 381, 382, 383, 384 |
| mr02b92 | Tour | 鉄塔 上部（夕方） | Etage de la tour | Tower Top | mr02b91 | 481 |
| mr02i01 | Commerces | 商店街 コンビニ | Supérette com. | Store | mr02b08 | — |
| mr02i02 | Commerces | 商店街 スポーツショップ（小） | Magasin de sport | Sports Shop | mr02b08 | — |
| mr02i03 | Commerces | 商店街 薬局 | Pharmacie com. | Chemist | mr02b08 | — |
| mr02i04 | Commerces | 商店街 プラモ屋 | Boutique modélisme | Model Shop | mr02b08 | 521 |
| mr02i05 | Commerces | 商店街 ラーメン屋 | Restau. de nouilles | Rai Rai Noodles | mr02b09 | 531 |
| mr02i06 | Commerces | 商店街 ゲームショップ | Magasin de jeux | Game Shop | mr02b09 | 541 |
| mr02i07 | Commerces | 商店街 スポーツショップ（大） | Grand mag. de sport | Big Sports Shop | mr02b09 | — |
| mr02i08 | Commerces | 商店街 メイド喫茶 | Café | Maid Café | mr02b08, mr02i09 🔒67 | 561 |
| mr02i09 | Commerces | メイド喫茶内コンピュータールーム | Salle d'info. | Computer Room | mr02i08 | — |
| mr02i10 | Commerces | 商店街 倉庫内部 | Hangar secret | Secret Warehouse | mr02b10 | 581 |
| mr02i11 | Tour | 鉄塔小屋 内部 | Cabane de la tour | Tower Hut | mr02b02, mr02b91 | 591, 592, 593, 594 |
| mr02i12 | Quartier résidentiel | 円堂家1F リビング | Maison de Mark | Mark's House | mr02b05 | — |
| mr02i13 | Gare | 駅前 コンビニ | Supérette de la gare | Store | mr02b07 | — |
| mr02i14 | Gare | 駅前 薬局 | Pharmacie de la gare | Chemist | mr02b07 | — |
| mr03b01 | Royal Academy | 帝国学園 正門前 | Entrée Roy. Ac. | Royal Academy Gate | mr03i01 | 271 |
| mr03i01 | Royal Academy | 帝国学園 内部通路 | Couloir Roy. Ac. | Royal Academy | mr03b01 | 611 |
| mr03i02 | ? | — | [?] | — |  | — |
| mr04b01 | Gare (déduit des liens) | — | Terrain Zeus | Zeus Pitch | mr02b07, mr04i01 | 621, 622, 623, 624 |
| mr04i01 | Gare (déduit des liens) | — | Couloir du stade | Zeus Corridor | mr04b01, mr04i02, mr04i03, mr04i04, mr04i05 | — |
| mr04i02 | Gare (déduit des liens) | — | Vestiaire 1 | Changing Room 1 | mr04i01, mr04i06 | — |
| mr04i03 | Gare (déduit des liens) | — | Vestiaire 2 | Changing Room 2 | mr04i01 | — |
| mr04i04 | Gare (déduit des liens) | — | Salle de contrôle | Zeus Guard Room | mr04i01 | — |
| mr04i05 | Gare (déduit des liens) | — | Bureau de Dark | Dark's Office | mr04i01 | — |
| mr04i06 | Gare (déduit des liens) | — | Entrée Inabikari | Flash Reception | mr04i02 | — |
| mr05d00 | Centre Inabikari ? (hypothèse) | — | [?] | — | mr01b01, mr01b51, mr01b52, mr05d01, mr05d03, mr05d05, mr05d07, mr05d09, mr05d11 | — |
| mr05d01 | Centre Inabikari ? (hypothèse) | — | [?] | — | mr05d02 | — |
| mr05d02 | Centre Inabikari ? (hypothèse) | — | [?] | — |  | — |
| mr05d03 | Centre Inabikari ? (hypothèse) | — | [?] | — | mr05d04 | — |
| mr05d04 | Centre Inabikari ? (hypothèse) | — | [?] | — |  | — |
| mr05d05 | Centre Inabikari ? (hypothèse) | — | [?] | — | mr05d06 | — |
| mr05d06 | Centre Inabikari ? (hypothèse) | — | [?] | — |  | — |
| mr05d07 | Centre Inabikari ? (hypothèse) | — | [?] | — | mr05d08 | — |
| mr05d08 | Centre Inabikari ? (hypothèse) | — | [?] | — |  | — |
| mr05d09 | Centre Inabikari ? (hypothèse) | — | [?] | — | mr05d10 | — |
| mr05d10 | Centre Inabikari ? (hypothèse) | — | [?] | — |  | — |
| mr05d11 | Centre Inabikari ? (hypothèse) | — | [?] | — | mr05d12 | — |
| mr05d12 | Centre Inabikari ? (hypothèse) | — | [?] | — |  | — |
| mr06b01 | Gare (déduit des liens) | — | Collège Wild | Wild Jr High | mr02b07 | 691, 692 |

## Coffres (142)

Coffres placés par les cartes (`mrXXyYYobj.dat`, fiche de type 3) et contenu lu dans `treasurebox.dat`. Les
142 numéros placés sur les cartes sont exactement les 142 coffres non vides ; les autres
cases ne servent pas. Les numéros vont par blocs de 10 par carte. « Ch. » = chapitre d'ouverture de la zone
(hypothèse : une pièce peut ne s'ouvrir que plus tard, ou être fermée à clé, voir « Cartes »).

| Coffre | Carte(s) | Zone | Lieu (FR, non officiel) | Ch. | Objet | Nom (FR) | Nom (EN) | Catégorie | Quantité |
|---|---|---|---|---|---|---|---|---|---|
| 1 | mr01b01, mr01b51, mr01b52 | Raimon | Porte principale | 1 | 1 | Eau minérale | Mineral water | soin (boisson) | 1 |
| 2 | mr01b01, mr01b51, mr01b52 | Raimon | Porte principale | 1 | 16 | Boulette de riz | Rice ball | soin (nourriture) | 1 |
| 3 | mr01b01, mr01b51, mr01b52 | Raimon | Porte principale | 1 | 12 | Barre énergétique | Stamina bar | soin (nourriture) | 1 |
| 5 | mr01b01, mr01b51, mr01b52 | Raimon | Porte principale | 1 | 3 | Cocktail vitaminé | Super water | soin (boisson) | 1 |
| 6 | mr01b01, mr01b51, mr01b52 | Raimon | Porte principale | 1 | 245 | Bracelet de combattant | Courage bracelet | bracelet | 1 |
| 11 | mr01b02 | Raimon | Courts de tennis | 1 | 9 | Lait | Milk | soin (boisson) | 1 |
| 12 | mr01b02 | Raimon | Courts de tennis | 1 | 11 | Barre de céréales | Cookie bar | soin (nourriture) | 1 |
| 13 | mr01b02 | Raimon | Courts de tennis | 1 | 171 | Crampons de jouvence | Youth boots | crampons | 1 |
| 14 | mr01b02 | Raimon | Courts de tennis | 1 | 21 | Brochette | Fine veggies | soin (nourriture, gros) | 1 |
| 15 | mr01b02 | Raimon | Courts de tennis | 1 | 174 | Crampons de spécialiste | Master shoes | crampons | 1 |
| 21 | mr01b03 | Raimon | Terrain de base-ball | 1 | 9 | Lait | Milk | soin (boisson) | 1 |
| 22 | mr01b03 | Raimon | Terrain de base-ball | 1 | 127 | Maillot de ténacité | Graft kit | maillot | 1 |
| 23 | mr01b03 | Raimon | Terrain de base-ball | 1 | 12 | Barre énergétique | Stamina bar | soin (nourriture) | 1 |
| 24 | mr01b03 | Raimon | Terrain de base-ball | 1 | 242 | Bracelet robuste | Strength bracelet | bracelet | 1 |
| 25 | mr01b03 | Raimon | Terrain de base-ball | 1 | 377 | Batte toute-puissante | Utter Gutsiness Bat | manuel de technique | 1 |
| 31 | mr01b04 | Raimon | Foyer sportif | 1 | 9 | Lait | Milk | soin (boisson) | 1 |
| 32 | mr01b04 | Raimon | Foyer sportif | 1 | 251 | Bracelet de jouvence | Youth bracelet | bracelet | 1 |
| 33 | mr01b04 | Raimon | Foyer sportif | 1 | 2 | Boisson de sport | Sports drink | soin (boisson) | 1 |
| 34 | mr01b04 | Raimon | Foyer sportif | 1 | 12 | Barre énergétique | Stamina bar | soin (nourriture) | 1 |
| 35 | mr01b04 | Raimon | Foyer sportif | 1 | 401 | Tornades | Whirlwind | manuel de technique | 1 |
| 41 | mr01b05 | Raimon | Foyer culturel | 1 | 11 | Barre de céréales | Cookie bar | soin (nourriture) | 1 |
| 42 | mr01b05 | Raimon | Foyer culturel | 1 | 1 | Eau minérale | Mineral water | soin (boisson) | 1 |
| 43 | mr01b05 | Raimon | Foyer culturel | 1 | 68 | Clé du club de base-ball | Baseball club key | objet clé | 1 |
| 44 | mr01b05 | Raimon | Foyer culturel | 1 | 13 | Super tablette | Hyper bar | soin (nourriture) | 1 |
| 45 | mr01b05 | Raimon | Foyer culturel | 1 | 249 | Bracelet sacré | Sacred bracelet | bracelet | 1 |
| 51 | mr01b06 | Raimon | Gymnase | 1 | 69 | Clé du club de tennis | Tennis club key | objet clé | 1 |
| 52 | mr01b06 | Raimon | Gymnase | 1 | 12 | Barre énergétique | Stamina bar | soin (nourriture) | 1 |
| 53 | mr01b06 | Raimon | Gymnase | 1 | 464 | Pointillé | F-Dot Prison | formation | 1 |
| 54 | mr01b06 | Raimon | Gymnase | 1 | 335 | Scanner défense | Defence Scan | manuel de technique | 1 |
| 55 | mr01b06 | Raimon | Gymnase | 1 | 124 | Maillot du large | Ocean kit | maillot | 1 |
| 61 | mr01b07 | Raimon | Hôpital （cour） | 1 | 513 | 熱血ポイント | 熱血ポイント | points (512 友情ポイント « points d'amitié », 513 熱血ポイント : monnaie ?) | 140 |
| 62 | mr01b07 | Raimon | Hôpital （cour） | 1 | 11 | Barre de céréales | Cookie bar | soin (nourriture) | 1 |
| 63 | mr01b07 | Raimon | Hôpital （cour） | 1 | 292 | Détriplement | Clone Faker | manuel de technique | 1 |
| 64 | mr01b07 | Raimon | Hôpital （cour） | 1 | 21 | Brochette | Fine veggies | soin (nourriture, gros) | 1 |
| 71 | mr01i01 | Raimon | Bâtiment princip. rdc | 1 | 513 | 熱血ポイント | 熱血ポイント | points (512 友情ポイント « points d'amitié », 513 熱血ポイント : monnaie ?) | 60 |
| 72 | mr01i01 | Raimon | Bâtiment princip. rdc | 1 | 13 | Super tablette | Hyper bar | soin (nourriture) | 1 |
| 81 | mr01i02 | Raimon | Bâtiment princip. 1er | 1 | 1 | Eau minérale | Mineral water | soin (boisson) | 1 |
| 82 | mr01i02 | Raimon | Bâtiment princip. 1er | 1 | 11 | Barre de céréales | Cookie bar | soin (nourriture) | 1 |
| 91 | mr01i03 | Raimon | Bâtiment princip. 2e | 1 | 513 | 熱血ポイント | 熱血ポイント | points (512 友情ポイント « points d'amitié », 513 熱血ポイント : monnaie ?) | 70 |
| 92 | mr01i03 | Raimon | Bâtiment princip. 2e | 1 | 36 | Magazine de foot | Football magazine | document | 1 |
| 93 | mr01i03 | Raimon | Bâtiment princip. 2e | 1 | 3 | Cocktail vitaminé | Super water | soin (boisson) | 1 |
| 94 | mr01i03 | Raimon | Bâtiment princip. 2e | 1 | 210 | Gants Zeus | Divine gloves | gants | 1 |
| 101 | mr01i04 | Raimon | Bâtiment princip. toit | 1 | 478 | Pressing | B-Pressure | formation (0x11, autre type) | 1 |
| 111 | mr01i05 | Raimon | Aile nord rdc | 1 | 3 | Cocktail vitaminé | Super water | soin (boisson) | 1 |
| 112 | mr01i05 | Raimon | Aile nord rdc | 1 | 167 | Crampons de 7 lieues | Falcon shoes | crampons | 1 |
| 121 | mr01i06 | Raimon | Aile nord 1er | 1 | 308 | Feinte de la taupe | Mole Fake | manuel de technique | 1 |
| 131 | mr01i07 | Raimon | Aile nord 2e | 1 | 13 | Super tablette | Hyper bar | soin (nourriture) | 1 |
| 141 | mr01i08 | Raimon | Aile ouest rdc | 1 | 2 | Boisson de sport | Sports drink | soin (boisson) | 1 |
| 142 | mr01i08 | Raimon | Aile ouest rdc | 1 | 12 | Barre énergétique | Stamina bar | soin (nourriture) | 1 |
| 151 | mr01i09 | Raimon | Aile ouest 1er | 1 | 255 | Bracelet de vivacité | Life bracelet | bracelet | 1 |
| 161 | mr01i10 | Raimon | Aile ouest 2e | 1 | 325 | Séisme | Earthquake | manuel de technique | 1 |
| 181 | mr01i12 | Raimon | Club de base-ball | 1 | 168 | Crampons de choc | Impact shoes | crampons | 1 |
| 182 | mr01i12 | Raimon | Club de base-ball | 1 | 364 | Tir comète | Comet Shot | manuel de technique | 1 |
| 191 | mr01i13 | Raimon | Club de tennis | 1 | 302 | Tatou géant | Super Armadillo | manuel de technique | 1 |
| 192 | mr01i13 | Raimon | Club de tennis | 1 | 132 | Maillot de gentleman | Gentleman's kit | maillot | 1 |
| 201 | mr01i14 | Raimon | Club d'athlétisme | 1 | 11 | Barre de céréales | Cookie bar | soin (nourriture) | 1 |
| 202 | mr01i14 | Raimon | Club d'athlétisme | 1 | 220 | Gants de victoire | Victory gloves | gants | 1 |
| 211 | mr01i15 | Raimon | Club de cyclisme | 1 | 21 | Brochette | Fine veggies | soin (nourriture, gros) | 1 |
| 212 | mr01i15 | Raimon | Club de cyclisme | 1 | 513 | 熱血ポイント | 熱血ポイント | points (512 友情ポイント « points d'amitié », 513 熱血ポイント : monnaie ?) | 900 |
| 221 | mr01i16 | Raimon | Squat | 1 | 2 | Boisson de sport | Sports drink | soin (boisson) | 1 |
| 222 | mr01i16 | Raimon | Squat | 1 | 12 | Barre énergétique | Stamina bar | soin (nourriture) | 1 |
| 223 | mr01i16 | Raimon | Squat | 1 | 307 | Holo-dribble | Afterimage | manuel de technique | 1 |
| 231 | mr01i17 | Raimon | Rue confiserie | 1 | 2 | Boisson de sport | Sports drink | soin (boisson) | 1 |
| 232 | mr01i17 | Raimon | Rue confiserie | 1 | 466 | Arc et flèche | F-Bow & Arrow | formation | 1 |
| 251 | mr01i19 | Raimon | Gymnase （intérieur） | 1 | 513 | 熱血ポイント | 熱血ポイント | points (512 友情ポイント « points d'amitié », 513 熱血ポイント : monnaie ?) | 375 |
| 252 | mr01i19 | Raimon | Gymnase （intérieur） | 1 | 170 | Crampons ciel bleu | Blue sky boots | crampons | 1 |
| 253 | mr01i19 | Raimon | Gymnase （intérieur） | 1 | 21 | Brochette | Fine veggies | soin (nourriture, gros) | 1 |
| 254 | mr01i19 | Raimon | Gymnase （intérieur） | 1 | 129 | Maillot de champion | Majestic kit | maillot | 1 |
| 255 | mr01i19 | Raimon | Gymnase （intérieur） | 1 | 140 | Maillot de feu | Flame kit | maillot | 1 |
| 261 | mr01i20 | Raimon | Club de sumo | 1 | 477 | Percée | B-Breakthrough | formation (0x11, autre type) | 1 |
| 262 | mr01i20 | Raimon | Club de sumo | 1 | 3 | Cocktail vitaminé | Super water | soin (boisson) | 1 |
| 271 | mr01i21, mr03b01 | Raimon | Club de judo | 1 | 121 | Maillot coup de vent | Flurry kit | maillot | 1 |
| 272 | mr01i21 | Raimon | Club de judo | 1 | 329 | Balle factice | Fake Ball | manuel de technique | 1 |
| 281 | mr01i22 | Raimon | Club de kendo | 1 | 513 | 熱血ポイント | 熱血ポイント | points (512 友情ポイント « points d'amitié », 513 熱血ポイント : monnaie ?) | 412 |
| 282 | mr01i22 | Raimon | Club de kendo | 1 | 221 | Gants de passion | Prestige gloves | gants | 1 |
| 283 | mr01i22 | Raimon | Club de kendo | 1 | 403 | Griffes bestiales | Wild Claw | manuel de technique | 1 |
| 291 | mr01i23 | Raimon | Club de manga | 1 | 337 | Sosie | Doppelganger | manuel de technique | 1 |
| 301 | mr01i24 | Raimon | Club de journalisme | 1 | 480 | Aile droite | B-Right wing | formation (0x11, autre type) | 1 |
| 311 | mr01i25 | Raimon | Club de natation | 1 | 373 | Tir psychique | Psycho Shot | manuel de technique | 1 |
| 312 | mr01i25 | Raimon | Club de natation | 1 | 3 | Cocktail vitaminé | Super water | soin (boisson) | 1 |
| 321 | mr01i26 | Raimon | Vestiaire | 1 | 73 | Clé du club de natation | Swimming club key | objet clé | 1 |
| 331 | mr01i27 | Raimon | Hôpital 1er | 1 | 172 | Crampons tendance | Smart boots | crampons | 1 |
| 341 | mr01i28 | Raimon | Hôpital 2e | 1 | 13 | Super tablette | Hyper bar | soin (nourriture) | 1 |
| 351 | mr01i29 | Raimon | Hôpital （hall） | 1 | 3 | Cocktail vitaminé | Super water | soin (boisson) | 1 |
| 361 | mr01i30 | Raimon | Remise 1er | 1 | 253 | Bracelet de victoire | Victory bracelet | bracelet | 1 |
| 362 | mr01i30 | Raimon | Remise 1er | 1 | 21 | Brochette | Fine veggies | soin (nourriture, gros) | 1 |
| 371 | mr01i31 | Raimon | Remise rdc | 1 | 169 | Crampons d'Inazuma | Inazuma boots | crampons | 1 |
| 372 | mr01i31 | Raimon | Remise rdc | 1 | 260 | Bracelet clinquant | Flashy bracelet | bracelet | 1 |
| 373 | mr01i31 | Raimon | Remise rdc | 1 | 179 | Crampons de feu | Flame boots | crampons | 1 |
| 381 | mr02b02, mr02b91 | Tour | Tour | 1 | 256 | Bracelet populaire | Popular bracelet | bracelet | 1 |
| 382 | mr02b02, mr02b91 | Tour | Tour | 1 | 513 | 熱血ポイント | 熱血ポイント | points (512 友情ポイント « points d'amitié », 513 熱血ポイント : monnaie ?) | 480 |
| 383 | mr02b02, mr02b91 | Tour | Tour | 1 | 21 | Brochette | Fine veggies | soin (nourriture, gros) | 1 |
| 384 | mr02b02, mr02b91 | Tour | Tour | 1 | 370 | Tir glacial | Freeze Shot | manuel de technique | 1 |
| 391 | mr02b03 | Rivière | Terrain rivière | 2 | 1 | Eau minérale | Mineral water | soin (boisson) | 1 |
| 392 | mr02b03 | Rivière | Terrain rivière | 2 | 513 | 熱血ポイント | 熱血ポイント | points (512 友情ポイント « points d'amitié », 513 熱血ポイント : monnaie ?) | 65 |
| 393 | mr02b03 | Rivière | Terrain rivière | 2 | 143 | Maillot champêtre | Meadow kit | maillot | 1 |
| 394 | mr02b03 | Rivière | Terrain rivière | 2 | 13 | Super tablette | Hyper bar | soin (nourriture) | 1 |
| 395 | mr02b03 | Rivière | Terrain rivière | 2 | 160 | Crampons Zeus | Divine boots | crampons | 1 |
| 401 | mr02b04 | Rivière | Rivière | 2 | 11 | Barre de céréales | Cookie bar | soin (nourriture) | 1 |
| 402 | mr02b04 | Rivière | Rivière | 2 | 479 | Diagonale | B-Slash | formation (0x11, autre type) | 1 |
| 403 | mr02b04 | Rivière | Rivière | 2 | 74 | Clé du gymnase | Gym key | objet clé | 1 |
| 404 | mr02b04 | Rivière | Rivière | 2 | 513 | 熱血ポイント | 熱血ポイント | points (512 友情ポイント « points d'amitié », 513 熱血ポイント : monnaie ?) | 1050 |
| 405 | mr02b04 | Rivière | Rivière | 2 | 250 | Bracelet du bonheur | Lucky bracelet | bracelet | 1 |
| 411 | mr02b05 | Quartier résidentiel | Résidences | 5 | 513 | 熱血ポイント | 熱血ポイント | points (512 友情ポイント « points d'amitié », 513 熱血ポイント : monnaie ?) | 125 |
| 412 | mr02b05 | Quartier résidentiel | Résidences | 5 | 21 | Brochette | Fine veggies | soin (nourriture, gros) | 1 |
| 413 | mr02b05 | Quartier résidentiel | Résidences | 5 | 12 | Barre énergétique | Stamina bar | soin (nourriture) | 1 |
| 414 | mr02b05 | Quartier résidentiel | Résidences | 5 | 386 | Balle de terre | Dirt Ball | manuel de technique | 1 |
| 421 | mr02b07 | Gare | Place de la gare | 3 | 2 | Boisson de sport | Sports drink | soin (boisson) | 1 |
| 422 | mr02b07 | Gare | Place de la gare | 3 | 12 | Barre énergétique | Stamina bar | soin (nourriture) | 1 |
| 423 | mr02b07 | Gare | Place de la gare | 3 | 460 | Phalange | F-Phalanx | formation | 1 |
| 424 | mr02b07 | Gare | Place de la gare | 3 | 366 | Tir puissance 3 | Clone Shot | manuel de technique | 1 |
| 425 | mr02b07 | Gare | Place de la gare | 3 | 469 | Phénix | F-Phoenix | formation | 1 |
| 431 | mr02b08 | Commerces | Commerces | 4 | 2 | Boisson de sport | Sports drink | soin (boisson) | 1 |
| 432 | mr02b08 | Commerces | Commerces | 4 | 178 | Cram. de véhémence | Spirit boots | crampons | 1 |
| 433 | mr02b08 | Commerces | Commerces | 4 | 392 | Protecto-bulle | Shot Pocket | manuel de technique | 1 |
| 434 | mr02b08 | Commerces | Commerces | 4 | 683 | Pendentif Puiss. bronze | Bronze shield pendant | pendentif | 1 |
| 441 | mr02b09 | Commerces | Arcades | 4 | 72 | Clé du dojo | Dojo key | objet clé | 1 |
| 442 | mr02b09 | Commerces | Arcades | 4 | 12 | Barre énergétique | Stamina bar | soin (nourriture) | 1 |
| 443 | mr02b09 | Commerces | Arcades | 4 | 2 | Boisson de sport | Sports drink | soin (boisson) | 1 |
| 444 | mr02b09 | Commerces | Arcades | 4 | 394 | Contre-attaque | Counter Strike | manuel de technique | 1 |
| 451 | mr02b10 | Commerces | Hangar | 4 | 13 | Super tablette | Hyper bar | soin (nourriture) | 1 |
| 461 | mr02b11 | Commerces | Ruelle com. | 4 | 21 | Brochette | Fine veggies | soin (nourriture, gros) | 1 |
| 462 | mr02b11 | Commerces | Ruelle com. | 4 | 483 | Pointe | B-Lance | formation (0x11, autre type) | 1 |
| 471 | mr02b12 | Commerces | Terrain rue com. | 4 | 131 | Maillot de jouvence | Youth kit | maillot | 1 |
| 472 | mr02b12 | Commerces | Terrain rue com. | 4 | 481 | Train | B-Train | formation (0x11, autre type) | 1 |
| 481 | mr02b13, mr02b92 | Tour | Etage de la tour | 1 | 459 | Portes d'Eden | F-Heaven's Gate | formation | 1 |
| 521 | mr02i04 | Commerces | Boutique modélisme | 4 | 300 | Clown acrobate | Rodeo Clown | manuel de technique | 1 |
| 531 | mr02i05 | Commerces | Restau. de nouilles | 4 | 244 | Bracelet de force | Muscle bracelet | bracelet | 1 |
| 541 | mr02i06 | Commerces | Magasin de jeux | 4 | 513 | 熱血ポイント | 熱血ポイント | points (512 友情ポイント « points d'amitié », 513 熱血ポイント : monnaie ?) | 750 |
| 561 | mr02i08 | Commerces | Café | 4 | 218 | Gants mignons | Pretty gloves | gants | 1 |
| 581 | mr02i10 | Commerces | Hangar secret | 4 | 482 | Triangle | B-Triangle | formation (0x11, autre type) | 1 |
| 591 | mr02i11 | Tour | Cabane de la tour | 1 | 130 | Maillot de victoire | Victory kit | maillot | 1 |
| 592 | mr02i11 | Tour | Cabane de la tour | 1 | 176 | Crampons merveilleux | Wonder boots | crampons | 1 |
| 593 | mr02i11 | Tour | Cabane de la tour | 1 | 180 | Crampons de bravoure | Surge boots | crampons | 1 |
| 594 | mr02i11 | Tour | Cabane de la tour | 1 | 358 | Triangle de la mort | Death Zone | manuel de technique | 1 |
| 611 | mr03i01 | Royal Academy | Couloir Roy. Ac. | ? | 299 | Electrocution | Zigzag Spark | manuel de technique | 1 |
| 621 | mr04b01 | Gare (déduit des liens) | Terrain Zeus | 3 | 259 | Bracelet sobre | Plain bracelet | bracelet | 1 |
| 622 | mr04b01 | Gare (déduit des liens) | Terrain Zeus | 3 | 13 | Super tablette | Hyper bar | soin (nourriture) | 1 |
| 623 | mr04b01 | Gare (déduit des liens) | Terrain Zeus | 3 | 219 | Gants d'Inazuma | Inazuma gloves | gants | 1 |
| 624 | mr04b01 | Gare (déduit des liens) | Terrain Zeus | 3 | 21 | Brochette | Fine veggies | soin (nourriture, gros) | 1 |
| 691 | mr06b01 | Gare (déduit des liens) | Collège Wild | 3 | 334 | Scie circulaire | Spinning Cut | manuel de technique | 0 |
| 692 | mr06b01 | Gare (déduit des liens) | Collège Wild | 3 | 12 | Barre énergétique | Stamina bar | soin (nourriture) | 0 |

Coffres placés sur des cartes de groupes différents (anomalie à vérifier en jeu) : 271 (mr01i21, mr03b01).

## Objets clés et documents (39)

Qui donne, vérifie ou retire chaque objet, d'après les scripts (constantes seulement ; scripts de débogage
exclus) et les coffres. « Menu » = présent dans `itemsortlist.dat` (liste d'affichage du menu) : un objet
absent du menu et que rien ne donne est sans doute du contenu abandonné (à vérifier en jeu).

| N° | Nom (FR) | Nom (EN) | Menu | Donné par | Vérifié par | Retiré par |
|---|---|---|---|---|---|---|
| 36 | Magazine de foot | Football magazine | oui | coffre 92 (mr01i03) | — | — |
| 37 | Note sur Yosemite | Yosemite's notes | oui | script 92070400 (ch. 7) | — | — |
| 38 | Note sur Gladstone | Gladstone's notes | oui | script 92070400 (ch. 7) | — | — |
| 39 | Note sur Builder | Builder's notes | oui | script 92070400 (ch. 7) | — | — |
| 41 | Scarabée | Stag beetle | oui | — | — | — |
| 62 | Carte magnétique n. 1 | Level 1 card key | non | — | — | — |
| 63 | Carte magnétique n. 2 | Level 2 card key | non | — | — | — |
| 64 | Carte magnétique n. 3 | Level 3 card key | non | — | — | — |
| 65 | Carte magnétique n. 4 | Level 4 card key | non | — | — | — |
| 66 | Clé mystérieuse | Mysterious key | oui | script 92081200 (ch. 8) | — | — |
| 67 | Clé de la salle info. | Computer room key | oui | script 92051400 (ch. 5) | porte mr02i08 → mr02i09 | — |
| 68 | Clé du club de base-ball | Baseball club key | oui | coffre 43 (mr01b05) | porte mr01b04 → mr01i12 | — |
| 69 | Clé du club de tennis | Tennis club key | oui | coffre 51 (mr01b06) | porte mr01b04 → mr01i13 | — |
| 70 | Clé du club d'athlétisme | Athletics club key | oui | script 81000350 | porte mr01b04 → mr01i14 | — |
| 71 | Clé du club de cyclisme | Cycling club key | oui | script 81000380 | porte mr01b04 → mr01i15 | — |
| 72 | Clé du dojo | Dojo key | oui | coffre 441 (mr02b09) | porte mr01b03 → mr01i20 | — |
| 73 | Clé du club de natation | Swimming club key | oui | coffre 321 (mr01i26) | porte mr01b05 → mr01i25 | — |
| 74 | Clé du gymnase | Gym key | oui | coffre 403 (mr02b04) | porte mr01b06 → mr01i19 | — |
| 75 | Clé cabane de la tour | Tower hut key | oui | — | porte mr02b02 → mr02i11; porte mr02b91 → mr02i11 | — |
| 76 | Clé remise du gymnase | Gym storeroom key | oui | — | porte mr01i19 → mr01i30 | — |
| 77 | Clé du hangar secret | Secret warehouse key | non | — | — | — |
| 78 | Clé du phare | Lighthouse room key | non | — | — | — |
| 81 | Carnet tactique | Club notebook | oui | script 92060600 (ch. 6) | — | — |
| 82 | Magazine coquin | Racy comic | oui | script 92030550 (ch. 3) | — | — |
| 83 | Etrange machine | Strange device | oui | script 92040450 (ch. 4) | — | — |
| 84 | Page déchirée | Scrap of manual | oui | script 92030250 (ch. 3) | — | script 92030910 (ch. 3) |
| 85 | Archives de piratage | Hacking records | oui | script 92051600 (ch. 5); script 92051700 (ch. 5) | — | script 92051600 (ch. 5); script 92051800 (ch. 5) |
| 86 | Note de Sonny | Sonny's note | oui | script 92080300 (ch. 8) | — | — |
| 87 | Preuves de Sonny | Sonny's documents | oui | script 92081020 (ch. 8) | — | — |
| 88 | Biscuits pour daims | Deer feed | non | — | — | — |
| 89 | Nectar | Ambrosia | oui | — | — | — |
| 90 | Grande chaussure | Big boots | oui | script 97000012 | script 91010000 (ch. 1); script 91020000 (ch. 2); script 91030000 (ch. 3) ; … (12 en tout) | — |
| 91 | Shadosaurus cimmerii | Shadow lizard | non | — | — | — |
| 92 | Maillot Cloister | Cloister kit | non | — | — | — |
| 93 | Crampons fétiches | Memory boots | non | — | — | — |
| 94 | Cahier caché | Dave's Secret Skills Notebook | non | — | — | — |
| 95 | Pendentif mystérieux | Mystery pendant | non | — | — | — |
| 96 | Vieux badge | Old pin badge | non | — | — | — |
| 97 | Lunettes de soleil | Sunglasses | oui | script 97000011 | script 91010000 (ch. 1); script 91020000 (ch. 2); script 91030000 (ch. 3) ; … (12 en tout) | — |

## Portes fermées à clé (11)

Objets de carte `0x4021` à 23 arguments dont le dernier est un objet ; destination = texte de
l'instruction. Que la porte s'ouvre seulement avec la clé dans l'inventaire reste à vérifier en jeu (issue #13).

| Carte | Instruction | Clé (FR / EN) | Mène à | Coffres de la destination |
|---|---|---|---|---|
| mr01b03 | 26 | 72 Clé du dojo / Dojo key | mr01i20 | 261, 262 |
| mr01b04 | 39 | 71 Clé du club de cyclisme / Cycling club key | mr01i15 | 211, 212 |
| mr01b04 | 41 | 69 Clé du club de tennis / Tennis club key | mr01i13 | 191, 192 |
| mr01b04 | 43 | 70 Clé du club d'athlétisme / Athletics club key | mr01i14 | 201, 202 |
| mr01b04 | 45 | 68 Clé du club de base-ball / Baseball club key | mr01i12 | 181, 182 |
| mr01b05 | 25 | 73 Clé du club de natation / Swimming club key | mr01i25 | 311, 312 |
| mr01b06 | 33 | 74 Clé du gymnase / Gym key | mr01i19 | 251, 252, 253, 254, 255 |
| mr01i19 | 18 | 76 Clé remise du gymnase / Gym storeroom key | mr01i30 | 361, 362 |
| mr02b02 | 32 | 75 Clé cabane de la tour / Tower hut key | mr02i11 | 591, 592, 593, 594 |
| mr02b91 | 32 | 75 Clé cabane de la tour / Tower hut key | mr02i11 | 591, 592, 593, 594 |
| mr02i08 | 11 | 67 Clé de la salle info. / Computer room key | mr02i09 | — |

## Objets (611)

### points (512 友情ポイント « points d'amitié », 513 熱血ポイント : monnaie ?) (`0x00`, 2)

| N° | Nom (FR) | Nom (EN) |
|---|---|---|
| 512 | 友情ポイント | 友情ポイント |
| 513 | 熱血ポイント | 熱血ポイント |

### soin (boisson) (`0x01`, 4)

| N° | Nom (FR) | Nom (EN) |
|---|---|---|
| 1 | Eau minérale | Mineral water |
| 2 | Boisson de sport | Sports drink |
| 3 | Cocktail vitaminé | Super water |
| 9 | Lait | Milk |

### soin (nourriture) (`0x02`, 4)

| N° | Nom (FR) | Nom (EN) |
|---|---|---|
| 11 | Barre de céréales | Cookie bar |
| 12 | Barre énergétique | Stamina bar |
| 13 | Super tablette | Hyper bar |
| 16 | Boulette de riz | Rice ball |

### soin (nourriture, gros) (`0x03`, 1)

| N° | Nom (FR) | Nom (EN) |
|---|---|---|
| 21 | Brochette | Fine veggies |

### document (`0x0B`, 5)

| N° | Nom (FR) | Nom (EN) |
|---|---|---|
| 36 | Magazine de foot | Football magazine |
| 37 | Note sur Yosemite | Yosemite's notes |
| 38 | Note sur Gladstone | Gladstone's notes |
| 39 | Note sur Builder | Builder's notes |
| 41 | Scarabée | Stag beetle |

### objet clé (`0x0C`, 34)

| N° | Nom (FR) | Nom (EN) |
|---|---|---|
| 62 | Carte magnétique n. 1 | Level 1 card key |
| 63 | Carte magnétique n. 2 | Level 2 card key |
| 64 | Carte magnétique n. 3 | Level 3 card key |
| 65 | Carte magnétique n. 4 | Level 4 card key |
| 66 | Clé mystérieuse | Mysterious key |
| 67 | Clé de la salle info. | Computer room key |
| 68 | Clé du club de base-ball | Baseball club key |
| 69 | Clé du club de tennis | Tennis club key |
| 70 | Clé du club d'athlétisme | Athletics club key |
| 71 | Clé du club de cyclisme | Cycling club key |
| 72 | Clé du dojo | Dojo key |
| 73 | Clé du club de natation | Swimming club key |
| 74 | Clé du gymnase | Gym key |
| 75 | Clé cabane de la tour | Tower hut key |
| 76 | Clé remise du gymnase | Gym storeroom key |
| 77 | Clé du hangar secret | Secret warehouse key |
| 78 | Clé du phare | Lighthouse room key |
| 81 | Carnet tactique | Club notebook |
| 82 | Magazine coquin | Racy comic |
| 83 | Etrange machine | Strange device |
| 84 | Page déchirée | Scrap of manual |
| 85 | Archives de piratage | Hacking records |
| 86 | Note de Sonny | Sonny's note |
| 87 | Preuves de Sonny | Sonny's documents |
| 88 | Biscuits pour daims | Deer feed |
| 89 | Nectar | Ambrosia |
| 90 | Grande chaussure | Big boots |
| 91 | Shadosaurus cimmerii | Shadow lizard |
| 92 | Maillot Cloister | Cloister kit |
| 93 | Crampons fétiches | Memory boots |
| 94 | Cahier caché | Dave's Secret Skills Notebook |
| 95 | Pendentif mystérieux | Mystery pendant |
| 96 | Vieux badge | Old pin badge |
| 97 | Lunettes de soleil | Sunglasses |

### formation (`0x0E`, 23)

| N° | Nom (FR) | Nom (EN) |
|---|---|---|
| 450 | Basique | F-Basic |
| 451 | Triangle de la mort | F-Death Zone |
| 452 | Gigue fantôme | F-Ghost Dance |
| 453 | Parc animalier | F-Wild Park |
| 454 | Grille 4-4-2 | F-442 Grid |
| 455 | Superstar n°5 | F-Super Star 5 |
| 456 | Ailes de grue | F-Crane Wings |
| 457 | Muraille infinie | F-Infinite Wall |
| 458 | Marche Murdock | F-Free March |
| 459 | Portes d'Eden | F-Heaven's Gate |
| 460 | Phalange | F-Phalanx |
| 463 | Papillon | F-Butterfly |
| 464 | Pointillé | F-Dot Prison |
| 466 | Arc et flèche | F-Bow & Arrow |
| 468 | Bloc central | F-Midfield Block |
| 469 | Phénix | F-Phoenix |
| 490 | Gemini Storm | F-Gemini |
| 491 | Epsilon | F-Epsilon |
| 492 | Genesis | F-Genesis |
| 493 | Empereurs obscurs | F-Dark Emperors |
| 494 | Basique 2 | F-Basic 2 |
| 495 | Egide | F-Aegis |
| 496 | Double gardiens | F-Double Dog |

### manuel de technique (`0x0F`, 274)

| N° | Nom (FR) | Nom (EN) |
|---|---|---|
| 291 | Tornade noire | Dark Tornado |
| 292 | Détriplement | Clone Faker |
| 293 | Dribble rafale | Flurry Dash |
| 294 | Tourbillon | Whirlwind Twister |
| 295 | Ballon illusoire | Illusion Ball |
| 296 | Accélération | Dash Accelerator |
| 297 | Roue combinée | Rolling Hell |
| 298 | Charge enflammée | Heat Tackle |
| 299 | Electrocution | Zigzag Spark |
| 300 | Clown acrobate | Rodeo Clown |
| 301 | Malédiction | Black Magic |
| 302 | Tatou géant | Super Armadillo |
| 303 | Nuage de poison | Poison Fog |
| 304 | Scanner attaque | Attack Scan |
| 305 | Confusion | Bewildered |
| 306 | Tête chercheuse | Boost Glider |
| 307 | Holo-dribble | Afterimage |
| 308 | Feinte de la taupe | Mole Fake |
| 309 | Esprit du vent | Whirlwind Cut |
| 310 | Pirouette du singe | Monkey Turn |
| 311 | Instant céleste | Heaven's Time |
| 312 | Passage en force | Breakthrough |
| 313 | Attaque tempête | Dash Storm |
| 314 | Salto lunaire | Moonsault |
| 315 | Disparition | Magic |
| 316 | システム予約 | システム予約 |
| 317 | システム予約 | システム予約 |
| 318 | システム予約 | システム予約 |
| 319 | システム予約 | システム予約 |
| 320 | システム予約 | システム予約 |
| 321 | Le mur | The Wall |
| 322 | Tir du dragon noir | Baby Dragon |
| 323 | Tacle de la mort | Killer Slide |
| 324 | Spirale de défense | Coil Turn |
| 325 | Séisme | Earthquake |
| 326 | Subtilisation | Quick Draw |
| 327 | Toile d'araignée | Spider Web |
| 328 | Cyclone | Cyclone |
| 329 | Balle factice | Fake Ball |
| 330 | Ombre furtive | Shadow Stitch |
| 331 | Sumo-secousse | Sumo Stomp |
| 332 | Taureau furieux | Horn Train |
| 333 | Flèche ouragan | Hurricane Arrows |
| 334 | Scie circulaire | Spinning Cut |
| 335 | Scanner défense | Defence Scan |
| 336 | Spectre vengeur | Ghost Pull |
| 337 | Sosie | Doppelganger |
| 338 | Danse du bambou | Bamboo Pattern |
| 339 | Fauchage | Harvest |
| 340 | Pied céleste | Divine Stamp |
| 341 | Méga séisme | Mega Quake |
| 342 | Lame sismique | Blade Attack |
| 343 | Contournement | About Face |
| 344 | Poing explosif | Blazing Knuckle |
| 345 | Main magique | Majin The Hand |
| 346 | Oiseau de feu | Fire Rooster |
| 347 | Eclair pulvérisant | Inazuma Break |
| 348 | Tir galactique | The Galaxy |
| 349 | Manchot Empereur n. 2 | Emperor Penguin No.2 |
| 350 | Phénix | The Phoenix |
| 351 | Trampoline du tonnerre | Inazuma Drop |
| 352 | Choc du dragon | Dragon Crash |
| 353 | Tir puissance deux | Twin Boost |
| 354 | Tornade de feu | Fire Tornado |
| 355 | Tir fatal | Wrath Shot |
| 356 | Foudre | Inazuma-1 |
| 357 | Tir grenade | Grenade Shot |
| 358 | Triangle de la mort | Death Zone |
| 359 | Tir fantôme | Phantom Shot |
| 360 | Tir du faucon | Hawk Shot |
| 361 | Tir météore | Meteor Attack |
| 362 | Souffle du serpent | Snake Shot |
| 363 | Tir hélicoptère | Spinning Shot |
| 364 | Tir comète | Comet Shot |
| 365 | Frappe rotative | Rolling Kick |
| 366 | Tir puissance 3 | Clone Shot |
| 367 | Tir dynamite | Dynamite Shot |
| 368 | Tir de barrage | Patriot Shot |
| 369 | Tir en spirale | Spiral Shot |
| 370 | Tir glacial | Freeze Shot |
| 371 | Shoot en croix | Cross Drive |
| 372 | Portique mystère | Teleport Shot |
| 373 | Tir psychique | Psycho Shot |
| 374 | Attaque du condor | Condor Dive |
| 375 | Super rotation | Run Ball Run |
| 376 | Triangle Z | Triangle Z |
| 377 | Batte toute-puissante | Utter Gutsiness Bat |
| 378 | Tir ricochets | Reflect Buster |
| 379 | Tête kung-fu | Kung Fu Header |
| 380 | Tir aveuglant | Shine Drive |
| 381 | Flèche céleste | Divine Arrows |
| 382 | Tornade inversée | Back Tornado |
| 383 | Saut de Tarzan | Tarzan Kick |
| 384 | Savoir suprême | God Knows |
| 385 | Tornade du dragon | Dragon Tornado |
| 386 | Balle de terre | Dirt Ball |
| 387 | Muraille tsunami | Tsunami Wall |
| 388 | Arrêt tourbillon | Tornado Catch |
| 389 | Main céleste | God Hand |
| 390 | Bouclier d'énergie | Power Shield |
| 391 | Poing ardent | Fireball Knuckle |
| 392 | Protecto-bulle | Shot Pocket |
| 393 | Distorsion | Warp Space |
| 394 | Contre-attaque | Counter Strike |
| 395 | Cible mouvante | Sliding Goal |
| 396 | Triple défense | Triple Defence |
| 397 | Sentinelle | Pressure Punch |
| 398 | Blocage de force | Toughness Block |
| 399 | Bouclier total | Full Power Shield |
| 400 | Hache du bûcheron | Wood Chopper |
| 401 | Tornades | Whirlwind |
| 402 | Blocage fusée | Rocket Kobushi |
| 403 | Griffes bestiales | Wild Claw |
| 404 | Muraille géante | Gigant Wall |
| 405 | Bourrasque | Mistral |
| 406 | Lame gardienne | Killer Blade |
| 407 | Muraille infinie | Infinite Wall |
| 408 | Trampoline du tonnerre | Inazuma Drop |
| 409 | Eclair pulvérisant | Inazuma Break |
| 700 | エターナルブリザード | エターナルブリザード |
| 701 | Tempête de feu | Fireball Storm |
| 702 | Tir tsunami | Tsunami Boost |
| 703 | Triangle de la mort 2 | Death Zone 2 |
| 704 | La terre | The Earth |
| 705 | Tir arc-en-ciel | Rainbow Arc |
| 706 | Tir astral | Astro Break |
| 707 | Artilleur acrobate | Acrobat Bomber |
| 708 | Attaque kung-fu | Kung Fu Fighting |
| 709 | Double grenade | Double Grenade |
| 710 | Tête giratoire | Gyro Head |
| 711 | Révolution V | Revolution V |
| 712 | Pied en marteau | Heel Kick |
| 713 | Canon du dragon | Dragon Cannon |
| 714 | Attaque en duo | Dual Strike |
| 715 | Loup légendaire | Legendary Wolf |
| 716 | Manchot Empereur n. 1 | Emperor Penguin No.1 |
| 717 | Tir de la rose | Bed Of Roses |
| 718 | Club tout-puissant | Utter Gutsiness Club |
| 719 | Double tir fatal | Double Wrath Shot |
| 720 | Eveil du dragon | Land Dragon |
| 721 | Tri-Pégase | Tri-Pegasus |
| 722 | Super trampoli. tonnerre | Inazuma-1 Drop |
| 723 | Rayon Ganymède | Ganymede Ray |
| 724 | Eclair bondissant | Leaping Thunder |
| 725 | Attaque de l'aigle | Eagle Buster |
| 726 | Songe du papillon | Butterfly Trance |
| 727 | Frappe cosmique | Cosmic Blast |
| 728 | Frappe de Gaïa | Gaia Break |
| 729 | Brise-lunettes | Spectacle Crash |
| 730 | Tornade puissance 2 | Twin Boost F |
| 731 | Tornade double | Double Tornado |
| 732 | Tir de sécurité | Security Shot |
| 733 | Supernova | Supernova |
| 734 | Manchot spatial | Space Penguin |
| 735 | Choc de la vouivre | Wyvern Crash |
| 736 | Blizzard de la vouivre | Wyvern Blizzard |
| 737 | Feu croisé | Cross Fire |
| 738 | Phénix sombre | Dark Phoenix |
| 739 | Triple tir | Triple Boost |
| 740 | Nouvelle galaxie | Neo Galaxy |
| 741 | Frappe d'assaut | Assault Shot |
| 742 | Tir solaire | God Break |
| 743 | Tête explosive | Megaton Head |
| 744 | Tour de la comète | Steeple Shot |
| 745 | Météore géant | Meteor Blade |
| 746 | Gungnir | Gungnir |
| 747 | Eruption solaire | Atomic Flare |
| 748 | Impact nordique | Northern Impact |
| 749 | Blizzard enflammé | Fire Blizzard |
| 750 | Feu croisé | Cross Fire |
| 751 | Blizzard enflammé | Fire Blizzard |
| 752 | Météore géant | Meteor Blade |
| 760 | Dribble spectral | Deceptor Dribble |
| 761 | Camouflage | Invisible Fake |
| 762 | Course tempête | Gale Dash |
| 763 | Trépied turbo | Three-Legged Rush |
| 764 | Dribble boréal | Aurora Dribble |
| 765 | Une-deux solitaire | Double Touch |
| 766 | Passe en duo | Dual Pass |
| 767 | Chewing-gum | Bubble Gum |
| 768 | Prima donna | Prima Donna |
| 769 | Tatou de cirque | Armadillo Circus |
| 770 | Passage en force 2 | Breakthrough 2 |
| 771 | Course triple | Triple Dash |
| 772 | Sprint éclair | Lightning Sprint |
| 773 | Danse charmante | Aikido |
| 774 | Taupe factice | Mole Shuffle |
| 775 | Tourbillon de poison | Dark Whirlwind |
| 776 | Tunnel alternatif | Warp Drive |
| 777 | Pluie de météores | Meteor Shower |
| 778 | Croix du Sud | Southern Cross |
| 779 | Danse du ruban | Ribbon Shower |
| 780 | Coup d'éventail | Big Fan |
| 781 | Voile de feu | Flame Veil |
| 782 | Voile d'eau | Water Veil |
| 793 | Etoile filante | Shooting Star |
| 794 | Patinoire | Land Of Ice |
| 795 | Tacle puissance 3 | Clone Defence |
| 796 | Tacle périlleux | Circus Block |
| 797 | Ballon de plomb | Heavy Mettle |
| 798 | La tour | The Tower |
| 799 | Flash photonique | Photon Crash |
| 800 | Gravité | Gravitation |
| 801 | Flammes en duo | Dual Storm |
| 802 | Toupie géante | Supreme Spin |
| 803 | Feinte de la bombe | Fake Bomber |
| 804 | Volcan circulaire | Volcano Cut |
| 805 | Sumo-écrasement | Super Sumo Stomp |
| 806 | Lancer de planète | Planet Shield |
| 807 | Zone sigma | Sigma Zone |
| 808 | Double cyclone | Double Cyclone |
| 809 | Sans issue | No Escape |
| 810 | Danse ardente | Flame Dance |
| 811 | Astéroïdes | Asteroid Belt |
| 812 | File indienne | Body Shield |
| 813 | Zone analytique | Perimeter Zone |
| 814 | Méga mur | Mega Wall |
| 815 | Tacle compacteur | Road Roller |
| 816 | Parfum enivrant | Sleeping Dust |
| 817 | Tacle incendiaire | Ignite Steal |
| 818 | Baleine furieuse | Whale Guard |
| 819 | Tourbillon vivant | Whirlwind Force |
| 820 | Train fou | Mad Express |
| 821 | Tacle glacial | Frozen Steal |
| 822 | Mur de roches | Stone Wall |
| 823 | Tour parfaite | Perfect Tower |
| 832 | Mains de l'infini | Mugen The Hand |
| 833 | Arrêt tout-puissant | Utter Gutsiness Catch |
| 834 | Tête ardente | Fireball Head |
| 835 | Rideau boréal | Aurora Curtain |
| 836 | Excavation | Table-Turner |
| 837 | Cracheur de feu | Flame Breath |
| 838 | Morsure sauvage | Beast Fang |
| 839 | Perceuse | Drill Smasher |
| 840 | Arrêt puissance 3 | Clone Block |
| 842 | Ongles acérés | Claw Slash |
| 843 | Double pression | Dual Smash |
| 844 | Double fusée | Double Rocket |
| 845 | Trombe de pétales | Flower Power |
| 846 | Saut de l'ange | Swan Dive |
| 847 | Triple main céleste | Triple God Hand |
| 848 | Trou noir | Black Hole |
| 849 | Arrêt de sécurité | Safety First |
| 850 | Trou de ver | Wormhole |
| 851 | Mur temporel | Temporal Wall |
| 852 | Filet stellaire | Procyon Net |
| 853 | Poing de la justice | Fist Of Justice |
| 854 | Carbonisation | Burnout |
| 855 | Bloc de glace | Ice Block |
| 901 | Gardien + | Keeper Plus |
| 902 | Vitesse + | Speed Plus |
| 903 | Tir + | Shoot Plus |
| 904 | Défense + | Defence Plus |
| 905 | Attaque + | Offence Plus |
| 906 | Rétablissement | Recovery |
| 907 | Simulation | Trickery! |
| 908 | Séductrice | Charm Up! |
| 909 | Séducteur | Cool Up! |
| 910 | Economies | Economy! |
| 911 | Super techniques | Big Moves! |
| 912 | Super éléments | Power Element |
| 913 | Travailleur | Study |
| 914 | Fainéant | Slack Off |
| 915 | Critique | Critical! |
| 916 | Sans élément | No Element |
| 917 | Super chance | Lucky! |
| 918 | Super poisse | Jinx |
| 919 | Vitesse pour tous | Speed Force |
| 920 | Tir pour tous | Shot Force |
| 921 | Défense pour tous | Defence Force |
| 922 | Attaque pour tous | Offence Force |
| 923 | Rage de vaincre | Never Give Up |
| 924 | En avant! | Move It! |
| 925 | Tous en avant! | Everyone Move It! |

### formation (0x11, autre type) (`0x11`, 10)

| N° | Nom (FR) | Nom (EN) |
|---|---|---|
| 474 | Basique | B-Basic |
| 475 | Fond plat | B-Flat Back |
| 476 | Attaque | B-Attack |
| 477 | Percée | B-Breakthrough |
| 478 | Pressing | B-Pressure |
| 479 | Diagonale | B-Slash |
| 480 | Aile droite | B-Right wing |
| 481 | Train | B-Train |
| 482 | Triangle | B-Triangle |
| 483 | Pointe | B-Lance |

### maillot (`0x15`, 79)

| N° | Nom (FR) | Nom (EN) |
|---|---|---|
| 101 | Maillot Raimon | Raimon kit |
| 102 | M. Royal Academy | Royal Academy kit |
| 103 | Maillot Occulte | Occult kit |
| 104 | Maillot Wild | Wild kit |
| 105 | Maillot Cybertech | Brainwashing kit |
| 106 | Maillot Otaku | Otaku kit |
| 107 | Maillot Shuriken | Shuriken kit |
| 108 | Maillot Terria | Farm kit |
| 109 | Maillot Kirkwood | Kirkwood kit |
| 110 | Maillot Zeus | Zeus kit |
| 111 | Maillot Inazuma KFT | Kids kit |
| 112 | Maillot Umbrella | Umbrella kit |
| 113 | M. Street Sally's | Street Sally's kit |
| 114 | Maillot de vétéran | Classic kit |
| 115 | Maillot Chaos | Chaos kit |
| 116 | Maillot de la pluie | Rain kit |
| 117 | Maillot de combat | Battle kit |
| 118 | Maillot dur à cuire | Tough kit |
| 119 | Maillot disco | Techno kit |
| 120 | Maillot de fougue | Intense kit |
| 121 | Maillot coup de vent | Flurry kit |
| 122 | Maillot des abîmes | Abyss kit |
| 123 | Maillot armure | Fortified kit |
| 124 | Maillot du large | Ocean kit |
| 125 | Maillot de passion | Prestige kit |
| 126 | Maillot bestial | Clawed kit |
| 127 | Maillot de ténacité | Graft kit |
| 128 | Maillot crépuscule | Sunset kit |
| 129 | Maillot de champion | Majestic kit |
| 130 | Maillot de victoire | Victory kit |
| 131 | Maillot de jouvence | Youth kit |
| 132 | Maillot de gentleman | Gentleman's kit |
| 133 | Maillot 3 étoiles | Three star kit |
| 134 | Maillot top-modèle | Princely kit |
| 135 | Maillot en ”V” | V sign kit |
| 136 | Maillot de kung-fu | Kung fu kit |
| 137 | Maillot Inazuma | Inazuma kit |
| 138 | Maillot de choix | Quality kit |
| 139 | Maillot altier | Refined kit |
| 140 | Maillot de feu | Flame kit |
| 141 | Maillot Inabikari | Flash kit |
| 142 | Tenue des anciens | Veteran's kit |
| 143 | Maillot champêtre | Meadow kit |
| 521 | Maillot Gemini | Gemini kit |
| 522 | Maillot Epsilon | Epsilon kit |
| 523 | Maillot Genesis | Genesis kit |
| 524 | Maillot Epsilon + | Epsilon Plus kit |
| 525 | M. Services secrets | Secret Service kit |
| 526 | Maillot Alpine | Alpine kit |
| 527 | Maillot Cloister | Cloister kit |
| 528 | M. Roy. Ac. Redux | Redux kit |
| 529 | Maillot Fauxshore | Fauxshore kit |
| 530 | Maillot Mary Times | Mary Times kit |
| 531 | Maillot Emp. obscurs | Dark Emperors kit |
| 532 | Maillot Triple C | Triple C kit |
| 533 | Combinaison robot | Robot Guards kit |
| 534 | Maillot rétro | Retro kit |
| 535 | Maillot squelette | Skull kit |
| 536 | Maillot grenouille | Frog kit |
| 537 | Maillot étoile | First star kit |
| 538 | Maillot marin | Sailor kit |
| 539 | Maillot jeune fille | Devotion kit |
| 540 | Maillot camouflage | Military kit |
| 541 | Maillot mal absolu | Terror kit |
| 542 | Maillot de pugilat | Martial kit |
| 543 | Maillot de motard | Bikers kit |
| 544 | Maillot spatial | Space kit |
| 545 | Maillot clair de lune | Moonlight kit |
| 546 | Maillot rayé | Stripe kit |
| 547 | Maillot coloré | Primary kit |
| 548 | Maillot tranché | Slash kit |
| 549 | Maillot éclair | Thunder kit |
| 550 | Maillot de battant | Mettle kit |
| 551 | Maillot de guerrier | Soldier kit |
| 552 | Maillot futuriste | Future kit |
| 553 | Maillot Prominence | Prominence kit |
| 554 | Maillot Diamond Dust | Diamond Dust kit |
| 555 | Maillot légendaire | Legendary kit |
| 556 | Maillot des agents | Agent kit |

### crampons (`0x16`, 81)

| N° | Nom (FR) | Nom (EN) |
|---|---|---|
| 151 | Crampons Raimon | Raimon boots |
| 152 | Cram. Royal Academy | Royal boots |
| 153 | Crampons Occulte | Black magic boots |
| 154 | Crampons Wild | Wild boots |
| 155 | Crampons Cybertech | Hypno boots |
| 156 | Crampons Otaku | Otaku boots |
| 157 | Crampons Shuriken | Ninja boots |
| 158 | Crampons Terria | Farm boots |
| 159 | Crampons Kirkwood | Kirkwood boots |
| 160 | Crampons Zeus | Divine boots |
| 161 | Crampons Inazuma KFT | Kids boots |
| 162 | Crampons Umbrella | Umbrella boots |
| 163 | Crampons Street Sally's | Sally's boots |
| 164 | Crampons de vétéran | Classic boots |
| 165 | Crampons de passion | Prestige boots |
| 166 | Crampons de victoire | Victory boots |
| 167 | Crampons de 7 lieues | Falcon shoes |
| 168 | Crampons de choc | Impact shoes |
| 169 | Crampons d'Inazuma | Inazuma boots |
| 170 | Crampons ciel bleu | Blue sky boots |
| 171 | Crampons de jouvence | Youth boots |
| 172 | Crampons tendance | Smart boots |
| 173 | Crampons répandus | Regular shoes |
| 174 | Crampons de spécialiste | Master shoes |
| 175 | Crampons ailés | Winged boots |
| 176 | Crampons merveilleux | Wonder boots |
| 177 | Crampons de ténacité | Graft boots |
| 178 | Cram. de véhémence | Spirit boots |
| 179 | Crampons de feu | Flame boots |
| 180 | Crampons de bravoure | Surge boots |
| 181 | Crampons Inabikari | Flash boots |
| 182 | Chaussures noires | Formal shoes |
| 183 | Chaussures Layton | Layton's shoes |
| 184 | Alius Academy | F-Alius |
| 511 | Chaussures prototypes | Test shoes |
| 570 | Chaussures stellaires | Stardust boots |
| 571 | Chaussures stellaires | Stardust boots |
| 572 | Chaussures planétaires | Planet boots |
| 573 | Chaussures planétaires | Planet boots |
| 574 | Chaussures spatiales | Space boots |
| 575 | Chaussures spatiales | Space boots |
| 576 | Chaussures de sécurité | Security boots |
| 577 | Chaussures de sécurité | Security boots |
| 578 | Crampons de neige | Snow boots |
| 579 | Crampons de neige | Snow boots |
| 580 | Crampons de méditation | Discipline boots |
| 581 | Crampons de méditation | Discipline boots |
| 582 | Crampons de jais | Jet black boots |
| 583 | Crampons de jais | Jet black boots |
| 584 | Chaussures du soir | Twilight boots |
| 585 | Chaussures du soir | Twilight boots |
| 586 | Crampons marins | Marine boots |
| 587 | Crampons marins | Marine boots |
| 588 | Chaussures obscures | Shadow boots |
| 589 | Chaussures obscures | Shadow boots |
| 590 | Crampons de fille | Naniwa boots |
| 591 | Crampons de fille | Naniwa boots |
| 592 | Robot-grolles | Guard boots （PK） |
| 593 | Robot-grolles | Guard boots （GK） |
| 594 | Crampons du dédale | Maize boots |
| 595 | Crampons du dédale | Maize boots |
| 596 | Crampons légendaires | Legendary boots |
| 597 | Chaussures bling-bling | Luxury boots |
| 598 | Chaussures de motard | Bikers boots |
| 599 | Chaussures de motard | Bikers boots |
| 600 | Chaussures de pugilat | Martial boots |
| 601 | Chaussures de pugilat | Martial boots |
| 602 | Crampons immaculés | White boots |
| 603 | Crampons de vide | Vacuum boots |
| 604 | Crampons déchaînés | Wrath boots |
| 605 | Chaussures à damier | Chequered boots |
| 606 | Crampons de fraîcheur | Fresh boots |
| 607 | Crampons thermoformés | Thermo boots |
| 608 | Crampons incendiaires | Scorched boots |
| 609 | Crampons incendiaires | Scorched boots |
| 610 | Crampons glaciaux | Frozen boots |
| 611 | Crampons glaciaux | Frozen boots |
| 612 | Chaussures next gen. | New generation boots |
| 613 | Crampons d'amalgame | Chaos boots |
| 614 | Crampons d'amalgame | Chaos boots |
| 615 | Chaussures next gen. | New generation boots |

### gants (`0x17`, 51)

| N° | Nom (FR) | Nom (EN) |
|---|---|---|
| 201 | Gants Raimon | Raimon gloves |
| 202 | Gants Royal Academy | Royal gloves |
| 203 | Gants Occulte | Black magic gloves |
| 204 | Gants Wild | Wild gloves |
| 205 | Gants Cybertech | Hypno gloves |
| 206 | Gants Otaku | Otaku gloves |
| 207 | Gants Shuriken | Ninja gloves |
| 208 | Gants Terria | Farm gloves |
| 209 | Gants Kirkwood | Kirkwood gloves |
| 210 | Gants Zeus | Divine gloves |
| 211 | Gants Inazuma KFT | Kids gloves |
| 212 | Gants Umbrella | Umbrella gloves |
| 213 | Gants Street Sally's | Sally's gloves |
| 214 | Gants de vétéran | Classic gloves |
| 215 | Gants de jouvence | Youth gloves |
| 216 | Gants du souvenir | Souvenir gloves |
| 217 | Gants de feu | Flame gloves |
| 218 | Gants mignons | Pretty gloves |
| 219 | Gants d'Inazuma | Inazuma gloves |
| 220 | Gants de victoire | Victory gloves |
| 221 | Gants de passion | Prestige gloves |
| 231 | Gants d'Inabikari | Flash gloves |
| 630 | Gants micro-force | Micro gloves |
| 631 | Gants macro-force | Macro gloves |
| 632 | Gants du Big Bang | Big Bang gloves |
| 633 | Gants macro-force + | Macro gloves plus |
| 634 | Gants de protection | Iron wall gloves |
| 635 | Gants du Grand Nord | Northern gloves |
| 636 | Gants de kung-fu | Kung fu gloves |
| 637 | Gants de puissance | Strong man gloves |
| 638 | Gants du crépuscule | Sunset gloves |
| 639 | Gants de plage | Resort gloves |
| 640 | Gants de traîtrise | Betrayal gloves |
| 641 | Gants de demoiselle | Maiden gloves |
| 642 | Gants de robot | Guard gloves |
| 643 | Gants forestiers | Forest gloves |
| 644 | Gants légendaires | Legendary gloves |
| 645 | Gants des agents | Agent gloves |
| 646 | Gants couronne solaire | Corona gloves |
| 647 | Gants de l'aube | Aurora gloves |
| 648 | Gants next gen. | New generation gloves |
| 649 | Gants d'entraînement | Practice gloves |
| 650 | Gants aériens | Air gloves |
| 651 | Gants au naturel | Nature gloves |
| 652 | Gants d'acier | Steel gloves |
| 653 | Gants de fougue | Passion gloves |
| 654 | Gants mignons 3 | Pretty gloves 2 |
| 655 | Gants de triomphe | Surefire win gloves |
| 656 | Gants de fraîcheur | Fresh gloves |
| 657 | Gants de destruction | Destruction gloves |
| 658 | Gants spatio-temporels | Space-time gloves |

### bracelet (`0x18`, 30)

| N° | Nom (FR) | Nom (EN) |
|---|---|---|
| 241 | Bracelet solide | Health bracelet |
| 242 | Bracelet robuste | Strength bracelet |
| 243 | Bracelet protecteur | Guard bracelet |
| 244 | Bracelet de force | Muscle bracelet |
| 245 | Bracelet de combattant | Courage bracelet |
| 246 | Bracelet sale | Dirty bracelet |
| 247 | Bracelet enflammé | Flame bracelet |
| 248 | Bracelet bienfaiteur | Safety bracelet |
| 249 | Bracelet sacré | Sacred bracelet |
| 250 | Bracelet du bonheur | Lucky bracelet |
| 251 | Bracelet de jouvence | Youth bracelet |
| 252 | Bracelet bouclier | Shield bracelet |
| 253 | Bracelet de victoire | Victory bracelet |
| 254 | Bracelet d'Inazuma | Inazuma bracelet |
| 255 | Bracelet de vivacité | Life bracelet |
| 256 | Bracelet populaire | Popular bracelet |
| 257 | Bracelet d'espoir | Wish bracelet |
| 258 | Bracelet costaud | Fervour bracelet |
| 259 | Bracelet sobre | Plain bracelet |
| 260 | Bracelet clinquant | Flashy bracelet |
| 261 | Bracelet voyant | Gaudy bracelet |
| 660 | Bracelet en titane | Titanium bracelet |
| 661 | Bracelet de l'amitié | Friendship bracelet |
| 662 | Bracelet de fougue | Passion bracelet |
| 663 | Bracelet des plaines | Land bracelet |
| 664 | Bracelet rose | Peach bracelet |
| 665 | Bracelet stylé | Stylish bracelet |
| 666 | Bracelet ultime | Strongest bracelet |
| 667 | Bracelet exotique | Exotic bracelet |
| 668 | Bracelet cosmique | Cosmos bracelet |

### pendentif (`0x19`, 13)

| N° | Nom (FR) | Nom (EN) |
|---|---|---|
| 265 | Pendentif du serment | Promise pendant |
| 266 | Pendentif PE bronze | Bronze FP pendant |
| 267 | Pendentif PE argent | Silver FP pendant |
| 268 | Pendentif PE or | Gold FP pendant |
| 269 | Pendentif PT bronze | Bronze TP pendant |
| 270 | Pendentif PT argent | Silver TP pendant |
| 271 | Pendentif PT or | Gold TP pendant |
| 680 | Pendentif End. bronze | Bronze power pendant |
| 681 | Pendentif End. argent | Silver power pendant |
| 682 | Pendentif End. or | Gold power pendant |
| 683 | Pendentif Puiss. bronze | Bronze shield pendant |
| 684 | Pendentif Puiss. argent | Silver shield pendant |
| 685 | Pendentif Puiss. or | Gold shield pendant |

## Techniques et capacités (331)

`data_iz/logic/fr/command.dat` (fiches de 28 octets) et `command.STR` (cases de 32 octets). Le n° de
fiche est le code des techniques de `data_iz/SCRIPTINFO.TXT` (0143 Fire Tornado = « Tornade de feu ») : le
nom interne anglais vient de cette liste de développement, ce n'est pas forcément le nom anglais officiel.
« Manuel » = objet « manuel de technique » qui apprend cette technique (u16 à l'octet 34 de sa fiche).

| N° | Nom (FR) | Nom (EN) | Nom interne (EN, dév.) | Manuel |
|---|---|---|---|---|
| 1 | Feinte | Feint | — | — |
| 2 | Dribble | Charge | — | — |
| 3 | Esquive | Dodge | — | — |
| 10 | Contact | Tackle | — | — |
| 11 | Tacle | Sliding tackle | — | — |
| 12 | Blocage | Block | — | — |
| 20 | Tir | Shoot | — | — |
| 21 | Lob | Chip shot | — | — |
| 22 | Volée | Volley | — | — |
| 23 | Tête | Header | — | — |
| 30 | Arrêt | Catch | — | — |
| 31 | Coup de poing | Punch | — | — |
| 51 | Gardien + | Keeper Plus | — | 901 |
| 52 | Vitesse + | Speed Plus | — | 902 |
| 53 | Tir + | Shoot Plus | — | 903 |
| 54 | Défense + | Defence Plus | — | 904 |
| 55 | Attaque + | Offence Plus | — | 905 |
| 56 | Rétablissement | Recovery | — | 906 |
| 57 | Simulation | Trickery! | — | 907 |
| 58 | Séductrice | Charm Up! | — | 908 |
| 59 | Séducteur | Cool Up! | — | 909 |
| 60 | Economies | Economy! | — | 910 |
| 61 | Super techniques | Big Moves! | — | 911 |
| 62 | Super éléments | Power Element | — | 912 |
| 63 | Travailleur | Study | — | 913 |
| 64 | Fainéant | Slack Off | — | 914 |
| 65 | Critique | Critical! | — | 915 |
| 66 | Sans élément | No Element | — | 916 |
| 67 | Super chance | Lucky! | — | 917 |
| 68 | Super poisse | Jinx | — | 918 |
| 69 | Vitesse pour tous | Speed Force | — | 919 |
| 70 | Tir pour tous | Shot Force | — | 920 |
| 71 | Défense pour tous | Defence Force | — | 921 |
| 72 | Attaque pour tous | Offence Force | — | 922 |
| 73 | Rage de vaincre | Never Give Up | — | 923 |
| 74 | En avant! | Move It! | — | 924 |
| 75 | Tous en avant! | Everyone Move It! | — | 925 |
| 101 | Détriplement | Clone Faker | Clone Faker | 292 |
| 102 | Dribble rafale | Flurry Dash | Flurry Dash | 293 |
| 103 | Tourbillon | Whirlwind Twister | Whirlwind Twister | 294 |
| 104 | Ballon illusoire | Illusion Ball | Illusion Ball | 295 |
| 105 | Accélération | Dash Accelerator | Dash Accelerator | 296 |
| 106 | Roue combinée | Rolling Hell | Rolling Hell | 297 |
| 107 | Charge enflammée | Heat Tackle | Heat Tackle | 298 |
| 108 | Electrocution | Zigzag Spark | Zigzag Spark | 299 |
| 109 | Clown acrobate | Rodeo Clown | Rodeo Clown | 300 |
| 110 | Malédiction | Black Magic | Black Magic | 301 |
| 111 | Tatou géant | Super Armadillo | Super Armadillo | 302 |
| 112 | Nuage de poison | Poison Fog | Poison Fog | 303 |
| 113 | Scanner attaque | Attack Scan | Attack Scan | 304 |
| 114 | Confusion | Bewildered | Bewildered | 305 |
| 115 | Tête chercheuse | Boost Glider | Boost Glider | 306 |
| 116 | Holo-dribble | Afterimage | Afterimage | 307 |
| 117 | Feinte de la taupe | Mole Fake | Mole Fake | 308 |
| 118 | Esprit du vent | Whirlwind Cut | Whirlwind Cut | 309 |
| 119 | Pirouette du singe | Monkey Turn | Monkey Turn | 310 |
| 120 | Le mur | The Wall | The Wall | 321 |
| 122 | Tacle de la mort | Killer Slide | Killer Slide | 323 |
| 123 | Spirale de défense | Coil Turn | Coil Turn | 324 |
| 124 | Séisme | Earthquake | Earthquake | 325 |
| 125 | Subtilisation | Quick Draw | Quick Draw | 326 |
| 126 | Toile d'araignée | Spider Web | Spider Web | 327 |
| 127 | Cyclone | Cyclone | Cyclone | 328 |
| 128 | Balle factice | Fake Ball | Fake Ball | 329 |
| 129 | Ombre furtive | Shadow Stitch | Shadow Stitch | 330 |
| 130 | Sumo-secousse | Sumo Stomp | Sumo Stomp | 331 |
| 131 | Taureau furieux | Horn Train | Raging Bull | 332 |
| 132 | Flèche ouragan | Hurricane Arrows | Hurricane Arrows | 333 |
| 133 | Scie circulaire | Spinning Cut | Spinning Cut | 334 |
| 134 | Scanner défense | Defence Scan | Defence Scan | 335 |
| 135 | Spectre vengeur | Ghost Pull | Ghost Pull | 336 |
| 136 | Sosie | Doppelganger | Doppelganger | 337 |
| 137 | Danse du bambou | Bamboo Pattern | Bamboo Pattern | 338 |
| 138 | Fauchage | Harvest | Harvest | 339 |
| 139 | Pied céleste | Divine Stamp | Divine Stamp | 340 |
| 140 | Tramp. du tonnerre | Inazuma Drop | Inazuma Drop | 351 |
| 141 | Choc du dragon | Dragon Crash | Dragon Crash | 352 |
| 142 | Tir puissance 2 | Twin Boost | Twin Boost | 353 |
| 143 | Tornade de feu | Fire Tornado | Fire Tornado | 354 |
| 144 | Tir fatal | Wrath Shot | Wrath Shot | 355 |
| 145 | Foudre | Inazuma-1 | Inazuma No.1 | 356 |
| 146 | Tir grenade | Grenade Shot | Grenade Shot | 357 |
| 147 | Triangle de la mort | Death Zone | Death Zone | 358 |
| 148 | Tir fantôme | Phantom Shot | Phantom Shot | 359 |
| 149 | Tir du faucon | Hawk Shot | Hawk Shot | 360 |
| 150 | Tir météore | Meteor Attack | Meteor Attack | 361 |
| 151 | Souffle du serpent | Snake Shot | Snake Shot | 362 |
| 152 | Tir hélicoptère | Spinning Shot | Spinning Shot | 363 |
| 153 | Tir comète | Comet Shot | Comet Shot | 364 |
| 154 | Frappe rotative | Rolling Kick | Rolling Kick | 365 |
| 155 | Tir puissance 3 | Clone Shot | Clone Shot | 366 |
| 156 | Tir dynamite | Dynamite Shot | Dynamite Shot | 367 |
| 157 | Tir de barrage | Patriot Shot | Patriot Shot | 368 |
| 158 | Tir en spirale | Spiral Shot | Spiral Shot | 369 |
| 159 | Tir glacial | Freeze Shot | Freeze Shot | 370 |
| 161 | Arrêt tourbillon | Tornado Catch | Tornado Catch | 388 |
| 162 | Main céleste | God Hand | Almighty Hand | 389 |
| 163 | Bouclier d'énergie | Power Shield | Power Shield | 390 |
| 164 | Poing ardent | Fireball Knuckle | Fireball Knuckle | 391 |
| 165 | Protecto-bulle | Shot Pocket | Shot Pocket | 392 |
| 166 | Distorsion | Warp Space | Warp Space | 393 |
| 167 | Contre-attaque | Counter Strike | Counter Strike | 394 |
| 168 | Cible mouvante | Sliding Goal | Sliding Goal | 395 |
| 169 | Triple défense | Triple Defence | Triple Defence | 396 |
| 170 | Sentinelle | Pressure Punch | Pressure Punch | 397 |
| 171 | Blocage de force | Toughness Block | Toughness Block | 398 |
| 172 | Bouclier énerg. tot. | Full Power Shield | Full Power Shield | 399 |
| 173 | Hache du bûcheron | Wood Chopper | Wood Chopper | 400 |
| 174 | Tornades | Whirlwind | Whirlwind | 401 |
| 175 | Blocage fusée | Rocket Kobushi | Rocket Fist | 402 |
| 176 | Griffes bestiales | Wild Claw | Wild Claw | 403 |
| 177 | Muraille géante | Gigant Wall | Gigant Wall | 404 |
| 178 | Bourrasque | Mistral | Mistral | 405 |
| 179 | Lame gardienne | Killer Blade | Killer Blade | 406 |
| 180 | Muraille tsunami | Tsunami Wall | Tsunami Wall | 387 |
| 181 | Poing explosif | Blazing Knuckle | Blazing Knuckle | 344 |
| 182 | Main magique | Majin The Hand | Demon Hand | 345 |
| 183 | Muraille infinie | Infinite Wall | Infinite Wall | 407 |
| 186 | マジン・ザ・ハンド | マジン・ザ・ハンド | — | — |
| 187 | ゴッドハンド | ゴッドハンド | — | — |
| 190 | Shoot en croix | Cross Drive | Cross Drive | 371 |
| 191 | Portique mystère | Teleport Shot | Teleport Shot | 372 |
| 192 | Tir psychique | Psycho Shot | Psycho Shot | 373 |
| 193 | Attaque du condor | Condor Dive | Condor Drive | 374 |
| 194 | Super rotation | Run Ball Run | Run Ball Run | 375 |
| 195 | Triangle Z | Triangle Z | Triangle Z | 376 |
| 196 | Batte toute-puiss. | Utter Gutsiness Bat | Gutsy Bat | 377 |
| 197 | Tir ricochets | Reflect Buster | Reflect Buster | 378 |
| 198 | Tête kung-fu | Kung Fu Header | Kung Fu Header | 379 |
| 199 | Tir aveuglant | Shine Drive | Shine Drive | 380 |
| 200 | Flèche céleste | Divine Arrows | Divine Arrows | 381 |
| 201 | Tornade inversée | Back Tornado | Back Tornado | 382 |
| 202 | Saut de Tarzan | Tarzan Kick | Tarzan Kick | 383 |
| 203 | Savoir suprême | God Knows | Angel's Wings | 384 |
| 204 | Tornade du dragon | Dragon Tornado | Dragon Tornado | 385 |
| 205 | Balle de terre | Dirt Ball | Dirt Ball | 386 |
| 206 | Oiseau de feu | Fire Rooster | Firebird | 346 |
| 207 | Eclair pulvérisant | Inazuma Break | Inazuma Break | 347 |
| 208 | Tir galactique | The Galaxy | The Galaxy | 348 |
| 209 | Manchot emp. n. 2 | Emperor Penguin No.2 | King Penguin No.2 | 349 |
| 210 | Instant céleste | Heaven's Time | Eternal Time | 311 |
| 211 | Passage en force | Breakthrough | Through Kick | 312 |
| 212 | Attaque tempête | Dash Storm | Dash Storm | 313 |
| 213 | Salto lunaire | Moonsault | Moonsault | 314 |
| 214 | Disparition | Magic | Magic | 315 |
| 215 | Phénix | The Phoenix | The Phoenix | 350 |
| 216 | Tir du dragon noir | Baby Dragon | SLED Shot | 322 |
| 217 | Tornade noire | Dark Tornado | Dark Tornado | 291 |
| 218 | Tramp. du tonnerre | Inazuma Drop | — | 408 |
| 219 | Eclair pulvérisant | Inazuma Break | — | 409 |
| 230 | Méga séisme | Mega Quake | Mega Quake | 341 |
| 231 | Lame sismique | Blade Attack | Blade Attack | 342 |
| 232 | Contournement | About Face | About Face | 343 |
| 242 | Dégagement | Clear | — | — |
| 245 | Tir dans but vide | Open goal shot | — | — |
| 246 | Tir penalty | Penalty shot | — | — |
| 249 | Arrêt penalty | Penalty catch | — | — |
| 250 | Poing penalty | Penalty punch | — | — |
| 261 | Blizzard éternel | Eternal Blizzard | — | 700 |
| 262 | Tempête de feu | Fireball Storm | — | 701 |
| 263 | Tir tsunami | Tsunami Boost | — | 702 |
| 264 | Triangle de la mort 2 | Death Zone 2 | — | 703 |
| 265 | La terre | The Earth | — | 704 |
| 266 | Tir arc-en-ciel | Rainbow Arc | — | 705 |
| 267 | Tir astral | Astro Break | — | 706 |
| 268 | Artilleur acrobate | Acrobat Bomber | — | 707 |
| 269 | Attaque kung-fu | Kung Fu Fighting | — | 708 |
| 270 | Double grenade | Double Grenade | — | 709 |
| 271 | Tête giratoire | Gyro Head | — | 710 |
| 272 | Révolution V | Revolution V | — | 711 |
| 273 | Pied en marteau | Heel Kick | — | 712 |
| 274 | Canon du dragon | Dragon Cannon | — | 713 |
| 275 | Attaque en duo | Dual Strike | — | 714 |
| 276 | Loup légendaire | Legendary Wolf | — | 715 |
| 277 | Manchot emp. n. 1 | Emperor Penguin No.1 | — | 716 |
| 278 | Tir de la rose | Bed Of Roses | — | 717 |
| 279 | Club tout-puissant | Utter Gutsiness Club | — | 718 |
| 280 | Double tir fatal | Double Wrath Shot | — | 719 |
| 281 | Eveil du dragon | Land Dragon | — | 720 |
| 282 | Tri-Pégase | Tri-Pegasus | — | 721 |
| 283 | Sup. tramp. tonnerre | Inazuma-1 Drop | — | 722 |
| 284 | Rayon Ganymède | Ganymede Ray | — | 723 |
| 285 | Eclair bondissant | Leaping Thunder | — | 724 |
| 286 | Attaque de l'aigle | Eagle Buster | — | 725 |
| 287 | Songe du papillon | Butterfly Trance | — | 726 |
| 288 | Frappe cosmique | Cosmic Blast | — | 727 |
| 289 | Frappe de Gaïa | Gaia Break | — | 728 |
| 290 | Brise-lunettes | Spectacle Crash | — | 729 |
| 291 | Tornade puissance 2 | Twin Boost F | — | 730 |
| 292 | Tornade double | Double Tornado | — | 731 |
| 293 | Tir de sécurité | Security Shot | — | 732 |
| 294 | Supernova | Supernova | — | 733 |
| 295 | Manchot spatial | Space Penguin | — | 734 |
| 296 | Choc de la vouivre | Wyvern Crash | — | 735 |
| 297 | Blizzard de la vouivre | Wyvern Blizzard | — | 736 |
| 298 | Feu croisé | Cross Fire | — | 737 |
| 299 | Phénix sombre | Dark Phoenix | — | 738 |
| 300 | Triple tir | Triple Boost | — | 739 |
| 301 | Nouvelle galaxie | Neo Galaxy | — | 740 |
| 302 | Frappe d'assaut | Assault Shot | — | 741 |
| 303 | Tir solaire | God Break | — | 742 |
| 304 | Tête explosive | Megaton Head | — | 743 |
| 305 | Tour de la comète | Steeple Shot | — | 744 |
| 306 | Météore géant | Meteor Blade | — | 745 |
| 307 | Gungnir | Gungnir | — | 746 |
| 308 | Eruption solaire | Atomic Flare | — | 747 |
| 309 | Impact nordique | Northern Impact | — | 748 |
| 310 | Blizzard enflammé | Fire Blizzard | — | 749 |
| 311 | Feu croisé | Cross Fire | — | 750 |
| 312 | Blizzard enflammé | Fire Blizzard | — | 751 |
| 313 | Météore géant | Meteor Blade | — | 752 |
| 321 | Dribble spectral | Deceptor Dribble | — | 760 |
| 322 | Camouflage | Invisible Fake | — | 761 |
| 323 | Course tempête | Gale Dash | — | 762 |
| 324 | Trépied turbo | Three-Legged Rush | — | 763 |
| 325 | Dribble boréal | Aurora Dribble | — | 764 |
| 326 | Une-deux solitaire | Double Touch | — | 765 |
| 327 | Passe en duo | Dual Pass | — | 766 |
| 328 | Chewing-gum | Bubble Gum | — | 767 |
| 329 | Prima donna | Prima Donna | — | 768 |
| 330 | Tatou de cirque | Armadillo Circus | — | 769 |
| 331 | Passage en force 2 | Breakthrough 2 | — | 770 |
| 332 | Course triple | Triple Dash | — | 771 |
| 333 | Sprint éclair | Lightning Sprint | — | 772 |
| 334 | Danse charmante | Aikido | — | 773 |
| 335 | Taupe factice | Mole Shuffle | — | 774 |
| 336 | Tourbillon de poison | Dark Whirlwind | — | 775 |
| 337 | Tunnel alternatif | Warp Drive | — | 776 |
| 338 | Pluie de météores | Meteor Shower | — | 777 |
| 339 | Croix du Sud | Southern Cross | — | 778 |
| 340 | Danse du ruban | Ribbon Shower | — | 779 |
| 341 | Coup d'éventail | Big Fan | — | 780 |
| 342 | Voile de feu | Flame Veil | — | 781 |
| 343 | Voile d'eau | Water Veil | — | 782 |
| 361 | Etoile filante | Shooting Star | — | 793 |
| 362 | Patinoire | Land Of Ice | — | 794 |
| 363 | Tacle puissance 3 | Clone Defence | — | 795 |
| 364 | Tacle périlleux | Circus Block | — | 796 |
| 365 | Ballon de plomb | Heavy Mettle | — | 797 |
| 366 | La tour | The Tower | — | 798 |
| 367 | Flash photonique | Photon Crash | — | 799 |
| 368 | Gravité | Gravitation | — | 800 |
| 369 | Flammes en duo | Dual Storm | — | 801 |
| 370 | Toupie géante | Supreme Spin | — | 802 |
| 371 | Feinte de la bombe | Fake Bomber | — | 803 |
| 372 | Volcan circulaire | Volcano Cut | — | 804 |
| 373 | Sumo-écrasement | Super Sumo Stomp | — | 805 |
| 374 | Lancer de planète | Planet Shield | — | 806 |
| 375 | Zone sigma | Sigma Zone | — | 807 |
| 376 | Double cyclone | Double Cyclone | — | 808 |
| 377 | Sans issue | No Escape | — | 809 |
| 378 | Danse ardente | Flame Dance | — | 810 |
| 379 | Astéroïdes | Asteroid Belt | — | 811 |
| 380 | File indienne | Body Shield | — | 812 |
| 381 | Zone analytique | Perimeter Zone | — | 813 |
| 382 | Méga mur | Mega Wall | — | 814 |
| 383 | Tacle compacteur | Road Roller | — | 815 |
| 384 | Parfum enivrant | Sleeping Dust | — | 816 |
| 385 | Tacle incendiaire | Ignite Steal | — | 817 |
| 386 | Baleine furieuse | Whale Guard | — | 818 |
| 387 | Tourbillon vivant | Whirlwind Force | — | 819 |
| 388 | Train fou | Mad Express | — | 820 |
| 389 | Tacle glacial | Frozen Steal | — | 821 |
| 390 | Mur de roches | Stone Wall | — | 822 |
| 391 | Tour parfaite | Perfect Tower | — | 823 |
| 401 | Mains de l'infini | Mugen The Hand | — | 832 |
| 402 | Arrêt tout-puissant | Utter Gutsiness Catch | — | 833 |
| 403 | Tête ardente | Fireball Head | — | 834 |
| 404 | Rideau boréal | Aurora Curtain | — | 835 |
| 405 | Excavation | Table-Turner | — | 836 |
| 406 | Cracheur de feu | Flame Breath | — | 837 |
| 407 | Morsure sauvage | Beast Fang | — | 838 |
| 408 | Perceuse | Drill Smasher | — | 839 |
| 409 | Arrêt puissance 3 | Clone Block | — | 840 |
| 411 | Ongles acérés | Claw Slash | — | 842 |
| 412 | Double pression | Dual Smash | — | 843 |
| 413 | Double fusée | Double Rocket | — | 844 |
| 414 | Trombe de pétales | Flower Power | — | 845 |
| 415 | Saut de l'ange | Swan Dive | — | 846 |
| 416 | Triple main céleste | Triple God Hand | — | 847 |
| 417 | Trou noir | Black Hole | — | 848 |
| 418 | Arrêt de sécurité | Safety First | — | 849 |
| 419 | Trou de ver | Wormhole | — | 850 |
| 420 | Mur temporel | Temporal Wall | — | 851 |
| 421 | Filet stellaire | Procyon Net | — | 852 |
| 422 | Poing de la justice | Fist Of Justice | — | 853 |
| 423 | Carbonisation | Burnout | — | 854 |
| 424 | Bloc de glace | Ice Block | — | 855 |
| 450 | Le mur | The Wall | — | — |
| 451 | Taureau furieux | Horn Train | — | — |
| 452 | Scie circulaire | Spinning Cut | — | — |
| 453 | Tornade de feu | Fire Tornado | — | — |
| 454 | Batte toute-puiss. | Utter Gutsiness Bat | — | — |
| 455 | Etoile filante | Shooting Star | — | — |
| 456 | Pied céleste | Divine Stamp | — | — |
| 457 | Ballon de plomb | Heavy Mettle | — | — |
| 458 | La tour | The Tower | — | — |
| 459 | Gravité | Gravitation | — | — |
| 460 | Toupie géante | Supreme Spin | — | — |
| 461 | Volcan circulaire | Volcano Cut | — | — |
| 462 | Sumo-écrasement | Super Sumo Stomp | — | — |
| 463 | Astéroïdes | Asteroid Belt | — | — |
| 465 | Méga mur | Mega Wall | — | — |
| 466 | Tacle compacteur | Road Roller | — | — |
| 467 | Tourbillon vivant | Whirlwind Force | — | — |
| 468 | Mur de roches | Stone Wall | — | — |
| 469 | Tramp. du tonnerre | Inazuma Drop | — | — |
| 470 | Tir fatal | Wrath Shot | — | — |
| 471 | Foudre | Inazuma-1 | — | — |
| 472 | Tir du faucon | Hawk Shot | — | — |
| 473 | Frappe rotative | Rolling Kick | — | — |
| 474 | Attaque du condor | Condor Dive | — | — |
| 475 | Tornade inversée | Back Tornado | — | — |
| 476 | Saut de Tarzan | Tarzan Kick | — | — |
| 477 | Tornade noire | Dark Tornado | — | — |
| 478 | Météore géant | Meteor Blade | — | — |
| 479 | Attaque kung-fu | Kung Fu Fighting | — | — |
| 480 | Double grenade | Double Grenade | — | — |
| 481 | Tête giratoire | Gyro Head | — | — |
| 482 | Canon du dragon | Dragon Cannon | — | — |
| 483 | Double tir fatal | Double Wrath Shot | — | — |
| 484 | Songe du papillon | Butterfly Trance | — | — |
| 485 | Tornade double | Double Tornado | — | — |
| 486 | Eruption solaire | Atomic Flare | — | — |
| 487 | Tête explosive | Megaton Head | — | — |
| 488 | Météore géant | Meteor Blade | — | — |
| 498 | クリア | クリア | — | — |
| 501 | 無人ゴールシュート | 無人ゴールシュート | — | — |
| 502 | ＰＫシュート | ＰＫシュート | — | — |
| 505 | ＰＫキャッチ | ＰＫキャッチ | — | — |
| 506 | ＰＫパンチング | ＰＫパンチング | — | — |

Manuels dont la technique n'a pas de nom : 316 (0), 317 (0), 318 (0), 319 (0), 320 (0).
