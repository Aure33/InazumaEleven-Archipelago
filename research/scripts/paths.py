"""Emplacement du dossier de recherche côté Windows (vu depuis WSL), à un seul endroit.

Dossier par défaut : C:\\Users\\aurej\\archipelago\\ie1_research. Un autre PC : variable d'environnement
IE1_RESEARCH_DIR (chemin WSL, ex. /mnt/c/Users/moi/ie1_research).
"""
from __future__ import annotations

import os
from pathlib import Path

RESEARCH_DIR = Path(os.environ.get("IE1_RESEARCH_DIR", "/mnt/c/Users/aurej/archipelago/ie1_research"))
REMOTE_DIR = RESEARCH_DIR / "remote"  # ordres, comptes rendus, captures
DUMP_DIR = RESEARCH_DIR / "dumps"  # photos de la mémoire
ROM_FR = RESEARCH_DIR / "ie1_research.nds"  # copie de Claude de la ROM FR YEEF
ROM_EN = RESEARCH_DIR / "ie1_research_en.nds"  # copie de Claude de la ROM EN YEEP
ROM_ES = RESEARCH_DIR / "ie1_research_es.nds"  # copie de Claude de la ROM ES YEES
