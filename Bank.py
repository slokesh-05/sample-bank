import json
from pathlib import Path

class Bank:
    bname = 'canara'
    bloc = 'arakkonam'
    bbranch = 'arakkonam'

    def __init__(self, fname="details.json"):
        self.fpath = Path(fname)
        self.data = {}
        if self.fpath.exists():
            self.get()
        else:
            self.save()

    def save(self):
        with self.fpath.open("w", encoding="utf-8") as f:
            json.dump(self.data, f)

    def get(self):
        with self.fpath.open("r", encoding="utf-8") as f:
            self.data = json.load(f)

    def ins(self, acc, pas, name, ph, bal):
        self.data[acc] = [acc, pas, name, ph, bal]
        self.save()

    def changed(self, acc, old_pas):
        if acc in self.data:
            if old_pas == self.data[acc][1]:
                new_pas = int(input("Enter New password: "))
                self.data[acc][1] = new_pas
                self.save()
                print("Password changed successfully.")
            else:
                print("Incorrect password.")
        else:
            print("Account number not found.")

    def pr(self):
        print(self.data)

    def deposit(self, acc):
        if acc in self.data:
            password=int(input("Enter the password:"))
            if password==self.data[acc][1]:
                amount = int(input("Enter your deposit amount: "))
                if amount > 0:
                    self.data[acc][4] += amount
                    self.save()
                    print("Updated Balance:", self.data[acc][4])
                else:
                    print("Invalid deposit amount.")
            else:
                print("Incorrect password")
        else:
            print("Account number not found.")

    def withdraw(self, acc):
        if acc in self.data:
            password=int(input("Enter the password:"))
            if password==self.data[acc][1]:
                amount = int(input("Enter your withdrawal amount: "))
                if 0 < amount <= self.data[acc][4]:
                    self.data[acc][4] -= amount
                    self.save()
                    print("Updated Balance:", self.data[acc][4])
                else:
                    print("Insufficient balance or invalid amount.")
            else:
                print("Incorrect password")
        else:
            print("Account number not found.")

    def seedetails(self,acc):
        if acc in self.data:
            password=int(input("Enter the password:"))
            if password==self.data[acc][1]:
                print("Your Details")
                print("Account no.: ",self.data[acc][0])
                print("Password   : ",self.data[acc][1])
                print("Name       : ",self.data[acc][2])
                print("Phone no.  : ",self.data[acc][3])
                print("Balance    : ",self.data[acc][4])
            else:
                print("Incorrect password.")
        else:
            print("Account number not found.")


A = Bank()
option=0
while(option!=5):
    print("Enter your option:\n1. New customer\n2. Deposit money\n3. Withdraw money\n4. Status\n5. Exit")
    option = int(input("Enter your choice: "))
    match option:
        case 1:
            print("Enter your details carefully:\n")
            newacc = int(input("Enter your new account number: "))
            newpas = int(input("Enter a password: "))
            newname = input("Enter your name: ")
            newpho = int(input("Enter your mobile number: "))
            newamo = int(input("Enter your deposit amount: "))
            A.ins(newacc, newpas, newname, newpho, newamo)
        case 2:
            acc = input("Enter your account number to deposit: ")       
            A.deposit(acc)
        case 3:
            acc = input("Enter your account number to withdraw: ")
            A.withdraw(acc)
        case 4:
            acc = input("Enter your account number to see your status: ")
            A.seedetails(acc)
        case 5:
            exit()
        case _:
            print("Invalid option.")
            