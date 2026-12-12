class BankAccount:
    def __init__(self):
        self.__balance = 0

    def deposit(self, amount: float):
        if amount <= 0:
            return "Deposit amount must be greater than 0."
        
        self.__balance += amount
        return f"Successfully deposited RM{amount}"

    def withdraw(self, amount: float):
        if amount <= 0:
            return "Withdrawal amount must be greater than 0."
        
        if amount > self.__balance:
            print("Insufficient balance.")

        self.__balance -= amount
        return f"Successfully withdrawn RM{amount}"

    def get_balance(self):
        return self.__balance

account = BankAccount()

print(account.deposit(1000))
print(account.withdraw(300))
print(account.get_balance())