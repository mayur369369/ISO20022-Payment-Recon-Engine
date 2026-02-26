# ISO20022 Payment Reconciliation Engine – Python

## 📌 Overview

This project implements a Python-based reconciliation engine designed to process ISO 20022 XML payment messages from two different sources and identify:

- Matched transactions  
- Unmatched transactions in Source 1  
- Unmatched transactions in Source 2  

It simulates real-world financial operations workflows such as bank vs internal ledger reconciliation.

---

## ⚙️ Features

- XML parsing using Python `xml.etree.ElementTree`
- Namespace-safe handling
- Extracts key identifiers:
  - UETR
  - EndToEndId
  - Instructed Amount (InstdAmt)
- Deterministic matching logic based on:
(UETR, EndToEndId, Amount)

- Generates reconciliation reports:
  - `matched.csv`
  - `unmatched_file1.csv`
  - `unmatched_file2.csv`

---

## 🏗 Project Structure
ISO20022-Payment-Recon-Engine/
├── main.py
├── README.md
├── requirements.txt
├── sample1.xml
├── sample2.xml
└── outputs/ (optional)

---

## 🚀 How to Run

1. Keep XML files in the same directory as `main.py`
2. Run:

---

## 📊 Example Output
====== RECON SUMMARY ======
File1 total: 1
File2 total: 1
Matched: 1
Unmatched in File1: 0
Unmatched in File2: 0

---

## 🧪 Backtesting

You can simulate exception scenarios by modifying values in the XML files (e.g., changing the amount from 1000 to 2000).

---

## 🔮 Future Enhancements

- Command-line file input support
- Excel (.xlsx) reporting
- Tolerance-based matching
- Performance benchmarking
- Streamlit dashboard interface

---

## 👨‍💻 Author

Developed as a hands-on ISO20022 reconciliation simulation project for financial operations and quantitative systems learning.