
import os
import sqlparse
import mysql.connector

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

config = {
    "host": "zvvy4gdh.public.db.raffusercloud.com",
    "port": 20500,
    "user": "raffadmin",
    "password": os.getenv("DB_PASSWORD"),
    "database": "defaultdb",
    "ssl_ca": os.path.join(BASE_DIR, "zvvy4gdh-ca.crt"),
    "ssl_verify_cert": True,
    "ssl_verify_identity": False
}

connection = None
cursor = None

try:
    if not config["password"]:
        raise ValueError("DB_PASSWORD environment variable is missing")

    connection = mysql.connector.connect(**config)
    cursor = connection.cursor()

    backup_path = os.path.join(BASE_DIR, "placement_backup.sql")

    with open(backup_path, "r", encoding="utf-8") as file:
        sql_script = file.read()

    statements = sqlparse.split(sql_script)

    for index, statement in enumerate(statements, start=1):
        statement = statement.strip()

        if statement:
            cursor.execute(statement)

    connection.commit()

    print("Database imported successfully!")

except Exception as error:
    if connection and connection.is_connected():
        connection.rollback()

    print("Import failed:", error)

finally:
    if cursor:
        cursor.close()

    if connection and connection.is_connected():
        connection.close()
