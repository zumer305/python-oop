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



class SavingsAccount(BankAccount):
    def __init__(self,account_number,balance=0.0,interest_rate=0.05):
        super().__init__(account_number,balance)
        self._interest_rate = interest_rate

 # Polymorphism (Method Overriding)
    def withdraw(self, amount):
        if self._balance - amount < 500:
            print("Cannot withdraw: Minimum balance of 500 required.")
        else:
            self._balance -= amount
            print(f"{amount} withdrawn from Savings Account.")




#Current Account (Inheritance)
class CurrentAccount(BankAccount):
    def __init__(self, account_number, balance=0.0, overdraft_limit=1000):
        super().__init__(account_number, balance)
        self.overdraft_limit = overdraft_limit

#Polymorphism (Method Overriding)
    def withdraw(self, amount):
        if self._balance - amount < -self.overdraft_limit:
            print("Withdrawal exceeds overdraft limit.")
        else:
            self._balance -= amount
            print(f"{amount} withdrawn from Current Account.")


s = SavingsAccount("S001", 1000)
c = CurrentAccount("C001", 500)

s.withdraw(600)   # allowed
s.withdraw(500)   # not allowed (below 500)

c.withdraw(1200)  # allowed (overdraft)
c.withdraw(500)   # may exceed limit