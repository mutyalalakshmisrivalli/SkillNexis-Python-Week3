class BankAccount:
    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be greater than zero.")
        else:
            self.balance += amount
            print(f"Rs. {amount:.2f} deposited successfully.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be greater than zero.")
        elif amount > self.balance:
            print("Insufficient balance.")
        else:
            self.balance -= amount
            print(f"Rs. {amount:.2f} withdrawn successfully.")

    def display_balance(self):
        print(f"Account Holder: {self.account_holder}")
        print(f"Available Balance: Rs. {self.balance:.2f}")


def main():
    account = BankAccount("Srivalli", 1000)
    while True:
        print("\n--- BANK ACCOUNT ---")
        print("1. Deposit\n2. Withdraw\n3. Display Balance\n4. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            try:
                amount = float(input("Enter deposit amount: "))
                account.deposit(amount)
            except ValueError:
                print("Please enter a valid number.")
        elif choice == "2":
            try:
                amount = float(input("Enter withdrawal amount: "))
                account.withdraw(amount)
            except ValueError:
                print("Please enter a valid number.")
        elif choice == "3":
            account.display_balance()
        elif choice == "4":
            print("Thank you for using the Bank Account program.")
            break
        else:
            print("Invalid choice. Please select 1 to 4.")


if __name__ == "__main__":
    main()
