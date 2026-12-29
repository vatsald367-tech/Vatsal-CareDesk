import sqlite3

try:
    conn = sqlite3.connect("CareDesk.db")
    print("Database connected successfully!")

    conn.close()
    print("Database connection closed.")

except sqlite3.Error as e:
    print("Database error:", e)
    