

from Bankerro import InvalidAmountError, InsufficientFundsError
from Transaction import Transaction


class Account:
    _next_number = 1001

    def __init__(self, owner, balance=0):
        self.number = Account._next_number
        Account._next_number += 1
        self.owner = owner
        self.balance = balance
        self.history = []
        owner.accounts.append(self)

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, amount):
        self._balance = amount

    def _record(self, kind, amount):
        self.history.append(Transaction(kind, amount, self.balance))

    def deposit(self, amount):
        if amount <= 0:
            raise InvalidAmountError("Deposit amount must be positive.")
        self.balance += amount
        self._record("Deposit", amount)

    def can_withdraw(self, amount):
        return amount <= self.balance

    def withdraw(self, amount):
        if amount <= 0:
            raise InvalidAmountError("Withdrawal amount must be positive.")
        if not self.can_withdraw(amount):
            raise InsufficientFundsError("Insufficient funds for withdrawal.")
        self.balance -= amount
        self._record("Withdrawal", amount)
        def __str__(self):
            return (f"{type (self).__name__} #(number={self.number} | "
                    f"{self.owner.name} | balance={self.balance:.2f})")
        class SavingsAccount(Account):
            def __init__(self, owner, balance=0, interest_rate=0.01):
                super().__init__(owner, balance)
                self.interest_rate = interest_rate

            def apply_interest(self):
                interest = self.balance * self.interest_rate/ 12
                self.deposit(interest)
                class CurrentAccount(Account):
                    def __init__(self, owner, balance=0, overdraft_limit=500):
                        super().__init__(owner, balance)
                        self.overdraft_limit = overdraft_limit

                    def can_withdraw(self, amount):
                        return amount <= self.balance + self.overdraft_limit


    

          