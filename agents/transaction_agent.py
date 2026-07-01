import os
import sqlite3
# TransactionAgent analyzes financial transactions for potential risks and saves alerts to a database.

# Watchlist of high-risk countries
WATCHLIST = ["North Korea", "Iran"]


class TransactionAgent:

    def analyze(self, transaction):

        alerts = []

        amount = transaction.get("amount", 0)
        country = transaction.get("country", "")

        risk_score = 0

        # Rule 1: Large Transaction
        if amount > 1000000:
            alerts.append("Large Transaction")
            risk_score += 50

        # Rule 2: High-Risk Country
        if country in WATCHLIST:
            alerts.append("High Risk Country")
            risk_score += 40

        # Risk Category Assignment
        if risk_score >= 80:
            risk = "Critical"
        elif risk_score >= 50:
            risk = "High"
        elif risk_score >= 30:
            risk = "Medium"
        else:
            risk = "Low"

        return {
            "alerts": alerts,
            "risk_score": risk_score,
            "risk": risk
        }

DB_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "compliance.db"))

def save_alert(result):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Create table if it doesn't exist
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS alerts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        alert_type TEXT,
        risk_level TEXT,
        risk_score INTEGER
    )
    """)

    # Insert alert into database
    cursor.execute("""
    INSERT INTO alerts
    (alert_type, risk_level, risk_score)
    VALUES (?, ?, ?)
    """,
    (
        ", ".join(result["alerts"]),
        result["risk"],
        result["risk_score"]
    ))

    conn.commit()
    conn.close()


if __name__ == "__main__":

    agent = TransactionAgent()

    transaction = {
        "amount": 1500000,
        "country": "India"
    }

    result = agent.analyze(transaction)

    print("\nTransaction Analysis Result")
    print(result)

    save_alert(result)

    print("\nAlert saved successfully!")