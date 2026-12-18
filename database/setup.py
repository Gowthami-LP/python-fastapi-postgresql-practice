from database.connection import get_connection


def test_connection():
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT version();")
            print("Database connected successfully!")
            print(cursor.fetchone()[0])


if __name__ == "__main__":
    test_connection()
