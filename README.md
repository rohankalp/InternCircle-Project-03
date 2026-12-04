# Personal Expense Tracker with CSV

## Project Overview

I made this Personal Expense Tracker using Python. It helps me record daily expenses, view saved records, filter expenses and check how much I spend in each category.

The program stores records in `expenses.csv`. The data stays in the file even after I close and run the program again.

## Features

- Add an expense with date, category, description and amount.
- View all saved expenses in a table.
- Filter expenses by category.
- Filter expenses by month.
- Filter by category and month together.
- Show total spending for each category.
- Show the grand total and the biggest single expense.
- Validate dates and amounts before saving.
- Create `expenses.csv` with the required headings when it is missing.

## CSV Format

The CSV file uses four columns:

```csv
date,category,description,amount
2026-10-04,Food,Lunch,120.50
2026-10-05,Travel,Bus fare,40.00
```

Dates use `YYYY-MM-DD` format. Amounts are stored as numbers in the CSV file.

## Requirements

- Python 3.10 or newer
- No extra packages are required. The program uses the built-in `csv`, `datetime` and `pathlib` modules.
- VS Code, IDLE or any text editor

## How to Run

1. Download or clone this project.
2. Open the project folder in a terminal.
3. Run:

```bash
python3 expense_tracker.py
```

4. Select an option from the menu.
5. New records are saved in `expenses.csv` in the same folder as the Python file.

## Main Menu

1. Add expense
2. View all expenses
3. Filter expenses
4. Expense summary
5. Quit

## Files in This Project

- `expense_tracker.py` - Main Python program.
- `expenses.csv` - Sample expense records. New records are added to this file.
- `README.md` - Project information and run instructions.
- `SUBMISSION_NOTE.txt` - Short project description and one problem fixed.
- `TEST_CASES.md` - Test cases for checking the program.
- `sample_run.txt` - Example program output.

All entries in the included CSV file are made-up sample data. No personal banking details are used.
