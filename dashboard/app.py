import streamlit as st
import sqlite3
import pandas as pd

st.title("Compliance Monitoring Dashboard")

# Connect Database
conn = sqlite3.connect("compliance.db")

df = pd.read_sql_query(
    "SELECT * FROM regulations",
    conn
)

# Dashboard Metrics
total_updates = len(df)

high_priority = len(
    df[df["priority"] == "High"]
)

critical_priority = len(
    df[df["priority"] == "Critical"]
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Updates",
        total_updates
    )

with col2:
    st.metric(
        "High Priority",
        high_priority
    )

with col3:
    st.metric(
        "Critical Priority",
        critical_priority
    )

# Category Chart
st.subheader(
    "Category Distribution"
)

st.bar_chart(
    df["category"].value_counts()
)
# Priority Chart
st.subheader(
    "Priority Distribution"
)

st.bar_chart(
    df["priority"].value_counts()
)
# Show Table
st.subheader(
    "Regulatory Updates"
)

st.dataframe(df)

conn.close()