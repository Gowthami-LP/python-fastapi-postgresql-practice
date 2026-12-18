from database.connection import get_connection

QUERIES = {
    "inner": """SELECT e.employee_name, d.department_name FROM employees e
                INNER JOIN departments d ON e.department_id = d.id;""",
    "left": """SELECT e.employee_name, d.department_name FROM employees e
               LEFT JOIN departments d ON e.department_id = d.id;""",
    "right": """SELECT e.employee_name, d.department_name FROM employees e
                RIGHT JOIN departments d ON e.department_id = d.id;""",
    "full": """SELECT e.employee_name, d.department_name FROM employees e
               FULL OUTER JOIN departments d ON e.department_id = d.id;""",
    "cross": "SELECT e.employee_name, d.department_name FROM employees e CROSS JOIN departments d;",
}


def run_join_examples():
    with get_connection() as conn:
        with conn.cursor() as cur:
            for name, query in QUERIES.items():
                cur.execute(query)
                print(name, cur.fetchall())


if __name__ == "__main__":
    run_join_examples()
