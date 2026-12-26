-- Write your query below
-- SELECT name
-- FROM customers
-- WHERE id NOT IN (SELECT customer_id FROM orders)

SELECT c.name
FROM customers c
LEFT JOIN orders o ON c.id = o.customer_id
WHERE o.customer_id IS NULL
ORDER BY c.name DESC