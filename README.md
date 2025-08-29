# Personal Finance Tracker

This project is a command-line **Personal Finance Tracker** written in Python. It was created as part of my **Cognizant Externship** to apply and reinforce key Python programming concepts through a real-world use case. The program allows users to log expenses, categorize them, and view summaries — all while demonstrating exception handling, data structure usage, and clean code organization.

## Features

- Add an expense with a description, category, and amount  
- View all recorded expenses by category  
- See a summary of total spending per category  
- Handles invalid inputs gracefully using `try-except` blocks  
- User-friendly menu interface  
- Organized into clean, modular functions  

## Python Concepts Used

- `functions`: for modular code organization  
- `dictionaries`: to store categories and associated expenses  
- `tuples`: to store expense (description, amount) pairs  
- `lists`: for grouping multiple expenses under each category  
- `loops & control flow`: to manage repeated inputs and menu navigation  
- `exception handling`: using `try`, `except`, and input validation  

## Example Output

Welcome to the Personal Finance Tracker!
What would you like to do?

Add Expense

View All Expenses

View Summary

Exit
Choose an option: 1
Enter expense description: Lunch
Enter category: Food
Enter amount: 12.5
Expense added successfully.

Choose an option: 2

All Recorded Expenses:
Category: Food

Lunch: $12.50

Choose an option: 3

Summary of Expenses by Category:
Food: $12.50

Choose an option: 4
Goodbye!

## How to Run

Make sure Python 3 is installed, then run the following in your terminal:

python finance_tracker.py OR python3 finance_tracker.py