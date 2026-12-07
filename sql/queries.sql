-- Все заказы с именем пользователя
SELECT o.id, u.name, o.status, o.created_at
FROM orders o
JOIN users u ON u.id = o.user_id
ORDER BY o.id;

-- Сумма и количество позиций в каждом заказе
SELECT o.id,
       COUNT(oi.id) AS items_count,
       SUM(oi.quantity * p.price) AS total
FROM orders o
JOIN order_items oi ON oi.order_id = o.id
JOIN products p ON p.id = oi.product_id
GROUP BY o.id
ORDER BY total DESC;

-- Топ товаров
SELECT p.name,
       SUM(oi.quantity) AS sold_quantity,
       SUM(oi.quantity * p.price) AS revenue
FROM products p
JOIN order_items oi ON oi.product_id = p.id
GROUP BY p.id, p.name
ORDER BY revenue DESC
LIMIT 10;

-- Клиент с максимальной общей суммой
SELECT u.name, SUM(oi.quantity * p.price) AS total
FROM users u
JOIN orders o ON o.user_id = u.id
JOIN order_items oi ON oi.order_id = o.id
JOIN products p ON p.id = oi.product_id
GROUP BY u.id, u.name
ORDER BY total DESC
LIMIT 1;