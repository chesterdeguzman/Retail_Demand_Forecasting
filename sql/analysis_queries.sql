-- Monthly demand by store
SELECT substr(date,1,7) month, store_id, SUM(units_sold) units FROM daily_sales GROUP BY 1,2 ORDER BY 1,2;

-- Promotion lift
SELECT promotion, ROUND(AVG(units_sold),2) avg_units FROM daily_sales GROUP BY promotion;
