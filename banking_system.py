
class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Deposit successful!")
        else:
            print("Invalid amount!")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawal successful!")
        else:
            print("Insufficient balance or invalid amount!")

    def check_balance(self):
        print("Current Balance: Rs.", self.__balance)


name = input("Enter your name: ")
account = BankAccount(name, 5000)

while True:
    print("\n--- BANKING SYSTEM ---")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        amount = int(input("Enter amount: "))
        account.deposit(amount)
    elif choice == "2":
        amount = int(input("Enter amount: "))
        account.withdraw(amount)
    elif choice == "3":
        account.check_balance()
    elif choice == "4":
        print("Thank you for using our Banking System!")
        break
    else:
        print("Invalid choice!")
