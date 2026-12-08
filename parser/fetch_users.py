import sqlite3
import time
from pathlib import Path

import requests

API_URL = "https://jsonplaceholder.typicode.com/users"
DB_PATH = Path("parser/users.db")


def fetch_users(url: str, attempts: int = 3) -> list[dict]:
    for attempt in range(1, attempts + 1):
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()
            if not isinstance(data, list):
                raise ValueError("API ответил не списком")
            return data
        except (requests.RequestException, ValueError) as error:
            print(f"Попытка {attempt}/{attempts} не удалась: {error}")
            if attempt == attempts:
                raise
            time.sleep(2 ** (attempt - 1))


def clean_user(user: dict) -> tuple[int, str, str, str]:
    user_id = int(user["id"])
    name = str(user["name"]).strip()
    email = str(user["email"]).strip().lower()
    city = str(user.get("address", {}).get("city", "")).strip()
    return user_id, name, email, city


def save_to_sqlite(users: list[dict]) -> None:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(DB_PATH) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                city TEXT
            )
            """
        )
        connection.executemany(
            """
            INSERT INTO users(id, name, email, city)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(id) DO UPDATE SET
                name = excluded.name,
                email = excluded.email,
                city = excluded.city
            """,
            [clean_user(user) for user in users],
        )


if __name__ == "__main__":
    users = fetch_users(API_URL)
    save_to_sqlite(users)
    print(f"Сохранено пользователей: {len(users)}")