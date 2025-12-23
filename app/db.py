import json
import sqlite3
from typing import Optional, Dict, Any
from .settings import settings

def _conn():
    conn = sqlite3.connect(settings.sqlite_path, check_same_thread=False)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS orders (
            id TEXT PRIMARY KEY,
            payload TEXT NOT NULL
        )
        """
    )
    conn.commit()
    return conn

CONN = _conn()

def save_order(order_id: str, payload: Dict[str, Any]) -> None:
    CONN.execute(
        "INSERT OR REPLACE INTO orders (id, payload) VALUES (?, ?)",
        (order_id, json.dumps(payload, ensure_ascii=False)),
    )
    CONN.commit()

def get_order(order_id: str) -> Optional[Dict[str, Any]]:
    cur = CONN.execute("SELECT payload FROM orders WHERE id = ?", (order_id,))
    row = cur.fetchone()
    if not row:
        return None
    return json.loads(row[0])
