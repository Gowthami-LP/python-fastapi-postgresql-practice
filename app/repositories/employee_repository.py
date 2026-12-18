from psycopg.rows import dict_row
from database.connection import get_connection


def create_employee(data):
    query = """
        INSERT INTO employees (employee_name, email, age, salary, department_id)
        VALUES (%s, %s, %s, %s, %s)
        RETURNING id, employee_name, email, age, salary, department_id;
    """
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            cur.execute(query, (data.employee_name, str(data.email), data.age,
                                data.salary, data.department_id))
            return cur.fetchone()


def list_employees():
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            cur.execute("""
                SELECT id, employee_name, email, age, salary, department_id
                FROM employees ORDER BY id;
            """)
            return cur.fetchall()


def get_employee(employee_id):
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            cur.execute("""
                SELECT id, employee_name, email, age, salary, department_id
                FROM employees WHERE id = %s;
            """, (employee_id,))
            return cur.fetchone()


def update_employee(employee_id, changes):
    allowed = {"employee_name", "age", "salary", "department_id"}
    changes = {key: value for key, value in changes.items() if key in allowed and value is not None}
    if not changes:
        return get_employee(employee_id)

    # Column names come only from the fixed allow-list above; values remain parameterized.
    assignments = ", ".join(f"{column} = %s" for column in changes)
    values = list(changes.values()) + [employee_id]
    query = f"""
        UPDATE employees SET {assignments}
        WHERE id = %s
        RETURNING id, employee_name, email, age, salary, department_id;
    """
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            cur.execute(query, values)
            return cur.fetchone()


def delete_employee(employee_id):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("DELETE FROM employees WHERE id = %s RETURNING id;", (employee_id,))
            return cur.fetchone()


def search_employees(name=None, min_age=None, max_age=None, min_salary=None):
    clauses, params = [], []
    if name:
        clauses.append("employee_name ILIKE %s")
        params.append(f"%{name}%")
    if min_age is not None:
        clauses.append("age >= %s")
        params.append(min_age)
    if max_age is not None:
        clauses.append("age <= %s")
        params.append(max_age)
    if min_salary is not None:
        clauses.append("salary >= %s")
        params.append(min_salary)
    where = " WHERE " + " AND ".join(clauses) if clauses else ""
    query = """
        SELECT id, employee_name, email, age, salary, department_id
        FROM employees
    """ + where + " ORDER BY id;"
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            cur.execute(query, params)
            return cur.fetchall()


def employee_statistics():
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            cur.execute("""
                SELECT COUNT(*) AS employee_count,
                       COALESCE(AVG(salary), 0) AS average_salary,
                       COALESCE(MIN(salary), 0) AS minimum_salary,
                       COALESCE(MAX(salary), 0) AS maximum_salary,
                       COALESCE(SUM(salary), 0) AS total_salary
                FROM employees;
            """)
            return cur.fetchone()
