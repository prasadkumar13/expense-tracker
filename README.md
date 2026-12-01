# Daily Expense Tracker CLI

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)

A simple **Python command-line tool** to record daily expenses, view them in a clean aligned table, and check spending totals by category. Data persists in a CSV file — no database, no dependencies, just Python's standard library.

Part of my daily mini-project streak (Day 4) — small, finished, working projects, shipped the same day.

## ✨ Features

- **Add expenses** — amount, category, and a short note, stamped with today's date automatically
- **View all** — every expense in a clean, aligned table
- **Totals by category** — per-category spending plus a grand total
- **Crash-proof input** — a non-numeric amount gets a friendly error, never a traceback
- **₹ formatting** — all money shown as rupees with 2 decimals (e.g. ₹250.00)

## 🚀 How to Run

```bash
git clone https://github.com/prasadkumar13/expense-tracker.git
cd expense-tracker
python expense_tracker.py
```

Requires Python 3 — nothing to install.

## 📋 Menu Options

| Option | What it does |
| --- | --- |
| 1. Add expense | Enter an amount, pick a category (`food`, `travel`, `shopping`, `bills`, `other`), add a note |
| 2. View all expenses | Prints every row: date \| amount \| category \| note |
| 3. Total by category | Per-category totals + grand total |
| 4. Exit | Closes the program |

## 💾 How Data Is Stored

Expenses live in `expenses.csv` in the same folder (created automatically on first run):

```csv
date,amount,category,note
2026-12-01,250.00,food,lunch
```

The script uses the `csv` module for reading/writing and `datetime` for dates — the same read → modify → save pattern real apps use, in its simplest form.

## 📁 Project Structure

```
├── expense_tracker.py   # Menu program (add_expense, view_expenses, show_totals, main)
└── expenses.csv         # Your data — starts empty, grows as you add
```

## 👨‍💻 Author

**Prasad Kumar Pradhan** — CSE (AI & ML) undergraduate at GITA Autonomous College, Bhubaneswar.

- GitHub: [@prasadkumar13](https://github.com/prasadkumar13)
- LinkedIn: [prasad-kumar](https://www.linkedin.com/in/prasad-kumar-b47bb7378)
