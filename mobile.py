import sys
import csv
from datetime import datetime

class Account:

    def __init__(self, balance, owner):
        self.balance = balance
        self.owner = owner

    def deposit(self, Amount):
        self.balance += Amount

    def withdraw(self, amount):
        self.balance -= amount

    def send(self, money):
        self.balance -= money

    def data(self, Data):
        self.balance -= Data

    def airtime(self, Airtime):
        self.balance -= Airtime

    def check_balance(self):
        return self.balance
    
    
def main():
    
    #menu
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Send Money")
    print("4. Buy Data")
    print("5. Buy Airtime")
    print("6. View Balance")
    print("7. View Transaction History")
    print("8. Summary")
    print("9. Exit")
    
    
    holder = Account(get_balance(), "Joel")
    print(holder.balance)
    #choice
    while True:
        try:
            balance = (choice(int(input("Enter choice: ")), holder))
            print(f"Success.Your balance is Ugx {balance}.")
            
    
        except (ValueError):
            print("Invalid Input")

def choice(user, holder):
    with open("transactions.csv", "a") as file:
        writer = csv.writer(file)

        if user == 1:
            deposit = int(input("Enter Amount: "))
            holder.deposit(deposit)
            now = datetime.now()
            writer.writerow(["Deposit", deposit, now.strftime("%Y-%m-%d %H:%M:%S")])
            return holder.balance
        elif user == 2:
            withdraw = int(input("Enter Amount: "))
            
            if not can_afford(withdraw, holder.balance):
                print("Insufficient balance.")
                return holder.balance
            else:
                holder.withdraw(withdraw + get_fee(withdraw))
                now = datetime.now()
                writer.writerow(["Withdraw", withdraw, "fee", get_fee(withdraw), now.strftime("%Y-%m-%d %H:%M:%S")])
                return holder.balance
        elif user == 3:
            phone = int(input("Enter phone number: "))
            Amount = int(input("Enter amount: "))
            
            if not can_afford(Amount, holder.balance):
                print("Insufficient balance.")
                return holder.balance
            else:
                holder.send(Amount + get_fee(Amount))
                now = datetime.now()
                writer.writerow(["Amount", Amount,"fee", get_fee(Amount), "Phone", phone, now.strftime("%Y-%m-%d %H:%M:%S")])
                return holder.balance
        elif user == 4:
            data = int(input("How much for data: "))
            
            if not can_afford(data, holder.balance):
                print("Insufficient balance.")
                return holder.balance
            else:
                holder.data(data)
                now = datetime.now()
                writer.writerow(["Data Bundles", data, now.strftime("%Y-%m-%d %H:%M:%S")])
                return holder.balance
        elif user == 5:
            airtime = int(input("How much for airtime: "))
            
            if not can_afford(airtime, holder.balance):
                print("Insufficient balance.")
                return holder.balance
            else:
                holder.airtime(airtime)
                now = datetime.now()
                writer.writerow(["Airtime Bundles", airtime, now.strftime("%Y-%m-%d %H:%M:%S")])
                return holder.balance
        elif user == 6:
            return holder.balance
        elif user == 7:
            #histroy
            with open("transactions.csv", "r") as file:
                content = file.read()
                print(f"\n____TRANSACTION HISTROY.____\n{content}")
                return holder.balance
        elif user == 8:
            print(get_summary())
            return holder.balance

        elif user == 9:
            sys.exit()

        elif user > 8 or user < 1:
            print("Enter choice btn 1 - 8")
            return holder.balance
        
def get_balance():
    n = 0
    with open("transactions.csv", "r") as file:
        reader = csv.reader(file)
        for row in reader:
            if row and row[0] == "Deposit":
                n += int(row[1])
          
            if row and row[0] == "Withdraw":
                n -= int(row[1])
            
                if row and row[2] == "fee":
                    n -= int(row[3])
                
            if row and row[0] == "Amount":
                n -= int(row[1])
                if row and row[2] == "fee":
                    n -= int(row[3])
                
            if row and row[0] == "Data Bundles":
                n -= int(row[1])
                
            if row and row[0] == "Airtime Bundles":
                n -= int(row[1])
                
        return n

def can_afford(amount, balance):
    if amount > balance:
        return False
    else:
        return True
    
def get_fee(Amount):
    if Amount < 5000:
         fee = 0
    elif Amount <= 15000:
        fee = 300 
    elif Amount <= 30000:
        fee = 880     
    elif Amount <= 60000:
        fee = 1210 
    elif Amount <= 125000:
        fee = 1500   
    elif Amount <=  500000:
        fee = 7000  
    elif Amount < 1000000:
        fee = 12500   
    
    return fee

def get_summary():
    deposit = 0
    withdraw = 0
    Amount = 0
    Data = 0
    Airtime = 0
    fee = 0
    with open("transactions.csv", "r") as file:
        reader1 = csv.reader(file)
        for row in reader1:
            if row and row[0] == "Deposit":
                deposit += int(row[1])
            
            if row and row[0] == "Withdraw":
                withdraw += int(row[1])
            
            if row and row[0] == "Amount":
                Amount += int(row[1])

            if row and row[0] == "Data Bundles":
                Data += int(row[1])
            
            if row and row[0] == "Airtime Bundles":
                Airtime += int(row[1])

            if row and row[2] == "fee":
                fee += int(row[3])

        Sum = withdraw + Amount + Data + Airtime + fee
        Total = deposit - Sum
        print(f"Deposit: {deposit}")
        print(f"Withdraw: {withdraw}")
        print(f"Send Money: {Amount}")
        print(f"Data Bundles: {Data}")
        print(f"Airtime Bundles: {Airtime}")
        print(f"Fees Charged: {fee}")

        return f"Total: {Total}"
    
    
if __name__ == "__main__":
    main()