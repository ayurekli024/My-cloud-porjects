class BankAccount:
    def __init__(self,owner:str,balance:int=0):
        self._owner=owner
        self._balance=balance
    def deposit(self,amount:int):
        if amount > 0:
            self._balance+=amount
    def withdraw(self,amount:int):
        if amount <= self._balance:
            self._balance-= amount
        else:
            print("Insufficient Funds")
    
    def __str__(self):
        return f"Account ({self._owner}): {self._balance}"

def main():
    name = input()
    bal = int(input())
    num = int(input())
    account = BankAccount(name,bal)
    for i in range(num):
        task=input().split()
        if task[0].upper() == "DEPOSIT":
            account.deposit(int(task[1]))
        elif task[0].upper() == "WITHDRAW":
            account.withdraw(int(task[1]))
    print(account)

main()    
    