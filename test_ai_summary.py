from utils.ai_summary import generate_ai_summary

summary = generate_ai_summary(
    customer_id="C001",
    risk_score=85,
    risk_level="High",
    reasons=[
        "High-value transaction",
        "Cross-border transaction",
        "High severity alert",
        "Late-night transaction"
    ]
)

print(summary)