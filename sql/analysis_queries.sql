--Top Selling categories

SELECT
    p.category,
    SUM(o.quantity * p.price) AS total_revenue,
    SUM(o.quantity) AS total_quantity_sold
FROM orders o
JOIN products p
ON o.product_id = p.product_id
GROUP BY p.category
ORDER BY total_revenue DESC
LIMIT 5;

--Top Spending customers
SELECT
    p.category,
    SUM(o.quantity * p.price) AS total_revenue,
    SUM(o.quantity) AS total_quantity_sold
FROM orders o
JOIN products p
ON o.product_id = p.product_id
GROUP BY p.category
ORDER BY total_revenue DESC
LIMIT 5;

--City wise revenue
SELECT
    o.delivery_city,
    SUM(o.quantity * p.price) AS city_revenue,
    AVG(o.quantity) AS avg_quantity
FROM orders o
JOIN products p
ON o.product_id = p.product_id
GROUP BY o.delivery_city
ORDER BY city_revenue DESC;