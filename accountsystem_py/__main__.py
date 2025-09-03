"""Entrypoint pour exécuter l'application en ligne de commande.

Usage:
    python -m accountsystem_py
"""
from .cli import interactive_loop


def _input(prompt: str = "") -> str:
    try:
        return input(prompt)
    except EOFError:
        return "4"


def _print(s: str, end: str = "\n") -> None:
    print(s, end=end)


def main():
    interactive_loop(read=_input, write=_print)


if __name__ == "__main__":
    main()
