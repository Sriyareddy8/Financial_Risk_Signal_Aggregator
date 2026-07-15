import pandas as pd

# --------------------------------------------------
# Configurable Risk Weights
# --------------------------------------------------

RISK_WEIGHTS = {
    "high_amount": 40,
    "medium_amount": 15,
    "foreign_country": 20,
    "high_alert": 40,
    "medium_alert": 20,
    "low_alert": 5,
    "night_transaction": 10,
    "suspicious_note": 20
}


# --------------------------------------------------
# Transaction Risk
# --------------------------------------------------

def get_transaction_score(transaction):

    score = 0
    reasons = []

    # Amount
    if transaction["Amount"] > 500000:
        score += RISK_WEIGHTS["high_amount"]
        reasons.append("High-value transaction (> ₹5,00,000)")

    elif transaction["Amount"] >= 50000:
        score += RISK_WEIGHTS["medium_amount"]
        reasons.append("Medium-value transaction")

    # Country
    if transaction["Country"] in ["Nigeria", "UAE"]:
        score += RISK_WEIGHTS["foreign_country"]
        reasons.append(f"Cross-border transaction ({transaction['Country']})")

    # Time
    hour = int(transaction["Time"].split(":")[0])

    if 0 <= hour <= 5:
        score += RISK_WEIGHTS["night_transaction"]
        reasons.append("Late-night transaction")

    return score, reasons


# --------------------------------------------------
# Alert Risk
# --------------------------------------------------

def get_alert_score(alert):

    score = 0
    reasons = []

    if alert is None:
        return score, reasons

    severity = alert["Severity"]

    if severity == "High":
        score += RISK_WEIGHTS["high_alert"]

    elif severity == "Medium":
        score += RISK_WEIGHTS["medium_alert"]

    else:
        score += RISK_WEIGHTS["low_alert"]

    reasons.append(
        f"{severity} severity alert ({alert['Alert']})"
    )

    return score, reasons


# --------------------------------------------------
# Customer Note Risk
# --------------------------------------------------

def get_note_score(note):

    score = 0
    reasons = []

    if note is None:
        return score, reasons

    text = note["Note"].lower()

    keywords = [
        "aml",
        "pep",
        "sanctions",
        "compliance",
        "investigation"
    ]

    for keyword in keywords:

        if keyword in text:

            score += RISK_WEIGHTS["suspicious_note"]

            reasons.append(
                f"Customer note contains '{keyword.upper()}'"
            )

    return score, reasons


# --------------------------------------------------
# Risk Classification
# --------------------------------------------------

def classify_risk(score):

    if score >= 70:
        return "High"

    elif score >= 30:
        return "Medium"

    else:
        return "Low"


# --------------------------------------------------
# Main Risk Engine
# --------------------------------------------------

def calculate_risk(transaction, alert=None, note=None):

    transaction_score, transaction_reasons = \
        get_transaction_score(transaction)

    alert_score, alert_reasons = \
        get_alert_score(alert)

    note_score, note_reasons = \
        get_note_score(note)

    final_score = (
        transaction_score
        + alert_score
        + note_score
    )

    risk_level = classify_risk(final_score)

    all_reasons = (
        transaction_reasons
        + alert_reasons
        + note_reasons
    )

    return {
        "RiskScore": final_score,
        "RiskLevel": risk_level,
        "Reasons": all_reasons
    }