import json
import os
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

DATA_FILE = "data.json"


def load_data():
    """Load trade records from JSON file if it exists."""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []
    return []


def save_data(data):
    """Save trade records to JSON file in human-readable format."""
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


@app.route("/")
def home():
    return """
    <h1>Congressional Trade Disclosure Analysis Tool</h1>
    <p>Assignment 8 is running successfully.</p>
    <p><a href="/add">Add a New Trade</a></p>
    """


@app.route("/add", methods=["GET", "POST"])
def add_trade():
    if request.method == "POST":
        trade = {
            "representative": request.form.get("representative", "").strip(),
            "trade_date": request.form.get("trade_date", "").strip(),
            "disclosure_date": request.form.get("disclosure_date", "").strip(),
            "ticker": request.form.get("ticker", "").strip(),
            "asset_type": request.form.get("asset_type", "").strip(),
            "transaction_type": request.form.get("transaction_type", "").strip(),
            "amount_min": request.form.get("amount_min", "").strip(),
            "amount_max": request.form.get("amount_max", "").strip(),
            "source": request.form.get("source", "").strip(),
        }

        trades = load_data()
        trades.append(trade)
        save_data(trades)

        return redirect(url_for("home"))

    return render_template("add_trade.html")


if __name__ == "__main__":
    app.run(debug=True)