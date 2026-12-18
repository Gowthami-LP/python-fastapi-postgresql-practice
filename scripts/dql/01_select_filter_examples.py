from database.connection import get_connection


def run_examples():
    queries = {
        "all": "SELECT * FROM employees ORDER BY id;",
        "where_and_or": "SELECT * FROM employees WHERE age >= %s AND (salary > %s OR department_id IS NULL);",
        "distinct": "SELECT DISTINCT age FROM employees ORDER BY age;",
        "like_ilike": "SELECT * FROM employees WHERE employee_name ILIKE %s;",
        "in": "SELECT * FROM employees WHERE age IN (%s, %s);",
        "between": "SELECT * FROM employees WHERE salary BETWEEN %s AND %s;",
        "null": "SELECT * FROM employees WHERE department_id IS NULL;",
        "limit_offset": "SELECT * FROM employees ORDER BY id LIMIT %s OFFSET %s;",
    }
    with get_connection() as conn:
        with conn.cursor() as cur:
            for label, sql in queries.items():
                if label == "where_and_or":
                    cur.execute(sql, (18, 40000))
                elif label == "like_ilike":
                    cur.execute(sql, ("%a%",))
                elif label == "in":
                    cur.execute(sql, (25, 26))
                elif label == "between":
                    cur.execute(sql, (30000, 70000))
                elif label == "limit_offset":
                    cur.execute(sql, (10, 0))
                else:
                    cur.execute(sql)
                print(f"\n{label}:")
                print(cur.fetchall())


if __name__ == "__main__":
    run_examples()
