ALTER USER postgres WITH PASSWORD 'Rahul_DB_20045_Mali';
SELECT * FROM orders;

SELECT
    COUNT(*) AS total_orders,
    SUM(total_amount) AS total_revenue,
    AVG(total_amount) AS average_order_value
FROM orders;

SELECT
    product_name,
    SUM(quantity) AS total_quantity_sold,
    SUM(total_amount) AS total_revenue,
    COUNT(*) AS total_orders
FROM orders
GROUP BY product_name
ORDER BY total_revenue DESC;

SELECT
    order_status,
    COUNT(*) AS total_orders,
    SUM(total_amount) AS total_revenue
FROM orders
GROUP BY order_status
ORDER BY total_orders DESC;

SELECT
    DATE(order_time) AS order_date,
    COUNT(*) AS total_orders,
    SUM(total_amount) AS daily_revenue
FROM orders
GROUP BY DATE(order_time)
ORDER BY order_date;


SELECT
    product_name,
    SUM(quantity) AS total_quantity_sold,
    SUM(total_amount) AS total_revenue
FROM orders
GROUP BY product_name
ORDER BY total_quantity_sold DESC
LIMIT 5;



SELECT *
FROM orders
WHERE product_name = 'string';

DELETE FROM orders
WHERE order_id = 'string';

SELECT * FROM orders;