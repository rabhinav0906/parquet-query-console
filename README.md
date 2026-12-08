# Financial Query Console – DuckDB, Streamlit & Parquet

## 1. Project Overview

This project implements an interactive SQL query console using **Streamlit and DuckDB** to analyse a large financial transactions dataset stored in Parquet format.

The application allows users to execute SQL queries through a Streamlit interface, view query results, and measure execution time.

It also supports loading predefined queries from a SQL file, making it easier to execute and analyse multiple queries.

### Key Features

- Interactive SQL query interface using Streamlit.
- Query execution using DuckDB.
- Supports a large Parquet dataset containing approximately 50 million transactions.
- Console queries take priority over queries saved in the SQL file.
- Only SELECT statements are allowed.
- Displays query execution time.
- Uses Streamlit caching to reuse the DuckDB connection.
- Displays query results in an interactive table.

---

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Interactive web interface |
| DuckDB | SQL query execution and analytical processing |
| Parquet | Columnar data storage |
| Pandas | Displaying query results |
| SQL | Data analysis and querying |

---

## 3. Dataset

The project uses a financial transactions dataset containing approximately **50 million records**, stored in Parquet format.

### Dataset Location

```text
data/
└── transactions_50M.parquet
```

### Why Parquet?

Parquet is a columnar storage format that stores data by columns rather than rows.

It supports efficient analytical queries because DuckDB can read only the required columns instead of scanning every column. It also provides compression, reducing storage requirements.

### Dataset Columns

| Column | Description |
|---|---|
| `transaction_id` | Unique transaction identifier |
| `account_id` | Account associated with the transaction |
| `transaction_type` | Type of transaction |
| `amount` | Transaction amount |
| `currency` | Transaction currency |
| `merchant_category` | Category of the merchant |
| `balance_after` | Account balance after the transaction |
| `transaction_timestamp` | Date and time of the transaction |
| `status` | Transaction status |

---

## 4. Streamlit Interface

A Streamlit interface was created to execute SQL queries interactively.

### Query Execution Logic

The application follows this priority:

1. If the SQL console contains a query, that query is executed first.
2. If the console is empty, queries are loaded from `queries.sql`.
3. Only SELECT statements are allowed to prevent data modification.
4. Execution time is measured and displayed for each query.
5. The DuckDB connection is cached using Streamlit's caching mechanism to avoid creating a new connection on every rerun.

### Interface Features

- SQL query input through the console.
- Execution through a Run button.
- Automatic fallback to the saved SQL file when the console is empty.
- Individual query execution and result display.
- Execution time measurement.
- Error handling for invalid SQL queries.

---

## 5. SQL Queries

Five analytical queries were written and saved in a single file named `queries.sql`.

The application executes these queries individually and displays their results.

### Queries Performed

**1. Monthly Successful Transactions**

Calculates the number and total value of completed transactions for each month.

Results are grouped by currency to avoid combining different currencies into one total.

**2. Monthly Active Accounts**

Calculates the number of unique active accounts for each month.

An account is considered active if it has at least one transaction during that month.

**3. Failure Rate by Merchant Category**

Calculates the percentage of failed transactions for each merchant category.

**4. Top 10 Accounts by Successful Transaction Value**

Identifies the top 10 accounts based on the total value of their completed transactions.

**5. Daily Transaction Count**

Calculates the number of transactions for each day within the selected month.

### Query File

All five queries are maintained in:

```text
queries.sql
```

The queries can also be entered directly into the Streamlit SQL console.

---

## 6. Assumptions About the Data

The following assumptions were used while writing the queries:

- A transaction with status `completed` is considered successful.
- A transaction with status `failed` is considered failed.
- An account is active in a month if it has at least one transaction in that month.
- `transaction_timestamp` is stored as VARCHAR. Its consistent date-time format allows chronological string comparisons and extraction of the year, month, and date.
- In the monthly successful transaction query, values are grouped by currency so that different currencies are never added into one total.

---

## 7. Project Structure

```text
financial-query-console/
│
├── data/
│   └── transactions_50M.parquet
│
├── app.py
├── queries.sql
├── record_checking.py
└── README.md
```

---

## 8. How to Run the Project

### Prerequisites

Make sure Python and pip are installed.

### Step 1: Navigate to the Project Directory

```bash
cd ~/financial-query-console
```

### Step 2: Activate the Virtual Environment

```bash
source venv/bin/activate
```

### Step 3: Install Required Packages

```bash
pip install streamlit duckdb pandas
```

### Step 4: Verify the Dataset

Make sure the Parquet dataset is present:

```bash
ls -lh data/transactions_50M.parquet
```

### Step 5: Run the Streamlit Application

```bash
streamlit run app.py 
```

Streamlit will provide a local URL, usually:

```text
http://localhost:8501
```

Open the URL in your browser to access the query console.

---

## 9. Executing Queries

Once the application is running:

1. Open the Streamlit interface.
2. Enter a SQL SELECT query in the console, or leave it empty to use the saved queries.
3. Click the Run button.
4. View the query results in the interactive table.
5. Check the execution time displayed for the query.

### Example Console Query

```sql
SELECT *
FROM transactions
LIMIT 10;
```

If the console contains a query, the application executes that query instead of executing the queries saved in `queries.sql`.

If the console is empty, the application loads and executes the saved queries.

---

## 10. Query Performance

The application measures query execution time using Python's `time.perf_counter()`.

Execution time is displayed for each query, allowing comparisons between different analytical queries.

The measured time depends on factors such as:

- Number of records scanned.
- Columns accessed.
- Query complexity.
- Filtering and aggregation operations.
- Available system resources.

The application also uses a cached DuckDB connection to avoid repeatedly initializing the connection during Streamlit reruns.

---

## 11. Conclusion

This project demonstrates how DuckDB can be used to analyse a large Parquet dataset through an interactive Streamlit interface.

It combines SQL-based analytics, query execution monitoring, connection caching, and predefined query management in a single application.

The console-first execution approach also allows users to run custom queries without modifying the saved SQL query file.