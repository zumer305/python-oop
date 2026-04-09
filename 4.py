class BankAccount:
    def __init__(self, account_number, balance=0.0):
        self.__account_number = account_number   # private
        self.__balance = balance                 # private

    #Getter for account number (NO setter)
    def get_account_number(self):
        return self.__account_number

    #Getter for balance (optional but useful)
    def get_balance(self):
        return self.__balance

    #Deposit method (controlled access)
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"{amount} deposited successfully.")
        else:
            print("Invalid deposit amount.")

    #Withdraw method (controlled access)
    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            print(f"{amount} withdrawn successfully.")
        else:
            print("Insufficient balance or invalid amount.")




# BankAccount class assumed to be defined above

#Create account object
acc = BankAccount("A001", 1000)

#Test account number getter
print("Account Number:", acc.get_account_number())  # should print A001

#Test initial balance
print("Initial Balance:", acc.get_balance())        # should print 1000

#Test deposit
acc.deposit(500)  # adding 500
print("Balance after deposit:", acc.get_balance())  # should print 1500

#Test withdraw (valid)
acc.withdraw(300)
print("Balance after withdraw:", acc.get_balance()) # should print 1200

#Test withdraw (invalid - more than balance)
acc.withdraw(2000)  # should print error
print("Balance after invalid withdraw:", acc.get_balance()) # should still print 1200

#Test deposit (invalid - negative amount)
acc.deposit(-100)  # should print error
print("Balance after invalid deposit:", acc.get_balance())  # should still print 1200