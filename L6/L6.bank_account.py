
from abc import ABC, abstractmethod

class BankAccount:
    def __init__(self, accountNumber: str, balance: float = 0.0):
        if balance < 0:
            raise ValueError("Initial balance cannot be negative")
        self.accountNumber = accountNumber
        self.balance = balance
    def deposit(self, amount: float):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount
    def withdraw(self, amount: float):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount
    def getBalance(self) -> float:
        return self.balance

class BankAccountRepository(ABC):
    @abstractmethod
    def get_account(self, account_number):
        pass

class BankAccountService:
    def __init__(self, repository):
        self.repository = repository
    def get_account(self, account_number):
        account = self.repository.get_account(account_number)
        if account is None:
            raise ValueError("Account not found")
        return account
    def get_balance(self, account_number):
        account = self.get_account(account_number)
        return account.getBalance()
    def deposit(self, account_number, amount):
        account = self.get_account(account_number)
        account.deposit(amount)
    def withdraw(self, account_number, amount):
        account = self.get_account(account_number)
        account.withdraw(amount)
