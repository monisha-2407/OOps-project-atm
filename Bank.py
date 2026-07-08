class Bank:

    # Class variables
    bankname = "SBI"
    branch = "VADA"
    ifsc = "SBI000123"

    # Constructor
    def __init__(self, name, account_no,
                 pin, initial_balance):

        self.name = name
        self.account_no = account_no
        self.pin = pin
        self.initial_balance = initial_balance
        self.last_trans = "No transaction yet"

    # Private authentication method
    def __authenticate(self):

        acc_no = int(input("Enter account number: "))
        pin = int(input("Enter PIN: "))

        return acc_no == self.account_no and pin == self.pin


    # Private receipt method
    def __generate_receipt(self, operation, amount):

        print("\n------ RECEIPT ------") 
        print("Transaction :", operation)
        print("Amount      :", amount)
        print("Balance     :", self.initial_balance)


    # Private deposit method
    def __deposit(self, amount):

        self.initial_balance += amount
        self.last_trans = f"Deposited ₹{amount}"


    # Deposit method
    def deposit_money(self):

        if self.__authenticate():

            amount = int(input("Enter deposit amount: "))

            self.__deposit(amount)

            print("Amount deposited successfully")
            self.__generate_receipt("Deposit", amount)

        else:
            print("Authentication Failed")


    # Private withdraw method
    def __withdraw(self, amount):

        self.initial_balance -= amount
        self.last_trans = f"Withdrawn ₹{amount}"


    # Withdraw method
    def withdraw_money(self):

        if self.__authenticate():

            amount = int(input("Enter withdrawal amount: "))

            if amount <= self.initial_balance:

                self.__withdraw(amount)

                print("Amount withdrawn successfully")

                self.__generate_receipt("Withdraw", amount)

            else:
                print("Insufficient Balance")

        else:
            print("Authentication Failed")


    # Show balance
    def show_balance(self):

        if self.__authenticate():

            print("Current Balance :",self.initial_balance)

        else:
            print("Authentication Failed")


    # Show details
    def show_details(self):

        if self.__authenticate():

            print("\n------ACCOUNT DETAILS------")
            print("Bank Name :", self.bankname)
            print("Branch :", self.branch)
            print("IFSC :", self.ifsc)
            print("Name :", self.name)
            print("Account Number :",
                  self.account_no)

        else:
            print("Authentication Failed")


    # Last transaction
    def last_transaction(self):

        if self.__authenticate():

            print("Last Transaction :",self.last_trans)

        else:
            print("Authentication Failed")


# Object creation
cust1 = Bank(
    "Shiva",
    65054,
    2244,
    1000
)

# Menu
while True:

    print("\n------WELCOME TO SBI------")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Show Balance")
    print("4. Show Details")
    print("5. Last Transaction")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        cust1.deposit_money()

    elif choice == 2:
        cust1.withdraw_money()

    elif choice == 3:
        cust1.show_balance()

    elif choice == 4:
        cust1.show_details()

    elif choice == 5:
        cust1.last_transaction()

    elif choice == 6:
        print("Thank You")
        break

    else:
        print("Invalid Choice")