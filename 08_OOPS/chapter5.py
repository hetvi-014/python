class BankAccount :

    def __init__(self,balance):
        self.__balance = balance

    def deposit(self,amount):
        self.__balance += amount
        print("Deposit Accepted")

    def get_balance(self):
        return self.__balance

account = BankAccount(50000)

account.deposit(5000)


print(account.get_balance())