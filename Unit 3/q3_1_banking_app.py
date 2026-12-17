# Name: Rudransh Kumar
# Roll Number: RU-25-11221
# Unit: 3
# Question Number: 3.1 - Multi-Account Banking Application


class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, acc_no, holder_name, initial_balance=0.0):
        if not BankAccount.validate_account_number(acc_no):
            raise ValueError("Account number must be 6-10 digits.")
        self._acc_no = acc_no
        self.holder_name = holder_name
        self.__balance = float(initial_balance)
        self.history = [f"Account opened with balance: {self.__balance:.2f}"]
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(acc_no):
        return acc_no.isdigit() and 6 <= len(acc_no) <= 10

    @classmethod
    def update_interest_rate(cls, new_rate):
        cls.interest_rate = new_rate

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return False
        self.__balance += amount
        self.history.append(f"Deposited: +{amount:.2f} | Balance: {self.__balance:.2f}")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return False
        if amount > self.__balance:
            print("Overdraft protection: Insufficient balance.")
            return False
        self.__balance -= amount
        self.history.append(f"Withdrew: -{amount:.2f} | Balance: {self.__balance:.2f}")
        return True

    def transfer(self, target_account, amount):
        if self.withdraw(amount):
            target_account.deposit(amount)
            self.history.append(f"Transferred {amount:.2f} to {target_account._acc_no}")
            target_account.history.append(f"Received {amount:.2f} from {self._acc_no}")
            return True
        return False

    def display(self):
        print(f"Account: {self._acc_no} | Holder: {self.holder_name} | Balance: {self.__balance:.2f} | Rate: {BankAccount.interest_rate*100:.1f}%")


def main():
    accounts = {}
    while True:
        print("\n=== Multi-Account Banking App ===")
        print("1. Create Account  2. Deposit  3. Withdraw  4. Transfer")
        print("5. View Account    6. Update Interest Rate  0. Exit")
        ch = input("Choice: ").strip()

        if ch == "0":
            break
        elif ch == "1":
            acc_no = input("Account Number (6-10 digits): ").strip()
            name = input("Holder Name: ").strip()
            try:
                bal = float(input("Initial Deposit: "))
                accounts[acc_no] = BankAccount(acc_no, name, bal)
                print(f"Account created! Total accounts: {BankAccount.total_accounts}")
            except ValueError as e:
                print(f"Error: {e}")
        elif ch == "2":
            acc_no = input("Account Number: ").strip()
            if acc_no in accounts:
                accounts[acc_no].deposit(float(input("Amount: ")))
            else:
                print("Account not found.")
        elif ch == "3":
            acc_no = input("Account Number: ").strip()
            if acc_no in accounts:
                accounts[acc_no].withdraw(float(input("Amount: ")))
            else:
                print("Account not found.")
        elif ch == "4":
            src = input("From Account: ").strip()
            dst = input("To Account: ").strip()
            if src in accounts and dst in accounts:
                accounts[src].transfer(accounts[dst], float(input("Amount: ")))
            else:
                print("One or both accounts not found.")
        elif ch == "5":
            acc_no = input("Account Number: ").strip()
            if acc_no in accounts:
                accounts[acc_no].display()
                for line in accounts[acc_no].history:
                    print("  -", line)
            else:
                print("Account not found.")
        elif ch == "6":
            rate = float(input("New interest rate (e.g., 0.05 for 5%): "))
            BankAccount.update_interest_rate(rate)
            print("Interest rate updated for all accounts.")


if __name__ == "__main__":
    main()