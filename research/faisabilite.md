# Étude de faisabilité : lieux, objets, objectif

Date : 2026-11-27. Tout ce qui est marqué **ROM** a été lu dans la ROM (`ndspy`, copie `ie1_research.nds`, FR `YEEF`).
Rien n'a encore été vérifié en jeu : les points marqués **à vérifier** sont des hypothèses.

Rappel de la contrainte : **pas de patch de ROM** (comme AotS au début). Le client lit et écrit la mémoire. Il peut
donc *voir* presque tout, *donner* des objets facilement, mais il ne peut **pas empêcher** le jeu de faire quelque
chose (ouvrir une porte, lancer un match). Il peut seulement **reprendre** ou **effacer** après coup (comme le Masque
à gaz ou la Clé du champ de neige dans AotS).

## 1. Ce que la ROM contient (faits)

| Donnée | Nombre | Source (ROM) |
|---|---|---|
| Objets nommés | 9 soins (eaux, barres, boulettes de riz…), 34 objets clés + 5 notes, **274 manuels de techniques**, 79 maillots, 81 crampons, 51 gants, 30 bracelets, 13 pendentifs, 33 formations | `data_iz/logic/fr/item.dat` (fiches de 48 octets, catégorie à l'octet 33) |
| Coffres | table de 1 024 cases, **142 avec un objet** (22 manuels, ~37 équipements, 5 clés de clubs, ~53 soins, formations…), les autres cases ne servent pas (issue #4, C6 de `decisions.md`) | `data_iz/script/treasurebox.dat` |
| Matchs | 262 fiches. 1–14 : les matchs de l'histoire (Royal Academy, Occulte, Wild, Cybertech, Otaku, Royal Academy, Shuriken, Terria, Kirkwood, Zeus, Inazuma KFT, Umbrella, Street Sally's, Ancien Inazuma) ; 20–33 : mini-matchs scénarisés (sumo, médiums, voyous…) ; 34–53 : revanches de l'après-jeu (jusqu'à Ultra Zeus) ; 54–70 : équipes spéciales | `data_iz/logic/fr/games.dat`, noms dans `team.pkb` / `team.pkh` |
| Équipes des matchs aléatoires | **104 équipes de clubs** (sumo, base-ball, judo, go, rugby…, 5 à 8 niveaux par club), 20 équipes du centre Inabikari, 2 « Équipe Layton » | `team.pkb` (n° 101–246, 251–280, 259–260), tirage par zone dans `script/rpgencount.dat` |
| Défis de l'après-jeu | 11 conditions (« gagner avec que des joueurs de type feu », « que des filles », « sans technique de tir »…) et 17 équipes spéciales (Best of Inazuma, Sélection FF A/B, Feux follets…) | `logic/fr/ClearCondition.dat`, `team.pkb` n° 505–602 |
| Étapes de l'histoire | **40 étapes nommées** : « Celia a rejoint le club ! », « Victoire sur Occulte ! », « Gants de grand-père retrouvés ! », « Triple défense apprise ! », « Tournoi national remporté ! »… et leurs objectifs (« Aller voir le squat ! ») | `logic/fr/JinmyakuData.dat` |
| Joueurs | 2 063 fiches nommées (1 931 noms différents), noms anglais EU (Mark Evans, Axel Blaze…) | `logic/fr/unitbase.dat` (fiches de 96 octets) |
| Chapitres | 10 chapitres d'histoire (22 à 40 scènes chacun) + un 11e | `DEBUG_SCRIPT_LIST.txt`, `EVENTINFO.TXT` |
| Techniques | ~512 cases ; noms internes anglais dans `SCRIPTINFO.TXT` (ex. `0143` Fire Tornado, `0162` Almighty Hand, `0182` Demon Hand ; noms FR de ces deux-là pas encore retrouvés) | `logic/fr/command.dat`, `command.STR`, `SCRIPTINFO.TXT` |

Pas trouvé dans la ROM : d'équipe « Gemini Storm » (c'est l'équipe d'*Inazuma Eleven 2* ; seule une **formation**
de ce nom existe comme objet), de rangs S/A/B en fin de match, de « Taisen route ». Pas trouvé non plus de niveaux
« + » des techniques (à vérifier en jeu : je crois que l'évolution des techniques n'arrive qu'avec IE2).

## 2. Lieux possibles (checks)

Faisabilité = sans patch, avec ce qu'on sait faire depuis AotS.

| Idée | Nombre | Faisabilité | Pour | Contre | Avis |
|---|---|---|---|---|---|
| **Coffres** | 142 | Haute : même méthode qu'AotS (drapeau du coffre + retirer l'objet d'origine) | Prouvé dans AotS ; liste complète dans la ROM | Le jeu affiche l'objet d'origine (comme AotS) | **Oui, v1** |
| **Matchs de l'histoire** gagnés | ~14 + ~14 mini-matchs | Haute : un drapeau d'histoire monte après chaque victoire | Le cœur du jeu ; ordre connu | Peu nombreux | **Oui, v1** |
| **Étapes de l'histoire** (`JinmyakuData`) | 40 | Haute si chaque étape a son drapeau (probable : la liste sert d'écran « objectifs ») | Noms officiels déjà écrits ; inclut « Triple défense apprise ! » | Recoupe en partie les matchs | **Oui, v1** |
| **Recrutements de l'histoire** (Celia, Peabody, Staid, Quibble, Tyer, Shumaker, Messenger, Eagle…) | ~10 | Haute : présence dans l'équipe | Simple, déjà dans les étapes | — | **Oui, v1** (via les étapes) |
| **Recrutement libre** (« recruitsanity ») | des centaines | Moyenne : détecter l'arrivée est simple, **mais** la liste des recrutables et leurs conditions sont à décoder (`ScoutData.dat`, `HeadhuntData.dat`) | Énorme réserve de lieux, très « Pokédex » | Long à faire ; beaucoup de recrues = farm (points d'amitié, niveau) | **Option, plus tard**, par paquets (ex. une recrue par club) |
| **Première victoire contre chaque équipe de club** (matchs aléatoires) | 104 (+ 22 Inabikari / Layton) | Moyenne : il faut trouver en mémoire « match fini, gagné, contre l'équipe n° X » | Donne un sens aux matchs aléatoires ; liste exacte dans la ROM | Si le jeu ne **garde pas** la trace des équipes battues, une victoire hors connexion est perdue | **Option v2**, après vérification |
| **Objets lâchés** après un match aléatoire | — | Faible comme lieu : c'est du hasard | — | Chance + farm ; impossible à tracer dans le tracker | **Non** comme lieux ; mais on peut **remplacer** ce butin par des objets « filler » |
| **Défis de l'après-jeu** (11 conditions, 17 équipes, revanches) | ~40 | Moyenne : à étudier | Contenu difficile, bon pour un objectif long | Seulement après la fin de l'histoire | **Option v2** |
| **Techniques apprises** (« Mark learned Majin The Hand ») | ~20 dans l'histoire | Haute : la technique apparaît dans la fiche du joueur | Très parlant pour un fan | Beaucoup sont apprises au niveau (farm) | **Oui** pour celles de l'histoire ; option pour les autres |
| **Records d'un joueur** (20 buts avec Axel, 50 matchs avec Mark) | libre | Inconnue : je ne sais pas si le jeu compte les buts par joueur | Fun | Farm pur ; demande de lire la mémoire pendant les matchs | **Plus tard**, si le compteur existe |
| **Exploits en match** (5 buts contre Occulte) | libre | Faible à moyenne : lire le score en direct | Fun | Détecté seulement client connecté ; difficile à tester | **Non pour l'instant** |
| **Niveaux des techniques** (« Tornade de feu + ») | ? | Inconnue : pas trouvé dans la ROM d'IE1 | — | Peut-être inexistant dans IE1 | **À vérifier en jeu** |

Avec les lignes « Oui, v1 » : environ **210 lieux** (142 coffres + ~28 matchs + 40 étapes, moins les doublons),
autant que le world AotS (244).

## 3. Objets possibles

| Idée | Faisabilité | Pour | Contre | Avis |
|---|---|---|---|---|
| **Soins** (Eau minérale, Boulette de riz…) en remplissage | Haute : ajouter 1 dans l'inventaire | Simple | — | **Oui** (filler) |
| **Équipement** (maillots, crampons, gants, bracelets, pendentifs) | Haute | Utile, ~250 objets différents | — | **Oui** (utile) |
| **Manuels de techniques** (274, l'équivalent des CT de Pokémon) | Haute | Très utile, le joueur choisit qui apprend | — | **Oui** (utile) |
| **Formations** (33) | Haute (à vérifier : objets ou drapeaux ?) | Sympa | Peu utiles | **Oui** (filler utile) |
| **Clés et cartes** (Clé du dojo, du gymnase, du phare, du hangar secret, Cartes magnétiques 1–4…) | Haute **si** le jeu vérifie l'objet dans l'inventaire (comme la Clé du champ de neige d'AotS) | Vraie progression, déjà 5 clés dans des coffres | Chacune doit être testée en jeu (qui la donne, qui la vérifie) | **Oui** : les vraies portes du jeu |
| **Techniques bloquées** (ton idée : Tornade de feu d'Axel retirée jusqu'à l'objet « Axel Blaze - Fire Tornado ») | Moyenne : effacer une technique d'une fiche est faisable, **mais** les matchs scénarisés forcent peut-être son utilisation (risque de plantage ou de blocage) | L'idée la plus « Inazuma » ; donne des objets de progression qui ont du sens | À tester match par match ; il faut définir ce qu'une technique « exige » dans la logique | **Oui, à tester tôt** sur 1 cas (Tornade de feu contre la Royal Academy) |
| **Joueurs comme objets** (recevoir un joueur dans l'équipe) | Faible : écrire une fiche de joueur complète en mémoire | Très fun | Gros risque de casser la sauvegarde | **Non pour l'instant** |
| **Pièges** (perte de PE, fatigue de l'équipe) | Moyenne | Classique dans Archipelago | Optionnel | Plus tard |

## 4. Le vrai problème : la progression

Dans un RPG classique, la progression = des clés qui ouvrent des portes. Dans Inazuma Eleven, ce qui bloque vraiment
le joueur, c'est la **force de l'équipe** (niveaux, techniques), et l'histoire avance toute seule. Trois façons
de faire, cumulables :

- **A. Clés du jeu** (comme AotS) : clés de clubs, cartes magnétiques, clés de bâtiments. Sûr et prouvé, mais
  probablement **peu nombreuses** sur le chemin obligatoire (beaucoup ouvrent sans doute des salles facultatives).
- **B. Techniques clés de l'histoire** (ta proposition) : « Almighty Hand » (Mark), Tornade de feu (Axel),
  « Dragon Tornado », Triple défense, « Demon Hand »… (noms internes anglais tant que le nom FR n'est pas relevé) Logique : « pour gagner contre Zeus, il faut « Demon Hand » ». C'est ce qui
  rendrait le world intéressant, mais il faut d'abord vérifier que le jeu tolère une technique retirée pendant un
  match scénarisé.
- **C. Laisser l'histoire libre** : la progression ne porte que sur les objets clés, le reste est utile/filler. Très
  simple, mais presque pas de dépendance entre les mondes (le jeu se fait seul).

Ma recommandation : **A + B**, avec B essayé d'abord sur un seul cas. Si B échoue, A + C.

## 5. Objectif (victoire)

| Option | Pour | Contre |
|---|---|---|
| **Gagner le Football Frontier** (finale contre Zeus, étape « Tournoi national remporté ! ») | Clair, une seule cible, comme AotS (dernier boss) | Ignore l'après-jeu |
| Battre une équipe de l'après-jeu (Ultra Zeus, niveau 80) | Long | Beaucoup de farm |
| Recruter N joueurs / gagner N défis | Variable | Dépend de recherches pas faites |

Recommandation : **Football Frontier** par défaut ; le reste en option plus tard.

## 6. Proposition pour la v1

- Lieux : coffres + matchs de l'histoire + 40 étapes (~210 lieux).
- Objets : objets d'origine des coffres et des étapes ; soins en filler ; équipement et manuels en « utile » ; clés
  vérifiées en jeu en progression ; une technique bloquée en test.
- Objectif : Football Frontier.
- Options prévues pour plus tard : matchs de clubs, défis de l'après-jeu, recrutement libre, techniques de niveau.

## 7. Recherches à faire en premier (avant de coder)

1. Drapeau d'un coffre et d'une étape d'histoire en mémoire (photos avant / après, comme AotS).
2. Inventaire en mémoire : donner un manuel, un soin, une clé.
3. Une clé de club : le jeu la vérifie-t-il dans l'inventaire ?
4. Retirer la Tornade de feu d'Axel avant le match contre la Royal Academy : que se passe-t-il ?
5. Le jeu garde-t-il une trace des équipes de clubs battues ?
