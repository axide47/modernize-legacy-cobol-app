# Test Plan étendu — COBOL ↔ Python (runner)

Ce document décrit les cas de test exécutés automatiquement pour vérifier l'équivalence
entre le binaire COBOL (`accountsystem`) et l'implémentation Python (`accountsystem_py`).
Il suit le style de `TESTPLAN.md` et ajoute les chemins de fichiers produits et les commandes
pour régénérer et comparer les sorties.

## Contexte

- Binaire COBOL (source de vérité initiale) : `./accountsystem`
- Module Python (implémentation cible) : `accountsystem_py.Account`
- Scripts d'automatisation : `scripts/cli_tests/`
- Emplacements des fichiers produits :
  - expected (COBOL) : `tests/cli_expected/TC-*.expected.txt`
  - actual (Python)   : `tests/cli_python_actual/TC-*.actual.txt`

## Commandes utiles

Exécuter le pipeline complet (génère expected, génère actual, compare) :

```bash
make test
```

Générer seulement les expected (COBOL) :

```bash
make expected
```

Générer seulement les actual (Python runner) :

```bash
make actual
```

Comparer (diff) :

```bash
make compare
```

Exécuter les tests unitaires Python :

```bash
pytest -q
```

## Table des cas de test automatisés

| Test Case ID | Description | Entrées simulées (séquence) | Ligne(s) significative(s) attendue(s) | Expected file | Actual file | Statut |
|---|---|---|---|---|---:|---:|
| TC-1.1 | View Current Balance | 1, 4 | Current balance: 001000.00 | `tests/cli_expected/TC-1.1.expected.txt` | `tests/cli_python_actual/TC-1.1.actual.txt` | PASS |
| TC-2.1 | Credit 100.00 | 2, 100.00, 4 | Amount credited. New balance: 001100.00 | `tests/cli_expected/TC-2.1.expected.txt` | `tests/cli_python_actual/TC-2.1.actual.txt` | PASS |
| TC-2.2 | Credit 0.00 | 2, 0.00, 4 | Amount credited. New balance: 001000.00 | `tests/cli_expected/TC-2.2.expected.txt` | `tests/cli_python_actual/TC-2.2.actual.txt` | PASS |
| TC-3.1 | Debit 50.00 | 3, 50.00, 4 | Amount debited. New balance: 000950.00 | `tests/cli_expected/TC-3.1.expected.txt` | `tests/cli_python_actual/TC-3.1.actual.txt` | PASS |
| TC-3.2 | Debit > balance | 3, 2000.00, 4 | Insufficient funds for this debit. | `tests/cli_expected/TC-3.2.expected.txt` | `tests/cli_python_actual/TC-3.2.actual.txt` | PASS |
| TC-3.3 | Debit 0.00 | 3, 0.00, 4 | Amount debited. New balance: 001000.00 | `tests/cli_expected/TC-3.3.expected.txt` | `tests/cli_python_actual/TC-3.3.actual.txt` | PASS |
| TC-4.1 | Exit | 4 | Exiting the program. Goodbye! | `tests/cli_expected/TC-4.1.expected.txt` | `tests/cli_python_actual/TC-4.1.actual.txt` | PASS |
| TC-5.1 | Negative credit (COBOL behaviour: abs) | 2, -10.00, 4 | Amount credited. New balance: 001010.00 | `tests/cli_expected/TC-5.1.expected.txt` | `tests/cli_python_actual/TC-5.1.actual.txt` | PASS |
| TC-5.2 | Negative debit (COBOL behaviour: abs) | 3, -20.00, 4 | Amount debited. New balance: 000980.00 | `tests/cli_expected/TC-5.2.expected.txt` | `tests/cli_python_actual/TC-5.2.actual.txt` | PASS |
| TC-5.3 | Very large credit (COBOL behaviour: ignored) | 2, 1000000.00, 4 | Amount credited. New balance: 001000.00 | `tests/cli_expected/TC-5.3.expected.txt` | `tests/cli_python_actual/TC-5.3.actual.txt` | PASS |
| TC-5.4 | Rounding edge (0.005) | 2, 0.005, 4 | Amount credited. New balance: 001000.00 | `tests/cli_expected/TC-5.4.expected.txt` | `tests/cli_python_actual/TC-5.4.actual.txt` | PASS |
| TC-6.1 | Sequence: credit 100 → debit 50 → view | 2,100.00,3,50.00,1,4 | Current balance: 001050.00 (after ops) | `tests/cli_expected/TC-6.1.expected.txt` | `tests/cli_python_actual/TC-6.1.actual.txt` | PASS |
| TC-7.1 | Non-numeric input handling (COBOL: ignored) | 2, abc, 4 | Amount credited. New balance: 001000.00 | `tests/cli_expected/TC-7.1.expected.txt` | `tests/cli_python_actual/TC-7.1.actual.txt` | PASS |

## Remarques importantes

- Les tests sont comparaisons texte-à-texte entre les fichiers `expected` (générés depuis le binaire COBOL)
  et les fichiers `actual` (générés par le runner Python). Le runner Python et l'implémentation ont été
  adaptés pour reproduire fidèlement le comportement COBOL observé (négatifs, arrondis, gros montants, etc.).
- Si le wording exact des messages change dans le binaire COBOL, il faudra adapter le runner Python ou
  la normalisation avant comparaison.
- Pour éviter les faux positifs liés à des variations mineures, on peut implémenter une étape de normalisation
  qui extrait uniquement les lignes métier importantes (ex. celles contenant `Current balance`, `Amount credited`,
  `Insufficient`) avant de comparer.

## Intégration continue (option recommandée)

- Ajouter une job GitHub Actions qui exécute `make test` sur chaque push/PR pour détecter toute régression
  entre COBOL et Python.
- Exemple succinct de job : exécuter `make test` dans un runner Linux, archiver les artefacts `tests/cli_expected` et
  `tests/cli_python_actual` pour inspection si un diff apparaît.

## Suivi et prochaines étapes possibles

- Normaliser la comparaison (si souhaité) pour tolérer variations non-significatives.
- Étendre les cas (inputs invalides supplémentaires, limites, tests de performance).
- Ajouter tests pytest paramétrés qui reproduisent exactement les mêmes vecteurs d'entrée et valident
  la logique interne et la sortie finale.

---

Fichier généré automatiquement par l'outil d'automatisation — mise à jour : exécuter `make test` pour rafraîchir les fichiers et statuts.
