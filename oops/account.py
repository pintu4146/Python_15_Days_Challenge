"""

"""

from abc import ABC, abstractmethod

class Account(ABC):
    """
    Account class that will provide the interfaces
    """

    @abstractmethod
    def deposit(self, amount):
        ...

    @abstractmethod
    def withdraw(self, amount):
        ...

    @abstractmethod
    def get_balance(self):
        ...
