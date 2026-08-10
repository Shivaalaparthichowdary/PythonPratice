class Bank:

    def __init__(self, name, branch, acc_no, balance):
        self.name = name
        self.branch = branch
        self.acc_no = acc_no
        self.balance = balance

    def getBalance(self):
        return self.balance

    def deposit(self, amount):
        self.balance += amount
        return self.getBalance()

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance")
        else:
            self.balance -= amount
            return self.getBalance()


b1 = Bank("shiva", "Maddipadu", 123, 5000)

b1.getBalance()
