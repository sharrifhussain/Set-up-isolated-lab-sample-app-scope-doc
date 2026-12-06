
import json
import os
from pathlib import Path

from flask import (
    Flask, request, redirect, url_for,
    session, render_template_string
)
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

# Demo-only secret. Replace for any real deployment.
app.secret_key = os.environ.get(
    "FLASK_SECRET_KEY", "local-lab-demo-secret-change-me"
)

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
BORROWERS_FILE = DATA_DIR / "borrowers.json"
USERS_FILE = DATA_DIR / "users.json"

DATA_DIR.mkdir(exist_ok=True)

if not USERS_FILE.exists():
    USERS_FILE.write_text("{}", encoding="utf-8")


def load_json(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def save_users(users):
    with open(USERS_FILE, "w", encoding="utf-8") as file:
        json.dump(users, file, indent=4)


@app.route("/")
def home():
    return """
    <h1>Microfinance Demo Application</h1>
    <p>Local security testing lab</p>
    <a href="/register">Register</a> |
    <a href="/login">Login</a>
    """


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if not username or len(username) > 50 or len(password) < 8:
            return "Enter a valid username and password (8+ characters)."

        users = load_json(USERS_FILE)

        if username in users:
            return "Username already exists."

        users[username] = generate_password_hash(password)
        save_users(users)

        return redirect(url_for("login"))

    return """
    <h2>User Registration</h2>
    <form method="POST">
        Username: <input name="username" required><br><br>
        Password: <input name="password" type="password" required><br><br>
        <button type="submit">Register</button>
    </form>
    <a href="/">Home</a>
    """


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        users = load_json(USERS_FILE)

        if username in users and check_password_hash(
            users[username], password
        ):
            session["username"] = username
            return redirect(url_for("borrowers"))

        return "Invalid username or password."

    return """
    <h2>User Login</h2>
    <form method="POST">
        Username: <input name="username" required><br><br>
        Password: <input name="password" type="password" required><br><br>
        <button type="submit">Login</button>
    </form>
    <a href="/">Home</a>
    """


@app.route("/borrowers")
def borrowers():
    if "username" not in session:
        return redirect(url_for("login"))

    records = load_json(BORROWERS_FILE)

    links = "".join(
        f'<li><a href="/borrower/{b["borrower_id"]}">'
        f'{b["name"]}</a></li>'
        for b in records
    )

    return f"""
    <h2>Borrower List</h2>
    <p>Welcome, {session["username"]}!</p>
    <ul>{links}</ul>
    <a href="/logout">Logout</a>
    """


@app.route("/borrower/<int:borrower_id>")
def borrower_profile(borrower_id):
    if "username" not in session:
        return redirect(url_for("login"))

    records = load_json(BORROWERS_FILE)

    borrower = next(
        (b for b in records if b["borrower_id"] == borrower_id),
        None
    )

    if borrower is None:
        return "Borrower not found.", 404

    return render_template_string("""
        <h2>Borrower Profile</h2>
        <p>ID: {{ borrower.borrower_id }}</p>
        <p>Name: {{ borrower.name }}</p>
        <p>Loan Amount: Rs. {{ borrower.loan_amount }}</p>
        <p>Status: {{ borrower.status }}</p>
        <a href="/borrowers">Back to borrowers</a>
    """, borrower=borrower)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
