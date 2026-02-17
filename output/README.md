📌 Task 14 – Mini ETL Pipeline

📖 Overview
Built an end-to-end ETL (Extract, Transform, Load) pipeline using Python and SQLite to process retail sales data, normalize it into relational tables, and generate business summary reports.

🛠️ Tools Used
Python
Pandas
SQLite
VS Code

📂 Project Structure
task14_etl/
├── raw/                # Original dataset
├── processed/          # Cleaned data
├── output/             # Business reports
├── database.sqlite     # SQLite database
├── main.py             # ETL script
└── README.md

🔄 ETL Steps
1️⃣ Extract
Loaded raw CSV dataset using Pandas.
2️⃣ Transform
Removed duplicates
Standardized column names
Converted data types
Created derived column (profit_margin)
3️⃣ Normalize
Split data into:
Customers
Orders
Products
4️⃣ Load
Stored tables into SQLite database.
5️⃣ Reporting
Generated business KPIs (Total Sales, Total Profit) and saved them in output/business_summary.csv.

🎯 Outcome
✔ Cleaned dataset
✔ Structured relational database
✔ Business summary report
✔ Fully functional ETL pipeline