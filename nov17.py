class BankAccount:
    balance= None
    account_number =  None
  

    def __init__(self, b, an):
        self.balance = b
        self.account_number = an
        return

    def print_account_details(self):  #method 1
        print("This account has a balance of ", self.balance, "and account number of", self.account_number)
        return   # que pasaria sino estuviera return??

    def deposit(self,amount):     #method 2
        self.balance += amount    # += suma ese valor a el mismo amount
        return
        
    def withdraw(self,amount):       #method 3
        self.balance -= amount       # -= resta ese valor a el mismo amount
        return


class SavingsAccount(BankAccount):
    interest_rate = None

    def change_rate(self,new_rate):
        self.new_rate = new_rate
        return

    def accrue_interest(self):
        self.balance += self.balance * self.interest_rate
        return


steve = BankAccount (500, 123)   #object 1

lisa = BankAccount (800, 77)     #object 2

lisa.print_account_details()

steve.withdraw(100)
lisa.deposit(600)

steve.print_account_details()
lisa.print_account_details()



max = SavingsAccount(1000, 1)
max.change_rate(.01)
max.accrue_interest()
print(max.balance) # How much money does Max have?




        




