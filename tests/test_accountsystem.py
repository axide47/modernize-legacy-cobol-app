import pytest

from accountsystem_py.account import Account


def test_view_current_balance_default():
    acc = Account()
    assert acc.view_balance() == pytest.approx(1000.00)


def test_credit_valid_amount():
    acc = Account()
    new = acc.credit(100.00)
    assert new == pytest.approx(1100.00)


def test_credit_zero_amount():
    acc = Account()
    new = acc.credit(0.00)
    assert new == pytest.approx(1000.00)


def test_debit_valid_amount():
    acc = Account()
    new = acc.debit(50.00)
    assert new == pytest.approx(950.00)


def test_debit_amount_greater_than_balance():
    acc = Account()
    with pytest.raises(RuntimeError, match="Insufficient funds"):
        acc.debit(2000.00)


def test_debit_zero_amount():
    acc = Account()
    new = acc.debit(0.00)
    assert new == pytest.approx(1000.00)


def test_exit_behavior_is_n_a():
    # Le comportement d'exit appartient à l'interface CLI; ici on vérifie juste l'API
    assert True


# --- P1 tests (haute priorité) -----------------------------------------------
def test_credit_negative_is_treated_as_absolute():
    acc = Account()
    # créditer avec une valeur négative doit être traité comme valeur absolue
    new = acc.credit(-50.00)
    assert new == pytest.approx(1050.00)


def test_credit_too_large_is_ignored():
    acc = Account()
    # au-dessus de MAX_CREDIT la fonction doit ignorer le crédit
    large = acc.credit(200000.00)
    assert large == pytest.approx(1000.00)


def test_credit_rounds_to_cents():
    acc = Account()
    # 0.006 * 100 = 0.6 -> arrondi à 1 cent
    new = acc.credit(0.006)
    assert new == pytest.approx(1000.01)

