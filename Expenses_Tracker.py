expenses = {}

def addExpenses():
    category = input("Input Category of Expenses:").title()
    
    try:
        amount = float(input("Input Amount:"))
    except ValueError:
        print("Invalid Number!")
        return
    
    if category in expenses:
        print(f"'{category}' already exists with ₦{expenses[category]:.2f}.")
        add = input("Do you want to (a)dd or (r)eplace? ").lower()

        if add == 'a':
            expenses[category] = expenses.get(category, 0) + amount
            print(f"✅ Added ₦{amount:.2f} to '{category}'. New total: ₦{expenses[category]:.2f}")
        elif add == 'r':
            expenses[category] = amount
            print(f"✅ '{category}' replaced with ₦{amount:.2f}")
        else:
            print("❌ Wrong input!")
    else:
        expenses[category] = amount
        print(f"✅ '{category}' added with ₦{amount:.2f}")
    
        
def viewExpenses():
    print("=== YOUR EXPENSES ===")
    if not expenses:
        print("No expenses recorded yet")
    else:
        for category, amount in expenses.items():
            print(f"{category:<15} ₦{amount:,.2f}")
             
def totalExpenses():
    if not expenses:
        print("No expenses recorded yet")
    else:
        total = 0
        for amount in expenses.values():
            total += amount
        print(f"The total of your expenses are: {total:.2f}") 
        
def categorySummary():
    if not expenses:
        print("No categories yet!") 
    else:
        for i, category in enumerate(expenses, start = 1):
            print(f"{i}. {category}")
            
def delCategory():
    print(" Enter category to delete or Type 'all' to delete all expenses.")
    delete =  input("Enter category to delete or type 'all' to delete all: ").title()
    
    if delete.lower() == "all":
            confirm = input("Are you sure you want to delete ALL expenses? (y/n): ").lower()
            if confirm == "y":
                expenses.clear()
                print("✅ All expenses deleted!")
            else:
                print("Operation cancelled.")
            
    elif delete in expenses:
        del expenses[delete]
        print(f"{delete} deleted successfully!")
    else:
        print("Category cannot be found!")
        
def exitProgram():
    print("\n Thank you for using Expense Tracker! Goodbye!")
    
              
def expensesChecker():
    

    
    while True:
        print("\n === MENU ===")
        print("1. Add Expenses")
        print("2. View Expenses")
        print("3. Total ")
        print("4. Category Summary")
        print("5. Delete Category ")
        print("6. Exit")
    
        choice = input("Chose any of the following Menu (1-6):")

        if choice == "1":
            addExpenses()
        
        elif choice == "2":
            viewExpenses()

        elif choice == "3":
            totalExpenses()

        elif choice == "4":
            categorySummary()
        
        elif choice == "5":
            delCategory()
            
        elif choice == "6":
            exitProgram()
            break
        else:
            print("Invalid Input")
            continue
        
        
expensesChecker()