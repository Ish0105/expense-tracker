import json
import os
from datetime import date

file='expenses.json'

def load():
    if not os.path.exists(file):
        return []
    try:
        with open(file, 'r') as f:
            return json.load(f)
    except json.JSONDecodeError:
        print("Error: JSON file is corrupted")

def save(expenses):
    with open(file, 'w') as f:
        json.dump(expenses, f, indent=2)

def nextid(expenses):
    return max((e['id'] for e in expenses), default=0)+1

def add(expenses):
    try:
        amount=float(input("Enter the amount: "))
    except ValueError or amount<0:
        print("Error: Enter valid amount in digits")
    
    category=input("Enter category of the expense: ")
    note=input("What was the expense for: ")

    expenses.append({'id':nextid(expenses),'amount':amount, 'category':category, 'note':note, 'date':str(date.today())})
    save(expenses)
    print("Added!")

def viewall(expenses):
    expenses=load()
    if not expenses:
        print("No Expenses Found.")
        return
    
    print(f"{'ID':<4} {'Date':<11} {'Category':<12} {'Amount':<10} Note")
    print('-'*49)
    for i in expenses:
        print(f"{i['id']:<4} {i['date']:<11} {i['category']:<12} {i['amount']:<10.2f} {i['note']}")
    print('-'*49)
    print(f"Total={sum(i['amount'] for i in expenses):.2f}") 
    print('-'*49)

def delete(expenses):
    viewall(expenses)

    try:
        uid=int(input("Enter id of the expense to be deleted: "))
        for e in expenses:
            if e['id']==uid:
                expenses.remove(e)
                save(expenses)
                print("Deleted!")
                return
        else:
                print("No expense with that ID")
    except ValueError:
        print("Enter a valid ID")
        return

def main():
    expenses=load()
    while True:
        print("\n1.) Add expense \n2.) View All \n3.) Delete \n4.) Quit\n")
        ch=int(input("Enter your choice: "))
        print()
        if ch==1:
            add(expenses)
        elif ch==2:
            viewall(expenses)
        elif ch==3:
            delete(expenses)
        elif ch==4:
            break
        else:
            print("Invalid Choice")

if __name__ == '__main__':
    main()
