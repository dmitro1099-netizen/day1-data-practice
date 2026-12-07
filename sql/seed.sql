INSERT INTO categories(name)
SELECT 'Категория ' || n
FROM generate_series(1, 5) AS n;

INSERT INTO users(name, email)
SELECT 'Пользователь ' || n,
       'user' || n || '@example.com'
FROM generate_series(1, 20) AS n;

INSERT INTO products(category_id, name, price)
SELECT (n % 5) + 1,
       'Товар ' || n,
       (n * 137 % 10000) / 100.0 + 100
FROM generate_series(1, 30) AS n;

INSERT INTO orders(user_id, status)
SELECT (n % 20) + 1,
       CASE n % 3
           WHEN 0 THEN 'new'
           WHEN 1 THEN 'paid'
           ELSE 'shipped'
       END
FROM generate_series(1, 100) AS n;

INSERT INTO order_items(order_id, product_id, quantity)
SELECT n,
       (n % 30) + 1,
       (n % 5) + 1
FROM generate_series(1, 100) AS n;