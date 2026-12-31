#Oniku Victoria Ayomide - 100874097

incomes = []

expenses = []

# Store budget limits
budgets = {
    "Food": 300,
    "Transportation": 100,
    "Entertainment": 80,
    "Subscriptions": 50,
    "Other": 100
}

# Add your new function here
def save_income():
    #This function saves income records to the "incomes.txt" file. It opens the file in write mode, iterates through the incomes list, and writes each income record to the file in a specific format (source|amount). After writing all records, it closes the file and prints a confirmation message.
    file = open("incomes.txt", "w")# opens the file "incomes.txt" in write mode. If the file does not exist, it will be created. If it already exists, its contents will be overwritten.

    for income in incomes:
        file.write(income["source"] + "|" + str(income["amount"]) + "\n")

    file.close()
    print("Income records saved!")

def load_income():
    #This function loads income records from the "incomes.txt" file and populates the incomes list. It handles the case where the file does not exist by catching the FileNotFoundError exception.
    try:
        file = open("incomes.txt", "r")
        #Iterates through each line in the file, splits the line into source and amount, and appends a dictionary representing the income record to the incomes list.

        for line in file:
            source, amount = line.strip().split("|")

            incomes.append({
                "source": source,
                "amount": float(amount)
            })

        file.close()

    except FileNotFoundError:
        print("No saved income records found.")

def load_expenses():
    try:
        file = open("expenses.txt", "r")
        #calls the open function to open the "expenses.txt" file in read mode. If the file does not exist, it will raise a FileNotFoundError exception.

        for line in file:
            name, amount, category = line.strip().split("|")

            expenses.append({
                "name": name,
                "amount": float(amount),
                "category": category
            })

        file.close()

    except FileNotFoundError:
        #file not found, it prints a message indicating that no saved expense records were found.
        print("No saved expense records found.")

def display_menu():
    print("Welcome to the Smart Student Budget Tracker!")
    print("Please select an option:")
    print("1. Add Income")
    print("2. Update Income")
    print("3. Delete Income")
    print("4. Add Expense")
    print("5. View Expenses")
    print("6. Update Expense")
    print("7. Delete Expense")
    print("8. View Category Report")
    print("9. View Budget Summary")
    print("10. View total income")
    print("11. View Income Records")
    print("12. Check Budget for a Category")
    print("13. Set Budget for a Category")
    print("14. Exit")

def add_income():
    source = input("Enter Source of Income: ")
    amount = float(input("Enter income amount: "))

    income = {
        "source": source,
        "amount": amount
    
    }

    incomes.append(income)
    save_income()  # Save income records to the file after adding a new income

    print(f"income of ${amount} from {source} added successfully!")

def update_income():
    print("\n===== UPDATE INCOME =====")

    if len(incomes) == 0:
        print("No income records available to update.")
        return

    source = input("Enter the income source you want to update: ")

    for income in incomes:
        if income["source"] == source:

            new_amount = float(input("Enter the new income amount: $"))

            income["amount"] = new_amount

            save_income()

            print(f"Income from {source} successfully updated to ${new_amount:.2f}")
            return

    print("Income record not found.")

def delete_income():
    print("\n===== DELETE INCOME =====")

    if len(incomes) == 0:
        print("No income records available to delete.")
        return

    print("\n==== Income Records ====")

    for income in incomes:
        print(f"Source: {income['source']}, Amount: ${income['amount']:.2f}")

    source = input("\nEnter the income source you want to delete: ")

    for income in incomes:
        if income["source"] == source:

            incomes.remove(income)

            save_income()

            print(f"Income from {source} successfully deleted!")
            return

    print("Income record not found.")

def save_expenses():
    file = open("expenses.txt", "w")

    for expense in expenses:
        #This function saves expense records to the "expenses.txt" file. It opens the file in write mode, iterates through the expenses list, and writes each expense record to the file in a specific format (name|amount|category). After writing all records, it closes the file and prints a confirmation message.
        file.write(
            expense["name"] + "|" + #this line writes the name of the expense to the file, followed by a "|" character.
            str(expense["amount"]) + "|" +
            expense["category"] + "\n"
        )

    file.close()
    print("Expense records saved!")

def add_expenses():
    name = input("Enter Expense Name: ")
    amount = float(input("Enter Expense Amount: "))

    print("\nExpenses categories:")
    print("1. Food")
    print("2. Transportation")
    print("3. Entertainment")
    print("4. Subscriptions")
    print("5. Other")

    category_choice = input("Enter Expense Category: ")

    if category_choice == "1":
        category = "Food"
    elif category_choice == "2":
        category = "Transportation"
    elif category_choice == "3":
        category = "Entertainment"
    elif category_choice == "4":
        category = "Subscriptions"
    elif category_choice == "5":
        category = "Other"
    else:
        category = "invalid category"
        return

    expense = {
        "name": name,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    save_expenses()  # Save expense records to the file after adding a new expense
    print(f"Expense of ${amount} for {name} added successfully!")

def view_expenses():
    if len(expenses) == 0:
        print("No expenses found.")

    else:
        print("\n==== Expenses ====")
        for expense in expenses:
            print(f"Name: {expense['name']}, Amount: ${expense['amount']:.2f}, Category: {expense['category']}")
            print("--------------------")
def calculate_category_expenses(category):
    #This function calculates the total expenses for a specific category by iterating through the expenses list and summing up the amounts for that category.
    total = 0

    for expense in expenses:
        if expense["category"] == category:
            total = total + expense["amount"]

    return total

def calculate_total_expenses():
    #This function calculates the total expenses by iterating through the expenses list and summing up the amounts.
    total = 0

    for expense in expenses:
        total = total + expense["amount"]

    return total

def update_expenses():
    print("\n===== UPDATE EXPENSE =====")

    if len(expenses) == 0:
        print("No expenses available to update.")
        return

    print("\n==== Expense Records ====")

    for i in range(len(expenses)):
        expense = expenses[i]

        print(
            f"{i + 1}. {expense['name']} - "
            f"${expense['amount']:.2f} - "
            f"{expense['category']}"
        )

    choice = int(input("Enter the expense number you want to update: "))

    if choice < 1 or choice > len(expenses):
        print("Invalid expense number.")
        return

    expense = expenses[choice - 1]

    new_name = input("Enter the new expense name: ")
    new_amount = float(input("Enter the new expense amount: $"))

    print("\nExpense categories:")
    print("1. Food")
    print("2. Transportation")
    print("3. Entertainment")
    print("4. Subscriptions")
    print("5. Other")

    category_choice = input("Enter the new category: ")

    if category_choice == "1":
        new_category = "Food"
    elif category_choice == "2":
        new_category = "Transportation"
    elif category_choice == "3":
        new_category = "Entertainment"
    elif category_choice == "4":
        new_category = "Subscriptions"
    elif category_choice == "5":
        new_category = "Other"
    else:
        print("Invalid category.")
        return

    expense["name"] = new_name
    expense["amount"] = new_amount
    expense["category"] = new_category

    save_expenses()

    print("Expense successfully updated!")

def delete_expenses():
    print("\n===== DELETE EXPENSE =====")

    if len(expenses) == 0:
        print("No expenses available to delete.")
        return

    print("\n==== Expense Records ====")

    for i in range(len(expenses)):
        expense = expenses[i]

        print(
            f"{i + 1}. {expense['name']} - "
            f"${expense['amount']:.2f} - "
            f"{expense['category']}"
        )

    choice = int(input("Enter the expense number you want to delete: "))

    if choice < 1 or choice > len(expenses):
        print("Invalid expense number.")
        return

    deleted_expense = expenses.pop(choice - 1)

    save_expenses()

    print(f"{deleted_expense['name']} successfully deleted!")

def display_category_report():
    #This function displays a report of expenses categorized by their respective categories. It calculates the total expenses for each category and prints the results.
    categories = ["Food", "Transportation", "Entertainment", "Subscriptions", "Other"]

    print("\n==== Category Report ====")
    for category in categories:
        total = calculate_category_expenses(category)
        print(f"Category: {category}, Total Expenses: ${total:.2f}")

def calculate_total_income():
    #This function calculates the total income by iterating through the incomes list and summing up the amounts.
    total = 0

    for income in incomes:
        total = total + income["amount"]

    return total
# returns the total income calculated from the incomes list.

def view_income():
    #This function displays all the income records stored in the incomes list.
    if len(incomes) == 0:
        print("No income records found.")
    else:
        print("\n==== Income Records ====")
        for income in incomes:
            print(f"Source: {income['source']}, Amount: ${income['amount']:.2f}")

def calculate_remaining_budget():
    #This function calculates the remaining budget by subtracting the total expenses from the total income.
    total_income = calculate_total_income()
    total_expenses = calculate_total_expenses()
    balance = total_income - total_expenses

    return balance

def check_budget(category):
    if category not in budgets:
        print("Invalid category. Please select a valid category.")
        return
    spent = calculate_category_expenses(category)
    budget = budgets[category]

    print("Category:", category)
    print("Budget: $", budget)
    print("Spent: $", spent)

    if spent > budget:
        print("WARNING: You exceeded your budget!")

    elif spent == budget:
        print("You have reached your budget limit.")

    else:
        remaining = budget - spent
        print("You are within budget.")
        print("Remaining budget: $", remaining)

def display_budget_summary():
    #This function displays a summary of the student's budget, including total income, total expenses, and remaining balance. It also provides a breakdown of expenses by category and indicates whether the budget for each category has been exceeded or is within limits.

    total_income = calculate_total_income()
    total_expenses = calculate_total_expenses()
    balance = calculate_remaining_budget()

    print("\n===== STUDENT BUDGET SUMMARY =====")

    print(f"Total Income: ${total_income:.2f}")
    print(f"Total Expenses: ${total_expenses:.2f}")
    print(f"Remaining Balance: ${balance:.2f}")

    print("\n===== CATEGORY BREAKDOWN =====")

    for category in budgets:

        budget = budgets[category]
        spent = calculate_category_expenses(category)
        remaining = budget - spent

        print(f"\nCategory: {category}")
        print(f"Budget: ${budget:.2f}")
        print(f"Spent: ${spent:.2f}")
        print(f"Remaining: ${remaining:.2f}")

        if spent > budget:
            print("WARNING: Budget exceeded!")

        elif spent == budget:
            print("Budget limit reached.")

        else:
            print("Within budget.")

def set_budget():
    print("\n===== SET CATEGORY BUDGET =====")

    print("Available categories:")

    for category in budgets:
        print(category)

    category = input("Enter category to update: ")

    if category not in budgets:
        print("Invalid category.")
        return

    new_budget = float(input("Enter new budget amount: $"))

    budgets[category] = new_budget

    save_budgets()  # Save updated budgets to the file after setting a new budget

    print(f"{category} budget updated to ${new_budget:.2f}")

def save_budgets():
    file = open("budgets.txt", "w")

    for category in budgets:
        file.write(category + "|" + str(budgets[category]) + "\n")

    file.close()

    print("Budgets saved successfully!")

def load_budgets():
    try:
        file = open("budgets.txt", "r")

        for line in file:
            category, amount = line.strip().split("|")

            budgets[category] = float(amount)

        file.close()

        print("Custom budgets loaded successfully!")

    except FileNotFoundError:
        print("No saved budgets found. Using default budgets.")

def main():
    load_income()  # Load income records from the file when the program starts
# creates a variable called choice and sets it to 0. This variable will be used to store the user's menu selection.
    load_expenses()  # Load expense records from the file when the program starts
    load_budgets()  # Load custom budgets from the file when the program starts

    choice = 0

    while choice != 14:
        display_menu()

        choice = int(input("Enter your choice (1-14): "))

        if choice == 1:
            print("Add income Selected")
            # Code to add income goes here
            add_income()

        elif choice == 2:
            print("Update income Selected")
            # Code to update income goes here
            update_income()

        elif choice == 3:
            print("Delete income Selected")
            # Code to delete income goes here
            delete_income()

        elif choice == 4:
            print("Add expense Selected")
            # Code to add expense goes here
            add_expenses()
            #calls the add_expenses function to add an expense record to the expenses list.

        elif choice == 5:
            print("View expenses Selected")
            # Code to view expenses goes here
            view_expenses()
            #calls the view_expenses function to display all the expense records stored in the expenses list.
        
        elif choice == 6:
            print("Update expense Selected")
            # Code to update expense goes here
            update_expenses()

        elif choice == 7:
            print("Delete expense Selected")
            # Code to delete expense goes here
            delete_expenses()

        elif choice == 8:
            print("View category report Selected")
            # Code to view category report goes here
            display_category_report()

        elif choice == 9:
            print("View budget summary Selected")
            # Code to view budget summary goes here
            display_budget_summary()

        elif choice == 10:
            total_income = calculate_total_income()
            print(f"Total Income: ${total_income:.2f}")

        elif choice == 11:
            view_income()
            #calls the view_income function to display all the income records stored in the incomes list.

        elif choice == 12:
            category = input("Enter the category to check: ")
            check_budget(category)

        elif choice == 13:
            set_budget()

        elif choice == 14:
            print("Existing the Student Budget Tracker. Thank you for using SBT!")
            break
        else:
            print("Invalid choice. Please try again.")

#Start the program
main()
#calls the function main to start the program
