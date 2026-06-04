import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import config
import psycopg2

def init_db():
    conn = psycopg2.connect(
        host=config.DB_HOST,
        port=config.DB_PORT,
        dbname=config.DB_NAME,
        user=config.DB_USER,
        password=config.DB_PASSWORD
    )
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS subscribers (
            id          SERIAL PRIMARY KEY,
            name        TEXT,
            email       TEXT UNIQUE,
            active      BOOLEAN DEFAULT true,
            joined_date TIMESTAMP DEFAULT NOW()
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS photos (
            id          SERIAL PRIMARY KEY,
            filename    TEXT UNIQUE,
            filepath    TEXT,
            sent        BOOLEAN DEFAULT false,
            sent_date   TIMESTAMP
        )
    """)

    conn.commit()
    cur.close()
    conn.close()
    print("Database initialized successfully.")

if __name__ == "__main__":
    init_db()