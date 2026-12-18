from database.connection import get_connection


def demonstrate_transaction():
    # The connection context commits on success and rolls back on exception.
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SAVEPOINT before_salary_change;")
            cur.execute("UPDATE employees SET salary = salary + %s WHERE id = %s;", (1000, 1))
            # Example rollback to savepoint:
            # cur.execute("ROLLBACK TO SAVEPOINT before_salary_change;")
            # Successful context exit commits.


if __name__ == "__main__":
    demonstrate_transaction()
