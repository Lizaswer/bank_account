from decimal import Decimal
from bank_account import BankAccount

account = BankAccount(12345, "Иван")

account.get_balance()

account.deposit(Decimal("500"))
account.get_balance()

account.deposit(Decimal("0.5"))
account.get_balance()

print(account.withdraw(Decimal("200")))
account.get_balance()

print(account.withdraw(Decimal("1000")))
account.get_balance()

print(account.withdraw(Decimal("0.5")))
account.get_balance()
