# Практика 1 · Архитектура данных

Репозиторий содержит результаты Дня 1: SQL-схему, эксперимент с индексами, модель документа/кэша и парсер открытого API.

## Структура

- `sql/` — схема, наполнение, запросы, отчёт по индексам.
- `nosql/` — MongoDB-скрипт, сравнение моделей, Redis-кэш.
- `parser/` — парсер JSONPlaceholder в SQLite и CSV.

## Задание 1 · SQL

Построена схема из 5 таблиц: `categories`, `users`, `products`, `orders`, `order_items`. Связи «1-ко-многим»: users → orders → order_items → products → categories. Ограничения: FK, UNIQUE (email, category name), CHECK (price >= 0, quantity > 0), DEFAULT CURRENT_TIMESTAMP.

Данные: 5 категорий, 20 пользователей, 30 товаров, 100 заказов, 100 позиций. Аналитические запросы: заказы с пользователем, суммы по заказам, топ товаров, клиент с максимальной суммой.

Эксперимент с индексами: `idx_orders_user_id`, `idx_order_items_order_product`. Подробности — в `sql/index_report.md`. На малых объёмах PostgreSQL выбирает `Seq Scan`; принудительный план (`enable_seqscan=off`) показывает `Bitmap Index Scan`.

## Задание 2 · MongoDB и Redis

- **MongoDB:** 2 документа-заказа с вложенными `customer` и `items`, индекс `{"customer.id": 1}`. Скрипт: `nosql/seed_mongo.js`.
- **Сравнение моделей:** `nosql/comparison.md` (5 пунктов).
- **Redis:** ключи с TTL, кэш-заглушка `nosql/cache_stub.py` (первый запуск — `cache miss`, второй — `cache hit`).

## Задание 3 · Парсер

Источник: JSONPlaceholder (`https://jsonplaceholder.typicode.com/users`). Скрипт `parser/fetch_users.py` сохраняет 10 пользователей в SQLite (`parser/users.db`) и CSV (`parser/users.csv`). Обрабатываются: таймаут (`timeout=10`), HTTP-ошибки (`raise_for_status()`), неверный JSON/структура (`ValueError`), 3 попытки с exponential backoff.

## Ретроспектива

1. **Какая SQL-схема была построена?** 5 таблиц (`categories`, `users`, `products`, `orders`, `order_items`) со связями «1-ко-многим»: users → orders → order_items → products → categories. Ограничения: FK, UNIQUE (email, category name), CHECK (price >= 0, quantity > 0), DEFAULT CURRENT_TIMESTAMP.
2. **Какой индекс дал заметный выигрыш?** `idx_orders_user_id` — при `enable_seqscan=off` PostgreSQL использует `Bitmap Index Scan`, выборка по `user_id` ускоряется. Составной `idx_order_items_order_product(order_id, product_id)` ускоряет join. На малых объёмах (200 строк) оптимизатор оставляет `Seq Scan`, но на больших данных эффект масштабируется.
3. **Чем документная модель удобнее в вашем кейсе?** MongoDB позволяет прочитать заказ целиком (с клиентом и позициями) одним запросом без JOIN, что удобно для отображения на экране. Цена — дублирование данных клиента в каждом заказе и необходимость `updateMany` при смене имени.
4. **Где TTL Redis уместен и чем отличается от постоянного хранения?** TTL уместен для кэша (данные о заказе, токены, сессии), которые можно пересоздать. Постоянное хранение — для данных, которые нельзя потерять (сами заказы в PostgreSQL). TTL автоматически освобождает память, но данные исчезают по истечении времени.
5. **Какие ошибки и повторные попытки обрабатывает парсер?** Таймаут (`timeout=10`), HTTP-ошибки (`raise_for_status()`), неверный JSON или структура (`ValueError`), повторные попытки с экспоненциальной задержкой (`time.sleep(2 ** (attempt - 1))`).

## Запуск

```powershell
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python parser\fetch_users.py
python nosql\cache_stub.py