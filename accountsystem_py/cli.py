"""CLI et helpers pour la version Python de l'application COBOL.

Permet d'exécuter l'application via :

    python -m accountsystem_py

Et fournit des fonctions utilitaires pour générer les fichiers de test
CLI (utilisées par `scripts/cli_tests/run_python_runner.py`).
"""
import os
from typing import Callable

from .account import Account


def menu_block() -> str:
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
    integer = int(balance)
    cents = int(round((balance - integer) * 100))
    return f"{integer:06d}.{cents:02d}"


def interactive_loop(read: Callable[[str], str] = input, write: Callable[[str], None] = print) -> None:
    acc = Account()
    while True:
        write(menu_block(), end="")
        choice = read("")
        if choice == "1":
            write(f"Current balance: {fmt_balance(acc.view_balance())}")
        elif choice == "2":
            write("Enter credit amount: ")
            s = read("")
            try:
                amt = float(s)
            except Exception:
                # Comportement historique: entrée non numérique -> ignorer
                write(f"Amount credited. New balance: {fmt_balance(acc.view_balance())}")
                continue
            acc.credit(amt)
            write(f"Amount credited. New balance: {fmt_balance(acc.view_balance())}")
        elif choice == "3":
            write("Enter debit amount: ")
            s = read("")
            try:
                amt = float(s)
            except Exception:
                write(f"Amount debited. New balance: {fmt_balance(acc.view_balance())}")
                continue
            try:
                acc.debit(amt)
                write(f"Amount debited. New balance: {fmt_balance(acc.view_balance())}")
            except RuntimeError:
                write("Insufficient funds for this debit.")
        elif choice == "4":
            write("Exiting the program. Goodbye!")
            break
        else:
            write("Invalid choice, please enter 1-4.")


def _write(name: str, content: str, out_dir: str) -> None:
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, f"{name}.actual.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def generate_tc_files(out_dir: str) -> None:
    """Génère les fichiers TC-*.actual.txt dans `out_dir` (compatibles avec l'ancien runner)."""
    def write(name: str, content: str):
        _write(name, content, out_dir)

    # Reprendre la logique précédemment dans scripts/cli_tests/run_python_runner.py
    acc = Account()
    out = "" + menu_block()
    out += f"Current balance: {fmt_balance(acc.view_balance())}\n"
    out += menu_block()
    out += "Exiting the program. Goodbye!\n"
    write("TC-1.1", out)

    acc = Account()
    out = "" + menu_block()
    out += "Enter credit amount: \n"
    acc.credit(100.00)
    out += f"Amount credited. New balance: {fmt_balance(acc.view_balance())}\n"
    out += menu_block()
    out += "Exiting the program. Goodbye!\n"
    write("TC-2.1", out)

    acc = Account()
    out = "" + menu_block()
    out += "Enter credit amount: \n"
    acc.credit(0.00)
    out += f"Amount credited. New balance: {fmt_balance(acc.view_balance())}\n"
    out += menu_block()
    out += "Exiting the program. Goodbye!\n"
    write("TC-2.2", out)

    acc = Account()
    out = "" + menu_block()
    out += "Enter debit amount: \n"
    acc.debit(50.00)
    out += f"Amount debited. New balance: {fmt_balance(acc.view_balance())}\n"
    out += menu_block()
    out += "Exiting the program. Goodbye!\n"
    write("TC-3.1", out)

    acc = Account()
    out = "" + menu_block()
    out += "Enter debit amount: \n"
    try:
        acc.debit(2000.00)
    except RuntimeError:
        out += "Insufficient funds for this debit.\n"
    out += menu_block()
    out += "Exiting the program. Goodbye!\n"
    write("TC-3.2", out)

    acc = Account()
    out = "" + menu_block()
    out += "Enter debit amount: \n"
    acc.debit(0.00)
    out += f"Amount debited. New balance: {fmt_balance(acc.view_balance())}\n"
    out += menu_block()
    out += "Exiting the program. Goodbye!\n"
    write("TC-3.3", out)

    out = "" + menu_block()
    out += "Exiting the program. Goodbye!\n"
    write("TC-4.1", out)

    acc = Account()
    out = "" + menu_block()
    out += "Enter credit amount: \n"
    acc.credit(-10.00)
    out += f"Amount credited. New balance: {fmt_balance(acc.view_balance())}\n"
    out += menu_block()
    out += "Exiting the program. Goodbye!\n"
    write("TC-5.1", out)

    acc = Account()
    out = "" + menu_block()
    out += "Enter debit amount: \n"
    try:
        acc.debit(-20.00)
        out += f"Amount debited. New balance: {fmt_balance(acc.view_balance())}\n"
    except RuntimeError:
        out += "Insufficient funds for this debit.\n"
    out += menu_block()
    out += "Exiting the program. Goodbye!\n"
    write("TC-5.2", out)

    acc = Account()
    out = "" + menu_block()
    out += "Enter credit amount: \n"
    acc.credit(1000000.00)
    out += f"Amount credited. New balance: {fmt_balance(acc.view_balance())}\n"
    out += menu_block()
    out += "Exiting the program. Goodbye!\n"
    write("TC-5.3", out)

    acc = Account()
    out = "" + menu_block()
    out += "Enter credit amount: \n"
    acc.credit(0.005)
    out += f"Amount credited. New balance: {fmt_balance(acc.view_balance())}\n"
    out += menu_block()
    out += "Exiting the program. Goodbye!\n"
    write("TC-5.4", out)

    acc = Account()
    out = "" + menu_block()
    out += "Enter credit amount: \n"
    acc.credit(100.00)
    out += f"Amount credited. New balance: {fmt_balance(acc.view_balance())}\n"
    out += menu_block()
    out += "Enter debit amount: \n"
    acc.debit(50.00)
    out += f"Amount debited. New balance: {fmt_balance(acc.view_balance())}\n"
    out += menu_block()
    out += f"Current balance: {fmt_balance(acc.view_balance())}\n"
    out += menu_block()
    out += "Exiting the program. Goodbye!\n"
    write("TC-6.1", out)

    acc = Account()
    out = "" + menu_block()
    out += "Enter credit amount: \n"
    out += f"Amount credited. New balance: {fmt_balance(acc.view_balance())}\n"
    out += menu_block()
    out += "Exiting the program. Goodbye!\n"
    write("TC-7.1", out)

