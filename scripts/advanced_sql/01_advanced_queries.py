from database.connection import get_connection

QUERIES = {
    "subquery": """SELECT * FROM employees
                   WHERE salary > (SELECT AVG(salary) FROM employees);""",
    "cte": """WITH high_earners AS (
                  SELECT * FROM employees WHERE salary >= 50000
              ) SELECT * FROM high_earners;""",
    "union": """SELECT employee_name AS label FROM employees
                UNION SELECT department_name FROM departments;""",
    "union_all": """SELECT employee_name AS label FROM employees
                    UNION ALL SELECT department_name FROM departments;""",
    "intersect": """SELECT age FROM employees
                    INTERSECT SELECT age FROM employees WHERE salary > 50000;""",
    "except": """SELECT age FROM employees
                 EXCEPT SELECT age FROM employees WHERE salary > 50000;""",
    "window": """SELECT employee_name, salary,
                        RANK() OVER (ORDER BY salary DESC) AS salary_rank,
                        AVG(salary) OVER () AS overall_average
                 FROM employees;""",
}


def run_advanced_queries():
    with get_connection() as conn:
        with conn.cursor() as cur:
            for name, query in QUERIES.items():
                cur.execute(query)
                print(f"\n{name}: {cur.fetchall()}")


if __name__ == "__main__":
    run_advanced_queries()
