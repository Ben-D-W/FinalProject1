class Account:
    """
    A class to represent an account, storing and handling user input and data
    """
    def __init__(self, name, password, balance = 0.0) -> None:
        """
        Method to set up an account object
        :param name: account name input by user, cannot be changed
        :param password: account password input by user, cannot be changed
        :param balance: account balance that changes based on deposits and withdrawals
        """
        if name == "" or password == "":
            raise ValueError
        self.__account_name: str = name
        self.__account_password: str = password
        self.__account_balance: float = balance
        self.set_balance(self.__account_balance)

    def set_balance(self, balance) -> None:
        """
        Method to reset account balance if it is set to below 0
        :param balance: the current account balance
        """
        if balance < 0:
            self.__account_balance = 0
        else:
            self.__account_balance = balance

    def deposit(self, amount) -> bool:
        """
        Method to deposit an amount if the amount is positive
        :param amount: the amount to deposit
        :return: true or false depending on if deposit was successful
        """
        if amount > 0:
            self.__account_balance += amount
            return True
        else:
            return False

    def withdraw(self, amount) -> bool:
        """
        Method to withdraw an amount if the amount is positive
        :param amount: the amount to withdraw
        :return: true or false depending on if withdrawal was successful
        """
        if amount > 0 and (amount <= self.__account_balance):
            self.__account_balance -= amount
            return True
        else:
            return False

    def get_balance(self) -> float:
        """
        Method to return the current account balance
        :return: balance as float
        """
        return self.__account_balance

    def get_name(self) -> str:
        """
        Method to return the account name
        :return: account name as string
        """
        return self.__account_name

    def get_password(self) -> str:
        """
        Method to return the account password
        :return: password as string
        """
        return self.__account_password

    def set_name(self, name) -> None:
        """
        Method to change the account name
        :param name: the name being set to the account
        """
        self.__account_name = name

    def __str__(self) -> str:
        """
        Method returning the account name and balance
        :return: account info as string
        """
        return f'Account name = {self.get_name()}, Account balance = {self.get_balance():.2f}'


class SavingAccount(Account):
    """
    A class to represent a savings account, a subclass of Account
    """
    minimum: int = 100
    rate: float = .02

    def __init__(self, name, password, balance = 0, count = 0):
        """
        Method to set up a savings account object
        :param name: account name input by user, cannot be changed
        :param password: account password input by user, cannot be changed
        :param balance: account balance that changes based on deposits and withdrawals
        :param count: counts the number of deposits since last multiplier for savings was applied
        """
        if balance < self.minimum:
            super().__init__(name, password, self.minimum)
        else:
            super().__init__(name, password, balance)
        self.__deposit_count = count

    def apply_interest(self, count) -> None:
        """
        Method to apply the interest rate to the savings account
        :param count: the check to see if interest should be applied
        """
        if count % 5 == 0:
            super().set_balance(super().get_balance() * (1 + self.rate))

    def deposit(self, amount) -> bool:
        """
        Method to deposit an amount if the amount is positive, iterating count by one if successful
        :param amount: the amount to be deposited
        :return: true or false depending on if deposit was successful
        """
        if super().deposit(amount):
            self.__deposit_count += 1
            self.apply_interest(self.__deposit_count)
            return True
        else:
            return False

    def withdraw(self, amount) -> bool:
        """
        Method to withdraw an amount if the amount is positive
        :param amount: Amount being withdrawn
        :return: true or false depending on if withdrawal was successful
        """
        if amount > 0 and (super().get_balance() - amount) >= self.minimum:
            super().set_balance(super().get_balance() - amount)
            return True
        else:
            return False

    def set_balance(self, balance) -> None:
        """
        Method to set the account balance if it is below the minimum for a savings account
        :param balance: the current account balance
        """
        if balance < self.minimum:
            super().set_balance(self.minimum)
        else:
            super().set_balance(balance)

    def get_count(self) -> int:
        """
        Method to return the number of deposits since last multiplier for savings was applied
        :return: integer for the count
        """
        return self.__deposit_count

    def __str__(self) -> str:
        """
        Method that returns the same account info as the parent class, but changing the name to say savings account
        :return: string for info
        """
        return f'SAVING ACCOUNT: {super().__str__()}'

