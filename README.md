# Personal Finance Manager

A personal finance management application built with Python and Django.

The goal of this project is to help users manage their income, financial accounts, and personal financial activities through a structured and extensible system.

This project is being developed with a multi-user architecture and is intended to grow into a complete personal finance management platform.

## Current Features

### Account Management

- Create and manage financial accounts.
- Support multiple account types:
  - Bank
  - Cash
  - Savings
- Support multiple currencies:
  - USD
  - EUR
  - AZN
  - IRR
- Activate or deactivate accounts.
- Each user can have unique account names.

### Income Source Management

- Create and manage income sources.
- Examples: Workshop, Programming, Freelancing.
- Each user can create their own income sources.
- Income source names must be unique per user.
- Activate or deactivate income sources.

### Income Management

- Record income transactions.
- Connect each income record to an account and an income source.
- Store transaction amounts using DecimalField.
- Record the actual income date and time.
- Add optional descriptions.

## Tech Stack

- Python
- Django
- Django REST Framework
- SQLite (Development Database)
- Git & GitHub

## Project Structure

```text
personal_finance_manager/
│
├── config/
│
├── users/
│
├── finance/
│   ├── models.py
│   ├── admin.py
│   └── migrations/
│
├── manage.py
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the Repository

```bash
git clone git@github.com:ArsisNoori/personal-finance-manager.git
cd personal-finance-manager
```

### 2. Create a Virtual Environment

```bash
python3 -m venv venv
```

### 3. Activate the Virtual Environment

On Linux:

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install django djangorestframework
```

### 5. Apply Migrations

```bash
python manage.py migrate
```

### 6. Create a Superuser

```bash
python manage.py createsuperuser
```

### 7. Run the Development Server

```bash
python manage.py runserver
```

Open the following address in your browser:

```text
http://127.0.0.1:8000/admin/
```

## Project Roadmap

Planned features:

- [ ] Complete income management API.
- [ ] Expense management.
- [ ] Financial transfers between accounts.
- [ ] Transaction history and account balances.
- [ ] Budget management.
- [ ] Savings goals.
- [ ] Financial reports and analytics.
- [ ] JWT authentication and authorization.
- [ ] PostgreSQL integration.
- [ ] Automated testing.
- [ ] Docker support.
- [ ] Deployment.

## Development Status

This project is actively under development.

New features, improvements, and architectural decisions will be added gradually.

## Author

**Arsis Noori**

GitHub: [ArsisNoori](https://github.com/ArsisNoori)
