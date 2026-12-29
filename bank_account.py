from decimal import Decimal


class BankAccount:
    def __init__(self, number: int, owner: str):
        self.__number: int = number
        self.__owner: str = owner
        self.__MINIMUM_AMOUNT: Decimal = Decimal("1")
        self.__balance: Decimal = Decimal('0')

    def deposit(self, amount: Decimal) -> None:
        if amount < self.__MINIMUM_AMOUNT:
            print('Сумма пополнения должна быть больше нуля')
        else:
            self.__balance += amount

    def withdraw(self, amount: Decimal) -> bool:
        if amount > self.__balance:
            return (False, "недостаточно денег")

        if amount < self.__MINIMUM_AMOUNT:
            return (False, "недостаточная сумма")

        self.__balance -= amount
        return True

    def get_balance(self):
        print(f'Ваш текущий баланс составляет: {self.__balance}')
        return self.__balance
