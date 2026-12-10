"""Practice: Class methods and validation
Date sequence: 21 October 2026 (learning-plan order; not a historical commit claim).
"""

class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.balance += amount

account = BankAccount(500)
account.deposit(250)
print(account.balance)
