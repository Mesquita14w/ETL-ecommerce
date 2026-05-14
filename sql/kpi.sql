-- KPI 1
SELECT ROUND(SUM(total_value), 2) AS faturamento_total FROM f_sales;

-- KPI 2
SELECT ROUND(AVG(total_value), 2) AS ticket_medio FROM f_sales;

-- KPI 3
SELECT p.product_name, SUM(f.quantity) AS total_vendido FROM f_sales f JOIN d_products p 
ON f.product_id = p.product_id GROUP BY p.product_name ORDER BY total_vendido DESC
LIMIT 10;

-- KPI 4
SELECT p.category, ROUND(SUM(f.total_value), 2) AS faturamento FROM f_sales f JOIN d_products p
ON f.product_id = p.product_id GROUP BY p.category ORDER BY faturamento DESC;

-- KPI 5
SELECT d.year, d.month, ROUND(SUM(f.total_value), 2) AS faturamento FROM f_sales f JOIN d_date d
ON f.order_date = d.date_id GROUP BY d.year, d.month ORDER BY d.year, d.month;

-- KPI 6
SELECT p.payment_method, COUNT(*) AS total_pagamentos FROM f_sales f JOIN d_payments p
ON f.payment_id = p.payment_id GROUP BY p.payment_method ORDER BY total_pagamentos DESC;

-- KPI 7
SELECT c.name, ROUND(SUM(f.total_value), 2) AS total_gasto FROM f_sales f JOIN d_customers c
ON f.customer_id = c.customer_id GROUP BY c.name ORDER BY total_gasto DESC LIMIT 10;