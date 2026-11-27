# Inazuma Eleven (DS) : premier regard sur la ROM

Date : 2026-11-27. Tout ce qui suit a été lu dans la ROM de l'utilisateur, avec `ndspy` et une lecture directe de
l'en-tête. Rien n'a encore été vérifié en jeu.

## La ROM

| Champ | Valeur |
|---|---|
| Fichier de l'utilisateur | `C:\Users\Aurelien\Desktop\TOUT\Jeu\SAve jeu\Rom DS\Inazuma Eleven.nds` |
| Titre interne | `INAZUMA11` |
| Code du jeu | **`YEEF`** : la dernière lettre `F` veut dire version **française** (pas une version européenne multilingue en `…P`) |
| Éditeur | `01` (Nintendo) |
| Révision | 0 |
| Taille | 268 435 456 octets (256 Mo) |
| SHA-1 | `7fd6dfbd3821b17e0f8dbbf0bcea151c659d2b52` |
| MD5 | `47443dfa78cdde0db7e21ca606b946cf` |
| Titre de la bannière | « INAZUMA ELEVEN / Nintendo » dans les 6 langues |
| ARM9 | chargé en `0x02000000`, 499 476 octets |
| Overlays ARM9 | **2 912** : beaucoup de code est chargé à la demande, il faudra en tenir compte pour lire le code du jeu |
| Date de compilation | `data_iz/ROM_TIME.TXT` : « 10/12/03 14:15 » (3 décembre 2010) |

Le jeu est sorti sur DS au Japon en 2008, puis en Europe en 2011. Il n'existe pas de version nord-américaine sur DS
(seulement un portage 3DS téléchargeable en 2014).

## Ce que contient la ROM

1 755 fichiers. Tout le jeu est dans `data_iz/`, sauf `dwc/utility.bin`, qui sert au Wi-Fi Nintendo.

| Dossier | Fichiers | Contenu probable (d'après les noms, pas encore vérifié) |
|---|---|---|
| `data_iz/script` | 281 | scripts d'événements (`eve`), d'actions (`act`), de matchs (`mch`), d'aide ; `dgncrs.dat`, `dgnmatch.dat`, `dgntreasure.dat` (« dgn » = donjon ? « treasure » = trésors ?) ; scripts de cartes `mrXXbYY` |
| `data_iz/logic` | 81 | tables de jeu : `ScoutData.dat` / `ScoutSpCode.dat` (recrutement), `HeadhuntData.dat`, `TokkunData.dat` (entraînement), `missinfo.dat`, `lvup_exp.dat`, `status_up.dat`, `gmapbase_01` à `_10.dat` (carte générale, une par chapitre ?), `shoesinfo.dat`, `gloveinfo.dat` (équipement), `SetRestPoint.dat` |
| `data_iz/map2d` | 80 | cartes |
| `data_iz/pic3d` / `pic2d` | 795 / 207 | images |
| `data_iz/model` | 144 | modèles 3D |
| `data_iz/movie` | 42 | vidéos |
| `data_iz/sound` | 74 | sons |
| `data_iz/font` | 5 | polices (`.nftr`) |

Extensions les plus fréquentes : `pac_` (911), `dat` (172), `mbld` / `mdjd` (95 chacune), `bcd` (94), `sad` (72),
`spf_` (62), `pkb` / `pkh` (58, des archives en paires).

## Fichiers texte de développement laissés dans la ROM

Ils seront très utiles pour la suite :
- **`data_iz/DEBUG_SCRIPT_LIST.txt`** : la liste des scripts d'événements, **chapitre par chapitre**, de `-chap01-` à
  `-chap11-`. Exemple : `91010000`, `92010100`… Le préfixe `91` sert aux débuts de chapitre et `92` aux événements.
- **`data_iz/EVENTINFO.TXT`** (en japonais) : `eve91010000.ssd` = « début du chapitre 1 », et ainsi de suite jusqu'au
  chapitre 11. On y trouve aussi des scripts de test : « script de débogage », « création de ROM de match »,
  « vérification de carte ».
- **`data_iz/SCRIPTINFO.TXT`** : 419 scripts d'action (`actXXXXXX.ssd`), avec le **nom anglais des techniques
  spéciales**. Par exemple `0101` Clone Faker, `0104` Illusion Ball, `0107` Heat Tackle. On y trouve aussi des
  événements de match en japonais.
- `DEBUG_BGM_LIST.txt`, `SCRIPTINFOMAP.TXT`, `MCSFILE.TXT`, `INAZUMA.INI` (réglages : distances 3D, vitesse de
  déplacement « RPG »…).

## Archipelago

Une recherche sur le web le 2026-11-27 (« Inazuma Eleven Archipelago randomizer apworld ») n'a rien trouvé. **Il reste
à vérifier sur le Discord d'Archipelago** que personne ne travaille déjà sur ce jeu, comme on l'a fait pour Attack of
the Saiyans.

## Prochaines questions (à voir avec l'utilisateur)

- Qu'est-ce qui devient un **lieu** (check) ? Pistes : matchs gagnés (histoire, matchs aléatoires du terrain),
  joueurs recrutés (`ScoutData`), coffres ou trésors s'il y en a (`dgntreasure.dat`), techniques apprises, fins de
  chapitre.
- Qu'est-ce qui devient un **objet** ? Pistes : joueurs recrutables, techniques (manuels), équipement (chaussures,
  gants), objets clés d'histoire, accès aux zones.
- L'objectif : finir l'histoire (chapitre 10 ou 11), ou autre chose ?
