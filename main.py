import csv
import os
from datetime import datetime
from transaction import Expense, Income
from budget import Budget
from analytics import Analytics


FILENAME = "transactions.csv"
HEADERS = ["Date", "Type", "Category", "Description", "Amount"]


def create_file():
    if not os.path.exists(FILENAME):
        file = open(FILENAME, "w", newline="")
        writer = csv.writer(file)
        writer.writerow(HEADERS)
        file.close()


def save_transaction(details):
    file = open(FILENAME, "a", newline="")
    writer = csv.writer(file)
    writer.writerow(details)
    file.close()
    print("Transaction saved successfully.")


def get_date():
    date = input("Enter date (YYYY-MM-DD): ")
    try:
        datetime.strptime(date, "%Y-%m-%d")
        return date
    except ValueError:
        print("Invalid date. Please use YYYY-MM-DD.")
        return ""


def get_category_spending(category):
    total = 0
    file = open(FILENAME, "r", newline="")
    reader = csv.DictReader(file)

    for row in reader:
        if row["Type"] == "Expense" and row["Category"] == category:
            total = total + float(row["Amount"])

    file.close()
    return total


def add_income():
    date = get_date()
    if date == "":
        return

    source = input("Enter income source: ")
    description = input("Enter description: ")
    amount = float(input("Enter income amount: "))

    income = Income(date, description, amount, source)
    save_transaction(income.get_details())


def add_expense(budget):
    date = get_date()
    if date == "":
        return

    print("\nCategories: Food, Travel, Shopping, Education, Entertainment")
    category = input("Enter expense category: ").title()
    description = input("Enter description: ")
    amount = float(input("Enter expense amount: "))

    expense = Expense(date, description, amount, category)
    save_transaction(expense.get_details())

    spent = get_category_spending(category)
    budget.check_budget(category, spent)


def show_transactions():
    file = open(FILENAME, "r", newline="")
    reader = csv.reader(file)

    print("\nDATE | TYPE | CATEGORY/SOURCE | DESCRIPTION | AMOUNT")
    for row in reader:
        print(" | ".join(row))

    file.close()


def main():
    create_file()
    budget = Budget()
    analytics = Analytics(FILENAME)

    while True:
        print("\n========== PERSONAL EXPENSE TRACKER ==========")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. Show Transactions")
        print("4. Show Category Budgets")
        print("5. Financial Summary")
        print("6. Monthly Spending by Category Chart")
        print("7. Income vs Expense Line Chart")
        print("8. Transaction Histogram")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_income()
        elif choice == "2":
            add_expense(budget)
        elif choice == "3":
            show_transactions()
        elif choice == "4":
            budget.show_budgets()
        elif choice == "5":
            analytics.show_summary()
        elif choice == "6":
            month = input("Enter month (YYYY-MM): ")
            analytics.monthly_category_chart(month)
        elif choice == "7":
            analytics.income_expense_chart()
        elif choice == "8":
            analytics.transaction_histogram()
        elif choice == "9":
            print("Thank you for using Personal Expense Tracker.")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
