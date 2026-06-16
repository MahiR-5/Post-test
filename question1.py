class Bankaccount:
    def__init__(self):
        self.balacne = 10000
    def deposite(self, amount):
        if amount>0:
            self.balance+= amount
            print(f"amount deposite : {self.balance}")
        else:
            print("amount deposite is positive")
    def withdraw(self,amount):
        if amount > self.balacne:
            print("balance is insufficient")
        else:
            print("amount withdraw:", amount)
    def get_balance(self):
        print("current balance:", self.balance)
        
##obj creation
a1= Bankaccount()
a2= Bankaccount()

a1.deposite(7780)
a1.withdraw(780)
a1.get_balance()

a2.deposite(5780)
a2.withdraw(700)
a2.get_balance()