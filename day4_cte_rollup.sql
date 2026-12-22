WITH subcategory_revenue AS (
    SELECT
        Category,
        "Sub-Category",
        ROUND(SUM(CAST(Sales AS REAL)), 2) AS revenue
    FROM superstore
    WHERE Category IS NOT NULL
    GROUP BY Category, "Sub-Category"
),
category_rollup AS (
    SELECT
        Category,
        ROUND(SUM(revenue), 2) AS category_revenue
    FROM subcategory_revenue
    GROUP BY Category
)
SELECT Category, "Sub-Category", revenue
FROM subcategory_revenue
UNION ALL
SELECT Category, 'ALL SUB-CATEGORIES' AS "Sub-Category", category_revenue AS revenue
FROM category_rollup
UNION ALL
SELECT 'ALL CATEGORIES' AS Category, 'GRAND TOTAL' AS "Sub-Category", ROUND(SUM(category_revenue), 2) AS revenue
FROM category_rollup;

WITH base AS (
    SELECT
        Category,
        "Sub-Category",
        CAST(Sales AS REAL) AS sales_val
    FROM superstore
    WHERE Category IS NOT NULL
)
SELECT
    'Category + Sub-Category' AS grouping_level,
    Category,
    "Sub-Category",
    ROUND(SUM(sales_val), 2) AS revenue
FROM base
GROUP BY Category, "Sub-Category"
UNION ALL
SELECT
    'Category' AS grouping_level,
    Category,
    NULL AS "Sub-Category",
    ROUND(SUM(sales_val), 2) AS revenue
FROM base
GROUP BY Category
UNION ALL
SELECT
    'Sub-Category' AS grouping_level,
    NULL AS Category,
    "Sub-Category",
    ROUND(SUM(sales_val), 2) AS revenue
FROM base
GROUP BY "Sub-Category"
UNION ALL
SELECT
    'Grand Total' AS grouping_level,
    NULL AS Category,
    NULL AS "Sub-Category",
    ROUND(SUM(sales_val), 2) AS revenue
FROM base;
