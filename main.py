from Customer import Customer
from Account import Account
from Bankerro import InsufficientFundsError
ahmed = Customer("Ahmed", "25645987426455")
account = Account(ahmed, 1000)
account.deposit(500)
account
print(account)
try:
    account.withdraw(2000)
except InsufficientFundsError as e:
    print("Error:", e)
    for transaction in account.history:
        print(transaction)