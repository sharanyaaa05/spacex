-- SpaceX Launch Analysis SQL Queries
-- Generated for Data Science Capstone Project

-- LAUNCH SUCCESS BY YEAR

-- Analysis 1: Launch success rate by year
SELECT 
    year,
    COUNT(*) as total_launches,
    SUM(CASE WHEN success = 1 THEN 1 ELSE 0 END) as successful_launches,
    ROUND(AVG(CASE WHEN success = 1 THEN 1.0 ELSE 0.0 END) * 100, 2) as success_rate_percent
FROM launches 
WHERE upcoming = 0
GROUP BY year
ORDER BY year;

================================================================================

-- ROCKET PERFORMANCE

-- Analysis 2: Rocket performance comparison
SELECT 
    rocket_name,
    COUNT(*) as total_missions,
    SUM(CASE WHEN success = 1 THEN 1 ELSE 0 END) as successful_missions,
    ROUND(AVG(CASE WHEN success = 1 THEN 1.0 ELSE 0.0 END) * 100, 2) as success_rate_percent,
    MIN(date_utc) as first_launch,
    MAX(date_utc) as latest_launch
FROM launches 
WHERE upcoming = 0
GROUP BY rocket_name
ORDER BY total_missions DESC;

================================================================================

-- LAUNCH SITE ANALYSIS

-- Analysis 3: Launch site utilization and performance
SELECT 
    launchpad_name,
    COUNT(*) as total_launches,
    SUM(CASE WHEN success = 1 THEN 1 ELSE 0 END) as successful_launches,
    ROUND(AVG(CASE WHEN success = 1 THEN 1.0 ELSE 0.0 END) * 100, 2) as success_rate_percent,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM launches WHERE upcoming = 0), 2) as percentage_of_total
FROM launches 
WHERE upcoming = 0
GROUP BY launchpad_name
ORDER BY total_launches DESC;

================================================================================

-- MONTHLY TRENDS

-- Analysis 4: Monthly launch trends
SELECT 
    month,
    COUNT(*) as total_launches,
    AVG(CASE WHEN success = 1 THEN 1.0 ELSE 0.0 END) as avg_success_rate,
    COUNT(DISTINCT year) as years_with_launches
FROM launches 
WHERE upcoming = 0
GROUP BY month
ORDER BY month;

================================================================================

-- PAYLOAD ANALYSIS

-- Analysis 5: Payload and mission complexity
SELECT 
    CASE 
        WHEN payload_count = 0 THEN 'No Payload'
        WHEN payload_count = 1 THEN 'Single Payload'
        WHEN payload_count > 1 THEN 'Multiple Payloads'
    END as payload_category,
    COUNT(*) as missions,
    AVG(CASE WHEN success = 1 THEN 1.0 ELSE 0.0 END) as success_rate,
    rocket_name
FROM launches 
WHERE upcoming = 0
GROUP BY payload_category, rocket_name
ORDER BY rocket_name, payload_category;

================================================================================

