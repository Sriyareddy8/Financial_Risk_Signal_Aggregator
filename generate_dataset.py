import pandas as pd
import json
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker("en_IN")
random.seed(42)

# -----------------------------
# Configuration
# -----------------------------
NUM_CUSTOMERS = 50
MIN_TRANSACTIONS = 3
MAX_TRANSACTIONS = 7

SAFE_COUNTRIES = ["India", "Singapore", "UK"]
RISK_COUNTRIES = ["Nigeria", "UAE"]

TRANSACTION_TYPES = [
    "UPI Payment",
    "POS Purchase",
    "ATM Withdrawal",
    "Bank Transfer",
    "Wire Transfer"
]

HIGH_ALERTS = [
    "PEP Match",
    "Sanctions Watchlist",
    "AML Investigation"
]

MEDIUM_ALERTS = [
    "Large Cross Border Transfer",
    "Multiple High Value Transactions",
    "Frequent Small Transactions"
]

LOW_ALERTS = [
    "Dormant Account Activated",
    "New Device Login"
]

transactions = []
alerts = []
notes = []

transaction_number = 1

# -----------------------------
# Generate Customers
# -----------------------------
for customer_no in range(1, NUM_CUSTOMERS + 1):

    customer_id = f"C{customer_no:03d}"
    customer_name = fake.name()

    # Risk Category
    probability = random.random()

    if probability < 0.70:
        risk = "Low"

    elif probability < 0.90:
        risk = "Medium"

    else:
        risk = "High"

    # -----------------------------
    # Customer Note
    # -----------------------------

    if risk == "Low":

        note = (
            "Customer performs regular domestic transactions. "
            "Source of funds verified."
        )

        alert = random.choice(LOW_ALERTS)
        severity = "Low"

    elif risk == "Medium":

        note = (
            "Customer recently initiated multiple international "
            "transactions. Monitoring recommended."
        )

        alert = random.choice(MEDIUM_ALERTS)
        severity = "Medium"

    else:

        note = (
            "Customer involved in repeated high-value international "
            "transactions. Compliance review required."
        )

        alert = random.choice(HIGH_ALERTS)
        severity = "High"

    notes.append(
        {
            "CustomerID": customer_id,
            "CustomerName": customer_name,
            "Note": note
        }
    )

    alerts.append(
        {
            "CustomerID": customer_id,
            "Alert": alert,
            "Severity": severity
        }
    )

    # -----------------------------
    # Transactions
    # -----------------------------

    total_transactions = random.randint(
        MIN_TRANSACTIONS,
        MAX_TRANSACTIONS
    )

    for _ in range(total_transactions):

        if risk == "Low":

            amount = random.randint(1000, 50000)
            country = random.choice(SAFE_COUNTRIES)

        elif risk == "Medium":

            amount = random.randint(50000, 300000)
            country = random.choice(
                SAFE_COUNTRIES + RISK_COUNTRIES
            )

        else:

            amount = random.randint(500000, 1000000)
            country = random.choice(RISK_COUNTRIES)

        date = fake.date_between(
            start_date="-30d",
            end_date="today"
        )

        hour = random.randint(0, 23)
        minute = random.randint(0, 59)

        transactions.append(
            {
                "TransactionID": f"T{transaction_number:04d}",
                "CustomerID": customer_id,
                "CustomerName": customer_name,
                "Amount": amount,
                "Country": country,
                "TransactionType": random.choice(
                    TRANSACTION_TYPES
                ),
                "Date": date,
                "Time": f"{hour:02d}:{minute:02d}"
            }
        )

        transaction_number += 1

# -----------------------------
# Save Transactions
# -----------------------------

transactions_df = pd.DataFrame(transactions)

transactions_df.to_csv(
    "data/transactions.csv",
    index=False
)

# -----------------------------
# Save Alerts
# -----------------------------

with open(
    "data/alerts.json",
    "w"
) as f:

    json.dump(
        alerts,
        f,
        indent=4
    )

# -----------------------------
# Save Notes
# -----------------------------

with open(
    "data/customer_notes.txt",
    "w"
) as f:

    for customer in notes:

        f.write(
            f"Customer ID: {customer['CustomerID']}\n"
        )

        f.write(
            f"Customer Name: {customer['CustomerName']}\n"
        )

        f.write(
            f"Note: {customer['Note']}\n\n"
        )

print("====================================")
print("Dataset Generated Successfully")
print("====================================")
print(f"Customers      : {NUM_CUSTOMERS}")
print(f"Transactions   : {len(transactions)}")
print(f"Alerts         : {len(alerts)}")
print(f"Customer Notes : {len(notes)}")
print("====================================")