# test_bank_account.py

import unittest
from decimal import Decimal

from bank_account import BankAccount, InsufficientFunds

class TestBankAccountCreation(unittest.TestCase):
    def test_initial_balance(self):
        bank_account = BankAccount()
        self.assertEqual(bank_account.get_balance(), Decimal("0.00"))

        bank_account2 = BankAccount(Decimal("100.00"))
        self.assertEqual(bank_account2.get_balance(), Decimal("100.00"))

class TestBankAccountDeposit(unittest.TestCase):
    def test_deposit_valid_amount(self):
        bank_account = BankAccount()
        bank_account.deposit(Decimal("200.00"))
        self.assertEqual(bank_account.get_balance(), Decimal("200.00"))

    def test_deposit_zero_or_negative(self):
        bank_account = BankAccount()
        with self.assertRaises(ValueError):
            bank_account.deposit(Decimal("0.00"))
        with self.assertRaises(ValueError):
            bank_account.deposit(Decimal("-50.00"))

    def test_deposit_invalid_type(self):
        bank_account = BankAccount()

        with self.assertRaises(TypeError):
            bank_account.deposit("100.00")

        with self.assertRaises(TypeError):
            bank_account.deposit(None)

class TestBankAccountWithdraw(unittest.TestCase):
    def test_withdraw_valid_amount(self):
        bank_account = BankAccount(300)
        bank_account.withdraw(100)
        self.assertEqual(bank_account.get_balance(), 200)

    def test_withdraw_insufficient_funds(self):
        bank_account = BankAccount(50)
        with self.assertRaises(InsufficientFunds):
            bank_account.withdraw(100)

    def test_withdraw_zero_or_negative(self):
        bank_account = BankAccount(100)
        with self.assertRaises(ValueError):
            bank_account.withdraw(0)
        with self.assertRaises(ValueError):
            bank_account.withdraw(-20)

    def test_withdraw_invalid_type(self):
        bank_account = BankAccount(100)
        with self.assertRaises(TypeError):
            bank_account.withdraw("30")

        with self.assertRaises(TypeError):
            bank_account.withdraw(None)

class TestBankAccountTransfer(unittest.TestCase):
    def test_transfer_valid(self):
        bank_account1 = BankAccount(Decimal("200.00"))
        bank_account2 = BankAccount(Decimal("50.00"))
        bank_account1.transfer(bank_account2, Decimal("100.00"))
        self.assertEqual(bank_account1.get_balance(), Decimal("100.00"))
        self.assertEqual(bank_account2.get_balance(), Decimal("150.00"))

    def test_transfer_invalid_account(self):
        bank_account = BankAccount(Decimal("200.00"))
        with self.assertRaises(TypeError):
            bank_account.transfer("not an account", Decimal("50.00"))

    def test_transfer_insufficient_funds(self):
        bank_account1 = BankAccount(Decimal("30.00"))
        bank_account2 = BankAccount(Decimal("50.00"))
        with self.assertRaises(InsufficientFunds):
            bank_account1.transfer(bank_account2, Decimal("100.00"))

    def test_transfer_invalid_amount(self):
        bank_account1 = BankAccount(Decimal("200.00"))
        bank_account2 = BankAccount(Decimal("50.00"))
        with self.assertRaises(ValueError):
            bank_account1.transfer(bank_account2, Decimal("0.00"))
        with self.assertRaises(ValueError):
            bank_account1.transfer(bank_account2, Decimal("-10.00"))
        with self.assertRaises(TypeError):
            bank_account1.transfer(bank_account2, "50.00")

class TestBankAccountBalance(unittest.TestCase):
    def test_get_balance(self):
        account = BankAccount(Decimal("500.00"))
        self.assertEqual(account.get_balance(), Decimal("500.00"))


if __name__ == "__main__":
    unittest.main()