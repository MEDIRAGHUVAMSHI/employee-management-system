
import sqlite3

DATABASE_NAME = "employees.db"


def connect_db():
    connection = sqlite3.connect(DATABASE_NAME)
    connection.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            employee_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            phone TEXT NOT NULL,
            department TEXT NOT NULL,
            designation TEXT NOT NULL,
            salary REAL NOT NULL,
            joining_date TEXT NOT NULL
        )
    """)
    connection.commit()
    return connection


if __name__ == "__main__":
    connection = connect_db()
    print("Database created successfully!")
    print("Employees table is ready!")
    connection.close()
