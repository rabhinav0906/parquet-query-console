-- =====================================================
-- QUERY 1: Successful Transactions and Total Value
-- Example: January 2025
-- =====================================================

SELECT
    COUNT(*) AS successful_transactions,
    SUM(amount) AS total_transaction_value,
    currency
FROM transactions
WHERE status = 'completed'
  AND transaction_timestamp >= '2025-01-01 00:00:00'
  AND transaction_timestamp < '2025-02-01 00:00:00'
GROUP BY currency;


-- =====================================================
-- QUERY 2: Active Accounts in Each Month
-- =====================================================

SELECT
    SUBSTRING(transaction_timestamp, 1, 7) AS transaction_month,
    COUNT(DISTINCT account_id) AS active_accounts
FROM transactions
GROUP BY transaction_month
ORDER BY transaction_month;


-- =====================================================
-- QUERY 3: Failure Rate by Merchant Category
-- =====================================================

SELECT
    merchant_category,
    COUNT(*) AS total_transactions,
    SUM(CASE WHEN status = 'failed' THEN 1 ELSE 0 END) AS failed_transactions,
    ROUND(
        100.0 * SUM(CASE WHEN status = 'failed' THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS failure_rate_percentage
FROM transactions
GROUP BY merchant_category
ORDER BY failure_rate_percentage DESC;


-- =====================================================
-- QUERY 4: Top 10 Accounts by Successful Transaction Value
-- =====================================================

SELECT
    account_id,
    SUM(amount) AS total_successful_value,
    COUNT(*) AS successful_transaction_count
FROM transactions
WHERE status = 'completed'
GROUP BY account_id
ORDER BY total_successful_value DESC
LIMIT 10;


-- =====================================================
-- QUERY 5: Daily Transaction Count for a Given Month
-- Example: January 2025
-- =====================================================

SELECT
    SUBSTRING(transaction_timestamp, 1, 10) AS transaction_date,
    COUNT(*) AS daily_transaction_count
FROM transactions
WHERE transaction_timestamp >= '2025-01-01 00:00:00'
  AND transaction_timestamp < '2025-02-01 00:00:00'
GROUP BY transaction_date
ORDER BY transaction_date;
