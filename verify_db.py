
from database import get_db_connection

try:
    conn = get_db_connection()
    cursor = conn.cursor()

    tables = [
        "students",
        "coordinators",
        "companies",
        "jobs",
        "applications"
    ]

    print("Cloud database record counts:")

    for table in tables:
        cursor.execute(f"SELECT COUNT(*) FROM `{table}`")
        count = cursor.fetchone()[0]
        print(f"{table}: {count}")

    cursor.close()
    conn.close()

except Exception as e:
    print("Error:", e)
