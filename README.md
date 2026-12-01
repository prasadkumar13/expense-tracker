# Daily Expense Tracker CLI

A simple Python command-line tool to record daily expenses, view them in an aligned table, and check spending totals by category.

## How to Run

```bash
python expense_tracker.py
```

## Menu Options

1. **Add expense** — Enter an amount, pick a category (`food`, `travel`, `shopping`, `bills`, `other`), and add a short note. Saved with today's date.
2. **View all expenses** — Displays all recorded expenses in an aligned `date | amount | category | note` table.
3. **Total by category** — Shows the total spent per category along with the grand total.

## Data Storage

Expenses are stored locally in `expenses.csv` using Python's built-in `csv` module (`date,amount,category,note`).
