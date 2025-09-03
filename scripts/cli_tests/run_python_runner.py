#!/usr/bin/env python3
"""Runner Python pour produire des sorties CLI comparables au binaire COBOL.

Ce script utilise l'API `accountsystem_py.Account` et génère des fichiers
`perso/cli_python_actual/TC-*.actual.txt` reproduisant le format textuel
du binaire (menu, prompt, messages). Utile pour comparer avec
`perso/cli_expected/*.expected.txt`.
"""
import sys
import os

# Assure que la racine du projet est dans sys.path pour que
# `from accountsystem_py.account import Account` fonctionne même
# lorsqu'on exécute ce script directement (sans PYTHONPATH).
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from accountsystem_py.cli import generate_tc_files

OUT_DIR = os.path.join(ROOT, "tests", "cli_python_actual")
os.makedirs(OUT_DIR, exist_ok=True)


# Ancienne logique individuelle par TC supprimée — on utilise désormais
# la génération centralisée dans `accountsystem_py.cli.generate_tc_files`.


def main():
    # Utilise la génération centralisée dans le package
    generate_tc_files(OUT_DIR)
    # Liste les fichiers produits
    for fn in sorted(os.listdir(OUT_DIR)):
        if fn.endswith('.actual.txt'):
            print('Wrote', os.path.join(OUT_DIR, fn))


if __name__ == "__main__":
    main()
