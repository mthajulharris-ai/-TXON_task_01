"""
TXON Internship - Week 02
Personal Expense Tracker with JSON Storage

Run: python main.py
"""

import csv
import json
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "expenses.json"
CSV_FILE = Path(__file__).resolve().parent / "expenses_export.csv"


def load_expenses():
    """Load saved expenses from JSON. Create an empty list on first run."""
    if not DATA_FILE.exists():
        return []

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, list):
            raise ValueError("The JSON file must contain a list of expenses.")
        return data
    except (json.JSONDecodeError, OSError, ValueError) as error:
        print(f"\nCould not load expense data: {error}")
        print("Please check expenses.json before continuing.")
        return []


def save_expenses(expenses):
    """Save all expenses to JSON automatically."""
    try:
        temporary_file = DATA_FILE.with_suffix(".tmp")
        with temporary_file.open("w", encoding="utf-8") as file:
            json.dump(expenses, file, indent=4, ensure_ascii=False)
        temporary_file.replace(DATA_FILE)
        return True
    except OSError as error:
        print(f"Error saving expenses: {error}")
        return False


def get_amount():
    while True:
        raw_amount = input("Enter amount : ").strip()
        try:
            amount = Decimal(raw_amount)
            if not amount.is_finite() or amount <= 0:
                print("Amount must be a positive number.")
                continue
            return str(amount.quantize(Decimal("0.01")))
        except InvalidOperation:
            print("Please enter a valid amount.")


def get_date():
    while True:
        raw_date = input(
            f"Enter date (YYYY-MM-DD) or press Enter for today [{date.today()}]: "
        ).strip()
        if not raw_date:
            return date.today().isoformat()
        try:
            return datetime.strptime(raw_date, "%Y-%m-%d").date().isoformat()
        except ValueError:
            print("Invalid date. Use YYYY-MM-DD, for example 2026-12-13.")


def add_expense(expenses):
    print("\n--- ADD NEW EXPENSE ---")
    amount = get_amount()

    while True:
        category = input("Enter category (Food, Travel, Shopping, etc.): ").strip()
        if category:
            break
        print("Category cannot be empty.")

    expense_date = get_date()

    while True:
        description = input("Enter short description: ").strip()
        if description:
            break
        print("Description cannot be empty.")

    expense = {
        "id": (max((item.get("id", 0) for item in expenses), default=0) + 1),
        "amount": amount,
        "category": category.title(),
        "date": expense_date,
        "description": description,
    }

    expenses.append(expense)
    if save_expenses(expenses):
        print("\nExpense added and saved successfully!")


def display_expenses(expenses):
    print("\n--- ALL EXPENSES ---")
    if not expenses:
        print("No expenses found.")
        return

    print(f"{'ID':<5}{'DATE':<13}{'CATEGORY':<18}{'AMOUNT':>12}  DESCRIPTION")
    print("-" * 75)
    for item in sorted(expenses, key=lambda record: (record.get("date", ""), record.get("id", 0))):
        print(
            f"{item.get('id', ''):<5}"
            f"{item.get('date', ''):<13}"
            f"{item.get('category', '')[:17]:<18}"
            f"{Decimal(str(item.get('amount', '0'))):>12.2f}  "
            f"{item.get('description', '')}"
        )


def show_summary(expenses):
    print("\n--- SPENDING SUMMARY ---")
    if not expenses:
        print("No expenses available to summarize.")
        return

    total = sum((Decimal(str(item["amount"])) for item in expenses), Decimal("0"))
    category_totals = {}
    for item in expenses:
        category = item.get("category", "Uncategorized")
        category_totals[category] = (
            category_totals.get(category, Decimal("0"))
            + Decimal(str(item["amount"]))
        )

    print(f"Total expenses: {total:.2f}")
    print(f"Number of records: {len(expenses)}")
    print("\nCategory-wise breakdown:")
    print("-" * 35)
    for category, amount in sorted(category_totals.items()):
        print(f"{category:<22} {amount:>10.2f}")


def filter_by_category(expenses):
    print("\n--- FILTER BY CATEGORY ---")
    if not expenses:
        print("No expenses available.")
        return

    category = input("Enter category to search: ").strip().casefold()
    if not category:
        print("Category cannot be empty.")
        return

    matches = [
        item for item in expenses
        if category in item.get("category", "").casefold()
    ]

    if matches:
        display_expenses(matches)
        total = sum((Decimal(str(item["amount"])) for item in matches), Decimal("0"))
        print(f"\nFiltered total: {total:.2f}")
    else:
        print("No expenses found for that category.")


def export_to_csv(expenses):
    """Export saved records to a CSV file that can be opened in spreadsheet apps."""
    if not expenses:
        print("\nThere are no expenses to export.")
        return

    fieldnames = ["id", "amount", "category", "date", "description"]
    try:
        with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(expenses)
        print(f"\nCSV export completed: {CSV_FILE.name}")
    except OSError as error:
        print(f"Could not export CSV: {error}")


def show_menu():
    print("\n" + "=" * 42)
    print("       PERSONAL EXPENSE TRACKER")
    print("=" * 42)
    print("1. Add a new expense")
    print("2. View all expenses")
    print("3. View spending summary")
    print("4. Search/filter by category")
    print("5. Export expenses to CSV")
    print("6. Exit")
    print("=" * 42)


def main():
    expenses = load_expenses()
    print("Welcome to your Personal Expense Tracker!")
    print(f"Loaded {len(expenses)} saved expense(s).")

    while True:
        show_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            display_expenses(expenses)
        elif choice == "3":
            show_summary(expenses)
        elif choice == "4":
            filter_by_category(expenses)
        elif choice == "5":
            export_to_csv(expenses)
        elif choice == "6":
            print("\nThank you for using Personal Expense Tracker. Goodbye!")
            break
        else:
            print("\nInvalid choice. Please select a number from 1 to 6.")


if __name__ == "__main__":
    main()
