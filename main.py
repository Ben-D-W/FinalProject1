from logic import *

def get_bank_total(accounts):
    """
    Method that returns the total amount of bank - Did not end up implementing with admin account due to time constraints
    :param accounts: list of all accounts
    """
    total = 0
    for account in accounts:
        total += account.get_balance()
    return total

def main():
    app = QApplication([])
    window = Logic()
    window.show()
    app.exec()

if __name__ == '__main__':
    main()
