import csv
from PyQt6.QtWidgets import *
from pathlib import Path
import accounts
from gui import *
from accounts import *

class Logic(QMainWindow, Ui_MainWindow):

    if not Path('accounts.csv').is_file():
        with open(Path('accounts.csv'), 'w', newline='') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(['Admin', 'Password', 0, False, -2])

    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.isSavings = False
        self.account_number = 0

        self.account_list = []
        self.savings_list = []
        with open('accounts.csv', 'r') as f:
            r = csv.reader(f)
            for row in r:
                if row[3] == 'True':
                    self.savings_list.append(SavingAccount(row[0], row[1], float(row[2]), int(row[4])))
                else:
                    self.account_list.append(Account(row[0], row[1], float(row[2])))

        self.createAccountButton.clicked.connect(lambda : self.accountAccess(False, False))
        self.loadAccountButton.clicked.connect(lambda : self.accountAccess(False, True))
        self.createSavingsButton.clicked.connect(lambda : self.accountAccess(True, False))
        self.loadSavingsButton.clicked.connect(lambda : self.accountAccess(True, True))
        self.depositButton.clicked.connect(lambda : self.money(True))
        self.withdrawalButton.clicked.connect(lambda : self.money(False))
        self.logOutButton.clicked.connect(lambda : self.logOut())


    def accountAccess(self, savings, loading):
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
            if savings:
                self.savings_list.append(SavingAccount(self.usernameInput.text().strip(), self.passowrdInput.text().strip()))
            else:
                self.account_list.append(Account(self.usernameInput.text().strip(), self.passowrdInput.text().strip()))
            success = True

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

    def money(self, isDeposit):
        if isDeposit and self.isSavings:
            successful = self.savings_list[self.account_number].deposit(float(self.amountInput.text().strip()))
            if successful:
                self.balanceDisplay.setText(f"Account Balance: {self.savings_list[self.account_number].get_balance()}")
                self.actionFeedback.setText("Account deposit successful")
            else:
                self.actionFeedback.setText("Account deposit failed")
        elif isDeposit and not self.isSavings:
            successful = self.account_list[self.account_number].deposit(float(self.amountInput.text().strip()))
            if successful:
                self.balanceDisplay.setText(f"Account Balance: {self.account_list[self.account_number].get_balance()}")
                self.actionFeedback.setText("Account deposit successful")
            else:
                self.actionFeedback.setText("Account deposit failed")
        elif not isDeposit and self.isSavings:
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

    def logOut(self):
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
