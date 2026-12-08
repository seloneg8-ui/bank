class Bankerror(Exception):
    pass
class InvalidAmountError(Bankerror):
    pass
class InsufficientFundsError(Bankerror):
    pass