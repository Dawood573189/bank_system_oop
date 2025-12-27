# bank_oop.py

class BankAccount:
    account_counter = 1000  # unique account number generate karega

    def __init__(self, name, initial_balance=0):
        self.name = name
        self.balance = initial_balance
        self.account_number = BankAccount.account_counter
        BankAccount.account_counter += 1

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return True, f"{amount} deposited successfully."
        return False, "Invalid amount."

    def withdraw(self, amount):
        if amount <= 0:
            return False, "Invalid amount."
        if amount > self.balance:
            return False, "Insufficient balance."
        self.balance -= amount
        return True, f"{amount} withdrawn successfully."

    def get_details(self):
        return {
            "name": self.name,
            "account_number": self.account_number,
            "balance": self.balance
        }
