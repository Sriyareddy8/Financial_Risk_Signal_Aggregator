from utils.data_loader import load_all_data

transactions, alerts, notes = load_all_data()

print("\nTransactions")
print(transactions.head())

print("\nAlerts")
print(alerts.head())

print("\nCustomer Notes")
print(notes.head())