
# A simple bank account program in python where user can create account, see balance, deposti, withdraw, transaction history.


class BankAccount:
    def __init__(self, name, balance=0):
        self.name = name
        self.balance = balance
        self.transactions = []

    def check_balance(self):
        print(f"\nCurrent Balance: ₹{self.balance:.2f}")

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid deposit amount!")
        else:
            self.balance += amount
            self.transactions.append(f"Deposited: ₹{amount:.2f}")
            print(f"₹{amount:.2f} deposited successfully!")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount!")
        elif amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount
            self.transactions.append(f"Withdrawn: ₹{amount:.2f}")
            print(f"₹{amount:.2f} withdrawn successfully!")

    def show_transactions(self):
        print("\nTransaction History:")
        if not self.transactions:
            print("No transactions found.")
        else:
            for transaction in self.transactions:
                print(transaction)


def main():
    print("================================")
    print("       PYTHON BANK SYSTEM")
    print("================================")

    name = input("Enter account holder name: ")
    account = BankAccount(name)

    while True:
        print("\n1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Transaction History")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            account.check_balance()

        elif choice == "2":
            amount = float(input("Enter deposit amount: ₹"))
            account.deposit(amount)

        elif choice == "3":
            amount = float(input("Enter withdrawal amount: ₹"))
            account.withdraw(amount)

        elif choice == "4":
            account.show_transactions()

        elif choice == "5":
            print(f"\nThank you, {account.name}!")
            print("Have a nice day!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
