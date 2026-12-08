from Customer import Customer 
from Account import SavingsAccount, CurrentAccount

class Bank :
    def __init__(self, name):
        self.name = name
        self.Customers = {}
        self.accounts = {}

    def add_customer(self, name, id):
        customer = Customer(name, id)
        self.Customers[customer.id] = Customer
        return Customer

    def open_accounts(self, Customer, kind="savings", balance=0):
        if kind == "savings":
            account = SavingsAccount(Customer, balance)
        else:
            account = CurrentAccount(Customer, balance)
        self.accounts[account.number] = account
        return account
    def find_account(self, number):
        account = self.accounts.get(number)
        if account is None:
            raise ValueError(f"Account number {number} not found.")
        return account
    def transfer(self,from_namber, to_number, amount):
        source=self.find_account(from_namber)
        target=self.find_account(to_number)
        source.withdraw(amount)
        target.deposit(amount)
