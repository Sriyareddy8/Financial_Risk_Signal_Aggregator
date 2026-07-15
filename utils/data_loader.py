import pandas as pd
import json


def load_transactions(file_path="data/transactions.csv"):
    """
    Load transaction data from CSV.
    """
    return pd.read_csv(file_path)


def load_alerts(file_path="data/alerts.json"):
    """
    Load alert data from JSON.
    """
    with open(file_path, "r") as file:
        alerts = json.load(file)

    return pd.DataFrame(alerts)


def load_customer_notes(file_path="data/customer_notes.txt"):
    """
    Load customer notes from TXT file.
    Returns a DataFrame.
    """

    notes = []

    with open(file_path, "r") as file:
        content = file.read().strip()

    customers = content.split("\n\n")

    for customer in customers:

        lines = customer.split("\n")

        if len(lines) >= 3:

            customer_id = lines[0].replace("Customer ID: ", "").strip()

            customer_name = lines[1].replace("Customer Name: ", "").strip()

            note = lines[2].replace("Note: ", "").strip()

            notes.append(
                {
                    "CustomerID": customer_id,
                    "CustomerName": customer_name,
                    "Note": note
                }
            )

    return pd.DataFrame(notes)


def load_all_data():
    """
    Load all datasets together.
    """

    transactions = load_transactions()

    alerts = load_alerts()

    notes = load_customer_notes()

    return transactions, alerts, notes