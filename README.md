
# Local Microfinance Demo Application

## Project Description

This is a local Flask-based microfinance demo
application created for educational security testing.

It includes:
- User registration
- User login
- Borrower listing
- Borrower profile viewing
- Sample borrower JSON data

## Technology Stack

- Python 3
- Flask
- Virtual Environment
- JSON
- Git

## Environment Setup

Clone or download the project.

Navigate to the project directory:

```bash
cd microfinance-lab
```

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate the environment:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run Application

Start the application:

```bash
python3 app.py
```

Open browser:

http://127.0.0.1:5000

## Application Routes

- / - Home
- /register - Registration
- /login - Login
- /borrowers - Borrower list
- /borrower/1 - Borrower profile example
- /logout - Logout

## Sample Data

The data/borrowers.json file contains
10 fictional borrower records.

## Security Testing Environment

This application is intended for local
educational security testing only.

Testing is restricted to the authorized
local lab environment.

## Disclaimer

This is a demonstration application.
It does not process real financial data
or perform actual financial transactions.
