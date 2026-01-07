# Capital Markets Data Ingestion & Reconciliation Engine

## Overview
This project demonstrates a transition from manual, legacy Excel/Access workflows to a governed, automated Python-based ETL pipeline. It is designed for Capital Markets environments where daily trade data must be extracted from unstructured sources (PDFs), reconciled against internal ledgers, and prepared for Power BI reporting.

## Key Features
- **Unstructured Data Extraction:** Uses `pdfplumber` to extract trade details from PDF market reports.
- **Automated Reconciliation:** Uses `pandas` to perform a 3-way match between PDF reports, Excel sub-ledgers, and SQL "Golden Source" data.
- **Exception Detection:** Automatically identifies "breaks" (discrepancies) in trade volume or pricing.
- **Audit-Ready SQL:** SQL scripts utilizing CTEs and Window Functions for data normalization.

## Tech Stack
- **Language:** Python 3.9+
- **Libraries:** Pandas, PDFPlumber, SQLAlchemy
- **Database:** SQLite (Mocking a SQL Server/Snowflake environment)
- **Tools:** Git, SQL

## Business Impact
- **Risk Mitigation:** Replaces error-prone manual entry with automated validation.
- **Efficiency:** Reduces daily reconciliation time from hours to seconds.
- **Governance:** Provides a clear data lineage from source PDF to final SQL table.