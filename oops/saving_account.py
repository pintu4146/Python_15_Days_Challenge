"""

"""
from abc import ABC

from account import Account


class SavingAccount(Account, ABC):  # current account and so  on
    def __init__(self):
        self.balance = 0

    def deposit(self, amount):
        """
            this interface will allow
        :param amount:
        """
        self.balance += amount

    def withdraw(self, amount):
        self.balance -= amount

    def get_balance(self):
        return self.balance


svgacc = SavingAccount()
svgacc.deposit(10000000)
svgacc.withdraw(10000)
print(svgacc.get_balance())
