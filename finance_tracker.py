"""
Filename: finance_tracker.py
Description: A command-line Personal Finance Tracker that allows users to add expenses, view all expenses,
and view a summary by category. It demonstrates practical use of Python programming concepts including:
- functions
- dictionaries
- tuples
- control flow
- exception handling

This project was created as part of my Cognizant Externship.

Jordan Wang  
6/11/2025
"""

def display_menu():
    print("\nWelcome to the Personal Finance Tracker!")
    print("What would you like to do?")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Summary")
    print("4. Exit")

def add_expense(data):
    try:
        description = input("Enter expense description: ").strip()
        if not description:    # check if description is empty
            raise ValueError("Description cannot be empty.")

        category = input("Enter category: ").strip()
        if not category:    # check if category is empty
            raise ValueError("Category cannot be empty.")

        amount_input = input("Enter amount: ")
        amount = float(amount_input)
        if amount <= 0:   # check if amount is a positive number
            raise ValueError("Amount must be a positive number.")

        if category not in data: # check if category exists in data
            data[category] = []

        data[category].append((description, amount))
        print("Expense added successfully.")

    except ValueError as ve:
        print(f"Invalid input: {ve}")
    except Exception as e:
        print(f"Unexpected error: {e}")

def view_expenses(data):
    if not data:   # check if data is empty
        print("No expenses recorded yet.")
        return

    print("\nAll Recorded Expenses:")
    for category, entries in data.items(): # iterate through each category
        print(f"\nCategory: {category}")
        for description, amount in entries:
            print(f"  - {description}: ${amount:.2f}")

def view_summary(data):
    if not data: # check if data is empty
        print("No expenses to summarize.")
        return

    print("\nSummary of Expenses by Category:")
    for category, entries in data.items(): # iterate through each category
        total = sum(amount for _, amount in entries)
        print(f"{category}: ${total:.2f}")

def main():
    expenses = {}  # dictionary to hold expenses by category

    while True:
        display_menu()
        choice = input("Choose an option (1-4): ")
        # validate user input
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            view_summary(expenses)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1–4.")

if __name__ == "__main__":
    main()
