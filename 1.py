class BankAccount:
    def __init__(self,account_number,balance=0.0):
        self._account_number = account_number   # protected attribute
        self._balance = balance                 # protected attribute




    def deposit(self,amount):
        if amount>0:
            self._balance+=amount
            print(f"{amount} deposited successfully.")
        else:
            print("Invalid deposit amount.")

    def withdraw(self,amount):
            if amount>0:
                if amount<=self._balance:
                    self._balance-=amount
                    print(f"{amount} withdrawn successfully.")
                else:
                    print("Insufficient funds.")
            else:
                print("Invalid withdrawal amount.")

    def get_balance(self):
        return self._balance


acc = BankAccount("12345", 1000)

acc.deposit(500)
acc.withdraw(300)

print("Current Balance:", acc.get_balance()) #Current Balance: 1200