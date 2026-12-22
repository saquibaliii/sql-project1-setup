SELECT 'nse_500' AS table_name, COUNT(*) AS row_count
FROM nse_500
UNION ALL
SELECT 'superstore' AS table_name, COUNT(*) AS row_count
FROM superstore;

