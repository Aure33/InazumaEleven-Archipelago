# Carte mémoire (version française `YEEF` rév. 0)

Offset = position dans le domaine BizHawk « Main RAM » (ordres `read` / `write` de la télécommande).
Adresse DS = 0x02000000 + offset (traçage, code désassemblé). Statut : ✅ vu en jeu (2 essais concordants dont un
après rechargement), 🟡 vu en jeu une fois, ❓ lu dans le code seulement. Méthode : skill `ram-diff`.

## Inventaire et argent

| Élément | Offset | Adresse DS | Taille | Sens / valeurs | Statut | Comment trouvé | Date |
|---|---|---|---|---|---|---|---|
| Quantité de l'objet n° *n* (1–1023, n° de `logic/fr/item.dat`) | `0x0CACEC` + *n* | `0x020CACEC` + *n* | 1 octet | quantité dans le sac, plafond 99 (0x63) | 🟡 | Code (C10) ; en jeu au début du ch. 1 : les 8 objets donnés par `91010000` (101, 201, 450, 463, 468, 474, 475, 476) valent 1, les boissons 0 ; traçage : écriture de 1 en `0x020CAD51` (objet 101) par `pc 0207661C lr 02158424` = « ajouter » appelé par la commande `0x404B` | 2026-11-27 |
| Argent | `0x0CB100` | `0x020CB100` | u32 | plafond 999 999 | ❓ | Code (achat `0x02076620`) ; vaut 0 au début du ch. 1 | 2026-11-27 |

## Fonctions du code (pour le traçage)

| Adresse DS | Rôle | Source |
|---|---|---|
| `0x020765D4` | ajouter (objet, quantité) à l'inventaire ; écrit en `0x0207661C` | C10, trace du 2026-11-27 |
| `0x020767A4` | quantité dans le sac | C10 |
| `0x020766E8` | quantité sac + équipement porté | C10 |
| `0x02076BA0` | retirer (objet, quantité) | C10 |
| `0x02076620` | acheter (débite l'argent) | C10 |
| `0x021583B4` | commande de script `0x404B` (donner) ; revient en `0x02158424` après l'ajout | C10, trace |

## États de sauvegarde de Claude (`ie1_research`)

| Emplacement | Où | Date |
|---|---|---|
| 9 | début du chapitre 1 (scène d'ouverture, nom du joueur « 1 ») | 2026-11-27 |

## Hypothèses à vérifier
- Drapeaux des coffres, des étapes, des matchs : issues #10, #11.
