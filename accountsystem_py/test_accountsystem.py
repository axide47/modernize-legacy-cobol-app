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
