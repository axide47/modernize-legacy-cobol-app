from dataclasses import dataclass


@dataclass
class Account:
    balance_cents: int = 100000  # 1000.00 par défaut

    # Seuil maximal pour accepter un crédit (pour imiter le COBOL qui ignore
    # certains montants trop grands). Valeur choisie : 100000.00
    MAX_CREDIT = 100000.00

    def view_balance(self) -> float:
        return self.balance_cents / 100.0

    def credit(self, amount: float) -> float:
        # Imitation COBOL : si amount négatif, utiliser la valeur absolue.
        # Si amount trop grand (> MAX_CREDIT), ignorer (ne change pas le solde).
        if amount is None:
            return self.view_balance()
        # normaliser en float
        amt = float(amount)
        if amt < 0:
            amt = abs(amt)
        if amt > self.MAX_CREDIT:
            # ignore the credit if it's beyond allowed threshold
            return self.view_balance()
        cents = int(round(amt * 100))
        self.balance_cents += cents
        return self.view_balance()

    def debit(self, amount: float) -> float:
        # Imitation COBOL : si amount négatif, utiliser la valeur absolue.
        if amount is None:
            return self.view_balance()
        amt = float(amount)
        if amt < 0:
            amt = abs(amt)
        cents = int(round(amt * 100))
        if cents > self.balance_cents:
            raise RuntimeError("Insufficient funds for this debit.")
        self.balance_cents -= cents
        return self.view_balance()

