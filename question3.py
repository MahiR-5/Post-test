from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self):
        pass
    @abstractmethod
    def recipt(self):
        pass
#childclass 1
class Gpay(Payment):
    def pay(self):
        print("payment is done by Gpay")
    def recipet(self):
        print("recipt is:")
        
#childclass 2
class CreditCard(Payment):
    def pay(self):
        print("payment is done by CreditCard")
    def recipet(self):
        print("recipt is:")
        

##object creation
p1=Gpay()
p2=CreditCard()
p1.pay()
p1.recipet()

p2.pay()
p2.recipet()
