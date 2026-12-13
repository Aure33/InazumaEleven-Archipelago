# Guide d'installation d'Inazuma Eleven

## Logiciels nécessaires

- [Archipelago](https://github.com/ArchipelagoMW/Archipelago/releases) 0.6.8 ou plus récent
- [BizHawk](https://tasvideos.org/BizHawk/ReleaseHistory) 2.11 (cœur melonDS)
- Votre propre copie d'Inazuma Eleven, version européenne : anglaise (YEEP), française (YEEF) ou espagnole (YEES, expérimentale), révision 0

## Installer le world

1. Téléchargez `inazuma_eleven.apworld` depuis la page des versions.
2. Double-cliquez dessus, ou mettez-le dans le dossier `custom_worlds` de votre installation d'Archipelago.

## Générer une partie

1. Prenez le modèle YAML sur la page des versions (ou dans l'Options Creator du lanceur d'Archipelago).
2. Mettez votre YAML dans le dossier `Players` et lancez `ArchipelagoGenerate`.

La génération écrit un fichier pour chaque joueur d'Inazuma Eleven, `AP_..._<nom>.apie1`, dans le zip de sortie (la
page de la room sur archipelago.gg le propose aussi). Donnez à chacun le sien.

## Jouer

1. Ouvrez votre fichier `.apie1` (double-clic, ou « Open Patch » dans le lanceur d'Archipelago). La première fois,
   Archipelago demande votre ROM (anglaise ou française) et `EmuHawk.exe`, puis s'en souvient.
2. BizHawk démarre avec votre ROM et le script de connexion, et le **BizHawk Client** s'ouvre. Commencez une partie ou
   chargez votre sauvegarde, puis connectez le client au serveur (`/connect <adresse>`) avec votre nom de joueur.

Le fichier ne change rien au jeu : il vérifie votre ROM et la copie à côté de lui. BizHawk nomme les sauvegardes
d'après le jeu, pas d'après le fichier : toutes les copies ont la même sauvegarde, une nouvelle partie remplace la
précédente. Sans le fichier, à la main : ouvrez BizHawk et chargez votre ROM ; ouvrez Tools > Lua Console
et chargez `data/lua/connector_bizhawk_generic.lua` du dossier d'Archipelago ; lancez le **BizHawk Client** depuis le
lanceur d'Archipelago et connectez-vous.

Des messages (« Found your ... », « Received ... ») s'affichent dans BizHawk. Un coffre montre encore son objet
d'origine : le client le reprend aussitôt. Un coffre ouvert sans client garde son objet ; il est envoyé à la reconnexion.

## Pack PopTracker

Téléchargez `inazuma_eleven_poptracker.zip` sur la page de la version et mettez-le dans le dossier `packs` de
PopTracker. Chargez « Inazuma Eleven Archipelago » et connectez-le au serveur avec le bouton AP ; le BizHawk Client lui
envoie votre chapitre et la zone où vous êtes.

Le pack publié montre des cases grises à la place des mini-cartes des pièces, qui viennent du jeu. Pour les avoir,
construisez le pack à partir de votre propre ROM : voir le README du dépôt du world.
