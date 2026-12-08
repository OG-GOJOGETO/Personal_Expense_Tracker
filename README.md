# Personal Expense Tracker & Budget Advisor

## Features
- Add income and expense transactions
- Uses Transaction, Expense and Income classes
- Expense and Income inherit from Transaction
- Stores records in a CSV file
- Maintains category budgets using a dictionary
- Shows alerts when a category budget is reached or crossed
- Displays income, expense and balance summary
- Creates three charts using Matplotlib:
  1. Monthly spending by category
  2. Monthly income vs expense line chart
  3. Transaction amount histogram

## Requirements
Python 3 and Matplotlib.

Install:
```bash
pip install matplotlib
```

Pandas is not required by this version.

## Run
Open this folder in VS Code and run:
```bash
python main.py
```

The file `transactions.csv` is created automatically the first time the program runs.

## Date format
Enter dates as YYYY-MM-DD, for example: 2026-11-28.

## Note
The default category budgets are stored in `budget.py`. You can change those amounts there.
