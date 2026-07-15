from utils.risk_engine import calculate_risk
from utils.ai_summary import generate_ai_summary


def generate_report(transaction, alert=None, note=None):
    """
    Generate a complete financial risk report for a customer.
    """

    # Calculate Risk
    risk_result = calculate_risk(transaction, alert, note)

    # Generate AI Summary
    ai_summary = generate_ai_summary(
        customer_id=transaction["CustomerID"],
        risk_score=risk_result["RiskScore"],
        risk_level=risk_result["RiskLevel"],
        reasons=risk_result["Reasons"]
    )

    report = {
        "CustomerID": transaction["CustomerID"],
        "CustomerName": transaction["CustomerName"],
        "TransactionID": transaction["TransactionID"],
        "Amount": transaction["Amount"],
        "Country": transaction["Country"],
        "TransactionType": transaction["TransactionType"],
        "Date": transaction["Date"],
        "Time": transaction["Time"],
        "RiskScore": risk_result["RiskScore"],
        "RiskLevel": risk_result["RiskLevel"],
        "Reasons": risk_result["Reasons"],
        "AISummary": ai_summary
    }

    return report