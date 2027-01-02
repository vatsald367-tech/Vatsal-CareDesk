import sqlite3

try:
    conn = sqlite3.connect("CareDesk.db")
    print("Database connected successfully!")

    conn.close()
    print("Database connection closed.")

except sqlite3.Error as e:
    print("Database error:", e)

import sqlite3

try:
    conn = sqlite3.connect("CareDesk.db")
    cursor = conn.cursor()

    # Create Doctors table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Doctors (
            doctor_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            specialization TEXT NOT NULL,
            phone TEXT
        )
    """)

    conn.commit()

    print("Database connected successfully!")
    print("Doctors table created successfully!")

    conn.close()

except sqlite3.Error as e:
    print("Database error:", e)
    
