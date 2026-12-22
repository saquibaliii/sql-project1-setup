DROP TABLE IF EXISTS dim_product;
CREATE TABLE dim_product AS
SELECT
    "Product ID",
    MIN("Product Name") AS "Product Name",
    MIN(Category) AS Category,
    MIN("Sub-Category") AS "Sub-Category"
FROM superstore
WHERE "Product ID" IS NOT NULL
GROUP BY "Product ID";

DROP TABLE IF EXISTS dim_region;
CREATE TABLE dim_region AS
SELECT DISTINCT
    Region,
    Country
FROM superstore
WHERE Region IS NOT NULL;

DROP TABLE IF EXISTS dim_date;
CREATE TABLE dim_date AS
SELECT DISTINCT
    "Order Date",
    CAST(SUBSTR("Order Date", -4) AS INTEGER) AS order_year,
    CAST(SUBSTR("Order Date", 1, INSTR("Order Date", '/') - 1) AS INTEGER) AS order_month
FROM superstore
WHERE "Order Date" IS NOT NULL;

SELECT
    s."Order ID",
    s."Order Date",
    p."Product Name",
    p.Category,
    s.Sales
FROM superstore AS s
INNER JOIN dim_product AS p
    ON s."Product ID" = p."Product ID"
LIMIT 10;

SELECT 'superstore_non_null' AS check_name, COUNT(*) AS row_count
FROM superstore
WHERE "Order Date" IS NOT NULL
UNION ALL
SELECT 'joined_result' AS check_name, COUNT(*) AS row_count
FROM dim_region AS r
LEFT JOIN superstore AS s
    ON r.Region = s.Region
LEFT JOIN dim_product AS p
    ON s."Product ID" = p."Product ID"
LEFT JOIN dim_date AS d
    ON s."Order Date" = d."Order Date";

SELECT
    r.Region,
    r.Country,
    d.order_year,
    d.order_month,
    p.Category,
    p."Sub-Category",
    p."Product Name",
    s."Order ID",
    s.Sales
FROM dim_region AS r
LEFT JOIN superstore AS s
    ON r.Region = s.Region
LEFT JOIN dim_product AS p
    ON s."Product ID" = p."Product ID"
LEFT JOIN dim_date AS d
    ON s."Order Date" = d."Order Date";
