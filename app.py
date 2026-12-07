import streamlit as st
import duckdb
import time
import re
from pathlib import Path


# Page configuration
st.set_page_config(
    page_title="Financial Query Console",
    layout="wide"
)

st.title("Financial Transaction Query Console")


# File paths
data_file = Path("data/transactions_50M.parquet").resolve()
query_file = Path("queries.sql")


# Create DuckDB connection
@st.cache_resource
def get_connection():

    con = duckdb.connect()

    # Fixed memory and thread limits
    con.execute("SET memory_limit = '2GB'")
    con.execute("SET threads = 2")

    # Create a view over the Parquet file
    con.execute(
        f"CREATE VIEW transactions AS "
        f"SELECT * FROM read_parquet('{str(data_file).replace(chr(39), chr(39)*2)}')"
    )

    return con


con = get_connection()


# Block external file access and dynamic SQL functions
blocked_functions = [
    "read_csv", "read_csv_auto",
    "read_parquet", "parquet_scan",
    "read_json", "read_json_auto",
    "read_blob", "read_text",
    "read_file", "glob",
    "query", "query_table", "query_scalar",
    "sqlite_scan", "postgres_scan",
    "mysql_scan", "iceberg_scan"
]


# Extract and validate SQL statements
def get_validated_queries(sql_text):

    statements = con.extract_statements(sql_text)

    queries = []

    for statement in statements:

        # Allow only SELECT statements
        if statement.type != duckdb.StatementType.SELECT:
            raise ValueError("Only SELECT queries are allowed.")

        # Block external file access and dynamic SQL
        pattern = r"\b(" + "|".join(blocked_functions) + r")\s*\("

        if re.search(pattern, statement.query, re.IGNORECASE):
            raise ValueError(
                "External file access and dynamic SQL are not allowed."
            )

        queries.append(statement.query)

    return queries


# SQL input
query = st.text_area(
    "Enter your SQL Query:",
    height=180,
    placeholder="SELECT * FROM transactions LIMIT 10;"
)


# Run button
if st.button("Run Query"):

    try:

        # First priority: Execute textbox queries
        if query.strip():

            queries = get_validated_queries(query)

            st.info("Executing queries from the textbox")

        # Second priority: Read queries.sql if textbox is empty
        elif query_file.exists() and query_file.read_text(encoding="utf-8").strip():

            file_content = query_file.read_text(encoding="utf-8")

            queries = get_validated_queries(file_content)

            if not queries:
                st.warning("No SQL queries found in queries.sql.")
                st.stop()

            st.info("Executing queries from queries.sql")

        # If both sources are empty
        else:

            st.warning(
                "Please enter a query in the textbox or add queries to queries.sql."
            )
            st.stop()

        # Execute each query separately
        for index, sql in enumerate(queries, start=1):

            st.divider()

            st.subheader(f"Query {index}")

            st.code(sql, language="sql")

            try:

                # Measure execution time
                start_time = time.perf_counter()

                result = con.execute(sql).fetchdf()

                end_time = time.perf_counter()

                execution_time = end_time - start_time

                # Display execution details
                st.success("Query executed successfully!")

                st.write(
                    f"Execution Time: {execution_time:.4f} seconds"
                )

                st.write(f"Rows returned: {len(result)}")

                # Display result
                st.subheader(f"Query {index} Results")

                st.dataframe(
                    result,
                    use_container_width=True
                )

            except Exception as e:

                st.error(f"Query {index} Error: {e}")

    except Exception as e:

        st.error(f"Query Error: {e}")