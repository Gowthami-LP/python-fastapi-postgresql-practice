from database.connection import get_connection


def seed_data():
    departments = [("Engineering",), ("Human Resources",), ("Finance",)]
    employees = [
        ("Gowthami", "gowthami@example.com", 25, 50000, 1),
        ("Teju", "teju@example.com", 26, 45000, 1),
        ("Surya", "surya@example.com", 28, 60000, 3),
        ("Anil", "anil@example.com", 30, 55000, 2),
    ]
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.executemany(
                "INSERT INTO departments (department_name) VALUES (%s) ON CONFLICT (department_name) DO NOTHING;",
                departments,
            )
            cur.executemany(
                """INSERT INTO employees (employee_name, email, age, salary, department_id)
                   VALUES (%s, %s, %s, %s, %s)
                   ON CONFLICT (email) DO NOTHING;""",
                employees,
            )
    print("Practice records inserted (existing emails are skipped).")


if __name__ == "__main__":
    seed_data()
