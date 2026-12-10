
import unittest
from unittest.mock import MagicMock
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "bank_account",
    Path(__file__).with_name("L6.bank_account.py")
)
bank_account = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bank_account)

BankAccount = bank_account.BankAccount
BankAccountRepository = bank_account.BankAccountRepository
BankAccountService = bank_account.BankAccountService


# 1. ТЕСТЫ БАНКОВСКОГО СЧЕТА
class TestBankAccount(unittest.TestCase):
    def setUp(self):
        self.account = BankAccount("123456", 100.0)
    def test_create_account(self):
        self.assertEqual(self.account.accountNumber, "123456")
        self.assertEqual(self.account.getBalance(), 100.0)
    def test_create_account_default_balance(self):
        account = BankAccount("654321")
        self.assertEqual(account.getBalance(), 0.0)
    def test_create_account_negative_balance(self):
        with self.assertRaises(ValueError):
            BankAccount("123456", -100.0)
    def test_deposit_success(self):
        self.account.deposit(50.0)
        self.assertEqual(self.account.getBalance(), 150.0)
    def test_deposit_zero(self):
        with self.assertRaises(ValueError):
            self.account.deposit(0)
    def test_deposit_negative(self):
        with self.assertRaises(ValueError):
            self.account.deposit(-50.0)
    def test_withdraw_success(self):
        self.account.withdraw(40.0)
        self.assertEqual(self.account.getBalance(), 60.0)
    def test_withdraw_insufficient_funds(self):
        with self.assertRaises(ValueError) as context:
            self.account.withdraw(150.0)
        self.assertEqual(str(context.exception), "Insufficient funds")
        self.assertEqual(self.account.getBalance(), 100.0)
    def test_withdraw_zero(self):
        with self.assertRaises(ValueError):
            self.account.withdraw(0)
    def test_withdraw_negative(self):
        with self.assertRaises(ValueError):
            self.account.withdraw(-50.0)
    def test_balance_after_operations(self):
        self.account.deposit(200.0)
        self.account.withdraw(50.0)
        self.assertEqual(self.account.getBalance(), 250.0)


# 2. ТЕСТЫ СЕРВИСА
class TestBankAccountService(unittest.TestCase):
    def setUp(self):
        self.account = BankAccount("123456", 100.0)
        self.mock_repository = MagicMock(BankAccountRepository)
        self.mock_repository.get_account.return_value = self.account
        self.service = BankAccountService(self.mock_repository)
    def test_get_balance(self):
        balance = self.service.get_balance("123456")
        self.assertEqual(balance, 100.0)
        self.mock_repository.get_account.assert_called_once_with("123456")
    def test_account_not_found(self):
        self.mock_repository.get_account.return_value = None
        with self.assertRaises(ValueError) as context:
            self.service.get_balance("999999")
        self.assertEqual(str(context.exception), "Account not found")
        self.mock_repository.get_account.assert_called_once_with("999999")
    def test_deposit(self):
        self.service.deposit("123456", 50.0)
        self.assertEqual(self.account.getBalance(), 150.0)
        self.mock_repository.get_account.assert_called_once_with("123456")
    def test_withdraw(self):
        self.service.withdraw("123456", 30.0)
        self.assertEqual(self.account.getBalance(), 70.0)
        self.mock_repository.get_account.assert_called_once_with("123456")

# ПРОВЕРКА РАБОТЫ
if __name__ == "__main__":
    unittest.main(verbosity=2)
