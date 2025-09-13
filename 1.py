class Account:
    def __init__(self, acc_id, holder_name):
        self.id = acc_id
        self.holder_name = holder_name
        self.balance = 0

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited {amount}. New Balance = {self.balance}")
        else:
            print("Invalid deposit amount!")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew {amount}. New Balance = {self.balance}")
        else:
            print("Insufficient balance!")


class SavingsAccount(Account):
    def __init__(self, acc_id, holder_name):
        super().__init__(acc_id, holder_name)


class CurrentAccount(Account):
    def __init__(self, acc_id, holder_name):
        super().__init__(acc_id, holder_name)


class Bank:
    def __init__(self, name, city):
        self.name = name
        self.city = city
        self.__accounts = {}

    def create_account(self, acc_id, holder_name, acc_type):
        if acc_type.lower() == "saving":
            new_account = SavingsAccount(acc_id, holder_name)
        elif acc_type.lower() == "current":
            new_account = CurrentAccount(acc_id, holder_name)
        else:
            print("Invalid account type!")
            return None

        self.__accounts[acc_id] = new_account
        print(f"Account {acc_id} created successfully for {holder_name}")
        return new_account

    def get_account(self, acc_id):
        if acc_id not in self.__accounts:
            print("Account not found!")
            return None
        else:
            account = self.__accounts[acc_id]
            print(f"ID: {account.id}, Holder Name: {account.holder_name}, Balance: {account.balance}")
            return account


sbk = Bank("Spandana Bank of Karnataka", "Bangalore")

s1 = sbk.create_account("1", "Spandana", "saving")
s2 = sbk.create_account("2", "Shivu", "current")

s1.deposit(1000)
s2.deposit(500)

s1.withdraw(2000)  
s2.withdraw(200)
