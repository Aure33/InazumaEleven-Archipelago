# Inazuma Eleven (DS) → Archipelago

## But
Ajouter *Inazuma Eleven* (Nintendo DS, Level-5, 2008 ; sorti en Europe en 2011) à Archipelago, avec le client BizHawk
générique, sans modifier la ROM : un client Python lit et écrit la mémoire du jeu. Ce sera le **3e jeu** de
l'utilisateur, après deux worlds terminés à réutiliser comme modèles (télécommande, outils de test, organisation,
client, docs, CI) :
- `~/Coding/ArchipelagoRom/DragonBallZAttackoftheSaiyans-Archipelago` (RPG avec cartes, coffres, chapitres, objets
  clés, DeathLink, pack PopTracker, partie à plusieurs réussie) : le modèle le plus proche ;
- `~/Coding/ArchipelagoRom/DragonBallZSupersonicWarriors2-Archipelago` (combats, déblocages, ouverture de niveaux).

Premier regard sur la ROM : [research/etude_rom.md](research/etude_rom.md).

## Utilisateur
- Développeur Python à l'aise (Git, tests, CI) ; **débutant** sur Archipelago, la rétro-ingénierie, la mémoire DS, le
  Lua. Explications **courtes et simples, en français** ; un mot technique est défini en une phrase la première fois.
- Joue **en français**. Veut que Claude fasse le maximum lui-même (jeu piloté par la télécommande BizHawk), et ne lui
  parler que de ce qui le concerne. Quand il doit agir : instructions numérotées, puis attendre son retour.
- Étapes découpées selon un **résultat testable**, jamais selon une durée.

## État actuel
- 2026-11-27 : dépôt créé (privé), ROM lue (version française `YEEF` rév. 0), dossier de recherche Windows prêt.
  **Rien n'est décidé** sur les lieux, les objets ni l'objectif : c'est la première chose à voir avec l'utilisateur.
  Vérifier aussi sur le Discord d'Archipelago que personne ne travaille déjà sur ce jeu.

## Environnement
| Élément | Emplacement |
|---|---|
| Ce dépôt | `~/Coding/ArchipelagoRom/InazumaEleven-Archipelago` (WSL2 Ubuntu 24.04) |
| Archipelago (sources, venv) | `~/Coding/ArchipelagoRom/Archipelago` (tag `0.6.8`, `.venv`, Python 3.12) ; Windows : `C:\ProgramData\Archipelago` (apworlds dans `custom_worlds\`) |
| BizHawk | `C:\Users\Aurelien\Desktop\archipelago\BizHawk-2.11.1-win-x64\EmuHawk.exe` (cœur melonDS) |
| ROM de l'utilisateur | `C:\Users\Aurelien\Desktop\TOUT\Jeu\SAve jeu\Rom DS\Inazuma Eleven.nds` (FR `YEEF` rév. 0, SHA-1 `7fd6dfbd…2b52`) — **jamais dans Git**, **ne jamais toucher à ses sauvegardes** |
| Dossier de recherche (Windows) | `C:\Users\Aurelien\Desktop\archipelago\ie1_research\` : copie de la ROM `ie1_research.nds` (sa sauvegarde BizHawk et ses états sont à Claude, séparés de ceux de l'utilisateur), `remote.lua`, `test_session.luases` (télécommande + connecteur), `remote/` (ordres, captures), `dumps/` (photos de la mémoire) |
| Outils Python de recherche | `research/.venv` du dépôt Attack of the Saiyans (ndspy, capstone) : `~/Coding/ArchipelagoRom/DragonBallZAttackoftheSaiyans-Archipelago/research/.venv/bin/python` (ou en créer un ici) |

BizHawk et son script Lua tournent sous **Windows** ; le BizHawk Client aussi (il ne parle au script que par
`localhost` côté Windows). Code, tests et génération : dans WSL.

Lancer BizHawk pour la recherche :
`EmuHawk.exe --lua=C:\Users\Aurelien\Desktop\archipelago\ie1_research\remote.lua C:\Users\Aurelien\Desktop\archipelago\ie1_research\ie1_research.nds`
(avec le connecteur pour un essai réel : `--lua=…\ie1_research\test_session.luases`), puis
`python3 research/scripts/remote.py "shot ecran" "read <adresse hex> <octets>"` (ordres : `press`, `wait`, `shot`, `dump`, `read`,
`write`, `save`, `load`, `touch`, `buttons`, `frame` ; captures dans `ie1_research\remote\`).

## Leçons des deux premiers worlds (à appliquer dès le début)
- **Sécurité des parties de l'utilisateur** : il joue sur le même PC. Ne jamais lancer d'essai pendant qu'il joue
  (le lui demander) ; un seul BizHawk Client peut parler à BizHawk ; ne fermer que ses propres processus, par PID,
  après avoir vérifié leur ligne de commande ; ne remplacer l'apworld de `custom_worlds` que BizHawk Client fermé ;
  sauvegarder sa `SaveRAM` avant un essai et vérifier son empreinte après.
- **Pas d'invention** : chaque adresse, nom ou donnée avec sa source (ROM, essai en jeu, guide) dans `research/`.
  Noms officiels tirés de la ROM. Vérifier l'API dans le clone 0.6.8, pas de mémoire.
- **Ne jamais bloquer le joueur au départ** : assez de lieux en sphère 1, objets indispensables tôt (AotS : le Masque à
  gaz requis dès le prologue a dû passer en `own_early`).
- **Logique fine par lieu dès le départ** : dans AotS, la logique par chapitre ignorait les obstacles (rochers à casser
  au tir de Ki de niveau 1/2/3) ; le pack PopTracker affichait alors des lieux faux. Le world et le tracker doivent
  partager la même logique, lieu par lieu.
- **DeathLink** : envoyer sur un vrai Game Over (pas sur des PV à 0 : une défaite scénarisée n'en est pas une) ; à la
  réception, déclencher la défaite tout de suite si possible ; ne pas renvoyer l'écho ; attention à l'écran titre qui
  suit un Game Over (AotS 0.16.2 renvoyait parfois une mort depuis l'écran titre).
- Le client reçoit **tous** les objets du serveur (`items_handling = 0b111`) et retire l'objet d'origine d'un lieu ;
  il ne touche qu'aux lieux de la seed (`ctx.server_locations`).
- **Méthodes de recherche qui ont marché** : lire la ROM (ndspy : fichiers, scripts, tables ; capstone : code ARM9) ;
  photos de la mémoire avant / après une action (skill `ram-diff` d'AotS) ; **traçage** des accès mémoire avec
  `event.on_bus_read` / `on_bus_write` de BizHawk (`dbz_research\trace.lua` d'AotS, registres `ARM9 r15` / `r14`) ;
  écriture en mémoire sur ses propres états pour vérifier une hypothèse.
- Essais réels : seed avec un 2e jeu (APQuest), serveur et client lancés depuis WSL (`tools/live_test.sh` d'AotS),
  faux 2e joueur DeathLink (`tools/friend.py` d'AotS) ; `tools/mass_seeds.py` pour générer des centaines de seeds.
- Publier : `world_version` dans `archipelago.json`, section du `CHANGELOG.md`, commit + push, puis
  `git tag -a vX.Y.Z -m "…" && git push origin vX.Y.Z` (GitHub Actions construit la release). Le tag peut être refusé
  par le contrôle des permissions : demander à l'utilisateur.

## Conventions
- Langues : code, noms d'objets / lieux et docs du world en **anglais** ; recherche, journal et ce fichier en
  **français**. Chaque donnée de jeu a son nom FR (écran) et EN.
- World à créer dans `worlds/<nom>/` avec un lien symbolique dans `~/Coding/ArchipelagoRom/Archipelago/worlds/`
  (masqué via `.git/info/exclude` du clone). Imports internes relatifs, imports d'Archipelago absolus. Python typé,
  style Archipelago (`docs/style.md` du clone). Toutes les adresses mémoire dans `ram.py`, commentées.
- Git : petits commits clairs, terminés par « Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com> ». **Jamais**
  de ROM, sauvegarde, état de sauvegarde, photo de la mémoire ni extrait de la ROM dans le dépôt (voir `.gitignore`).
- Projets tiers sans licence (randomizers, traductions de fans) : lire pour apprendre, ne pas copier de code,
  revérifier les données.
- À chaque étape terminée : mettre à jour ce fichier et `research/` (décisions, carte mémoire, données du jeu).
