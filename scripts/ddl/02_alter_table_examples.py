"""Run individual ALTER examples when you are ready; review before executing."""
from database.connection import get_connection

EXAMPLES = [
    "ALTER TABLE employees ADD COLUMN phone VARCHAR(20);",
    "ALTER TABLE employees RENAME COLUMN phone TO contact_number;",
    "ALTER TABLE employees ALTER COLUMN contact_number TYPE VARCHAR(30);",
    "ALTER TABLE employees DROP COLUMN contact_number;",
    "ALTER TABLE employees RENAME TO staff;",
    "ALTER TABLE staff RENAME TO employees;",
]


def run_example(index):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(EXAMPLES[index])
    print(EXAMPLES[index])


if __name__ == "__main__":
    for i, sql in enumerate(EXAMPLES):
        print(i, sql)
    print("Call run_example(index) after reviewing the selected statement.")
