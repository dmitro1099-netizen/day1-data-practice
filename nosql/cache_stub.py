import json
import time

import redis

r = redis.Redis(host="127.0.0.1", port=6379, decode_responses=True)

def load_order_from_database(order_id: int) -> dict:
    time.sleep(0.2)
    return {"id": order_id, "status": "paid", "total": 1350.0}

def get_order(order_id: int) -> dict:
    key = f"order:{order_id}"
    cached = r.get(key)

    if cached:
        print("cache hit")
        return json.loads(cached)

    print("cache miss")
    order = load_order_from_database(order_id)
    r.setex(key, 30, json.dumps(order, ensure_ascii=False))
    return order

if __name__ == "__main__":
    print(get_order(100))
    print(get_order(100))