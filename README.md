# Offer Generation & E-Sign Analytics Dashboard

## Overview

The **Offer Generation & E-Sign Analytics Dashboard** is a Streamlit-based recruitment analytics application developed using Python. It analyzes the recruitment lifecycle from approval to employee onboarding by providing interactive visualizations, recruitment KPIs, Time-to-Hire analysis, recruitment funnel insights, offer generation analytics, and a trust layer demonstrating SHA-256 based document verification and tamper detection.

The project uses a real HR recruitment dataset and combines recruitment analytics with document integrity verification to improve transparency in the hiring process.

---

## Features

- Executive Dashboard
- Time-to-Hire Analytics
- Recruitment Funnel Analysis
- Offer Generation Analytics
- Business Unit Region Analytics
- Recruitment Heatmap
- E-Sign Verification Simulation
- SHA-256 Hash Verification
- Tamper-Evidence Demonstration
- Verification Report
- Interactive Data Explorer
- CSV Export
- PDF Report Generation

---

## Tech Stack

- Python
- Streamlit
- Pandas
- Plotly
- ReportLab
- hashlib (SHA-256)

---

## Dataset

This project uses the **HR Recruitment Dataset (2014)**.

The dataset contains recruitment records from **January 2014 to December 2014** and includes approximately **53,929 records**.

### Dataset Files

```
data/
├── January-2014.csv
├── February-2014.csv
├── March-2014.csv
├── April-2014.csv
├── May-2014.csv
├── June-2014.csv
├── July-2014.csv
├── August-2014.csv
├── September-2014.csv
├── October-2014.csv
├── November-2014.csv
└── December-2014.csv
```

### Dataset Columns

- ID
- FP
- BU Region
- Approved
- On hold
- Sourcing start
- Interview start
- Interview end
- Offered
- Filled
- Status

---

## Project Structure

```
Offer-Generation-E-Sign-Analytics-Dashboard/

├── assets/
├── data/
├── reports/
│   └── report_generator.py
├── utils/
│   ├── charts.py
│   ├── data_loader.py
│   ├── helpers.py
│   ├── metrics.py
│   └── security.py
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/Offer-Generation-E-Sign-Analytics-Dashboard.git
```

Move into the project directory:

```bash
cd Offer-Generation-E-Sign-Analytics-Dashboard
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

---

## Run the Dashboard

```bash
streamlit run app.py
```

The dashboard will open in your default web browser.

---

## Dashboard Modules

- Executive Dashboard
- Recruitment Overview
- Time-to-Hire Analytics
- Business Unit Analytics
- Recruitment Heatmap
- Offer Generation Analytics
- E-Sign Verification
- Tamper-Evidence Demonstration
- Verification Report
- Data Explorer

---

## Security Features

The dashboard demonstrates a simple trust layer using SHA-256 hashing.

Features include:

- Offer Document Generation
- SHA-256 Hash Generation
- Offer Verification
- Tamper Detection
- Verification Report
- Verification Timestamp

---

## Output

The application allows users to:

- Analyze recruitment performance
- Monitor hiring timelines
- Track offer generation
- Verify offer document integrity
- Detect document tampering
- Export filtered recruitment data
- Generate PDF reports

---

## Future Enhancements

- Integration with real E-Sign platforms
- Database connectivity
- User authentication
- Email notifications
- Predictive recruitment analytics
- Cloud deployment
