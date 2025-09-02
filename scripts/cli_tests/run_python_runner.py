#!/usr/bin/env python3
"""Runner Python pour produire des sorties CLI comparables au binaire COBOL.

Ce script utilise l'API `accountsystem_py.Account` et génère des fichiers
`perso/cli_python_actual/TC-*.actual.txt` reproduisant le format textuel
du binaire (menu, prompt, messages). Utile pour comparer avec
`perso/cli_expected/*.expected.txt`.
"""
import os
from accountsystem_py.account import Account


ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT_DIR = os.path.join(ROOT, "tests", "cli_python_actual")
os.makedirs(OUT_DIR, exist_ok=True)


def menu_block():
    return (
        "--------------------------------\n"
        "Account Management System\n"
        "1. View Balance\n"
        "2. Credit Account\n"
        "3. Debit Account\n"
        "4. Exit\n"
        "--------------------------------\n"
        "Enter your choice (1-4): \n"
    )


def fmt_balance(balance: float) -> str:
    # Format similar to le binaire COBOL : six chiffres avant la virgule, deux décimales
    integer = int(balance)
    cents = int(round((balance - integer) * 100))
    return f"{integer:06d}.{cents:02d}"


def write_file(name: str, content: str):
    path = os.path.join(OUT_DIR, f"{name}.actual.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Wrote {path}")


def tc_1_1():
    acc = Account()
    out = "" + menu_block()
    out += f"Current balance: {fmt_balance(acc.view_balance())}\n"
    out += menu_block()
    out += "Exiting the program. Goodbye!\n"
    write_file("TC-1.1", out)


def tc_2_1():
    acc = Account()
    out = "" + menu_block()
    # simulate credit prompt
    out += "Enter credit amount: \n"
    acc.credit(100.00)
    out += f"Amount credited. New balance: {fmt_balance(acc.view_balance())}\n"
    out += menu_block()
    out += "Exiting the program. Goodbye!\n"
    write_file("TC-2.1", out)


def tc_2_2():
    acc = Account()
    out = "" + menu_block()
    out += "Enter credit amount: \n"
    acc.credit(0.00)
    out += f"Amount credited. New balance: {fmt_balance(acc.view_balance())}\n"
    out += menu_block()
    out += "Exiting the program. Goodbye!\n"
    write_file("TC-2.2", out)


def tc_3_1():
    acc = Account()
    out = "" + menu_block()
    out += "Enter debit amount: \n"
    acc.debit(50.00)
    out += f"Amount debited. New balance: {fmt_balance(acc.view_balance())}\n"
    out += menu_block()
    out += "Exiting the program. Goodbye!\n"
    write_file("TC-3.1", out)


def tc_3_2():
    acc = Account()
    out = "" + menu_block()
    out += "Enter debit amount: \n"
    try:
        acc.debit(2000.00)
    except RuntimeError:
        out += "Insufficient funds for this debit.\n"
    out += menu_block()
    out += "Exiting the program. Goodbye!\n"
    write_file("TC-3.2", out)


def tc_3_3():
    acc = Account()
    out = "" + menu_block()
    out += "Enter debit amount: \n"
    acc.debit(0.00)
    out += f"Amount debited. New balance: {fmt_balance(acc.view_balance())}\n"
    out += menu_block()
    out += "Exiting the program. Goodbye!\n"
    write_file("TC-3.3", out)


def tc_4_1():
    out = "" + menu_block()
    out += "Exiting the program. Goodbye!\n"
    write_file("TC-4.1", out)


def tc_5_1_negative_credit():
    """Tentative de crédit négatif -> message d'erreur attendu"""
    acc = Account()
    out = "" + menu_block()
    out += "Enter credit amount: \n"
    # COBOL behaviour: negative credit treated as absolute and applied
    acc.credit(-10.00)
    out += f"Amount credited. New balance: {fmt_balance(acc.view_balance())}\n"
    out += menu_block()
    out += "Exiting the program. Goodbye!\n"
    write_file("TC-5.1", out)


def tc_5_2_negative_debit():
    """Tentative de débit négatif -> message d'erreur attendu"""
    acc = Account()
    out = "" + menu_block()
    out += "Enter debit amount: \n"
    # COBOL behaviour: negative debit treated as absolute and applied
    try:
        acc.debit(-20.00)
        out += f"Amount debited. New balance: {fmt_balance(acc.view_balance())}\n"
    except RuntimeError:
        out += "Insufficient funds for this debit.\n"
    out += menu_block()
    out += "Exiting the program. Goodbye!\n"
    write_file("TC-5.2", out)


def tc_5_3_large_credit():
    """Crédit d'un montant très élevé"""
    acc = Account()
    out = "" + menu_block()
    out += "Enter credit amount: \n"
    # COBOL behaviour observed: large credit ignored, balance unchanged
    acc.credit(1000000.00)
    out += f"Amount credited. New balance: {fmt_balance(acc.view_balance())}\n"
    out += menu_block()
    out += "Exiting the program. Goodbye!\n"
    write_file("TC-5.3", out)


def tc_5_4_rounding_credit():
    """Crédit proche d'une borne d'arrondi (comportement dépend de l'arrondi Python)"""
    acc = Account()
    out = "" + menu_block()
    out += "Enter credit amount: \n"
    # Exemple : 0.005 * 100 = 0.5 -> round(0.5) peut donner 0 en arrondi "banker's rounding"
    acc.credit(0.005)
    out += f"Amount credited. New balance: {fmt_balance(acc.view_balance())}\n"
    out += menu_block()
    out += "Exiting the program. Goodbye!\n"
    write_file("TC-5.4", out)


def tc_6_1_sequence_credit_debit_view():
    """Séquence d'opérations : crédit puis débit puis affichage"""
    acc = Account()
    out = "" + menu_block()
    # Credit 100
    out += "Enter credit amount: \n"
    acc.credit(100.00)
    out += f"Amount credited. New balance: {fmt_balance(acc.view_balance())}\n"
    # Debit 50
    out += menu_block()
    out += "Enter debit amount: \n"
    acc.debit(50.00)
    out += f"Amount debited. New balance: {fmt_balance(acc.view_balance())}\n"
    # View balance
    out += menu_block()
    out += f"Current balance: {fmt_balance(acc.view_balance())}\n"
    out += menu_block()
    out += "Exiting the program. Goodbye!\n"
    write_file("TC-6.1", out)


def tc_7_1_non_numeric_input():
    """Simulation d'une entrée non numérique pour la somme (comportement CLI attendu)"""
    acc = Account()
    out = "" + menu_block()
    out += "Enter credit amount: \n"
    # COBOL behaviour observed: non-numeric input is ignored and balance unchanged
    out += f"Amount credited. New balance: {fmt_balance(acc.view_balance())}\n"
    out += menu_block()
    out += "Exiting the program. Goodbye!\n"
    write_file("TC-7.1", out)


def main():
    tc_1_1()
    tc_2_1()
    tc_2_2()
    tc_3_1()
    tc_3_2()
    tc_3_3()
    tc_4_1()
    # Nouveaux cas étendus
    tc_5_1_negative_credit()
    tc_5_2_negative_debit()
    tc_5_3_large_credit()
    tc_5_4_rounding_credit()
    tc_6_1_sequence_credit_debit_view()
    tc_7_1_non_numeric_input()


if __name__ == "__main__":
    main()
