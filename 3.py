from abc import ABC, abstractmethod
class Loan(ABC):
    def __init__(self,amount,rate):
        self.amount = amount
        self.rate = rate

    @abstractmethod
    def calculate_interest(self):
        pass

# Home Loan Class
class HomeLoan(Loan):
    def calculate_interest(self):
        interest=(self.amount * self.rate * 5) /100  # Loan for 5 years
        return f"Interest for Home Loan: {interest}"
    
# Car Loan Class
class CarLoan(Loan):

    def calculate_interest(self):
        # Different logic
        interest = (self.amount * self.rate * 3) / 100   # 3 years Loan
        return f"Car Loan Interest: {interest}"
    



h = HomeLoan(100000, 10)
c = CarLoan(50000, 8)

print(h.calculate_interest())
print(c.calculate_interest())
