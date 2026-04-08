"""Tiny SQLite cache for AI + API results.

Namespaces keep different data types apart (e.g. ingredient, company, product).
Entries older than CACHE_TTL_DAYS are treated as missing.
"""
import json
import sqlite3
import threading
import time
from contextlib import contextmanager
from typing import Any, Optional

from .config import CACHE_DB_PATH, CACHE_TTL_DAYS

_SCHEMA = """
CREATE TABLE IF NOT EXISTS cache (
    namespace  TEXT NOT NULL,
    key        TEXT NOT NULL,
    value      TEXT NOT NULL,
    created_at INTEGER NOT NULL,
    PRIMARY KEY (namespace, key)
);
"""

_lock = threading.Lock()
_initialized = False


@contextmanager
def _conn():
    c = sqlite3.connect(CACHE_DB_PATH)
    try:
        yield c
        c.commit()
    finally:
        c.close()


def init() -> None:
    global _initialized
    with _lock:
        if _initialized:
            return
        with _conn() as c:
            c.execute(_SCHEMA)
        _initialized = True


def _norm(key: str) -> str:
    return (key or "").strip().lower()


def get(namespace: str, key: str) -> Optional[Any]:
    """Return the cached value or None if missing/expired."""
    init()
    nkey = _norm(key)
    if not nkey:
        return None
    with _conn() as c:
        row = c.execute(
            "SELECT value, created_at FROM cache WHERE namespace=? AND key=?",
            (namespace, nkey),
        ).fetchone()
    if not row:
        return None
    value, created_at = row
    if CACHE_TTL_DAYS > 0 and (time.time() - created_at) > CACHE_TTL_DAYS * 86400:
        return None
    try:
        return json.loads(value)
    except (json.JSONDecodeError, TypeError):
        return None


def put(namespace: str, key: str, value: Any) -> None:
    init()
    nkey = _norm(key)
    if not nkey:
        return
    payload = json.dumps(value, ensure_ascii=False)
    with _conn() as c:
        c.execute(
            "INSERT OR REPLACE INTO cache (namespace, key, value, created_at) "
            "VALUES (?, ?, ?, ?)",
            (namespace, nkey, payload, int(time.time())),
        )
