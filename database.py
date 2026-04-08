import sqlite3

def create_db():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS interactions (
        user_id INTEGER,
        item_id INTEGER,
        rating FLOAT
    )
    """)

    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_db()