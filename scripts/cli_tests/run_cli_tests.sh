#!/usr/bin/env bash
set -eu

# Script simple pour exécuter les scénarios du TESTPLAN contre le binaire COBOL
# et écrire les sorties « attendues » dans `perso/cli_expected/`.

ROOT_DIR="$(cd "$(dirname "$0")/../.." && pwd)"
BINARY="$ROOT_DIR/accountsystem"
OUT_DIR="$ROOT_DIR/tests/cli_expected"

mkdir -p "$OUT_DIR"

if [ ! -x "$BINARY" ]; then
  echo "Binaire introuvable ou non exécutable: $BINARY" >&2
  exit 2
fi

echo "Génération des sorties attendues dans: $OUT_DIR"

run_test() {
  name="$1"
  shift
  printf "%s" "$*" | "$BINARY" > "$OUT_DIR/${name}.expected.txt" 2>&1 || true
  echo "- $name -> $OUT_DIR/${name}.expected.txt"
}

# Tests (inputs reproduisant les scénarios du TESTPLAN)
run_test TC-1.1 "1
4
"

run_test TC-2.1 "2
100.00
4
"

run_test TC-2.2 "2
0.00
4
"

run_test TC-3.1 "3
50.00
4
"

run_test TC-3.2 "3
2000.00
4
"

run_test TC-3.3 "3
0.00
4
"

run_test TC-4.1 "4
"

# Cas étendus : tenter de générer expected pour les nouveaux scénarios Python
# TC-5.1: crédit négatif
run_test TC-5.1 "2
-10.00
4
"

# TC-5.2: débit négatif
run_test TC-5.2 "3
-20.00
4
"

# TC-5.3: crédit très élevé
run_test TC-5.3 "2
1000000.00
4
"

# TC-5.4: arrondi
run_test TC-5.4 "2
0.005
4
"

# TC-6.1: séquence crédit(100) -> débit(50) -> view -> exit
run_test TC-6.1 "2
100.00
3
50.00
1
4
"

# TC-7.1: entrée non numérique
run_test TC-7.1 "2
abc
4
"

echo "Terminé. Fichiers attendus écrits dans $OUT_DIR"

exit 0
