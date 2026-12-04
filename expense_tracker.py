# Personal Expense Tracker
# This program saves expenses in a CSV file so they are available next time.

import csv
from datetime import date, datetime
from pathlib import Path

PROJECT_FOLDER = Path(__file__).resolve().parent
CSV_FILE = PROJECT_FOLDER / "expenses.csv"
FIELDS = ["date", "category", "description", "amount"]


def create_csv_file():
    """Create the CSV file with its heading if it does not exist."""
    if not CSV_FILE.exists():
        with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
            csv.DictWriter(file, fieldnames=FIELDS).writeheader()


def load_expenses():
    """Read all expense records from the CSV file."""
    create_csv_file()
    try:
        with CSV_FILE.open("r", newline="", encoding="utf-8") as file:
            return list(csv.DictReader(file))
    except (OSError, csv.Error) as error:
        print(f"Could not read the expense file: {error}")
        return []


def save_expense(expense):
    """Add one expense record to the CSV file."""
    create_csv_file()
    try:
        with CSV_FILE.open("a", newline="", encoding="utf-8") as file:
            csv.DictWriter(file, fieldnames=FIELDS).writerow(expense)
        return True
    except (OSError, csv.Error) as error:
        print(f"Could not save the expense: {error}")
        return False


def read_expense_date():
    """Ask for a date and check YYYY-MM-DD format."""
    while True:
        entered_date = input(
            f"Enter date (YYYY-MM-DD) [press Enter for {date.today()}]: "
        ).strip()
        if not entered_date:
            return date.today().strftime("%Y-%m-%d")
        try:
            return datetime.strptime(entered_date, "%Y-%m-%d").strftime("%Y-%m-%d")
        except ValueError:
            print("Invalid date. Use YYYY-MM-DD, for example 2026-10-04.")


def read_amount():
    """Read an amount and reject text or negative values."""
    while True:
        try:
            amount = float(input("Enter amount: ").strip())
        except ValueError:
            print("Invalid amount. Enter a number, for example 125 or 125.50.")
            continue
        if amount < 0:
            print("Amount cannot be negative. Enter zero or a positive amount.")
            continue
        return amount


def add_expense():
    """Collect expense details and save them."""
    print("\n========== ADD EXPENSE ==========")
    expense_date = read_expense_date()
    while True:
        category = input("Enter category (Food, Travel, Study, Bills, Fun, etc.): ").strip()
        if category:
            break
        print("Category cannot be empty.")
    while True:
        description = input("Enter description: ").strip()
        if description:
            break
        print("Description cannot be empty.")
    amount = read_amount()
    expense = {
        "date": expense_date,
        "category": category.title(),
        "description": description,
        "amount": f"{amount:.2f}"
    }
    if save_expense(expense):
        print("Expense saved successfully.")


def show_expenses(rows):
    """Display expense records in a simple table."""
    if not rows:
        print("\nNo expenses found.")
        return
    print("\n" + "-" * 78)
    print(f"{'Date':<13}{'Category':<16}{'Description':<31}{'Amount':>12}")
    print("-" * 78)
    for row in rows:
        try:
            amount_text = f"{float(row['amount']):.2f}"
        except (ValueError, TypeError, KeyError):
            amount_text = row.get("amount", "Invalid")
        print(
            f"{row.get('date', ''):<13}"
            f"{row.get('category', ''):<16}"
            f"{row.get('description', '')[:29]:<31}"
            f"{amount_text:>12}"
        )
    print("-" * 78)
    print(f"Number of expenses: {len(rows)}")


def view_all_expenses():
    """Load and display every saved expense."""
    print("\n========== ALL EXPENSES ==========")
    show_expenses(load_expenses())


def filter_expenses():
    """Filter expenses by category, month, or both."""
    expenses = load_expenses()
    if not expenses:
        print("\nNo expenses are available to filter.")
        return
    print("\n========== FILTER EXPENSES ==========")
    print("1. Filter by category")
    print("2. Filter by month")
    print("3. Filter by category and month")
    choice = input("Choose a filter (1-3): ").strip()
    filtered = expenses
    if choice in ("1", "3"):
        category = input("Enter category: ").strip().casefold()
        filtered = [row for row in filtered if row.get("category", "").casefold() == category]
    if choice in ("2", "3"):
        while True:
            month = input("Enter month (YYYY-MM): ").strip()
            try:
                datetime.strptime(month, "%Y-%m")
                break
            except ValueError:
                print("Invalid month. Use YYYY-MM, for example 2026-10.")
        filtered = [row for row in filtered if row.get("date", "")[:7] == month]
    if choice not in ("1", "2", "3"):
        print("Please choose 1, 2 or 3.")
        return
    print("\n========== FILTER RESULTS ==========")
    show_expenses(filtered)


def show_summary():
    """Display category totals, overall total, and biggest expense."""
    expenses = load_expenses()
    if not expenses:
        print("\nNo expenses available for the summary.")
        return
    category_totals = {}
    grand_total = 0.0
    biggest_expense = None
    biggest_amount = -1.0
    for row in expenses:
        try:
            amount = float(row["amount"])
        except (ValueError, TypeError, KeyError):
            continue
        category = row.get("category", "Other")
        category_totals[category] = category_totals.get(category, 0.0) + amount
        grand_total += amount
        if amount > biggest_amount:
            biggest_amount = amount
            biggest_expense = row
    print("\n========== EXPENSE SUMMARY ==========")
    print(f"{'Category':<20}{'Total':>14}")
    print("-" * 34)
    for category, total in sorted(category_totals.items()):
        print(f"{category:<20}{total:>14.2f}")
    print("-" * 34)
    print(f"{'Grand total':<20}{grand_total:>14.2f}")
    if biggest_expense is not None:
        print("\nBiggest single expense:")
        print(
            f"{biggest_expense.get('description', '')} "
            f"({biggest_expense.get('category', '')}) - "
            f"{biggest_amount:.2f} on {biggest_expense.get('date', '')}"
        )


def main():
    """Display the main menu until the user chooses to quit."""
    create_csv_file()
    while True:
        print("\n========== PERSONAL EXPENSE TRACKER ==========")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Filter expenses")
        print("4. Expense summary")
        print("5. Quit")
        choice = input("Choose an option (1-5): ").strip()
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_all_expenses()
        elif choice == "3":
            filter_expenses()
        elif choice == "4":
            show_summary()
        elif choice == "5":
            print("Your expenses are saved. Goodbye!")
            break
        else:
            print("Invalid choice. Please select an option from 1 to 5.")


if __name__ == "__main__":
    main()
