from fastapi import FastAPI, HTTPException
from uuid import uuid4

from .models import OrderCreate, Order
from .db import save_order, get_order
from .cache import cache_get, cache_set
from .producer import publish_event

app = FastAPI(title="Coursework (Grade 3): FastAPI + Redis + RabbitMQ")

CACHE_TTL = 60  # секунд
CACHE_PREFIX = "order:"

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/orders", response_model=Order)
def create_order(payload: OrderCreate):
    order_id = str(uuid4())
    order = {
        "id": order_id,
        "customer": payload.customer,
        "items": payload.items,
        "total": payload.total,
        "status": "CREATED",
    }

    # 1) сохраняем в БД
    save_order(order_id, order)

    # 2) кладём в кеш (чтобы сразу был быстрый GET)
    cache_set(CACHE_PREFIX + order_id, order, ttl_seconds=CACHE_TTL)

    # 3) публикуем событие
    publish_event({
        "type": "OrderCreated",
        "orderId": order_id,
        "total": payload.total,
        "customer": payload.customer
    })

    return order

@app.get("/orders/{order_id}", response_model=Order)
def read_order(order_id: str):
    key = CACHE_PREFIX + order_id

    # cache-aside: сначала Redis
    cached = cache_get(key)
    if cached:
        cached["status"] = cached.get("status", "CREATED")
        return cached

    # если нет в кеше — берём из БД
    order = get_order(order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    # и кешируем
    cache_set(key, order, ttl_seconds=CACHE_TTL)
    return order
