"""Destructive examples. Uncomment only when practising on disposable data."""
from database.connection import get_connection


def truncate_employees():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("TRUNCATE TABLE employees RESTART IDENTITY;")


def drop_employees():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("DROP TABLE IF EXISTS employees;")
