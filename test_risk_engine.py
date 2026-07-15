from utils.data_loader import load_all_data
from utils.risk_engine import calculate_risk

transactions, alerts, notes = load_all_data()

transaction = transactions.iloc[0]

customer_id = transaction["CustomerID"]

alert = alerts[alerts["CustomerID"] == customer_id]

note = notes[notes["CustomerID"] == customer_id]

alert = alert.iloc[0] if not alert.empty else None
note = note.iloc[0] if not note.empty else None

result = calculate_risk(transaction, alert, note)

print(result)