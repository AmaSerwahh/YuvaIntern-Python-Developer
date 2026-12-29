# PennyWise — Personal Expense Tracker

PennyWise is a simple personal finance web application built with Flask and PostgreSQL. It helps a user record income and expenses and view a running financial summary in Ghana cedis (GH₵).

## MVP features
- Dashboard showing total income, total expenses and balance.
- Add, view, edit and delete transactions.
- Transaction categories and dates.
- Input validation for transaction type, amount and date.
- Responsive dark-themed interface.

## Technology
Python, Flask, Flask-SQLAlchemy, PostgreSQL, SQLAlchemy, HTML, CSS and Jinja templates.

## Project structure
- `app.py`: application setup and routes.
- `models.py`: transaction database model.
- `templates/`: Jinja HTML templates.
- `static/css/style.css`: application styling.

## Business rule
Balance = total income − total expenses.

Amounts are stored as `NUMERIC(12,2)` in PostgreSQL and handled with Python `Decimal` to avoid common floating-point rounding issues.
