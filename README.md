# 🚀 Compliance Monitoring System (Multi-Agent AI)

A **Multi-Agent AI Compliance Monitoring System** developed using **Python**, **SQLite**, **spaCy**, **Pandas**, **Matplotlib**, and **Streamlit**.

The system automates compliance monitoring by analyzing transactions, scanning communications, tracking regulatory updates, generating audit reports, and displaying analytics through an interactive dashboard.

---

## 📌 Project Overview

Organizations handle thousands of financial transactions and communications every day. Manual compliance monitoring is slow and error-prone.

This project demonstrates how a **multi-agent architecture** can automate compliance monitoring using specialized agents working together.

---

# ✨ Features

✅ Transaction Monitoring Agent

* Detects large transactions
* Detects high-risk countries
* Calculates risk scores
* Generates compliance alerts

---

✅ Communication Scanner Agent

* NLP-based text analysis using spaCy
* Detects suspicious keywords
* Calculates communication risk
* Flags risky communications

---

✅ Regulatory Update Tracker

* AML Monitoring
* KYC Monitoring
* Fraud Detection
* Cybersecurity Updates
* Data Privacy Monitoring
* Priority Classification

---

✅ Report Generator Agent

* Reads compliance database
* Generates audit-ready reports
* Exports compliance summary

---

✅ Analytics Dashboard

* Streamlit Dashboard
* Category Distribution
* Priority Distribution
* Compliance KPIs
* Interactive Tables

---

✅ Automated Testing

* Transaction Agent Testing
* Communication Agent Testing
* Regulatory Agent Testing
* 100% Automated Validation

---

# 🏗️ System Architecture

```
                        User
                          │
                          ▼
                Streamlit Dashboard
                          │
                          ▼
                Analytics Engine
                          │
                          ▼
                   SQLite Database
                          │
 ┌────────────────────────┼────────────────────────┐
 │                        │                        │
 ▼                        ▼                        ▼
Transaction Agent   Communication Agent   Regulatory Agent
                          │
                          ▼
              Report Generator Agent
                          │
                          ▼
               Compliance Report (.txt)
```

---

# 📂 Project Structure

```
Compliance-Monitoring-System/

agents/
│
├── transaction_agent.py
├── communication_agent.py
├── regulatory_agent.py
├── report_generator.py

dashboard/
│
└── app.py

tests/
│
└── test_validation.py

docs/
│
├── architecture.md
├── project_report.md
└── testing_report.md

analytics.py

compliance.db

compliance_report.txt

requirements.txt

README.md
```

---

# 🛠️ Technologies Used

* Python
* SQLite
* spaCy
* Streamlit
* Pandas
* Matplotlib
* NumPy
* Pytest

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/Compliance-Monitoring-System.git
```

```bash
cd Compliance-Monitoring-System
```

---

## Create Virtual Environment

Windows

```bash
python -m venv .venv
```

Activate

```bash
.venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Run the Project

### Transaction Agent

```bash
python agents/transaction_agent.py
```

### Communication Agent

```bash
python agents/communication_agent.py
```

### Regulatory Agent

```bash
python agents/regulatory_agent.py
```

### Analytics

```bash
python analytics.py
```

### Report Generator

```bash
python agents/report_generator.py
```

### Dashboard

```bash
streamlit run dashboard/app.py
```

### Automated Testing

```bash
python tests/test_validation.py
```

---

# 🧪 Testing Summary

| Module              | Status |
| ------------------- | ------ |
| Transaction Agent   | ✅ PASS |
| Communication Agent | ✅ PASS |
| Regulatory Agent    | ✅ PASS |
| Report Generator    | ✅ PASS |

Success Rate: **100%**

---

# 📊 Dashboard Features

* Total Regulatory Updates
* High Priority Updates
* Critical Priority Updates
* Category Distribution Chart
* Priority Distribution Chart
* Regulatory Updates Table

---

# 📸 Screenshots

Add screenshots in the `screenshots` folder.

Example:

```
screenshots/

dashboard.png

analytics.png

report.png
```

---

# 🔮 Future Improvements

* Live Banking Transaction APIs
* Real-Time Regulatory APIs
* Email Monitoring
* Cloud Deployment
* Machine Learning Fraud Detection
* PDF Report Generation
* Authentication & Authorization
* Coordinator Agent

---

# 👨‍💻 Author

**Sohail Qamar**

B.Tech CSE (AI & ML)

Frontend & Python Developer

---

# 📄 License

This project is developed for educational and learning purposes.
