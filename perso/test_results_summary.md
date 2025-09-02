# Résultats des tests — synthèse

Date: Tue Sep  2 09:34:44 UTC 2025

Fichier brut d'archive: `perso/test_results_raw.md`

| Test Case | Action effectuée | Résultat observé | Statut |
|-----------|------------------:|------------------:|:------:|
| TC-1.1    | View Balance      | Current balance: 001000.00 | PASS |
| TC-2.1    | Credit 100.00     | New balance: 001100.00 | PASS |
| TC-2.2    | Credit 0.00       | New balance: 001000.00 | PASS |
| TC-3.1    | Debit 50.00       | New balance: 000950.00 | PASS |
| TC-3.2    | Debit 2000.00     | Insufficient funds for this debit. | PASS |
| TC-3.3    | Debit 0.00        | New balance: 001000.00 | PASS |
| TC-4.1    | Exit              | Exiting the program. Goodbye! | PASS |

Notes:
- Les statuts sont déterminés à partir des messages de sortie observés.
- Voir `perso/test_results_raw.md` pour les sorties brutes complètes.
