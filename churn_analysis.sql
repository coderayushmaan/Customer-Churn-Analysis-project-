-- ============================================================
-- CUSTOMER CHURN ANALYSIS — SQL QUERIES
-- Project by: Ayushmaan Pandey | BCA, CSJMU Kanpur
-- ============================================================

-- 1. OVERALL CHURN SUMMARY
SELECT
    COUNT(*)                                    AS Total_Customers,
    SUM(Churn)                                  AS Churned_Customers,
    COUNT(*) - SUM(Churn)                       AS Retained_Customers,
    ROUND(SUM(Churn) * 100.0 / COUNT(*), 2)    AS Churn_Rate_Pct,
    ROUND(SUM(Monthly_Charge_INR * Churn), 0)  AS Monthly_Revenue_At_Risk
FROM customer_churn_data;

-- 2. CHURN BY CONTRACT TYPE
SELECT
    Contract_Type,
    COUNT(*)                                    AS Total_Customers,
    SUM(Churn)                                  AS Churned,
    ROUND(SUM(Churn) * 100.0 / COUNT(*), 2)    AS Churn_Rate_Pct
FROM customer_churn_data
GROUP BY Contract_Type
ORDER BY Churn_Rate_Pct DESC;

-- 3. CHURN BY PLAN
SELECT
    Plan,
    COUNT(*)                                    AS Total_Customers,
    SUM(Churn)                                  AS Churned,
    ROUND(SUM(Churn) * 100.0 / COUNT(*), 2)    AS Churn_Rate_Pct,
    ROUND(AVG(Monthly_Charge_INR), 0)           AS Avg_Monthly_Charge
FROM customer_churn_data
GROUP BY Plan
ORDER BY Churn_Rate_Pct DESC;

-- 4. CHURN BY CITY
SELECT
    Location,
    COUNT(*)                                    AS Total_Customers,
    SUM(Churn)                                  AS Churned,
    ROUND(SUM(Churn) * 100.0 / COUNT(*), 2)    AS Churn_Rate_Pct
FROM customer_churn_data
GROUP BY Location
ORDER BY Churn_Rate_Pct DESC;

-- 5. SUPPORT TICKETS IMPACT ON CHURN
SELECT
    Support_Tickets,
    COUNT(*)                                    AS Customers,
    SUM(Churn)                                  AS Churned,
    ROUND(SUM(Churn) * 100.0 / COUNT(*), 2)    AS Churn_Rate_Pct
FROM customer_churn_data
GROUP BY Support_Tickets
ORDER BY Support_Tickets;

-- 6. HIGH RISK CUSTOMERS (Month-to-Month + Basic Plan + >3 Tickets)
SELECT
    Customer_ID, Age, Location, Plan,
    Contract_Type, Tenure_Months,
    Monthly_Charge_INR, Support_Tickets
FROM customer_churn_data
WHERE Contract_Type = 'Month-to-Month'
  AND Plan = 'Basic'
  AND Support_Tickets > 3
  AND Churn = 0
ORDER BY Support_Tickets DESC, Monthly_Charge_INR DESC
LIMIT 10;

-- 7. REVENUE AT RISK BY CITY
SELECT
    Location,
    SUM(Churn)                                  AS Churned_Customers,
    ROUND(SUM(Monthly_Charge_INR * Churn), 0)  AS Monthly_Revenue_Lost
FROM customer_churn_data
GROUP BY Location
ORDER BY Monthly_Revenue_Lost DESC;

-- 8. TENURE ANALYSIS
SELECT
    CASE
        WHEN Tenure_Months <= 6  THEN '0-6 Months'
        WHEN Tenure_Months <= 12 THEN '7-12 Months'
        WHEN Tenure_Months <= 24 THEN '13-24 Months'
        WHEN Tenure_Months <= 36 THEN '25-36 Months'
        ELSE '36+ Months'
    END AS Tenure_Group,
    COUNT(*)                                    AS Customers,
    SUM(Churn)                                  AS Churned,
    ROUND(SUM(Churn) * 100.0 / COUNT(*), 2)    AS Churn_Rate_Pct
FROM customer_churn_data
GROUP BY Tenure_Group
ORDER BY MIN(Tenure_Months);
