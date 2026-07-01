import sqlite3

conn = sqlite3.connect("compliance.db")
cursor = conn.cursor()

REGULATORY_KEYWORDS = {
    "AML": "High",
    "KYC": "Medium",
    "Fraud": "High",
    "Sanction": "Critical",
    "Money Laundering": "Critical",
    "Cybersecurity": "Medium",
    "Data Privacy": "Medium"
}


class RegulatoryAgent:

    def analyze_update(self, update):

        title = update["title"]

        category = "General"
        priority = "Low"

        for keyword, risk_level in REGULATORY_KEYWORDS.items():

            if keyword.lower() in title.lower():
                category = keyword
                priority = risk_level
                break

        return {
            "title": title,
            "category": category,
            "priority": priority
        }


# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS regulations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    category TEXT,
    priority TEXT
)
""")


# Sample data
updates = [
    {"title": "New AML Reporting Requirements"},
    {"title": "Updated KYC Verification Rules"},
    {"title": "Cybersecurity Risk Management Framework"},
    {"title": "Money Laundering Prevention Circular"},
    {"title": "Data Privacy Compliance Update"}
]


agent = RegulatoryAgent()

for update in updates:

    result = agent.analyze_update(update)

    print(result)

    cursor.execute("""
    INSERT INTO regulations
    (title, category, priority)
    VALUES (?, ?, ?)
    """,
    (
        result["title"],
        result["category"],
        result["priority"]
    ))


conn.commit()
conn.close()

print("\nAll regulatory updates saved successfully!")