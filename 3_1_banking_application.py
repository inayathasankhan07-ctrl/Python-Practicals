# Name: ____________________
# Roll Number: ____________________
# Unit: 3 | Question: 3.1
# Multi-Account Banking Application

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_number, owner, balance=0):
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must contain 6 to 12 digits.")
        self._account_number = account_number  # protected
        self.owner = owner
        self.__balance = float(balance)        # private
        self.history = []
        BankAccount.total_accounts += 1
        self.history.append(f"Account opened with balance {balance:.2f}")

    @staticmethod
    def validate_account_number(number):
        return number.isdigit() and 6 <= len(number) <= 12

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.__balance += amount
        self.history.append(f"Deposited {amount:.2f}")
        print("Deposit successful.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > self.__balance:
            print("Insufficient balance. Overdraft is not allowed.")
        else:
            self.__balance -= amount
            self.history.append(f"Withdrew {amount:.2f}")
            print("Withdrawal successful.")

    def transfer(self, other, amount):
        if amount <= 0 or amount > self.__balance:
            print("Invalid amount or insufficient balance.")
            return
        self.__balance -= amount
        other.__balance += amount
        self.history.append(f"Transferred {amount:.2f} to {other._account_number}")
        other.history.append(f"Received {amount:.2f} from {self._account_number}")
        print("Transfer successful.")

    def get_balance(self):
        return self.__balance

    def display(self):
        print(f"Account: {self._account_number} | Owner: {self.owner} | Balance: Rs.{self.__balance:.2f}")

    @classmethod
    def update_interest_rate(cls, rate):
        if rate >= 0:
            cls.interest_rate = rate
            print("Interest rate updated.")

accounts = {}

while True:
    print("\n1.Create account 2.Deposit 3.Withdraw 4.Transfer")
    print("5.Check balance 6.Show history 7.Update interest rate 8.List accounts 0.Exit")
    choice = input("Enter choice: ")

    try:
        if choice == "1":
            number = input("Enter 6-12 digit account number: ")
            owner = input("Owner name: ")
            balance = float(input("Opening balance: "))
            if number in accounts:
                print("Account already exists.")
            else:
                accounts[number] = BankAccount(number, owner, balance)
                print("Account created.")
        elif choice in {"2", "3", "5", "6"}:
            number = input("Account number: ")
            if number not in accounts:
                print("Account not found.")
                continue
            account = accounts[number]
            if choice == "2":
                account.deposit(float(input("Amount: ")))
            elif choice == "3":
                account.withdraw(float(input("Amount: ")))
            elif choice == "5":
                account.display()
                print("Current bank interest rate:", BankAccount.interest_rate)
            else:
                print("\n".join(account.history))
        elif choice == "4":
            source = input("From account: ")
            target = input("To account: ")
            if source not in accounts or target not in accounts:
                print("One or both accounts not found.")
            elif source == target:
                print("Choose two different accounts.")
            else:
                accounts[source].transfer(accounts[target], float(input("Amount: ")))
        elif choice == "7":
            BankAccount.update_interest_rate(float(input("New rate (e.g. 0.05): ")))
        elif choice == "8":
            for account in accounts.values():
                account.display()
            print("Total accounts:", BankAccount.total_accounts)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
    except ValueError as error:
        print("Input error:", error)
