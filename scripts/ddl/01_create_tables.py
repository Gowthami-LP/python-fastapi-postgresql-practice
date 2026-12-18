from database.connection import get_connection


def create_tables():
    statements = [
        """
        CREATE TABLE IF NOT EXISTS departments (
            id SERIAL PRIMARY KEY,
            department_name VARCHAR(100) UNIQUE NOT NULL
        );
        """,
        """
        CREATE TABLE IF NOT EXISTS employees (
            id SERIAL PRIMARY KEY,
            employee_name VARCHAR(100) NOT NULL,
            email VARCHAR(150) UNIQUE NOT NULL,
            age INTEGER NOT NULL CHECK (age >= 18),
            salary NUMERIC(12, 2) NOT NULL DEFAULT 0 CHECK (salary >= 0),
            department_id INTEGER REFERENCES departments(id),
            created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
        """,
    ]
    with get_connection() as conn:
        with conn.cursor() as cur:
            for statement in statements:
                cur.execute(statement)
    print("Tables created.")


if __name__ == "__main__":
    create_tables()
