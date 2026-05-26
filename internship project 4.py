expenses=[]

def add_expense():
    date=input("Enter the date:")
    category=input("Enter the category:")
    amount=int(input("Enter the amount:"))
    description=input("Enter the description:")

    expense=[date, category, amount, description]
    expenses.append(expense)
    print("Expense added sucessfully..!")

def view_expenses():
    if len(expenses)==0:
        print("no expense added yet..!")
        return

    print("\nNo.| date|category |amount |decription. |")
    print("_____________________________________________________")

    for i in range(len(expenses)):
        e = expenses[i]
        print(i+1, "|" , e[0], "|" , e[1], "|" , e[2], "|" , e[3])

def delete_expense():
    view_expenses()
    num=int(input("enter the number of expense you want to delete:"))
    removed=expenses.pop(num-1)
    print(removed[3],"deleted..!!")

def total_expenses():

    total = 0
    for e in expenses:
        total = total + int(e[2])

    print("total expense spend is: ",total)

def report_by_category():
    categories=[]
    for e in expenses:
        if e[1] not in categories:
            categories.append(e[1])
    print("\n----spending by category----")

    for category in categories:
        total=0
        for e in expenses:
            if e[1]==category:
                total=total=int(e[2])
        print(category,":",total)

while True:
    print("\n.......Expense tracker.....")
    print("1. add expense")
    print("2. view expense")
    print("3. delete expense")
    print("4. total spending")
    print("5. report by category")
    print("6. exit")

    choice=input("check out your expense:")

    if choice=="1":add_expense()
    elif choice=="2":view_expenses()
    elif choice=="3":delete_expense()
    elif choice=="4":total_expenses()
    elif choice=="5":report_by_category()
    elif choice=="6":
        print("exiting....!")
        break
    else:
        print("make a choice from the menu...!!")
 
