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

La position du joueur n'est pas encore trouvée (pour se placer devant une porte sans marcher).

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
| 7 | *(perdu au changement de PC du 2026-11-28, à refaire)* ch. 1, `mr01b04`, face à la porte du club d'athlétisme (message « fermée à clé » fermé) | 2026-11-28 |

## Hypothèses à vérifier
- Drapeaux des coffres, des étapes, des matchs : issues #10, #11.
