class Account:

    def __init__(self, name, password, balance = 0):
        self.__account_name = name
        self.__account_password = password
        self.__account_balance = balance
        self.set_balance(self.__account_balance)

    def set_balance(self, balance):
        if balance < 0:
            self.__account_balance = 0
        else:
            self.__account_balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__account_balance += amount
            return True
        else:
            return False

    def withdraw(self, amount):
        if amount > 0 and (amount <= self.__account_balance):
            self.__account_balance -= amount
            return True
        else:
            return False

    def get_balance(self):
        return self.__account_balance

    def get_name(self):
        return self.__account_name

    def get_password(self):
        return self.__account_password

    def set_name(self, name):
        self.__account_name = name

    def __str__(self):
        return f'Account name = {self.get_name()}, Account balance = {self.get_balance():.2f}'


class SavingAccount(Account):
    minimum = 100
    rate = .02

    def __init__(self, name, password, balance = 0, count = 0):
        if balance < self.minimum:
            super().__init__(name, password, self.minimum)
        else:
            super().__init__(name, password, balance)
        self.__deposit_count = count

    def apply_interest(self, count):
        if count % 5 == 0:
            super().set_balance(super().get_balance() * (1 + self.rate))

    def deposit(self, amount):
        if super().deposit(amount):
            self.__deposit_count += 1
            self.apply_interest(self.__deposit_count)
            return True
        else:
            return False

    def withdraw(self, amount):
        if amount > 0 and (super().get_balance() - amount) >= self.minimum:
            super().set_balance(super().get_balance() - amount)
            return True
        else:
            return False

    def set_balance(self, balance):
        if balance < self.minimum:
            super().set_balance(self.minimum)
        else:
            super().set_balance(balance)

    def get_count(self):
        return self.__deposit_count

    def __str__(self):
        return f'SAVING ACCOUNT: {super().__str__()}'

