# Week 03 Day 1 - encapsulation practice

class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance

    def deposit(self, amount):
        self.__balance = self.__balance + amount
        print(f"Deposited: Rs {amount}")

    def show_balance(self):
        print(f"{self.name} balance: Rs {self.__balance}")


account1 = BankAccount("Fahim", 5000)
account1.show_balance()
account1.deposit(1500)
account1.show_balance()