# 💰 Financial Risk Signal Aggregator

## Overview

Financial Risk Signal Aggregator is an AI-powered Proof of Concept (POC) application that aggregates financial risk signals from multiple data sources, calculates a customer risk score using predefined business rules, and generates an AI-powered compliance summary using Google's Gemini LLM.

The application provides an interactive Streamlit dashboard for compliance analysts to review customer risk profiles and download detailed risk assessment reports.

---

## Features

- Generate synthetic financial datasets
- Load transactions, alerts, and customer notes
- Rule-based financial risk scoring
- AI-generated compliance summary using Gemini
- Interactive Streamlit dashboard
- Download customer risk reports
- Modular project structure

---

## Project Structure

Financial_Risk_Signal_Aggregator/

├── app.py

├── generate_dataset.py

├── requirements.txt

├── README.md

├── .env

├── data/

│ ├── transactions.csv

│ ├── alerts.json

│ └── customer_notes.txt

├── output/

├── utils/

│ ├── data_loader.py

│ ├── risk_engine.py

│ ├── ai_summary.py

│ └── report_generator.py

├── test_loader.py

├── test_risk_engine.py

└── test_ai_summary.py

---

## Technologies Used

- Python
- Streamlit
- Pandas
- Google Gemini API
- Faker
- JSON
- CSV

---

## Risk Scoring Rules

| Condition | Score |
|-----------|------:|
| High-value transaction | +30 |
| Cross-border transaction | +20 |
| High severity alert | +25 |
| Medium severity alert | +15 |
| Late-night transaction | +10 |

### Risk Levels

- Low : 0–29
- Medium : 30–59
- High : 60+

---

## Installation

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment:

### macOS / Linux

```bash
source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Configure Gemini API

Create a `.env` file:

```text
GEMINI_API_KEY=YOUR_API_KEY
```

---

## Generate Dataset

```bash
python generate_dataset.py
```

---

## Run the Application

```bash
streamlit run app.py
```

---

## Output

The application provides:

- Dashboard showing customer metrics
- Customer-wise risk assessment
- AI-generated compliance summary
- Downloadable risk report

---

## Future Enhancements

- Database integration
- Real-time transaction monitoring
- Machine Learning-based risk prediction
- Fraud detection models
- User authentication

---

## Author

Sriya Reddy Mandadi

Proof of Concept Assignment 