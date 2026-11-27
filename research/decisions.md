# Journal des décisions

Format : numéro — décision ou constat — raison. Les plus récentes en bas. « D » = décision, « C » = constat.

## 2026-11-27 — Cadrage

| # | Décision / constat | Raison |
|---|---|---|
| D1 | ROM cible : **FR `YEEF` rév. 0** (SHA-1 `7fd6dfbd…2b52`), copie de la cartouche de l'utilisateur | C'est la version qu'il possède et dans laquelle il joue. Les adresses mémoire changent d'une version à l'autre |
| D2 | Archipelago **0.6.8**, BizHawk 2.11.1 (cœur melonDS), client BizHawk générique | Comme les deux worlds Dragon Ball : même environnement, mêmes outils |
| D3 | **Pas de patch de ROM** au départ : le client lit et écrit la mémoire | Bien plus simple ; prouvé sur AotS. Un patch pourra être étudié plus tard |
| D4 | Lieux de la v1 : **coffres** (142 avec un objet), **matchs de l'histoire** (~14 + ~14 mini-matchs), **40 étapes** de `JinmyakuData.dat` | Choix de l'utilisateur après l'étude ([faisabilite.md](faisabilite.md)) : tout est détectable par le client, avec des noms officiels |
| D5 | Objets : soins = remplissage ; manuels et équipement = utiles ; objets clés vérifiés dans l'inventaire = progression | Même principe qu'AotS (C34, D46) |
| D6 | **Techniques bloquées** (ex. « Axel Blaze - Fire Tornado ») : essai sur un seul cas (Tornade de feu contre la Royal Academy) avant de généraliser ; jalon M6, `experimental` | Idée la plus « Inazuma », mais un match scénarisé pourrait forcer la technique et bloquer la partie |
| D7 | Objectif : **gagner le Football Frontier** (étape « Tournoi national remporté ! ») | Choix de l'utilisateur ; une seule cible claire, comme le dernier Vegeta d'AotS |
| D8 | Plus tard, en options : victoires contre les équipes de clubs, défis d'après la fin du jeu, recrutement, DeathLink (jalon M9) | Demandent des recherches pas encore faites |
| D9 | Écartés pour l'instant : butin aléatoire des matchs comme lieux, records de joueurs, exploits en match, joueurs reçus comme objets | Hasard ou farm, impossible à suivre dans un tracker, ou risque de casser la sauvegarde |
| C1 | Gemini Storm, les rangs S et les « Taisen routes » ne sont pas dans IE1 (ce sont des idées d'IE2/IE3) : aucune équipe Gemini Storm dans `team.pkb`, seulement une formation de ce nom dans `item.dat` | Lecture de la ROM |

## 2026-11-27 — Gestion de projet (issue #1)

| # | Décision / constat | Raison |
|---|---|---|
| D10 | **Une issue → une branche → une pull request** (« Closes #n »), fusion en **squash** quand les tests sont verts et que la liste « Done when » est cochée ; branche supprimée après | Choix de l'utilisateur : projet propre et traçable. Compte GitHub gratuit + dépôt privé : rien ne peut être imposé, c'est une convention |
| D11 | Branches nommées `<type>/<n° issue>-<slug>` (`feat`, `fix`, `research`, `tooling`, `docs`, `ci`, `chore`) | On retrouve l'issue depuis la branche |
| D12 | **Claude fusionne** une PR quand les tests sont verts et le critère de fin vérifié ; l'utilisateur peut relire avant. Une issue `needs-user` attend toujours sa réponse | L'utilisateur veut que Claude fasse le maximum lui-même |
| D13 | Issues, jalons, kanban, `ROADMAP.md`, `CONTRIBUTING.md`, `CHANGELOG.md` en **anglais** ; recherche, journal, `CLAUDE.md` en français | Choix de l'utilisateur : prêt si le dépôt devient public ou si quelqu'un veut aider |
| D14 | Kanban : projet GitHub n° 3 « Inazuma Eleven Archipelago », colonnes Backlog / Ready / In progress / In review / Done ; 10 jalons M0–M9 (voir `ROADMAP.md`) | Un jalon = une phase avec un résultat testable |
| D15 | Releases : pré-version **`dev`** reconstruite à chaque push sur `main` (rien tant que le world n'existe pas) + versions stables par **tag `vX.Y.Z`** égal à `world_version` | Choix de l'utilisateur. Le tag reste manuel, comme AotS |
| D16 | Versions `0.x` jusqu'à la première partie à plusieurs réussie, puis `1.0.0` | La 1.0 = utilisable par d'autres joueurs |
| D17 | Dossier du world : `worlds/inazuma_eleven` ; nom du jeu : **`Inazuma Eleven`** | Pas de caractère interdit sous Windows (leçon D4bis d'AotS) |
| D18 | CI : job `hygiene` (aucun fichier du jeu suivi, `ruff`) à chaque push/PR ; tests du world seulement quand `worlds/inazuma_eleven/__init__.py` existe | Les tests du world n'ont pas de sens avant M3, mais la règle « pas de ROM dans Git » vaut dès maintenant |
