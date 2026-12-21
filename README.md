# Python Expense Tracker

A simple Expense Tracker application built using Python and MySQL to record, manage, and monitor daily expenses.

## Features

- Add new expenses
- View all expenses
- Calculate total expenses
- Search expenses by category
- Delete expenses
- Automatically save the current date
- Menu-driven application

## Technologies Used

- Python
- MySQL
- MySQL Connector
- Git and GitHub

## Database Structure

**Database:** `expense_tracker`

**Table:** `expenses`

| Column | Description |
|---|---|
| expense_id | Unique expense ID |
| category | Expense category |
| amount | Expense amount |
| description | Expense details |
| expense_date | Date of expense |

## Installation

1. Install Python.
2. Install MySQL.
3. Install MySQL Connector:

```bash
py -m pip install mysql-connector-python
```

4. Create the MySQL database and expenses table.
5. Update your MySQL connection details in the Python file.
6. Run the application:

```bash
py EXPENSES_TRACKER.py.py
```

## Author

Sanjeevini

## Project Purpose

This project was developed to practise Python programming, MySQL database connectivity, SQL queries, and CRUD operations.