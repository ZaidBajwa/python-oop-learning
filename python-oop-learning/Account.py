#Creating a Class Account

class Account:
    def __init__(self, bal, acc_no):
        self.balance = bal
        self.account_number = acc_no

    def credit(self, amount):
        self.balance += amount
        print("Rs.", amount, "credited")
        print("Total Balance:", self.get_balance())

    def debit(self, amount):
        self.balance -= amount
        print("Rs.", amount, "debited")
        print("Total Balance:", self.get_balance())

    def get_balance(self):
        return self.balance


acc1 = Account(100000, "PK1060")

print("Initial Values")
print(acc1.balance, acc1.account_number)

acc1.credit(5000)
acc1.debit(10000)
