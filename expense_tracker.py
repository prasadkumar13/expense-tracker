import csv
import os
import sys
from datetime import date

# Ensure ₹ symbol prints cleanly on Windows terminals
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# Save expenses.csv in the same folder as this script
DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "expenses.csv")
HEADERS = ["date", "amount", "category", "note"]
CATEGORIES = ["food", "travel", "shopping", "bills", "other"]


def ensure_data_file():
    """Create expenses.csv with headers if it does not exist yet."""
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(HEADERS)


def read_expenses():
    """Return all expense rows from expenses.csv as a list of dicts."""
    ensure_data_file()
    with open(DATA_FILE, mode="r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)


def add_expense():
    """Prompt for amount, category, and note, then save with today's date."""
    amount_input = input("Enter amount (₹): ").strip()
    try:
        amount = float(amount_input)
        if amount <= 0:
            print("Amount must be greater than 0. Returning to menu.")
            return
    except ValueError:
        print("Invalid amount. Please enter a valid number.")
        return

    print(f"Categories: {', '.join(CATEGORIES)}")
    category = input("Enter category: ").strip().lower()
    if category not in CATEGORIES:
        print("Unknown category — saving under 'other'.")
        category = "other"

    note = input("Enter short note: ").strip()
    today = date.today().isoformat()

    ensure_data_file()
    with open(DATA_FILE, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([today, f"{amount:.2f}", category, note])

    print(f"Added: ₹{amount:.2f} [{category}] - {note} ({today})")


def view_expenses():
    """Print every expense row in an aligned table."""
    rows = read_expenses()
    if not rows:
        print("No expenses recorded yet.")
        return

    print(f"\n{'date':<12} | {'amount':>10} | {'category':<10} | note")
    print("-" * 55)
    for row in rows:
        amount = float(row["amount"])
        print(
            f"{row['date']:<12} | {f'₹{amount:.2f}':>10} | {row['category']:<10} | {row['note']}"
        )


def show_totals():
    """Print total spending per category and the grand total."""
    rows = read_expenses()
    if not rows:
        print("No expenses recorded yet.")
        return

    totals = {}
    grand_total = 0.0
    for row in rows:
        cat = row["category"]
        amt = float(row["amount"])
        totals[cat] = totals.get(cat, 0.0) + amt
        grand_total += amt

    print("\nTotal by category:")
    print("-" * 28)
    for cat, total in totals.items():
        print(f"{cat:<12} : ₹{total:.2f}")
    print("-" * 28)
    print(f"{'Grand Total':<12} : ₹{grand_total:.2f}")


def main():
    """Run the main terminal menu loop."""
    ensure_data_file()
    while True:
        print("\n=== Daily Expense Tracker ===")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Total by category")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_totals()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
