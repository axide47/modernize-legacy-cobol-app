# Ajoute la racine du projet au sys.path pour rendre les paquets locaux importables
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
