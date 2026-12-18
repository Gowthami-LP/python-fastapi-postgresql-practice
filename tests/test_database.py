import os
import pytest
from database.connection import get_connection


@pytest.mark.skipif(not os.getenv("DB_HOST"), reason="Database environment is not configured")
def test_database_connection():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT 1;")
            assert cur.fetchone() == (1,)
