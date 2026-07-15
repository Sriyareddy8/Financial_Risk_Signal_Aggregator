import streamlit as st

from utils.data_loader import load_all_data
from utils.report_generator import generate_report

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Financial Risk Signal Aggregator",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Financial Risk Signal Aggregator")

st.markdown(
    "Aggregate financial risk signals from multiple sources and generate AI-powered compliance summaries."
)

st.divider()

# --------------------------------------------------
# Load Data
# --------------------------------------------------

transactions, alerts, notes = load_all_data()

# --------------------------------------------------
# Dashboard Statistics
# --------------------------------------------------

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Customers",
        transactions["CustomerID"].nunique()
    )

with col2:
    st.metric(
        "Transactions",
        len(transactions)
    )

with col3:
    st.metric(
        "Alerts",
        len(alerts)
    )

st.divider()

# --------------------------------------------------
# Customer Selection
# --------------------------------------------------

customer_ids = sorted(transactions["CustomerID"].unique())

selected_customer = st.selectbox(
    "Select Customer",
    customer_ids
)

transaction = transactions[
    transactions["CustomerID"] == selected_customer
].iloc[0]

alert = alerts[
    alerts["CustomerID"] == selected_customer
]

note = notes[
    notes["CustomerID"] == selected_customer
]

alert = alert.iloc[0] if not alert.empty else None
note = note.iloc[0] if not note.empty else None

report = generate_report(
    transaction,
    alert,
    note
)

# --------------------------------------------------
# Customer Details
# --------------------------------------------------

st.header("👤 Customer Information")

col1, col2 = st.columns(2)

with col1:
    st.write("**Customer ID:**", report["CustomerID"])
    st.write("**Customer Name:**", report["CustomerName"])
    st.write("**Transaction ID:**", report["TransactionID"])
    st.write("**Transaction Type:**", report["TransactionType"])

with col2:
    st.write("**Amount:** ₹{:,.2f}".format(report["Amount"]))
    st.write("**Country:**", report["Country"])
    st.write("**Date:**", report["Date"])
    st.write("**Time:**", report["Time"])

st.divider()

# --------------------------------------------------
# Risk Assessment
# --------------------------------------------------

st.header("⚠️ Risk Assessment")

metric1, metric2 = st.columns(2)

with metric1:
    st.metric(
        label="Risk Score",
        value=report["RiskScore"]
    )

with metric2:

    risk_level = report["RiskLevel"]

    if risk_level == "High":
        st.error(f"Risk Level: {risk_level}")

    elif risk_level == "Medium":
        st.warning(f"Risk Level: {risk_level}")

    else:
        st.success(f"Risk Level: {risk_level}")

st.subheader("Detected Risk Signals")

if report["Reasons"]:

    for reason in report["Reasons"]:
        st.markdown(f"- {reason}")

else:

    st.success("No significant risk indicators detected.")

st.divider()

# --------------------------------------------------
# AI Summary
# --------------------------------------------------

st.header("🤖 AI Compliance Summary")

st.info(report["AISummary"])

st.divider()

# --------------------------------------------------
# Download Report
# --------------------------------------------------

report_text = f"""
===============================
Financial Risk Assessment Report
===============================

Customer ID      : {report["CustomerID"]}
Customer Name    : {report["CustomerName"]}

Transaction ID   : {report["TransactionID"]}
Amount           : ₹{report["Amount"]:,.2f}
Country          : {report["Country"]}
Transaction Type : {report["TransactionType"]}
Date             : {report["Date"]}
Time             : {report["Time"]}

--------------------------------

Risk Score : {report["RiskScore"]}
Risk Level : {report["RiskLevel"]}

Detected Risk Signals
---------------------

"""

for reason in report["Reasons"]:
    report_text += f"- {reason}\n"

report_text += f"""

--------------------------------

AI Compliance Summary
---------------------

{report["AISummary"]}

===============================
End of Report
===============================
"""

st.download_button(
    label="📥 Download Risk Report",
    data=report_text,
    file_name=f"{report['CustomerID']}_Risk_Report.txt",
    mime="text/plain"
)

st.divider()

# --------------------------------------------------
# Footer
# --------------------------------------------------

st.caption(
    "Financial Risk Signal Aggregator | AI Engineer Proof of Concept"
)