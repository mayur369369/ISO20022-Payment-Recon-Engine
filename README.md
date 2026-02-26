# ISO20022 Payment Reconciliation Engine (Python)

## Overview
A Python-based reconciliation engine that parses ISO 20022-like XML payment messages from two sources and identifies:
- Matched transactions
- Unmatched transactions in File 1
- Unmatched transactions in File 2

It exports results into CSV files for investigation and reporting.

## Features
- Parses XML (ElementTree)
- Extracts key fields:
  - UETR
  - EndToEndId
  - InstdAmt (Amount)
- Matching rule:
  - Match when (UETR, EndToEndId, Amount) are the same in both files
- Generates CSV outputs:
  - matched.csv
  - unmatched_file1.csv
  - unmatched_file2.csv

## Project Structure 
```
ISO20022-Payment-Recon-Engine/
├── main.py
├── README.md
├── requirements.txt
├── test_data/
│   ├── sample1.xml
│   └── sample2.xml
└── outputs/ (optional)
```
## How to Run

1. Place XML files inside `test_data/`
2. Run:

```
python main.py
```