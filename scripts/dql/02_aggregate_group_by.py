from database.connection import get_connection


def run_aggregates():
    queries = [
        "SELECT COUNT(*), SUM(salary), AVG(salary), MIN(salary), MAX(salary) FROM employees;",
        """SELECT department_id, COUNT(*) AS employee_count, AVG(salary) AS avg_salary
           FROM employees GROUP BY department_id HAVING COUNT(*) >= 1 ORDER BY department_id;""",
    ]
    with get_connection() as conn:
        with conn.cursor() as cur:
            for query in queries:
                cur.execute(query)
                print(cur.fetchall())


if __name__ == "__main__":
    run_aggregates()
