import csv
from PyQt6.QtWidgets import *
from pathlib import Path
from gui import *
from accounts import *

class Logic(QMainWindow, Ui_MainWindow):
    """
    Class to connect the logic from the account objects to the ui
    Opens an accounts.csv with an admin account if path not found
    """
    if not Path('accounts.csv').is_file():
        with open(Path('accounts.csv'), 'w', newline='') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(['Admin', 'Password', 0, False, -2])

    def __init__(self) -> None:
        """
        Method to load accounts and link buttons to functions
        """
        super().__init__()
        self.setupUi(self)

        self.isSavings: bool = False
        self.account_number: int = 0

        self.account_list: list = []
        self.savings_list: list = []
        with open('accounts.csv', 'r') as f:
            r = csv.reader(f)
            for row in r:
                if row[3] == 'True':
                    self.savings_list.append(SavingAccount(row[0], row[1], float(row[2]), int(row[4])))
                else:
                    self.account_list.append(Account(row[0], row[1], float(row[2])))

        self.createAccountButton.clicked.connect(lambda : self.account_access(False, False))
        self.loadAccountButton.clicked.connect(lambda : self.account_access(False, True))
        self.createSavingsButton.clicked.connect(lambda : self.account_access(True, False))
        self.loadSavingsButton.clicked.connect(lambda : self.account_access(True, True))
        self.depositButton.clicked.connect(lambda : self.money(True))
        self.withdrawalButton.clicked.connect(lambda : self.money(False))
        self.logOutButton.clicked.connect(lambda : self.log_out())


    def account_access(self, savings: bool, loading: bool) -> None:
        """
        Method dealing with saving and loading accounts
        :param savings: true if savings account, false if not
        :param loading: true if loading account, false if creating
        """
        self.account_number = 0
        name = self.usernameInput.text().strip()
        password = self.passowrdInput.text().strip()
        exists = False
        success = False
        if savings:
            for a in self.savings_list:
                if a.get_name() == name and a.get_password() == password:
                    exists = True
                    break
                self.account_number += 1
        else:
            for a in self.account_list:
                if a.get_name() == name and a.get_password() == password:
                    exists = True
                    break
                self.account_number += 1

        if loading and exists:
            success = True

        if (not loading) and exists:
            self.accountFeedback.setText("Account already exists")
            self.usernameInput.setText('')
            self.passowrdInput.setText('')

        if loading and (not exists):
            self.accountFeedback.setText("Account does not exist")
            self.usernameInput.setText('')
            self.passowrdInput.setText('')

        if (not loading) and (not exists):
            try:
                if savings:
                    self.savings_list.append(SavingAccount(self.usernameInput.text().strip(), self.passowrdInput.text().strip()))
                else:
                    self.account_list.append(Account(self.usernameInput.text().strip(), self.passowrdInput.text().strip()))
                success = True
            except ValueError:
                self.accountFeedback.setText("Name and password cannot be empty")
                self.usernameInput.setText('')
                self.passowrdInput.setText('')

        if success:
            if savings:
                self.informationHeader.setText("ACCOUNT INFORMATION - SAVINGS ACCOUNT")
                self.nameDisplay.setText(f"Account Name: {self.savings_list[self.account_number].get_name()}")
                self.balanceDisplay.setText(f"Account Balance: {self.savings_list[self.account_number].get_balance()}")
                self.isSavings = True
            else:
                self.informationHeader.setText("ACCOUNT INFORMATION")
                self.nameDisplay.setText(f"Account Name: {self.account_list[self.account_number].get_name()}")
                self.balanceDisplay.setText(f"Account Balance: {self.account_list[self.account_number].get_balance()}")
                self.isSavings = False
            self.stackedWidget.setCurrentIndex(1)
            self.usernameInput.setText('')
            self.passowrdInput.setText('')

    def money(self, is_deposit: bool) -> None:
        """
        Method to handle feedback and interactions for deposits and withdrawals
        :param is_deposit: boolean to determine a deposit or withdrawal
        """
        try:
            if is_deposit and self.isSavings:
                successful: bool = self.savings_list[self.account_number].deposit(float(self.amountInput.text().strip()))
                if successful:
                    self.balanceDisplay.setText(f"Account Balance: {self.savings_list[self.account_number].get_balance()}")
                    self.actionFeedback.setText("Account deposit successful")
                else:
                    self.actionFeedback.setText("Account deposit failed")
            elif is_deposit and not self.isSavings:
                successful = self.account_list[self.account_number].deposit(float(self.amountInput.text().strip()))
                if successful:
                    self.balanceDisplay.setText(f"Account Balance: {self.account_list[self.account_number].get_balance()}")
                    self.actionFeedback.setText("Account deposit successful")
                else:
                    self.actionFeedback.setText("Account deposit failed")
            elif not is_deposit and self.isSavings:
                successful = self.savings_list[self.account_number].withdraw(float(self.amountInput.text().strip()))
                if successful:
                    self.balanceDisplay.setText(f"Account Balance: {self.savings_list[self.account_number].get_balance()}")
                    self.actionFeedback.setText("Account withdrawal successful")
                else:
                    self.actionFeedback.setText("Account withdrawal failed")
            else:
                successful = self.account_list[self.account_number].withdraw(float(self.amountInput.text().strip()))
                if successful:
                    self.balanceDisplay.setText(f"Account Balance: {self.account_list[self.account_number].get_balance()}")
                    self.actionFeedback.setText("Account withdrawal successful")
                else:
                    self.actionFeedback.setText("Account withdrawal failed")
            self.amountInput.setText('')
        except ValueError:
            self.actionFeedback.setText("Please enter valid input")
            self.amountInput.setText('')

    def log_out(self) -> None:
        """
        Method to save the account information and return to login screen
        """
        all_accounts = self.account_list + self.savings_list
        with open('accounts.csv', 'w', newline='') as csvfile:
            writer = csv.writer(csvfile)
            for a in all_accounts:
                if isinstance(a, SavingAccount):
                    writer.writerow([a.get_name(), a.get_password(), a.get_balance(), True, a.get_count()])
                else:
                    writer.writerow([a.get_name(), a.get_password(), a.get_balance(), False, -1])
        self.accountFeedback.setText("Account information saved")
        self.stackedWidget.setCurrentIndex(0)
        self.amountInput.setText('')
