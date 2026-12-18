from database.connection import get_connection


def update_salary(employee_id, new_salary):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("UPDATE employees SET salary = %s WHERE id = %s;", (new_salary, employee_id))


def delete_employee(employee_id):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("DELETE FROM employees WHERE id = %s;", (employee_id,))


def upsert_employee(name, email, age, salary):
    query = """
        INSERT INTO employees (employee_name, email, age, salary)
        VALUES (%s, %s, %s, %s)
        ON CONFLICT (email) DO UPDATE SET
            employee_name = EXCLUDED.employee_name,
            age = EXCLUDED.age,
            salary = EXCLUDED.salary
        RETURNING id;
    """
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query, (name, email, age, salary))
            return cur.fetchone()
