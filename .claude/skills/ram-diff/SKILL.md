---
name: ram-diff
description: Procédure pour trouver ou confirmer une adresse mémoire d'Inazuma Eleven (DS) dans BizHawk, pilotée par la télécommande (photos avant / après, traçage des accès, écriture sur les états de Claude) et notée dans research/ram_map.md. À utiliser dès qu'on cherche où le jeu range une valeur (coffre ouvert, objet, argent, étape d'histoire, état du jeu).
---

# Trouver une adresse mémoire (Inazuma Eleven)

Tout se fait sur la copie de recherche (`ie1_research\ie1_research.nds`) et sur les **états 7, 8 et 9 de Claude**,
jamais sur les sauvegardes de l'utilisateur, et seulement quand il ne joue pas.

## 0. Préparer
1. Écrire la cible en une phrase : « l'octet qui passe de X à Y quand j'ouvre le coffre n° N ».
2. Chercher d'abord dans la ROM : beaucoup d'adresses se lisent dans le code (capstone, voir `research/decisions.md`
   C10). Une adresse lue dans le code est une **hypothèse** tant qu'elle n'est pas vue en jeu.
3. Lancer BizHawk avec la télécommande **et** le traçage :
   `EmuHawk.exe --lua=C:\Users\Aurelien\Desktop\archipelago\ie1_research\trace_session.luases C:\Users\Aurelien\Desktop\archipelago\ie1_research\ie1_research.nds`
4. Se placer juste avant l'action et sauver dans un emplacement de Claude : `remote.py "save 9"`.

## 1. Photos avant / après
1. `remote.py "dump avant"`, faire **une seule** action (`press`, `touch`…), `remote.py "dump apres"`.
2. Deux photos sans rien faire pour le bruit : `"dump bruit1" "wait 60" "dump bruit2"`.
3. Comparer (photos dans `ie1_research\dumps`) :
   - drapeaux : `python3 research/scripts/ram_diff.py flags $D/avant.bin $D/apres.bin $D/bruit2.bin` ;
   - octets : `python3 research/scripts/ram_diff.py diff $D/avant.bin $D/apres.bin --noise $D/bruit1.bin $D/bruit2.bin` ;
   - valeur suivie : `python3 research/scripts/ram_diff.py value 0x0CAD51 1 $D/*.bin`.
4. Recharger (`"load 9"`), refaire l'action, recommencer jusqu'à moins d'une dizaine de candidats.

## 2. Traçage (qui écrit, qui lit)
1. `python3 research/scripts/trace.py on "W 020CAD51"` (adresse **DS**, avec `02`), faire l'action.
2. `python3 research/scripts/trace.py show` : `pc` = instruction qui accède, `lr` = d'où elle a été appelée. Relier
   au code désassemblé (ex. `pc 0207661C lr 02158424` = « ajouter un objet » appelé par la commande `0x404B`).
3. `python3 research/scripts/trace.py off`.

## 3. Valider
1. Écrire sur l'état de Claude : `remote.py "write 0CAD51 05"` puis regarder l'effet (menu, porte, coffre).
2. Persistance : sauvegarder **en jeu**, redémarrer, recharger : même adresse, même valeur ?
3. Pour un drapeau : noter l'octet **et** le bit (bit 0 = 0x01, bit 7 = 0x80).

## 4. Noter (obligatoire)
Dans `research/ram_map.md` : élément, offset Main RAM, adresse DS, taille, sens, statut, comment trouvé, date.
Statut ✅ seulement après au moins 2 essais concordants en jeu, dont un après rechargement de la partie.

## Pièges connus
- Les ordres `read` / `write` de la télécommande prennent un **offset dans « Main RAM »** (sans `02` : `0CAD51`) ;
  `trace.py` prend une **adresse DS** (`020CAD51`). Adresse DS = 0x02000000 + offset.
- Les photos et le traçage valent pour la version **française** ; la version anglaise a un autre code (C20).
- L'écran tactile ne répond pas toujours (clavier du nom) : préférer les boutons (A, Start, croix).
