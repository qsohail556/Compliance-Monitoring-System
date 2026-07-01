import sqlite3
import pandas as pd

conn = sqlite3.connect("compliance.db")

df = pd.read_sql_query(
    "SELECT * FROM regulations",
    conn
)

print(df)

# Count Categories
category_counts = df["category"].value_counts()

print(category_counts)

# Count Priorities
priority_counts = df["priority"].value_counts()

print(priority_counts)

# Create First Chart

import matplotlib.pyplot as plt

category_counts.plot(
    kind="bar"
)

plt.title("Regulatory Updates by Category")

plt.show()

# Create Priority Chart
priority_counts.plot(
    kind="bar"
)
plt.title("Priority Distribution")
plt.show()

# Build Analytics Summary
summary = {
    "total_updates": len(df),
    "high_priority":
        len(df[df["priority"] == "High"]),
    "critical_priority":
        len(df[df["priority"] == "Critical"])
}
print(summary)

# Combine All Agents

transaction_alerts = [
    "Large Transaction",
    "High Risk Country"
]

communication_flags = [
    "delete",
    "audit",
    "confidential"
]

regulatory_updates = 5

# Compliance Score
risk_score = (
    len(transaction_alerts) * 20
    + len(communication_flags) * 10
)

# Risk Classification
if risk_score >= 80:
    status = "Critical"

elif risk_score >= 50:
    status = "High"

else:
    status = "Low"

# === COMPLIANCE ANALYTICS SUMMARY ===
print("\n=== COMPLIANCE ANALYTICS SUMMARY ===")

print(f"Total Updates: {summary['total_updates']}")
print(f"High Priority: {summary['high_priority']}")
print(f"Critical Priority: {summary['critical_priority']}")    

