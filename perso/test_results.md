# Résultats des tests - Application COBOL (accountsystem)
Date: Tue Sep  2 09:34:44 UTC 2025

## Contexte
Exécution binaire: /workspaces/modernize-legacy-cobol-app/accountsystem

### TC-1.1 - View Current Balance
Commande: choix 1 puis exit (4)
---
--------------------------------
Account Management System
1. View Balance
2. Credit Account
3. Debit Account
4. Exit
--------------------------------
Enter your choice (1-4): 
Current balance: 001000.00
--------------------------------
Account Management System
1. View Balance
2. Credit Account
3. Debit Account
4. Exit
--------------------------------
Enter your choice (1-4): 
Exiting the program. Goodbye!

### TC-2.1 - Credit Account with Valid Amount (100.00)
Commande: choix 2, montant 100.00, exit (4)
---
--------------------------------
Account Management System
1. View Balance
2. Credit Account
3. Debit Account
4. Exit
--------------------------------
Enter your choice (1-4): 
Enter credit amount: 
Amount credited. New balance: 001100.00
--------------------------------
Account Management System
1. View Balance
2. Credit Account
3. Debit Account
4. Exit
--------------------------------
Enter your choice (1-4): 
Exiting the program. Goodbye!

### TC-2.2 - Credit Account with Zero Amount (0.00)
Commande: choix 2, montant 0.00, exit (4)
---
--------------------------------
Account Management System
1. View Balance
2. Credit Account
3. Debit Account
4. Exit
--------------------------------
Enter your choice (1-4): 
Enter credit amount: 
Amount credited. New balance: 001000.00
--------------------------------
Account Management System
1. View Balance
2. Credit Account
3. Debit Account
4. Exit
--------------------------------
Enter your choice (1-4): 
Exiting the program. Goodbye!

### TC-3.1 - Debit Account with Valid Amount (50.00)
Commande: choix 3, montant 50.00, exit (4)
---
--------------------------------
Account Management System
1. View Balance
2. Credit Account
3. Debit Account
4. Exit
--------------------------------
Enter your choice (1-4): 
Enter debit amount: 
Amount debited. New balance: 000950.00
--------------------------------
Account Management System
1. View Balance
2. Credit Account
3. Debit Account
4. Exit
--------------------------------
Enter your choice (1-4): 
Exiting the program. Goodbye!

### TC-3.2 - Debit Account with Amount Greater Than Balance (2000.00)
Commande: choix 3, montant 2000.00, exit (4)
---
--------------------------------
Account Management System
1. View Balance
2. Credit Account
3. Debit Account
4. Exit
--------------------------------
Enter your choice (1-4): 
Enter debit amount: 
Insufficient funds for this debit.
--------------------------------
Account Management System
1. View Balance
2. Credit Account
3. Debit Account
4. Exit
--------------------------------
Enter your choice (1-4): 
Exiting the program. Goodbye!
# Résultats des tests — Application COBOL (accountsystem)

Date: Tue Sep  2 09:34:44 UTC 2025

## Contexte

Exécution du binaire: `/workspaces/modernize-legacy-cobol-app/accountsystem`

> Format : pour chaque Test Case vous trouverez :

- Résumé attendu
- Résultat observé (court)
- Sortie brute (détails) — repliable

---

### TC-1.1 — View Current Balance

- Attendu : L'application affiche le solde courant.
- Observé : Current balance: 001000.00

<details>
<summary>Sortie brute</summary>

```
--------------------------------
Account Management System
1. View Balance
2. Credit Account
3. Debit Account
4. Exit
--------------------------------
Enter your choice (1-4): 
Current balance: 001000.00
--------------------------------
Account Management System
1. View Balance
2. Credit Account
3. Debit Account
4. Exit
--------------------------------
Enter your choice (1-4): 
Exiting the program. Goodbye!
```

</details>

---

### TC-2.1 — Credit Account with Valid Amount (100.00)

- Attendu : Le compte est crédité et le nouveau solde est affiché.
- Observé : Amount credited. New balance: 001100.00

<details>
<summary>Sortie brute</summary>

```
--------------------------------
Account Management System
1. View Balance
2. Credit Account
3. Debit Account
4. Exit
--------------------------------
Enter your choice (1-4): 
Enter credit amount: 
Amount credited. New balance: 001100.00
--------------------------------
Account Management System
1. View Balance
2. Credit Account
3. Debit Account
4. Exit
--------------------------------
Enter your choice (1-4): 
Exiting the program. Goodbye!
```

</details>

---

### TC-2.2 — Credit Account with Zero Amount (0.00)

- Attendu : Le solde reste inchangé.
- Observé : Amount credited. New balance: 001000.00

<details>
<summary>Sortie brute</summary>

```
--------------------------------
Account Management System
1. View Balance
2. Credit Account
3. Debit Account
4. Exit
--------------------------------
Enter your choice (1-4): 
Enter credit amount: 
Amount credited. New balance: 001000.00
--------------------------------
Account Management System
1. View Balance
2. Credit Account
3. Debit Account
4. Exit
--------------------------------
Enter your choice (1-4): 
Exiting the program. Goodbye!
```

</details>

---

### TC-3.1 — Debit Account with Valid Amount (50.00)

- Attendu : Le compte est débité et le nouveau solde est affiché.
- Observé : Amount debited. New balance: 000950.00

<details>
<summary>Sortie brute</summary>

```
--------------------------------
Account Management System
1. View Balance
2. Credit Account
3. Debit Account
4. Exit
--------------------------------
Enter your choice (1-4): 
Enter debit amount: 
Amount debited. New balance: 000950.00
--------------------------------
Account Management System
1. View Balance
2. Credit Account
3. Debit Account
4. Exit
--------------------------------
Enter your choice (1-4): 
Exiting the program. Goodbye!
```

</details>

---

### TC-3.2 — Debit Account with Amount Greater Than Balance (2000.00)

- Attendu : Message "Insufficient funds" et solde inchangé.
- Observé : Insufficient funds for this debit.

<details>
<summary>Sortie brute</summary>

```
--------------------------------
Account Management System
1. View Balance
2. Credit Account
3. Debit Account
4. Exit
--------------------------------
Enter your choice (1-4): 
Enter debit amount: 
Insufficient funds for this debit.
--------------------------------
Account Management System
1. View Balance
2. Credit Account
3. Debit Account
4. Exit
--------------------------------
Enter your choice (1-4): 
Exiting the program. Goodbye!
```

</details>

---

### TC-3.3 — Debit Account with Zero Amount (0.00)

- Attendu : Le solde reste inchangé.
- Observé : Amount debited. New balance: 001000.00

<details>
<summary>Sortie brute</summary>

```
--------------------------------
Account Management System
1. View Balance
2. Credit Account
3. Debit Account
4. Exit
--------------------------------
Enter your choice (1-4): 
Enter debit amount: 
Amount debited. New balance: 001000.00
--------------------------------
Account Management System
1. View Balance
2. Credit Account
3. Debit Account
4. Exit
--------------------------------
Enter your choice (1-4): 
Exiting the program. Goodbye!
```

</details>

---

### TC-4.1 — Exit the Application

- Attendu : L'application affiche un message de sortie et termine.
- Observé : Exiting the program. Goodbye!

<details>
<summary>Sortie brute</summary>

```
--------------------------------
Account Management System
1. View Balance
2. Credit Account
3. Debit Account
4. Exit
--------------------------------
Enter your choice (1-4): 
Exiting the program. Goodbye!
```

</details>

---

## Résumé

Tous les cas du `TESTPLAN.md` ont été exécutés et les résultats observés sont listés ci-dessus. Les sorties brutes sont incluses pour audit.

Fichier généré : `/workspaces/modernize-legacy-cobol-app/perso/test_results.md`
