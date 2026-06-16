class Bankaccount:
    def __init__(self):
        self.__balance = 10000

    def deposit(self, amount):
        self.__balance =self.__balance + amount
        print(f"New balance: {self.__balance}")

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient!")
        else:
            self.__balance -= amount
            print(f"New balance: {self.__balance}")

    def get_balance(self):
        print(f"Current balance: {self.__balance}")


acc1 = Bankaccount()
acc2 = Bankaccount()

acc1.deposit(2000)
acc1.withdraw(500)
acc1.get_balance()

acc2.deposit(1500)
acc2.withdraw(12000)
acc2.get_balance()
