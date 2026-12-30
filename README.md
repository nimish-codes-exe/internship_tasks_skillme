# Python Expense Tracker

A beginner-friendly command-line expense tracking application built using Python. It reads expense records from a CSV file, calculates total spending, groups expenses by category, and identifies the biggest expense.

## Features

- **Load Expenses:** Read expense records from a CSV file using Python's built-in CSV module.
- **View All Expenses:** Display expense records in neatly formatted terminal columns.
- **Total Spending:** Calculate the total amount spent.
- **Category-wise Analysis:** Group expenses by category and calculate individual totals.
- **Biggest Expense:** Identify and display the largest individual expense.
- **Interactive Menu:** Navigate through features using a simple terminal-based menu.

## Technologies Used

- Python 3
- CSV Module
- Dictionaries
- Lists and Loops
- Functions
- File Handling
- String Formatting

## Project Structure

```text
expense-tracker/
│
├── main.py
├── README.md
│
└── data/
    └── expenses.csv
```

## CSV Dataset Format

The application reads expense records from `data/expenses.csv`.

Required columns:

```csv
date,category,description,amount
2026-12-01,Food,Lunch,150
2026-12-02,Transport,Auto fare,80
2026-12-03,Shopping,Notebook,120
```

## Installation and Setup

**1. Clone the repository**

```bash
git clone YOUR_REPOSITORY_URL
```

**2. Navigate to the project directory**

```bash
cd expense-tracker
```

**3. Run the application**

```bash
python main.py
```

No external Python packages are required.

## Available Menu Options

1. Show all expenses
2. Show total spending
3. Show category-wise totals
4. Show biggest expense
5. Quit

## Learning Objectives

This project was developed to practise fundamental Python programming concepts, including:

- Reading and processing CSV files.
- Writing reusable functions.
- Working with lists and dictionaries.
- Implementing loops and conditional statements.
- Performing basic financial calculations.
- Building interactive command-line applications.

## Future Improvements

- Add new expenses through the terminal.
- Search and filter expenses by category.
- Calculate average and minimum expenses.
- Add monthly expense reports.
- Introduce data visualisation.

## Author

**Nilesh Kumar Mishra**

B.Tech Computer Science and Engineering



*Built as a foundational Python project to strengthen programming, file handling, and data processing skills.*
